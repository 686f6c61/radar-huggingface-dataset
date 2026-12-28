# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-35B-A3B, realizada por Xylolabs y distribuida en formato MLX para su uso con las librerias `mlx-lm` y `oMLX` en hardware de Apple Silicon. El modelo base es un transformer de tipo mixto de expertos (MoE) con un total de 35 000 millones de parametros y 3 000 millones activos por token, orientado a generacion de texto conversacional, razonamiento y codigo. Esta variante reduce el peso del repositorio a 21,6 GB y mantiene una divergencia KL media de 0,018223 frente al modelo BF16 en WikiText-2, con un 94,53 % de acuerdo top-1.

La cuantizacion conserva los pesos del lenguaje y anade un drafter de decodificacion especulativa MTP de 8 bits (`model-mtp.safetensors`, 905 MB) para acelerar la generacion en `oMLX >= 0.8.6rc1`. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial y modificaciones. El modelo piensa por defecto mediante etiquetas think y puede configurarse para responder de forma directa desactivando `enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (archivo de modelo `qwen3_5_moe`), transformer |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes oficiales en 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` en 8 bits |
| Tamano del repositorio | 21,6 GB |
| Libreria | mlx-lm, oMLX |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 35 000 millones de parametros totales y 3 000 millones activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. Esta variante es una conversion a MLX seguida de cuantizacion a 4 bits realizada por Xylolabs; no se ha reentrenado el modelo, por lo que la informacion sobre datos de entrenamiento, tokens, composicion del dataset y tecnicas de alineacion (RLHF, DPO) no esta disponible en la informacion proporcionada.

La innovacion tecnica destacable de esta release es la inclusion de un drafter MTP (multi-token prediction) de 8 bits en `model-mtp.safetensors` (905 MB, 44 tensores `language_model.mtp.*`), que permite decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. Ademas, la cuantizacion 4-bit mantiene una divergencia KL media de 0,018223 en WikiText-2, 0,019602 en chat y 0,033360 en texto held-out, con un acuerdo top-1 del 94,53 %, 96,07 % y 94,16 % respectivamente respecto al modelo BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de pensamiento activado por defecto mediante etiquetas think.
- Respuesta directa sin traza de razonamiento desactivando `enable_thinking` en la configuracion del chat template.
- Generacion de codigo y asistencia a agentes de programacion (la model card incluye un prompt listo para agentes de coding).
- Decodificacion especulativa mediante drafter MTP de 8 bits en `oMLX >= 0.8.6rc1`.
- Integracion con `mlx-lm` (version 0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo local en Apple Silicon: el modelo se ejecuta con `mlx-lm` en un Mac con chip M-series y permite autocompletado, explicacion y refactorizacion sin enviar codigo a servicios externos, con 3B parametros activos por token para reducir latencia.
- Chat conversacional en local: mediante `mlx_lm.chat` se pueden mantener conversaciones multi-turno con un modelo de 35B totales que cabe en 21,6 GB, adecuado para prototipos de asistentes privados.
- Generacion acelerada con decodificacion especulativa: en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`, el drafter MTP de 8 bits acelera la generacion en tareas de texto largo donde la latencia por token es critica.
- Razonamiento con traza explicita: activando el modo think por defecto se obtienen cadenas de razonamiento para tareas de matematicas, logica y analisis, utiles en entornos de investigacion que requieren inspeccionar el proceso.
- Agentes de programacion autonomos: la model card proporciona un prompt para agentes de coding que ejecutan el modelo en `mlx-lm`, adecuado para tareas de edicion de codigo en repositorios locales.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16 y frente a las variantes 3, 6 y 8 bits, lo que permite elegir el equilibrio tamano/precision en funcion del presupuesto de memoria del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al modelo BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 21,63 GB | 0,018223 | 94,53 % | 0,019602 | 96,07 % | 0,033360 | 94,16 % |
| Xylolabs MLX 8-bit | 37,73 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % |
| Xylolabs MLX 6-bit | 29,70 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % |
| Xylolabs MLX 3-bit | 17,44 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el repositorio ocupa 21,6 GB, por lo que se recomienda al menos 24 GB de memoria unificada en Apple Silicon para cargar los pesos 4-bit con margen para la cache KV.
- GPU recomendadas: chips Apple M-series con 24 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No aplica a GPU NVIDIA/AMD porque el formato es MLX exclusivo de Apple Silicon.
- Cabe en GPUs de consumo: si, en Mac con chip M-series de 24 GB o superior; no es compatible con RTX 4090 ni otras GPU de consumo convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP puede reducir la latencia por token pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | 4 bits MLX | 21,63 GB | Apache 2.0 |
| Xylolabs Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | 8 bits MLX | 37,73 GB | Apache 2.0 |
| Xylolabs Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | 6 bits MLX | 29,70 GB | Apache 2.0 |
| Xylolabs Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | 3 bits MLX | 17,44 GB | Apache 2.0 |

La comparativa con modelos de otros autores (GGUF, transformers o formatos equivalentes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de plataforma: los pesos estan en formato MLX y solo se ejecutan en Apple Silicon con `mlx-lm` u `oMLX`; no son compatibles con llama.cpp, vLLM, TGI ni GPUs NVIDIA.
- Perdida de precision por cuantizacion: la divergencia KL de 0,018223 en WikiText-2 implica diferencias medibles frente al modelo BF16; las variantes 6 y 8 bits son mas fieles si la memoria lo permite.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido factualmente incorrecto; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin datos del modelo base.
- Longitud de contexto: no disponible; debe consultarse la model card del modelo base antes de desplegar en produccion.
- Modo think por defecto: las respuestas incluyen traza de razonamiento salvo que se desactive `enable_thinking`, lo que consume mas tokens en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; consultar el archivo `NOTICE` por las condiciones de la conversion.
- El recuento de parametros no ha sido verificado por Hugging Face y las cifras de tamano y memoria son estimaciones basadas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
