# Xylolabs/Pine-1-MLX-4bit

## Resumen

Pine-1-MLX-4bit es la cuantizacion en 4 bits para Apple Silicon (formato MLX) de Pine-1, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos (35B-A3B) desarrollado por Xylolabs. El modelo base se entrena a partir de Qwen4-35B-A3B y esta orientado a razonamiento, generacion de codigo y coreano, con soporte de vision, una ventana de contexto de 1 millon de tokens y una cabeza MTP (multi-token prediction) nativa.

Esta variante concreta reduce el peso en disco a 36,15 GB mediante cuantizacion de 4 bits, lo que permite ejecutar un modelo de 35B en equipos Apple Silicon con memoria unificada de 48 GB o mas. El repositorio conserva ademas los pesos de vision en BF16 y la cabeza MTP en 8 bits, aunque `mlx-lm` solo ejecuta la parte de texto y no utiliza ninguno de los dos.

Su relevancia ahora es practica: demuestra que un MoE de 35B con contexto de 1M puede caber en un portatil o Mac Studio de gama alta, con una perdida de fidelidad medida frente al BF16 (KL medio de 0,01902 y 93,71 % de coincidencia top-1 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP nativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits (variantes publicadas: 8, 6, 4 y 3 bits) |
| Idiomas soportados | Coreano, ingles (orientado a coreano; el resto no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (vision en BF16, MTP en 8 bits) |

## Arquitectura y entrenamiento

Pine-1 emplea una arquitectura de mezcla de expertos derivada de Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incluye una cabeza de prediccion multi-token (MTP) nativa, que permite decodificacion especulativa interna, y un modulo de vision separado en BF16 que no se ejecuta en `mlx-lm`.

El modelo fue entrenado por Xylolabs a partir de Qwen4-35B-A3B con enfasis en razonamiento, codigo y coreano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. La cuantizacion a 4 bits se evalua frente al BF16 con metricas de divergencia KL y coincidencia top-1 en WikiText-2, chat y splits reservados.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (`low`, `high`, `xhigh`) y opcion de desactivarlo.
- Generacion y comprension de codigo (HumanEval+ 91,8 % en BF16).
- Matematicas y razonamiento cientifico (MATH-500 84,3 %, AIME 85,6 % en BF16).
- Vision: lectura de imagenes (MMMU-Pro 69,7 % en BF16), aunque `mlx-lm` no ejecuta los pesos de vision.
- Tool calling y function calling (BFCL 80,6 % en BF16).
- Razonamiento multi-paso y uso en agentes (AutomationBench 1.0 41,7 %, 1.5 53,3 % en BF16).
- Multilingue orientado a coreano e ingles, con baja mezcla de idiomas segun la model card.
- Contexto largo de hasta 1M tokens.
- Cabeza MTP para decodificacion especulativa (no usada por `mlx-lm`).

## Casos de uso

- Asistente local en Mac: ejecucion de un MoE de 35B en Apple Silicon con 48 GB o mas de memoria unificada, sin GPU dedicada, para tareas de razonamiento y codigo en local.
- Atencion al cliente en coreano: conversaciones multi-turno con contexto de hasta 1M tokens, adecuado para historiales largos y documentacion de producto extensa.
- Generacion de codigo asistida: el modelo soporta tool calling (BFCL 80,6 %) y puede integrarse en editores o pipelines para autocompletado y refactorizacion.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar manuales, expedientes o bases de codigo completas en una sola pasada.
- Agentes automatizados: uso de razonamiento multi-paso y function calling para orquestar herramientas en flujos de automatizacion.
- Procesamiento de imagenes cuando se use el stack completo con los pesos de vision en BF16 (fuera de `mlx-lm`), por ejemplo para extraccion de informacion de capturas o documentos escaneados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL por tamano, util para decidir entre 8, 6, 4 y 3 bits segun memoria disponible.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a Pine-1 BF16 en `mlx-lm` (WikiText-2, chat y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| MLX-6bit | 47,98 GB | 0,00962 | 95,75 % | 0,00480 | 0,01117 | 0,00853 | 7/7 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71 % | 0,01016 | 0,02629 | 0,01902 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31 % | 0,02462 | 0,06698 | 0,04764 | 7/7 |

Benchmarks de Pine-1 en BF16 (greedy, MTP desactivado; no son del archivo MLX):

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|
| AIME 26 / GPQA | 85,6/84,6 | 93,3/85,1 | 90,0/86,9 | 93,3/80,3 | 73,3/78,3 | 60,0/61,1 |
| MATH-500 / HLE | 84,3/16,8 | 81,0/17,8 | 79,0/31,2† | 88,2/14,0† | 86,8/11,4 | 86,4/11,0 |
| MMLU-Pro / SuperGPQA | 82,6/61,8 | 84,6/66,5 | 82,7/59,8 | 80,4/59,8 | 79,2/53,4 | 74,8/49,7 |
| LCB v6 / HumanEval+ | 58,9/91,8 | 56,6/91,8 | 71,4/94,5 | 55,4/95,1† | 59,4/89,6 | 41,7/90,2 |
| IFEval EN / IFBench | 88,4/47,7 | 89,6/45,9 | 96,3/86,9 | 86,7/81,1 | 74,8/48,0 | 83,7/48,0 |
| CLIcK / KMMLU-Pro | 82,2/71,4 | 82,7/72,2 | 90,8/75,6 | 84,9/72,5 | 81,0/68,0 | 74,2/61,4 |
| KoBALT / HAE-RAE | 60,1/66,4 | 60,1/64,0 | 65,4/68,3 | 58,9/69,0 | 48,9/63,2 | 36,1/62,0 |
| AutomationBench 1.0 / BFCL | 41,7/80,6 | 46,7/77,8 | 13,3/75,4† | 1,7/65,1† | -/78,2 | -/80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3/69,7 | 82,2/72,3 | - | - | - | - |

Segun la model card, con limites iguales Pine-1 supera a Qwen4 en 3 puntos en MATH-500 y queda por detras en AIME, SuperGPQA, CSAT, MMMU-Pro y AutomationBench; el resto esta a menos de 3 puntos. Solar destaca en IFBench y LiveCodeBench.

## Requisitos de hardware

- VRAM/memoria unificada: 36,15 GB de pesos en 4 bits; la model card recomienda 48 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 48 GB o superior; no aplica a GPU NVIDIA con el formato MLX.
- Cabe en GPU de consumo: si, en Mac con 48 GB o mas; no en GPUs consumer NVIDIA con este formato.
- Despliegue: `mlx-lm` (requiere la version del pull request 2140, ya que la ultima release 0.32.2 no conoce Qwen4), instalada con `pip install "mlx-lm @ git+https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-MLX-4bit | 35B totales / 3B activos | 1M | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Solar 4.5 | no disponible | no disponible | no disponible | no disponible |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | no disponible |

En benchmarks BF16, Pine-1 y Qwen4-35B-A3B estan muy proximos (diferencia menor de 3 puntos en la mayoria de tareas), con ventaja de Pine-1 en MATH-500 y de Qwen4 en AIME, SuperGPQA, MMMU-Pro y AutomationBench. Solar 4.5 lidera en IFBench y LiveCodeBench.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce divergencia frente al BF16: KL medio de 0,01902 y 93,71 % de coincidencia top-1, con mayor degradacion en held-out (KL 0,02629).
- `mlx-lm` no ejecuta los pesos de vision ni la cabeza MTP; el modelo en esta variante es solo de texto.
- Requiere una version de `mlx-lm` no publicada en release (pull request 2140); sin ella no carga Qwen4.
- Dependencia de hardware Apple Silicon: no es ejecutable en GPU NVIDIA con este formato.
- En coreano, la model card reporta 0 respuestas con mezcla de chino en 200 respuestas cotidianas, pero no hay datos equivalentes para otros idiomas.
- El modelo base tiene un rendimiento inferior a Qwen4 en AutomationBench 1.5 (53,3 frente a 82,2), relevante para agentes.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial; consultar `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Benchmarks: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Precisión por tamano: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit/blob/main/accuracy-by-size.csv
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Web de Xylolabs: https://xylolabs.com/en/
