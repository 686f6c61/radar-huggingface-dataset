# Xylolabs/Pine-1-MLX-6bit

## Resumen

Pine-1-MLX-6bit es la cuantizacion en 6 bits para Apple Silicon (MLX) de Pine-1, un modelo MoE de 35B de parametros totales con 3B activos desarrollado por Xylolabs. El modelo original se ha entrenado a partir de Qwen4-35B-A3B y esta orientado a razonamiento, generacion de codigo y coreano, con soporte de vision (lectura de imagenes) y una ventana de contexto de 1M de tokens. La cuantizacion se distribuye en formato safetensors compatible con la libreria `mlx` y ocupa 47,98 GB.

El paquete conserva los pesos de vision en BF16 (`model-vision.safetensors`) y la cabeza MTP (multi-token prediction) en 8 bits (`model-mtp.safetensors`), aunque `mlx-lm` actualmente ejecuta solo el modelo de texto y no utiliza ninguno de los dos componentes. El autor recomienda 64 GB o mas de memoria unificada en Apple Silicon y advierte de que ninguna version publicada de `mlx-lm` soporta todavia la arquitectura Qwen4, por lo que hay que instalar desde la pull request 2140.

Su relevancia actual radica en que permite ejecutar en Mac un modelo MoE de escala 35B con razonamiento, codigo y contexto muy largo, manteniendo una fidelidad del 95,75% en Top-1 frente a la version BF16 del modelo base segun las metricas de degradacion publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen4) con cabeza MTP nativa y modulo de vision |
| Parametros totales | 35B (35B-A3B, segun model card) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits (distribucion principal); pesos de vision en BF16; cabeza MTP en 8 bits |
| Idiomas soportados | No disponibles de forma explicita; la model card menciona coreano y el modelo base es Qwen4 |
| Licencia | Apache-2.0 (Copyright 2026 Jiyong Youn / Xylolabs Inc.) |
| Formato de pesos | safetensors (MLX, 47,98 GB en repo de 48,0 GB) |

## Arquitectura y entrenamiento

Arquitectura de tipo Mixture of Experts heredada de Qwen4-35B-A3B: 35B parametros totales con 3B activos por token, una cabeza de prediccion multi-token (MTP) nativa y un modulo de vision que permite procesar imagenes. El contexto nominal alcanza 1M de tokens. El modelo se ha entrenado a partir de Qwen4-35B-A3B con un post-entrenamiento orientado a razonamiento, codigo y coreano; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La innovacion tecnica mas destacable de esta publicacion no esta en el modelo base, sino en el proceso de cuantizacion en 6 bits para MLX, acompanado de una evaluacion de degradacion frente a BF16 en WikiText-2, chat y conjuntos held-out. Segun esos datos, la version de 6 bits (47,98 GB) obtiene una KL media de 0,00853 y un acuerdo Top-1 del 95,75%, comparado con 0,00677/95,99% en 8 bits (61,15 GB), 0,01880/93,71% en 4 bits (36,15 GB) y 0,04729/90,31% en 3 bits (29,56 GB). Ademas el modelo expone un modo de razonamiento configurable (thinking con niveles `low`, `high` y `xhigh`, o desactivado) mediante la configuracion del chat template.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M de tokens.
- Razonamiento explicito en modo thinking, con tres niveles de esfuerzo (`low`, `high`, `xhigh`) y modo sin razonamiento.
- Generacion de codigo: los benchmarks del modelo base incluyen HumanEval+, LiveCodeBench v6 y Automatizacion (AutomationBench).
- Matematicas y razonamiento cientifico (AIME 2026, MATH-500, GPQA Diamond, HLE).
- Comprension de imagenes mediante el modulo de vision incluido en el repo (MMMU-Pro evaluado en el modelo base; no operativo en `mlx-lm`).
- Tool calling y function calling (BFCL v4 en el modelo base).
- Capacidades de agente y razonamiento multi-paso (AutomationBench 1.0 y 1.5 en el modelo base).
- Multilingue, con enfasis declarado en coreano (CLIcK, KMMLU-Pro, KoBALT-700, HAE-RAE, CSAT).
- Cabeza MTP nativa para prediccion multi-token, incluida en el repo en 8 bits aunque no usada por `mlx-lm`.

