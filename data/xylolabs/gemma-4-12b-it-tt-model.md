# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

`Xylolabs/gemma-4-12B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo denso `google/gemma-4-12B-it` sobre aceleradores Tenstorrent Blackhole (`P150` de un chip y `P300` de dos chips) mediante un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es una cuantizacion en formato `bfp4` (block floating point de 4 bits empaquetado) del modelo base de Google, acompanada de scripts de instalacion, kernels TT-NN y configuracion de servido.

Su relevancia radica en que ofrece una via concreta para servir un modelo de 12.000 millones de parametros en hardware no-GPU (ASIC Tensix), con metricas de rendimiento publicadas y un flujo reproducible de un solo comando (`tt-model pull` / `tt-model serve`). El bundle expone unicamente el modelo de texto (entrada de texto, salida de texto) y esta pensado para despliegue monousuario con un contexto por defecto de 4.352 tokens.

La ficha se basa exclusivamente en la informacion de la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-12B-it`), ejecutado sobre TT-NN en Tenstorrent Blackhole |
| Parametros totales | 12B (segun el identificador del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en el servido incluido |
| Tipos de cuantizacion | `bfp4` empaquetado (block floating point de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor del bundle; los pesos conservan la licencia upstream Apache-2.0) |
| Formato de pesos | Pesos cargados desde `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` (revision `64fc328c87c6`), formato especifico de Tenstorrent/TT-NN; no se indica GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-12B-it`, una arquitectura transformer densa de 12.000 millones de parametros en version instruida. Xylolabs no reentrena el modelo: produce una cuantizacion `bfp4` (block floating point de 4 bits empaquetado) y un conjunto de artefactos de ejecucion para el stack Tenstorrent (`tensix-runner`, `tensix-kernels`, `ttnn==0.83.0`). El servido se expone como servidor HTTP compatible con OpenAI, con decodificacion greedy en dispositivo por defecto y modo de traza simple de decodificacion (MTP desactivado en las mediciones publicadas).

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no se documentan en la informacion disponible. En cuanto a innovaciones del bundle, destacan: compilacion de kernels TT-NN a cache en el primer arranque (cada longitud de prompt nueva se compila una vez), soporte de ejecucion en dos chips con tensor parallelism (TP2) en `P300`, y gestion de resultados de tool calling en el formato propio del modelo (cambio registrado el 27 de diciembre de 2026).

## Capacidades

- Generacion de texto en un unico turno y en conversaciones multi-turno (pipeline `text-generation`).
- Soporte de tool calling / function calling: el servido incluye una comprobacion especifica (`tt-model check --tools`) y gestiona resultados de herramientas en el formato del modelo.
- Capacidades de modelo instruido del base `gemma-4-12B-it` (razonamiento y codigo), aunque el bundle solo sirve el modelo de texto.
- Modo de decodificacion greedy determinista por defecto en dispositivo.
- Contexto de 4.352 tokens por defecto, con soporte de concurrencia limitado a un unico usuario (`max_num_seqs: 1`).
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada (el bundle sirve explicitamente "text in, text out").

## Casos de uso

- Servicio de chat monousuario en hardware Tenstorrent: desplegar el modelo como endpoint HTTP compatible con OpenAI para un unico usuario o flujo interno, aprovechando la ventana de 4.352 tokens y el servido llave en mano con `tt-model serve`.
- Asistentes de codigo con tool calling: usar `--tools` y el formato de resultados de herramientas del modelo para integrar el endpoint en agentes de programacion que invocan funciones locales.
- Prototipado y evaluacion de hardware no-GPU: medir latencia y consumo (73,3 W en `P150`; 121,0 W en `P300`) de un modelo de 12B en ASIC Tensix frente a GPU, con metricas reproducibles de TTFT y tokens/s.
- Despliegue en entornos con presupuesto termico estricto: el perfil `P300` (dos chips TT-QuietBox 2, 125 W TDP por chip) ofrece 57,71 tokens/s de generacion con 162,4 ms de TTFT, adecuado para equipos de escritorio o laboratorio con refrigeracion limitada.
- Inferencia local de bajo consumo energetico: con 1,605 J/token en `P150`, es viable para tareas por lotes de generacion de texto donde la eficiencia energetica prima sobre la concurrencia.
- Automatizacion de pipelines de evaluacion: el cache de kernels TT-NN permite fijar longitudes de prompt frecuentes y reducir el coste de compilacion en arranques sucesivos, util para suites de pruebas repetitivas.
- Integracion en agentes via prompt de arranque: la tarjeta facilita que un agente de codigo ejecute la instalacion y el servido del bundle de forma desatendida en una maquina Linux x86_64 con Blackhole.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del servido (ISL 512, OSL 128, 1 usuario, batch 1, decodificacion trazada simple, ttnn 0.83.0, 4 Hz hwmon):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 | 1 chip, bfp4 empaquetado (tg512: 45,70; d4096: 43,36) |
| p300 | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 | 2 chips TP2, bfp4 empaquetado (tg512: 59,03; d4096: 55,32) |

La propia tarjeta indica 59,03 tokens/s de decodificacion en regimen estable en el perfil `P300` TP2. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: al menos un chip Tenstorrent Blackhole (`P150`); dos chips para `P300` con TP2 (`--chips 2`).
- Sistema operativo: Linux x86_64; requiere `TT-KMD >= 2.11`.
- VRAM/HBM: no se publica la memoria necesaria del dispositivo en la informacion disponible; los pesos se cuantizan a `bfp4` empaquetado para caber en la memoria de un chip Blackhole.
- Consumo: 73,3 W en `P150` y 121,0 W en `P300` (TT-QuietBox 2 con 125 W TDP por chip).
- Compatibilidad con GPU convencionales (A100, H100, RTX 4090, consumer): no disponible; el bundle esta atado a TT-NN y a Blackhole.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull` / `tt-model serve` / `tt-model check`), sobre `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`; servidor HTTP compatible con OpenAI en el puerto 20000 por defecto. No se referencia soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (la etiqueta `vllm` aparece en los tags, sin detalle adicional en la tarjeta).
- Latencia y throughput: TTFT de 206,7 ms (`P150`) y 162,4 ms (`P300`) con ISL 512; generacion de 44,48 y 57,71 tokens/s respectivamente; procesamiento de prompt de 2.476,6 y 3.155,7 tokens/s.
- Provisionado: SFPI 7.96.0 se instala automaticamente en el venv del bundle si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-tt-model` | 12B denso, bfp4 | 4.352 tokens | 44,48 tok/s (P150) / 57,71 tok/s (P300), TTFT 162-207 ms | Apache-2.0 | Bundle Tenstorrent en HF |
| `google/gemma-4-12B-it` (base) | 12B denso | No disponible en la informacion proporcionada | No disponible | Apache-2.0 (segun la tarjeta) | Modelo base en HF |
| `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` | 12B denso, pesos Tenstorrent | No disponible | No disponible | Apache-2.0 (upstream) | Pesos en HF |

No se dispone de datos de comparativas con alternativas de otros fabricantes en la informacion proporcionada; los tres elementos listados representan el propio linaje del modelo (base, pesos y bundle de despliegue) y no alternativas equivalentes de terceros.

## Limitaciones y advertencias

- El bundle sirve exclusivamente el modelo de texto ("text in, text out"); cualquier capacidad multimodal del modelo base queda fuera del alcance de este despliegue.
- Contexto por defecto limitado a 4.352 tokens y concurrencia de un solo usuario (`max_num_seqs: 1`): no es adecuado para cargas multiusuario sin cambios de configuracion.
- Requiere hardware propietario Blackhole y Linux x86_64 con `TT-KMD >= 2.11`; no es ejecutable en GPU ni en CPU.
- La cuantizacion `bfp4` introduce perdida de precision respecto al modelo base; no se publican evaluaciones de calidad comparativas.
- La primera ejecucion compila kernels TT-NN en cache y puede alargar el arranque; longitudes de prompt nuevas se compilan una vez.
- La decodificacion es greedy por defecto, lo que limita la diversidad de las respuestas si no se ajusta.
- Al ser un proyecto comunitario independiente, no cuenta con respaldo ni soporte oficial de Tenstorrent Inc.; las marcas mencionadas pertenecen a sus propietarios.
- La licencia Apache-2.0 del bundle no exime de revisar la licencia upstream de los pesos; la tarjeta afirma que se conserva Apache-2.0, pero las condiciones de uso comercial deben verificarse en la fuente original.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan analisis especificos en la informacion disponible.
- Idiomas soportados no declarados en las etiquetas de HF; no asumir cobertura multilingue sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tt-model/
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
