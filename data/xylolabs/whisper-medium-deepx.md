# Xylolabs/whisper-medium-DEEPX

## Resumen

whisper-medium-DEEPX es una version cuantizada a INT8 del modelo openai/whisper-medium, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs. El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (769 millones de parametros en la version medium) y esta pensado para ejecutar reconocimiento automatico del habla (ASR) en hardware de borde con aceleracion NPU, en lugar de en GPU de servidor.

La particularidad del despliegue es la particion de computo: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) se encarga del calculo log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El paquete pesa 1,2 GB e incluye 226 grafos DXNN que ocupan 1155,1 MB de memoria del dispositivo.

Es relevante porque demuestra una via practica de servir Whisper medium en una NPU de bajo consumo (tarjeta M.2 PCIe Gen3 x4) con una tasa de error de palabra (WER) muy cercana a la referencia en FP32: 3,56 % frente a 3,53 % sobre 500 clips de LibriSpeech test-clean, con un factor de tiempo real de 0,2428.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) cuantizado a INT8, empaquetado como grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base openai/whisper-medium tiene 769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s por ventana (limite estandar de Whisper) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (solo se evaluo transcripcion en ingles sin timestamps) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a INT8 del checkpoint openai/whisper-medium (commit `abdf7c39ab9d`). No se ha reentrenado: los pesos derivan del modelo original de OpenAI, entrenado sobre datos de audio supervisados a gran escala con la receta estandar de Whisper (encoder-decoder con atencion, prediccion de tokens BPE y multitarea de transcripcion/traduccion). La cuantizacion se materializa en 226 grafos DXNN compilados para la NPU DX-M1.

La innovacion tecnica no esta en el modelo sino en el reparto de trabajo entre NPU y host: la NPU asume las operaciones densas (encoder, proyecciones del decoder y cabeza de vocabulario), y la CPU del host calcula el front-end log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El runtime es `dx-open-runtime`, con un runner en C++20 incluido en el repositorio (`src/whisper_dx.cpp`). Se menciona un runner en Rust como trabajo futuro.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, sobre audio mono de 16 kHz de hasta 30 s por ventana.
- Transcripcion sin timestamps (el prompt del paquete `pack/manifest.txt` esta configurado para transcripcion en ingles sin marcas temporales).
- Salida en IDs de tokens BPE, decodificables con el tokenizer de `openai/whisper-medium`.
- Ejecucion en NPU DEEPX DX-M1 con driver `dxm1-open` en host Linux.
- No se ha evaluado traduccion ni otros idiomas; la model card lo indica explicitamente.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo cabe en 1155,1 MB de memoria de dispositivo en una tarjeta DX-M1 M.2, lo que permite transcribir audio localmente en equipos con restricciones de consumo y sin GPU dedicada.
- Subtitulado y actas de reuniones en ingles: con un factor de tiempo real de 0,2428 (2,687 s para un clip de 11,065 s), el sistema procesa audio mas rapido que en tiempo real, adecuado para transcripcion por lotes en un host modesto (el benchmark uso un Ryzen 5 9600X).
- Pipelines de voz en produccion con requisitos de privacidad: al ejecutarse en NPU local, el audio no sale del dispositivo, lo que encaja en entornos con datos sensibles (sanidad, legal, industria).
- Integracion en aplicaciones de escritorio o embebidas Linux: el runner C++20 con `dx-open-runtime` se compila con `g++` y OpenMP, y se invoca desde linea de comandos, lo que facilita su inclusion en servicios locales.
- Evaluacion y prototipado de ASR en hardware DEEPX: el paquete sirve como referencia reproducible para medir latencia, memoria y WER en DX-M1 frente a whisper.cpp o las cifras publicadas por DEEPX.
- Procesamiento por lotes de grabaciones en ingles: la precision (WER 3,56 % en LibriSpeech test-clean) es practicamente identica a FP32 (3,53 %), por lo que es apta para transcripcion de calidad en dominios cercanos a lectura limpia.

## Benchmarks y rendimiento

Mediciones del autor en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6), host Ryzen 5 9600X, driver `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones, con temperatura de dispositivo igual o inferior a 70 °C:

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 2,687 s (factor de tiempo real 0,2428) |
| Tiempo del encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 500 clips test-clean | 3,56 % (PyTorch FP32: 3,53 %) |

El clip de referencia es `6930-75918-0004` de LibriSpeech test-clean (11,065 s); el WER se calculo sobre 500 clips adicionales de test-clean (10.027 palabras). El repositorio incluye un `BENCHMARKS.md` con comparaciones frente a whisper.cpp y las cifras publicadas por DEEPX, no disponibles en la informacion proporcionada.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 (M.2, PCIe Gen3 x4), con 1155,1 MB de memoria de dispositivo ocupados por los 226 grafos DXNN.
- Host: Linux con el driver `dxm1-open` cargado; el benchmark uso un Ryzen 5 9600X. El runner se compila con `g++ -O3 -std=c++20 -march=native -fopenmp`.
- Memoria del host: con `WHISPER_MODE=fast` se reservan aproximadamente 154 MiB para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.
- GPU: no aplica; el modelo esta empaquetado para NPU DEEPX, no para CUDA ni ROCm.
- Opciones de despliegue: `dx-open-runtime` con el runner C++ incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,687 s por clip de 11,065 s (RTF 0,2428); el encoder consume 1,502 s de ese total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-DEEPX | No disponible (base: 769 M) | 30 s de audio | WER 3,56 % en 500 clips test-clean; RTF 0,2428 en DX-M1 | Apache 2.0 | Hugging Face, formato DXNN |
| openai/whisper-medium (FP32) | 769 M | 30 s de audio | WER 3,53 % en los mismos 500 clips (segun el autor) | Apache 2.0 | Hugging Face, safetensors |
| whisper.cpp (medium) | 769 M | 30 s de audio | Comparativa referenciada en `BENCHMARKS.md`; cifras no disponibles | MIT (software) / Apache 2.0 (pesos) | GitHub, GGUF |
| Cifras publicadas por DEEPX | No disponible | No disponible | Referenciadas en `BENCHMARKS.md`; no disponibles | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ha evaluado transcripcion en ingles sin timestamps; otros idiomas y la tarea de traduccion no fueron evaluadas y no hay garantia de calidad.
- El modelo esta acoplado al hardware DEEPX DX-M1 y al driver `dxm1-open`; no es portable a GPU convencional sin reconvertir los pesos.
- La cuantizacion INT8 introduce una degradacion minima pero medible (WER 3,56 % frente a 3,53 % en FP32); en dominios con ruido, acentos o vocabulario tecnico el impacto puede ser mayor y no esta medido.
- Los benchmarks se tomaron con el dispositivo a 70 °C o menos; el rendimiento en regimen termico sostenido no se documenta.
- El runner C++ es una copia del runtime con el que se cronometro; el runner en Rust esta planificado pero no disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- La licencia Apache 2.0 proviene de openai/whisper-medium; debe revisarse el archivo `NOTICE` para atribuciones.
- Riesgo de alucinacion propio de Whisper en audio con silencios largos o ruido, no mitigado especificamente en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y referencia a tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