## Casos de uso

- Asistente de programacion en local en macOS: el modelo ejecuta generacion de codigo con tool calling y modo thinking en Apple Silicon con 64 GB de memoria unificada, integrandose en flujos de agentes de edicion de codigo mediante `mlx_lm.generate` o `mlx-lm` diplomatico.
- Atencion al cliente multilingue, especialmente en coreano: la ventana de 1M tokens permite mantener historiales conversacionales largos sin truncar, y el modelo base muestra un CSAT 11,1 puntos superior a Qwen4 en la tabla publicada.
- Analisis de documentos largos en local: resumen, busqueda semantica y preguntas sobre contratos, informes o codigo fuente de gran extension aprovechando el contexto de 1M tokens.
- Automatizacion de tareas con agentes: llamadas a funciones (BFCL v4) y razonamiento multi-paso permiten orquestar herramientas en pipelines internos; la cuantizacion de 6 bits reduce el coste de ejecucion local.
- Analisis de imagenes en el modelo base (no en `mlx-lm`): con los pesos de vision en BF16 es posible construir pipelines de extraccion de informacion desde capturas o documentos escaneados, aunque requiere integrar el modulo de vision fuera de `mlx-lm`.
- Evaluacion e investigacion de cuantizacion: la familia MLX 3/4/6/8 bits con metricas de KL y Top-1 por tamano permite estudiar el compromiso precision-memoria en Apple Silicon en modelos MoE.
- Generacion asistida de textos tecnicos en coreano: redaccion de documentacion o correos con baja mezcla de caracteres chinos, aspecto que la model card del modelo base ilustra explicitamente.
- Razonamiento matematico y cientifico: con modo thinking y 1M de contexto, para resolver problemas de competicion o analizar series de resultados con contexto extenso.

## Benchmarks y rendimiento

Metricas de cuantizacion del propio Pine-1-MLX-6bit frente a Pine-1 BF16 en `mlx-lm` (KL menor es mejor; Top-1 mayor es mejor):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 |
| MLX 6-bit | 47,98 GB | 0,00962 | 95,75% | 0,00479 | 0,01117 | 0,00853 |
| MLX 4-bit | 36,15 GB | 0,02062 | 93,71% | 0,00949 | 0,02629 | 0,01880 |
| MLX 3-bit | 29,56 GB | 0,05132 | 90,31% | 0,02356 | 0,06698 | 0,04729 |

Benchmarks del modelo base Pine-1 en BF16 (no del fichero MLX), en porcentaje, mayor es mejor; misma configuracion de prompts y decodificacion greedy para todos:

| Benchmark | Pine-1 | Qwen4 | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|-:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | 96,7 | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | 86,9 | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | 91,2 | 86,8 | 86,4 |
| HLE (texto) | 16,8 | 17,8 | 31,2 | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | 84,6 | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | 66,5 | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | 71,4 | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | 95,1 | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | 96,3 | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | 86,9 | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | 82,1 | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | 46,7 | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | 82,2 | - | - | - | - | - |
| MMMU-Pro | 69,7 | 72,3 | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | 90,8 | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | 75,6 | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | 65,4 | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | 71,5 | 65,2 | 62,3 | - |
| 2027 CSAT (sobre 352,5) | 315,5 | 304,4 | 327,7 | 303,7 | 304,1 | 263,5 | 217,8 |

