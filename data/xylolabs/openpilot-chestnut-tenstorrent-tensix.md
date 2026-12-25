# Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix

## Resumen

Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix es un port a hardware de Tenstorrent (arquitectura Tensix, en concreto chip Blackhole) de los 18 checkpoints big driving (Chestnut) del proyecto commaai/openpilot_driving_models, que a su vez son el modelo de conduccion autonoma de extremo a extremo de openpilot. El repositorio esta mantenido por Xylolabs y contiene los pesos convertidos a un formato propio denominado `bf16x2`, ejecutables con TT-NN (tt-metal) sobre chips Tensix.

No es un modelo de lenguaje generativo, sino un modelo de conduccion nivel 2 que predice la trayectoria y el comportamiento del vehiculo a partir de imagenes de camara. Es relevante ahora (2026) porque demuestra que el modelo de openpilot puede ejecutarse con inferencia pura sobre silicio RISC-V/Tensix y alcanzar entre 1,88 y 2,24 FPS en un unico chip Blackhole p300c con paridad numerica muy alta frente a ONNX Runtime FP32 (PCC minima 0,999999).

El repo ocupa 19,8 GB en total (los 18 checkpoints), y el checkpoint raiz (`bf16x2/`) corresponde a la version mas reciente, Impala (`0468a55e`, 2026-12-17). El modelo base upstream se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion end-to-end (modelo driving de commaai/openpilot), formato `bf16x2` con tiles BF16 alto + residuo y sesgos en FP32 |
| Parametros totales | Aproximadamente 1,75 mil millones (los pesos ocupan 1.747.750.140 bytes en BF16 para Impala); numero exacto de parametros no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision/control por frames, no un LLM con ventana de contexto) |
| Tipos de cuantizacion | `bf16x2` (par BF16 + residuo BF16, sesgos FP32); no se declaran otras cuantizaciones |
| Idiomas soportados | no disponibles (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | Tiles binarios propios para TT-NN/Tenstorrent (`bf16x2`), no safetensors ni GGUF |
| Libreria | ttnn |
| Hardware objetivo | Tenstorrent Blackhole p300c (arquitectura Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos de conduccion de openpilot (commaai), que combinan una torre de vision que procesa imagenes de camara con una cabecera recurrente que emite la trayectoria futura y las predicciones de comportamiento del vehiculo. El port de Xylolabs no entrena el modelo: convierte los checkpoints oficiales al esquema `bf16x2` para que TT-NN los ejecute sobre Tensix. En ese esquema, cada matriz de pesos se descompone en dos tiles BF16 (parte alta y residuo) y los sesgos se mantienen en FP32, lo que permite acercarse numericamente a la inferencia FP32 de referencia.

El proceso de validacion consistio en una prueba de paridad recurrente (2 semillas x 4 frames) frente a ONNX Runtime FP32 en un unico chip Blackhole p300c (TT-QuietBox 2, TT-NN, batch 1). Se publican 18 checkpoints: Cinque v2 hasta Impala, con fechas entre 2026-10 y 2026-12-17. Las mediciones de latencia provienen del interprete eager en Python de `bf16x2` (sin captura de traza), con FPS calculado como 1000 / mediana en milisegundos. No se aportan datos sobre el dataset de entrenamiento original, numero de tokens, RLHF/DPO ni innovaciones en el bucle de entrenamiento.

## Capacidades

- Prediccion de trayectoria y control de conduccion de extremo a extremo a partir de imagenes de camara.
- Inferencia recurrente frame a frame sobre secuencias (validada con 2 semillas x 4 frames).
- Ejecucion en un unico chip Tenstorrent Blackhole p300c con batch 1.
- Salidas numericas equivalentes a ONNX Runtime FP32 (PCC minima 0,999999240 en Impala; 0,999999961 en checkpoints anteriores).
- Variante de condicionamiento de comportamiento (checkpoint Behavior Conditioning).
- Compatible con el ecosistema tt-metal / TT-NN.
- No soporta generacion de texto, codigo, tool calling, agentes, vision general-purpose, audio ni capacidades multilingues (no es un LLM).

## Casos de uso

- **Validacion de integracion en silicio Tenstorrent**: usar los checkpoints para comprobar que el pipeline de openpilot produce las mismas salidas en Tensix que en ORT FP32, comparando PCC por frame y descartando regresiones de kernel.
- **Prototipado de conduccion autonoma en hardware RISC-V/Tensix**: ejecutar el modelo sobre un chip Blackhole de bajo consumo (2,09 FPS en Impala con interprete eager) como banco de pruebas antes de portar a un vehiculo.
- **Estudio de ruptura numerica en `bf16x2`**: comparar la desviacion de cada checkpoint frente a FP32 y analizar como evoluciona el error con la recalibracion de kernels TT-NN.
- **Benchmarking de rendimiento en TT-QuietBox 2**: medir latencia, potencia y FPS de los 18 checkpoints con el interprete eager como linea base antes de introducir captura de traza o compilacion de kernels.
- **Reproduccion de incidentes en openpilot**: dado un log concreto y una version de openpilot, ejecutar el checkpoint correspondiente (p. ej. Mountain Dew v0.11.2) fuera del coche en hardware Tensix para depurar comportamiento.
- **Investigacion academica sobre conduccion end-to-end en aceleradores no-GPU**: usar los datos de paridad y latencia publicados como referencia en articulos comparativos sobre ASIC de IA frente a HPC convencional.

## Benchmarks y rendimiento

Datos publicados en la model card (interprete eager Python, batch 1, chip Blackhole p300c, FPS = 1000 / mediana):

| Checkpoint | Fecha | Bytes de pesos | FPS (Blackhole) | Mediana (ms) | PCC minima |
|---|---|---:|---:|---:|---:|
| Impala (`0468a55e`, raiz) | 2026-12-17 | 1.747.750.140 | 2,09 | 478,79 | 0,999999240 |
| Impala v2 (`3b61cf0d`) | 2026-12-15 | 1.752.781.804 | 2,24 | 446,35 | 0,999999961 |
| Behavior Conditioning | 2026-12-09 | 1.755.010.356 | 2,15 | 464,61 | 0,999999951 |
| Warthog | 2026-12-09 | 1.752.781.804 | 2,24 | 446,69 | 0,999999961 |
| Springbock | 2026-12-09 | 1.752.781.804 | 1,88 | 532,54 | 0,999999961 |
| Mountain Dew (v0.11.2) | 2026-10-13 | 1.804.221.300 | 2,01 | 497,51 | 0,999999961 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K (el modelo no es un LLM). El repositorio incluye un BENCHMARKS.md con el indice completo de los 18 checkpoints y metricas de latencia, potencia y paridad, no incluido en la informacion proporcionada.

## Requisitos de hardware

- **Hardware objetivo**: un unico chip Tenstorrent Blackhole p300c (arquitectura Tensix); el entorno de pruebas declarado es TT-QuietBox 2 con TT-NN y batch 1.
- **VRAM**: no aplica (no es GPU). El checkpoint Impala ocupa 1.747.750.140 bytes de pesos en `bf16x2`, aproximadamente 1,75 GB; el resto de memoria depende del runtime TT-NN (no publicado).
- **GPU consumer**: no soportado; el formato `bf16x2` y la libreria ttnn estan orientados a Tensix, no a CUDA/ROCm.
- **Opciones de despliegue**: TT-NN sobre tt-metal (`tenstorrent/tt-metal`); no se publican planes para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput declarados**: 1,88-2,24 FPS en interprete eager sin captura de traza (446-533 ms por frame segun checkpoint).
- **Almacenamiento**: 19,8 GB para el repositorio completo con los 18 checkpoints; descarga selectiva de un unico checkpoint (`bf16x2/*`) disponible con `hf download`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix | Port `bf16x2` de openpilot Chestnut | ~1,75 GB en pesos BF16 | Tenstorrent Blackhole (Tensix/TT-NN) | MIT | Hugging Face (43 descargas) |
| commaai/openpilot_driving_models | Modelos oficiales de openpilot | no disponible en la informacion | GPU / ONNX Runtime FP32 (referencia de paridad) | MIT | Hugging Face |
| Alternativas de conduccion end-to-end comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros ports de openpilot a Tensix ni checkpoints comparables de conduccion end-to-end ejecutados en ASIC de Tenstorrent.

## Limitaciones y advertencias

- El modelo es de conduccion (ADAS/big driving), no un modelo de lenguaje: no ofrece generacion de texto, codigo, razonamiento, tool calling ni capacidades multilingues.
- Las metricas publicadas corresponden a un interprete eager en Python sin captura de traza; en produccion el rendimiento real dependera de la compilacion de kernels y de la version de tt-metal.
- La paridad numerica con ONNX Runtime FP32 es extremadamente alta (PCC > 0,999999), pero la exactitud funcional de la conduccion en carretera no se ha validado en la informacion proporcionada.
- Los 18 checkpoints son versiones distintas del modelo upstream; usar uno incorrecto (por ejemplo, `Mountain Dew` cuando se necesite `Impala`) puede producir resultados inconsistentes con una build concreta de openpilot.
- El repo ocupa 19,8 GB si se descarga completo; conviene usar `--include` para bajar solo el checkpoint deseado.
- Las descargas (43) y likes (0) son muy bajas, lo que sugiere que no existe validacion comunitaria amplia del port.
- Nota de marcas: el proyecto es comunitario, no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Se recomienda revisar `BENCHMARKS.md` y la guia del Model Zoo antes de desplegar en produccion, porque la model card no detalla requisitos de memoria/driver ni versiones minimas de tt-metal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix
- Modelo base (commaai): https://huggingface.co/commaai/openpilot_driving_models
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-chestnut-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repo de assets/referencia de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Archivo de benchmarks incluido en el repo: BENCHMARKS.md (path relativo dentro del repositorio de Hugging Face)
