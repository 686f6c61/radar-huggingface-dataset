# Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix

## Resumen

RLDX-1.1-FT-GR1-Tenstorrent-Tensix es una version cuantizada del modelo vision-lenguaje-accion (VLA) RLDX-1.1-FT-GR1 de RLWRLD, empaquetada por Xylolabs para su ejecucion en procesadores Tensix de Tenstorrent. El modelo original esta especializado en manipulacion robotica diestra: recibe cuatro fotogramas de una camara, el estado articular y una instruccion en lenguaje natural, y produce 40 pasos de objetivos articulares para el robot GR-1 de Fourier Intelligence. Esta variante sustituye los pesos en punto flotante por formatos de bloque (BFP8 y BFP4/BFP8 mixto) compatibles con el runtime `tensix-runner`.

La relevancia de esta publicacion radica en que traslada un VLA de ultima generacion a aceleradores de IA de Tenstorrent (Blackhole/Wormhole), abriendo la inferencia robotica a hardware no dependiente de CUDA. El repositorio ocupa 12,2 GB e incluye dos carpetas empaquetadas: `bfp8/` (6,98 GB) y `bfp4/` (5,24 GB), la segunda con matrices decodificadoras GPTQ en BFP4. La validacion se ha realizado con emulacion en GPU en fp32 y con el simulador `ttsim` de Blackhole, sin ejecucion todavia sobre hardware fisico.

