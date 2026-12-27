# Xylolabs/Pine-1-MLX-6bit

## Resumen

Pine-1-MLX-6bit es una cuantizacion de 6 bits para Apple Silicon (formato MLX) del modelo Pine-1 de Xylolabs, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos (35B-A3B) derivado de Qwen4-35B-A3B y ajustado para razonamiento, codigo y coreano. La model card indica que lee imagenes, dispone de 1M de tokens de contexto y de una cabeza MTP nativa.

Esta variante pesa 47,98 GB y esta pensada para ejecutarse en Macs con Apple Silicon y memoria unificada de 64 GB o mas mediante `mlx-lm`. El repositorio incluye tambien los pesos de vision en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`), aunque `mlx-lm` en su version actual solo procesa texto y no hace uso de ninguno de los dos.

Su relevancia practica radica en que la cuantizacion de 6 bits mantiene un acuerdo de Top-1 del 95,75% respecto al modelo en BF16 con una reduccion de tamano cercana al 27% frente a la version de 8 bits (61,15 GB), lo que permite ejecutar un MoE de rango 35B en hardware de consumo de gama alta. La licencia es Apache-2.0, sin restricciones de uso comercial conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, base Qwen4-35B-A3B, con cabeza MTP nativa y torre de vision |
| Parametros totales | 35B (35B-A3B, segun model card) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | 6 bits (esta build); el autor publica tambien builds de 8, 4 y 3 bits |
| Idiomas soportados | no disponible (la model card menciona coreano de forma destacada y benchmarks en coreano, ingles y chino) |
| Licencia | Apache-2.0 (Copyright 2026 Jiyong Youn / Xylolabs Inc.) |
| Formato de pesos | MLX safetensors (repo de 48,0 GB); pesos de vision en BF16 y cabeza MTP en 8 bits |
| Libreria | mlx / mlx-lm (requiere PR 2140 para soporte de Qwen4) |
| Tamano del repo | 48,0 GB (47,98 GB segun model card) |
| Modelo base | Xylolabs/Pine-1 |

## Arquitectura y entrenamiento

Pine-1 es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que le permite un coste de inferencia propio de un modelo de 3B pese a su capacidad de representacion de 35B. Se entrena a partir de Qwen4-35B-A3B (Xylolabs) y la model card indica que esta especializado en razonamiento, generacion de codigo y coreano. Incluye una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) nativa, lo que facilita decodificacion especulativa.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el tipo de atencion (full attention o hibride con atencion lineal) mas alla de la ventana declarada de 1M de tokens. La build de 6 bits se genera con la herramienta de cuantizacion de MLX y mantiene independientes los pesos de vision (BF16) y la cabeza MTP (8 bits), que `mlx-lm` no carga en su version actual.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M de tokens declarado.
- Razonamiento con modo thinking configurable (`reasoning_effort`: `low`, `high` o `xhigh`) mediante el chat template, ademas de modo sin thinking (`enable_thinking: false`).
- Generacion de codigo, con resultados destacados en HumanEval+ (91,8), LiveCodeBench v6 (58,9) e IFEval (88,4) segun los benchmarks del modelo base en BF16.
- Matematicas y razonamiento formal: AIME 2026 (85,6), MATH-500 (84,3) y GPQA Diamond (84,6).
- Tool calling y function calling: BFCL v4 con 80,6 puntos y AutomationBench 1.0 con 41,7.
- Capacidad multimodal de vision: MMMU-Pro con 69,7; requiere cargar `model-vision.safetensors`, no soportado por `mlx-lm` en la version actual.
- Competencia linguistica fuerte en coreano (CLIcK 82,2, KMMLU-Pro 71,4, KoBALT-700 60,1, HAE-RAE 1.1 69,0 y 2027 CSAT 315,5 sobre 352,5).
- Prediccion multi-token (cabeza MTP nativa) para decodificacion especulativa si el runtime la soporta.

## Casos de uso

- **Asistente de programacion local en Mac**: con 47,98 GB y `mlx-lm` sobre Apple Silicon de 64 GB, se puede desplegar un asistente de codigo con tool calling (BFCL v4 de 80,6) totalmente en local, sin envio de codigo propietario a terceros, apropiado para equipos con politicas estrictas de privacidad.
- **Agente de automatizacion de tareas multi-paso**: los resultados en AutomationBench 1.0 (41,7) y BFCL v4 (80,6) lo hacen adecuado para pipelines agenteicos con llamadas a funciones, comprobaciones intermedias y razonamiento encadenado usando el modo thinking.
- **Analisis de repositorios o documentos largos**: la ventana declarada de 1M tokens permite pasar ficheros completos o historiales extensos sin troceado agresivo, util para revisiones de codigo, resumenes de documentacion tecnica o analisis de logs.
- **Atencion al cliente en coreano**: los benchmarks de idioma coreano (KoBALT-700 60,1, HAE-RAE 69,0) y la puntuacion en CSAT (315,5 sobre 352,5, 11,1 puntos por encima de Qwen4) lo posicionan para chatbots de soporte en coreano con contexto conversacional largo.
- **Analisis de imagenes en local (si se integra la torre de vision)**: cargando `model-vision.safetensors` con un runtime MLX que lo soporte, sirve para extraccion de informacion de capturas, diagramas o documentos escaneados sin salir del equipo, con MMMU-Pro de 69,7 como referencia.
- **Evaluacion de calidad de cuantizacion en un flujo MLX**: el repositorio publica `accuracy-by-size.csv` y `BENCHMARKS.md` con KL de WikiText-2, chat y held-out, util para comparar 8/6/4/3 bits antes de decidir el compromiso memoria-calidad en produccion.
- **Generacion de codigo en entornos de investigacion**: LiveCodeBench v6 de 58,9 y HumanEval+ de 91,8 permiten usarlo como generador de parches o tests en prototipos academicos con licencia Apache-2.0 sin friccion legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible; los datos siguientes son del modelo base Pine-1 en BF16 y de la comparativa de fidelidad de cuantizacion frente a BF16.

Calidad de cuantizacion frente a BF16 (MLX, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| **MLX-6bit** | **47,98 GB** | **0,00962** | **95,75%** | **0,00479** | **0,01117** | **0,00853** | **7/7** |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71% | 0,00949 | 0,02629 | 0,01880 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31% | 0,02356 | 0,06698 | 0,04729 | 7/7 |

Benchmarks de Pine-1 en BF16 (porcentaje, mayor es mejor, decodificacion greedy):

| Benchmark | Pine-1 | Qwen4 | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|-:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | **96,7** | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | **86,9** | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | **91,2** | 86,8 | 86,4 |
| HLE, text | 16,8 | 17,8 | **31,2** | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | **84,6** | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | **66,5** | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | **71,4** | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | **95,1** | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | **96,3** | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | **86,9** | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | **82,1** | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | **46,7** | 13,3 | 1,7 | 10,0 | no disponible | no disponible |
| AutomationBench 1.5 | 53,3 | **82,2** | no disponible | no disponible | no disponible | no disponible | no disponible |
| MMMU-Pro | 69,7 | **72,3** | no disponible | no disponible | no disponible | no disponible | no disponible |
| CLIcK | 82,2 | 82,7 | **90,8** | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | **75,6** | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | **65,4** | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | **71,5** | 65,2 | 62,3 | no disponible |
| 2027 CSAT (de 352,5) | 315,5 | 304,4 | **327,7** | 303,7 | 304,1 | 263,5 | 217,8 |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas en Apple Silicon (la model card lo indica explicitamente para esta build).
- Tamano en disco: 47,98 GB solo de pesos del modelo, mas espacio temporal durante la carga.
- No cabe en GPUs de consumo tipo RTX 4090 con 24 GB en esta cuantizacion; requeriria builds de menor bit-width o hardware con memoria adecuada al formato MLX (compatible exclusivamente con Apple Silicon).
- No hay soporte para vLLM, TGI, llama.cpp ni Ollama en esta build: usa `mlx-lm` desde el PR 2140 del repositorio `ml-explore/mlx-lm`, sin version estable que reconozca Qwen4.
- Latencia y throughput no disponibles en la informacion proporcionada.
- Para usar vision o MTP hace falta un runtime MLX que cargue `model-vision.safetensors` y `model-mtp.safetensors`; la build actual de `mlx-lm` solo ejecuta texto.

## Comparativa con modelos similares

| Aspecto | Pine-1-MLX-6bit | Pine-1 (BF16) | Qwen4-35B-A3B | MLX-8bit / 4bit de Pine-1 |
|-|-|-|-|-|
| Parametros | 35B totales / 3B activos | 35B / 3B | 35B / 3B | 35B / 3B |
| Contexto | 1M | 1M | 1M | 1M |
| Tamano | 47,98 GB | pesos BF16 no indicados | pesos BF16 no indicados | 61,15 GB / 36,15 GB |
| Calidad | Mean KL 0,00853, Top-1 95,75% | Referencia | Mejor en AIME, SuperGPQA y AutomationBench | Mean KL 0,00677 (8bit) / 0,01880 (4bit) |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible | Apache-2.0 |
| Ejecucion | Apple Silicon (mlx-lm) | depende del runtime | depende del runtime | Apple Silicon (mlx-lm) |

Frente a modelos comparables de la misma tabla de benchmarks (Solar 4.5, Mi:dm 3.0, Raon-1, EXAONE-4.5 y Kanana-2 Think), Pine-1 no lidera ninguna de las 19 filas y Solar 4.5 lidera 9; sus puntos fuertes relativos son BFCL v4 (80,6) y CSAT (315,5), mientras que queda por debajo de Qwen4 en AIME, SuperGPQA y AutomationBench.

## Limitaciones y advertencias

- La model card indica que Pine-1 esta por detras de Qwen4 en AIME 2026, SuperGPQA y AutomationBench 1.5 (53,3 frente a 82,2), por lo que no es la mejor opcion para tareas de automatizacion compleja ni de razonamiento matematico de alto nivel.
- La build de 6 bits degrada ligeramente frente a 8 bits (Mean KL 0,00853 frente a 0,00677) y frente a BF16; para tareas sensibles conviene validar con evaluacion propia.
- `mlx-lm` solo ejecuta texto en esta build: vision (MMMU-Pro 69,7) y MTP no estan operativos en la version actual, por lo que el contexto multimodal declarado no se aprovecha.
- Requiere instalar `mlx-lm` desde un PR (2140) en lugar de una version publicada, lo que implica riesgo de cambios incompatibles y falta de soporte de largo plazo.
- No funciona fuera de Apple Silicon al estar en formato MLX; en GPUs CUDA o CPU no hay ruta de despliegue directa.
- No hay informacion sobre sesgos, idiomas soportados de forma oficial ni datos de entrenamiento; el foco declarado en coreano sugiere que el rendimiento en castellano no esta garantizado.
- Aunque la licencia Apache-2.0 permite uso comercial, se recomienda revisar `LICENSE` y `NOTICE` del repositorio por atribuciones adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; usar en produccion con verificacion humana o restricciones en tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Build de 4 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Build de 3 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Sitio de Xylolabs: https://xylolabs.com/en/
- Pull request de mlx-lm con soporte de Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Benchmarks del modelo base: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit/blob/main/accuracy-by-size.csv