Nota del autor: Pine-1 va por detras de Qwen4 en AIME, SuperGPQA y AutomationBench y lidera por 11,1 puntos en CSAT; el resto de diferencias queda dentro de 4 puntos. Solar Mini 4.5 lidera en 9 de las 19 filas y Pine-1 en ninguna. La celda marcada con † puede estar subestimada por un evaluador anterior.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 64 GB o mas en Apple Silicon; el repo de pesos ocupa 47,98 GB, por lo que no cabe en configuraciones de 32 GB o menos.
- GPU compatibles: chips Apple Silicon (series M) con Metal y suficiente memoria unificada. No aplica CUDA (A100, H100, RTX 4090) en este formato MLX.
- No cabe en GPU de consumo con 24 GB (por ejemplo, RTX 4090) por el tamano de los pesos en 6 bits; para esos entornos habria que usar las cuantizaciones 4-bit (36,15 GB) o 3-bit (29,56 GB) del mismo modelo o bien otro formato.
- Despliegue: `mlx-lm` instalado desde la pull request 2140 (no hay version estable publicada que soporte Qwen4); el autor indica que la ultima version disponible es 0.32.2. La model card tambien referencia la guia de Model Zoo.
- Parametros de generacion recomendados: modo thinking con `--chat-template-config '{"reasoning_effort":"low"}'` (niveles `low`, `high`, `xhigh`), temperature 0,6 y top-p 0,95; modo sin thinking con `--chat-template-config '{"enable_thinking":false}'`, temperature 0,7 y top-p 0,80.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado (BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1 (base) | 35B totales / 3B activos (MoE) | 1M tokens | CSAT 315,5; MMLU-Pro 82,6; BFCL v4 80,6 | Apache-2.0 | Hugging Face (Xylolabs) |
| Pine-1-MLX-6bit | 35B totales / 3B activos | 1M tokens | Top-1 95,75% frente a BF16; KL media 0,00853 | Apache-2.0 | Hugging Face (48,0 GB) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | AIME 93,3; SuperGPQA 66,5; AutomationBench 1.5 82,2 | no disponible en esta ficha | Hugging Face (Qwen) |
| Solar Mini 4.5 | no disponible | no disponible | Lidera en 9 de 19 benchmarks; LiveCodeBench v6 71,4 | no disponible | no disponible en esta ficha |
| Raon-1 | no disponible | no disponible | AIME 2026 96,7; BFCL v4 82,1 | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de lenguaje, aplicable en especial a dominios con HLE bajo (16,8 en texto) y preguntas de conocimiento muy especifico.
- Idiomas: la informacion sobre idiomas soportados no esta disponible de forma explicita; la documentacion se centra en coreano y el entrenamiento parte de Qwen4, por lo que el rendimiento en castellano no esta documentado.
- El fichero MLX-6bit introduce una degradacion medible frente a BF16: Top-1 del 95,75% y KL media de 0,00853, con mayor perdida relativa en conjuntos held-out (KL 0,01117) que en chat (0,00479).
- El modo vision no esta operativo en `mlx-lm`; los pesos de vision se distribuyen aparte y no son cargados por la libreria, de modo que las capacidades de imagen no estan disponibles en este flujo de ejecucion.
- La cabeza MTP tampoco se usa en `mlx-lm`, por lo que la ventaja de decodificacion especulativa del modelo base no se aprovecha en este paquete.
- Compatibilidad: ninguna version estable de `mlx-lm` soporta Qwen4; es obligatorio instalar desde la pull request 2140, lo que supone riesgo de incompatibilidades al actualizar la libreria.
- Licencia Apache-2.0 permite uso comercial con atribucion y conservacion del NOTICE, pero la distribucion se limita a entornos Apple Silicon por el formato MLX; para uso en GPU NVIDIA/AMD haria falta otra cuantizacion.
- Requisito de memoria alto: 48 GB de pesos mas overhead implica 64 GB o mas de memoria unificada; los Mac de 32 GB o inferiores no pueden ejecutar esta variante.
- Los benchmarks de la tabla principal corresponden al modelo base en BF16 y no al fichero MLX-6bit, por lo que no deben interpretarse como rendimiento medido de la cuantizacion salvo las metricas KL/Top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request 2140 de mlx-lm (soporte Qwen4): https://github.com/ml-explore/mlx-lm/pull/2140
- Web de Xylolabs: https://xylolabs.com/en/
- BENCHMARKS.md (modelo base): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (repo MLX-6bit): https://huggingface.co/Xylolabs/Pine-1-MLX-6bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md (repo MLX-6bit): https://huggingface.co/Xylolabs/Pine-1-MLX-6bit/blob/main/BENCHMARKS.md
