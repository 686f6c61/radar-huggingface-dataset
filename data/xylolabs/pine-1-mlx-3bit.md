# Xylolabs/Pine-1-MLX-3bit

## Resumen

Pine-1-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Pine-1, un MoE de 35B de parametros totales y 3B activos desarrollado por Xylolabs a partir de Qwen4-35B-A3B. El modelo base esta entrenado para razonamiento, codigo y coreano, lee imagenes, dispone de una ventana de contexto de 1M tokens y de una cabeza MTP (multi-token prediction) nativa.

Esta variante reduce el peso en disco a 29,56 GB (frente a los 61,15 GB de la version MLX-8bit) para ejecutarse en Apple Silicon con memoria unificada, con un requisito recomendado de 48 GB o mas. Es relevante porque permite correr localmente un MoE de 35B con contexto de 1M en Macs de gama alta, a cambio de una perdida medible de fidelidad frente al BF16: 90,31 % de acuerdo top-1 y un KL medio de 0,04764 en las pruebas del autor.

El repo incluye los pesos de vision en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`), pero `mlx-lm` solo ejecuta texto y no usa ninguno de los dos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con cabeza MTP nativa y torre de vision separada; familia Qwen4 |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit MLX (esta build); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible en la model card; el modelo base esta entrenado para coreano, ademas de ingles por los benchmarks |
| Licencia | Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | safetensors en formato MLX (`model-vision.safetensors` en BF16, `model-mtp.safetensors` en 8-bit) |
| Tamano del repo | 29,6 GB (29,56 GB segun la model card) |
| Libreria | mlx / mlx-lm |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE con 35B de parametros totales y 3B activos, derivado de Qwen4-35B-A3B mediante entrenamiento adicional de Xylolabs orientado a razonamiento, codigo y coreano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la cabeza MTP (multi-token prediction) nativa, que permite decodificacion especulativa; los benchmarks del autor se publicaron con MTP desactivado. El modelo incorpora ademas una torre de vision en BF16 que, segun la model card, no se usa en `mlx-lm`, por lo que esta build solo ejecuta texto. El modo thinking se controla mediante `reasoning_effort` con tres niveles (`low`, `high`, `xhigh`) o se desactiva con `enable_thinking: false`.

La cuantizacion a 3 bits se evalua frente al BF16 en WikiText-2, chat y splits held-out: KL medio de 0,04764, acuerdo top-1 del 90,31 % y 7/7 respuestas correctas en el conjunto de preguntas de control del autor.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable en tres niveles de esfuerzo.
- Generacion de codigo: HumanEval+ de 91,8 % y LiveCodeBench v6 de 58,9 % en BF16.
- Matematicas: MATH-500 de 84,3 % y AIME 26 de 85,6 % en BF16.
- Soporte de tool calling / function calling: BFCL de 80,6 % en BF16.
- Razonamiento agente multi-paso: AutomationBench 1.0 de 41,7 % y 1.5 de 53,3 % en BF16.
- Capacidades multilingues centradas en coreano (CLIcK 82,2 %, KMMLU-Pro 71,4 %, KoBALT 60,1 %, HAE-RAE 66,4 %) e ingles.
- Capacidad de vision en el modelo base (MMMU-Pro 69,7 %), no operativa en esta build de `mlx-lm`.
- Cabeza MTP nativa para decodificacion especulativa (incluida en el repo en 8 bits, no usada por `mlx-lm`).
- Contexto de hasta 1M tokens.

## Casos de uso

- Asistente de programacion local en Mac: con 29,56 GB de pesos y 3B parametros activos, el modelo cabe en un Mac de 48 GB o mas y ofrece HumanEval+ de 91,8 % en BF16, adecuado para autocompletado y refactorizacion sin salida a la nube.
- Atencion al cliente en coreano: los resultados en KoBALT (60,1 %), HAE-RAE (66,4 %) y KMMLU-Pro (71,4 %) lo hacen util para soporte multi-turno en coreano con la ventana de 1M tokens para historiales largos.
- Agentes con tool calling: BFCL de 80,6 % y AutomationBench de 41,7 % permiten integrarlo en flujos de automatizacion con llamadas a funciones, aunque el rendimiento en tareas agente complejas queda por debajo de Qwen4.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada, con la advertencia de la degradacion propia de la cuantizacion a 3 bits.
- Razonamiento matematico asistido: MATH-500 de 84,3 % y AIME 26 de 85,6 % en BF16 lo sitúan como opcion para tutoria o verificacion de ejercicios, activando el modo thinking en nivel `high` o `xhigh`.
- Prototipado offline en Apple Silicon: al no requerir GPU dedicada, sirve para desarrollo y pruebas de pipelines de generacion de texto en portatiles y equipos de escritorio Mac.
- Evaluacion de cuantizaciones: el repo publica curvas de KL y acuerdo top-1 por tamano, util para decidir entre 3, 4, 6 y 8 bits segun la memoria disponible.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a Pine-1 en BF16 (datos del autor, `mlx-lm` nativo):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| MLX-6bit | 47,98 GB | 0,00962 | 95,75 % | 0,00480 | 0,01117 | 0,00853 | 7/7 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71 % | 0,01016 | 0,02629 | 0,01902 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31 % | 0,02462 | 0,06698 | 0,04764 | 7/7 |

Benchmarks del modelo base Pine-1 en BF16 (no de los ficheros MLX; greedy, MTP desactivado):

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|
| AIME 26 / GPQA | 85,6 / 84,6 | 93,3 / 85,1 | 90,0 / 86,9 | 93,3 / 80,3 | 73,3 / 78,3 | 60,0 / 61,1 |
| MATH-500 / HLE | 84,3 / 16,8 | 81,0 / 17,8 | 79,0 / 31,2 | 88,2 / 14,0 | 86,8 / 11,4 | 86,4 / 11,0 |
| MMLU-Pro / SuperGPQA | 82,6 / 61,8 | 84,6 / 66,5 | 82,7 / 59,8 | 80,4 / 59,8 | 79,2 / 53,4 | 74,8 / 49,7 |
| LCB v6 / HumanEval+ | 58,9 / 91,8 | 56,6 / 91,8 | 71,4 / 94,5 | 55,4 / 95,1 | 59,4 / 89,6 | 41,7 / 90,2 |
| IFEval EN / IFBench | 88,4 / 47,7 | 89,6 / 45,9 | 96,3 / 86,9 | 86,7 / 81,1 | 74,8 / 48,0 | 83,7 / 48,0 |
| CLIcK / KMMLU-Pro | 82,2 / 71,4 | 82,7 / 72,2 | 90,8 / 75,6 | 84,9 / 72,5 | 81,0 / 68,0 | 74,2 / 61,4 |
| KoBALT / HAE-RAE | 60,1 / 66,4 | 60,1 / 64,0 | 65,4 / 68,3 | 58,9 / 69,0 | 48,9 / 63,2 | 36,1 / 62,0 |
| AutomationBench 1.0 / BFCL | 41,7 / 80,6 | 46,7 / 77,8 | 13,3 / 75,4 | 1,7 / 65,1 | - / 78,2 | - / 80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3 / 69,7 | 82,2 / 72,3 | - | - | - | - |

Segun el autor, con limites iguales Pine-1 supera a Qwen4 en 3 puntos en MATH-500 y queda por detras en AIME, SuperGPQA, CSAT, MMMU-Pro y, de forma clara, en AutomationBench; el resto de diferencias esta dentro de 3 puntos. En el CSAT 2027 (preguntas de texto, sobre 352,5): Solar 327,7, Mi:dm 303,7, Qwen4 296,6, Pine-1 278,5, EXAONE 201,7, Raon 161,1, Kanana 154,8.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas en Apple Silicon; el repo pesa 29,56 GB, por lo que 32 GB es el minimo teorico ajustado y 48 GB deja margen para el contexto KV.
- Inferencia en Mac con chip de la serie M (M1/M2/M3/M4 Pro, Max o Ultra); no hay soporte CUDA en esta build.
- No cabe en GPU consumer con 24 GB (RTX 4090) por el tamano de los pesos en esta cuantizacion; para NVIDIA habria que usar otra build del modelo base.
- Despliegue: `mlx-lm` desde el pull request 2140 (ninguna release publica, la mas reciente es 0.32.2, conoce Qwen4). Instalacion indicada por el autor: `pip install "mlx-lm @ git+https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17"`.
- Ejecucion: `mlx_lm.generate --model Xylolabs/Pine-1-MLX-3bit --temp 0.6 --top-p 0.95`; en modo thinking `--chat-template-config '{"reasoning_effort":"low"}'` (valores `low`, `high`, `xhigh`), y sin thinking `--chat-template-config '{"enable_thinking":false}'` con temperatura 0,7 y top-p 0,80.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pine-1-MLX-3bit | 35B totales / 3B activos | 1M | Apache-2.0 | Hugging Face, MLX | Cuantizacion 3-bit; top-1 90,31 % frente al BF16 |
| Pine-1 (BF16) | 35B / 3B | 1M | Apache-2.0 | Hugging Face | Referencia completa con vision y MTP |
| Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Hugging Face | Modelo origen; mejor en AIME, SuperGPQA, CSAT, MMMU-Pro y AutomationBench |
| Solar 4.5 | no disponible | no disponible | no disponible | no disponible | Lidera IFBench (86,9) y LiveCodeBench v6 (71,4); 151 de 200 respuestas en coreano contenian chino segun el autor |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | no disponible | Mejor MATH-500 (88,2) y HumanEval+ (95,1) del grupo comparado |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad frente al BF16: KL medio de 0,04764 y acuerdo top-1 del 90,31 %, con peor comportamiento en held-out (KL 0,06698) que en chat (0,02462).
- El repo incluye pesos de vision y MTP que `mlx-lm` no utiliza: en esta build no hay capacidades multimodales ni decodificacion especulativa.
- Requiere instalar `mlx-lm` desde un pull request sin fusionar; ninguna release publica soporta Qwen4, lo que implica riesgo de cambios de API y falta de soporte estable.
- Solo funciona en Apple Silicon con memoria unificada; no hay despliegue en CUDA con esta build.
- La model card no especifica los idiomas soportados oficialmente ni el dataset de entrenamiento; el soporte multilingue fuera de coreano e ingles no esta verificado.
- Riesgo de mezcla de idiomas documentado por el autor en modelos comparables (151 de 200 respuestas en coreano de Qwen4 contenian chino); Pine-1 registro 0 casos en esa prueba, pero el fenomeno es relevante en el ecosistema.
- Rendimiento por debajo de Qwen4 en tareas agente (AutomationBench 1.5: 53,3 frente a 82,2) y en razonamiento matematico de competicion (AIME 26: 85,6 frente a 93,3).
- Los benchmarks publicados corresponden al modelo en BF16, no a esta cuantizacion de 3 bits; las cifras reales de esta build seran inferiores.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial con atribucion; revisar `LICENSE` y `NOTICE` del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Modelo base Pine-1: https://huggingface.co/Xylolabs/Pine-1
- Modelo origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Benchmarks del modelo base: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Pull request de mlx-lm con soporte para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Web de Xylolabs: https://xylolabs.com/en/