Los pesos heredan la licencia RLWRLD Model License v2.0, de caracter no comercial, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action con Multi-Stream Action Transformer (MSAT) sobre backbone VLM preentrenado |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de 4 fotogramas de video + estado articular + instruccion) |
| Tipos de cuantizacion | BFP8 (315 matrices) + BF16 (proyeccion state-encoder); BFP4 GPTQ (126 matrices decodificadoras) + BFP8 (190 matrices) + BF16 en embeddings, normas y sesgos |
| Idiomas soportados | No disponible |
| Licencia | RLWRLD Model License v2.0 (no comercial en la licencia completa; scripts auxiliares en Apache-2.0) |
| Formato de pesos | safetensors empaquetados para `tensix-runner` (carpetas `bfp8/` y `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base, RLDX-1.1-FT-GR1, emplea una arquitectura Multi-Stream Action Transformer (MSAT) que anade tres capacidades funcionales sobre un backbone VLM preentrenado: conciencia de movimiento, memoria a largo plazo y percepcion fisica. La salida se genera mediante flow-matching sobre objetivos articulares, con enmascarado de dimensiones de accion rellenadas (`mask_padded_action_dims=True`) durante el preentrenamiento para evitar que el ruido de flow-matching afecte a articulaciones no utilizadas.

El checkpoint GR-1 esta afinado sobre el dataset GR-1 Tabletop partiendo de RLDX-1.1-PT, que se entreno sobre el corpus RLDX-1 junto a un amplio conjunto de datasets roboticos de codigo abierto con aumento sintetico. Esta version cuantizada no ha sido reentrenada: Xylolabs aplica GPTQ y cuantizacion de bloques flotantes sobre los pesos originales para el formato Tensix. Segun la model card, la arquitectura mejora la velocidad de entrenamiento en 2,27x frente a RLDX-1 y la de inferencia hasta 9,4x en H100 y 3,7x en RTX 5090 en su version original (fp8 y nvfp4).

## Capacidades

- Generacion de acciones robotica de 40 pasos a partir de 4 fotogramas de video de una camara, estado articular e instruccion textual.
- Control de manipulacion diestra de alta dimension (brazos y manos) con enmascarado de articulaciones no usadas.
- Conciencia de movimiento: el modulo de movimiento se activa al usar entrada de video (los checkpoints de imagen no lo usan).
- Memoria a largo plazo y percepcion fisica integradas en el flujo de accion.
- Comprension de instrucciones en lenguaje natural heredada del backbone VLM.
- Inferencia optimizada en hardware Tenstorrent Tensix via `tensix-runner`.
- No se documentan capacidades de tool calling ni de agentes conversacionales; el modelo es de proposito robotico, no de chat general.

## Casos de uso

- Manipulacion de mesa con GR-1: el pipeline nativo (`tensix-runner policy`) consume `observation.safetensors` y produce `action.safetensors` con 40 objetivos articulares; es el uso directo para el que se empaqueta el modelo.
- Despliegue en aceleradores Tenstorrent: equipos que no quieren depender de CUDA pueden ejecutar el VLA en Blackhole o Wormhole con las carpetas BFP8/BFP4.
- Investigacion academica en VLA: comparar el rendimiento de un VLA cuantizado en BFP4/BFP8 frente a la version BF16 con las metricas nMSE, nRMSE y coseno ya publicadas.
- Evaluacion de cuantizacion en pipelines roboticos: usar la carpeta `bfp4/` (5,24 GB) para analizar el impacto de GPTQ BFP4 en la precision de la trayectoria.
- Prototipado en simulacion: el modelo se ha validado con `ttsim` sobre Blackhole en episodios `00-1`/`04-1`, lo que permite probar el flujo antes de adquirir hardware.
- Integracion en laboratorios de robotica con hardware no NVIDIA: reducir la dependencia de proveedor ejecutando el controlador de acciones en un stack Tenstorrent.
- Benchmarking de formato de bloque: servir como referencia para medir la perdida de precision (max nMSE <= 0,001) al pasar de BF16 a BFP4/BFP8.

## Benchmarks y rendimiento

Emulacion en GPU float32 (TF32 desactivado) sobre 16 observaciones frente a BF16 (chunks de 40x29 acciones):

| Carpeta | Casos aprobados | Max nMSE (<=0,001) | Min cos (>=0,995) | Max nRMSE (<=0,05) |
|---|---:|---:|---:|---:|
| BFP8 | 16/16 | 0,00028362 | 0,999859 | 0,0168410 |
| BFP4 | 16/16 | 0,00006168 | 0,999970 | 0,00785340 |

La evaluacion incluye 16 episodios en GPU FP32 y el simulador `ttsim` de Blackhole (episodios `00-1`/`04-1`). No se han ejecutado pruebas sobre hardware Tenstorrent fisico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia nativa en procesadores Tensix de Tenstorrent (Blackhole/Wormhole) mediante `tensix-runner` v0.4.0 o superior y `tensix-bfp-gptq` v0.5.0 o superior.
- Tamaño de pesos empaquetados: 6,98 GB (carpeta `bfp8/`) y 5,24 GB (carpeta `bfp4/`); el repositorio completo ocupa 12,2 GB.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.
- No cabe en consumer GPU con el runtime Tenstorrent; para emulacion en GPU se ha usado float32 (TF32 desactivado) sobre 16 observaciones, lo que exige una GPU de datacenter o workstation con memoria suficiente.
- Opciones de despliegue documentadas: `tensix-runner` (nativo), simulado con `ttsim` de Blackhole. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput sobre hardware fisico Tenstorrent: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1 (BF16, RLWRLD) | No disponible | 4 fotogramas + estado + texto | RLWRLD v2.0 | Hugging Face | Checkpoint original, pre-cuantizacion |
| RLDX-1.1-FT-GR1-Tenstorrent-Tensix (este) | No disponible | 4 fotogramas + estado + texto | RLWRLD v2.0 | Hugging Face | BFP8 / BFP4 GPTQ para Tensix |
| RLDX-1.1-FT-ROBOCASA | No disponible | Video | RLWRLD v2.0 | Hugging Face | Fine-tune sobre RoboCasa Kitchen |
| RLDX-1.1-FT-LIBERO | No disponible | Video | RLWRLD v2.0 | Hugging Face | Fine-tune sobre LIBERO |

No se dispone de comparativas con otros VLA de terceros (OpenVLA, pi-0, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia RLWRLD Model License v2.0: la licencia completa es no comercial; cualquier uso comercial requiere permiso de RLWRLD.
- No se ha ejecutado sobre hardware Tenstorrent fisico; la validacion se limita a emulacion GPU FP32 y al simulador `ttsim`.
- El modelo esta especializado en el robot GR-1 Tabletop; no es de proposito general y no se documentan otros dominios.
- Idiomas soportados no especificados; solo se garantiza la instruccion en el lenguaje del backbone VLM, no disponible explicitamente.
- No se documentan sesgos ni tasas de alucinacion del backbone VLM.
- La cuantizacion BFP4 reduce precision respecto a BF16; aunque los 16 casos de validacion pasan, no se han probado escenarios fuera de la distribucion del dataset de evaluacion.
- El proyecto es independiente y no esta afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son de Tenstorrent.
- Requiere `tensix-runner` >= v0.4.0 y `tensix-bfp-gptq` >= v0.5.0, y la primera compilacion de kernels es lenta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/rldx-1.1-ft-gr1-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: https://arxiv.org/abs/2605.03269
- Project page: https://rlwrld.ai/rldx-1
- Codigo: https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Coleccion de modelos: https://huggingface.co/collections/RLWRLD/rldx-11
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
