# wiiiktor/chopper-0.31B

## Resumen

Chopper 0.31B es un modelo de reranking y compresión de contexto desarrollado por el usuario wiiiktor, construido como un fine-tuning de `jhu-clsp/mmBERT-base`. Su particularidad es que combina en un único forward pass dos tareas que habitualmente requieren dos modelos separados: la puntuación de relevancia de cada pasaje recuperado (reranking) y la extracción literal de las frases exactas que responden a la pregunta (chops), sin reescritura alguna. Esto lo hace especialmente útil en pipelines RAG donde se quiere reducir el contexto enviado al generador sin perder la trazabilidad de las citas.

El modelo tiene 0.31B parámetros, licencia MIT y un tamaño de repositorio de 0.6 GB. Según la model card, procesa 20 fragmentos (~2.400 tokens) en aproximadamente 50 ms sobre una RTX 3090. Ha sido evaluado en MTEB, donde ocupa el primer puesto en WikipediaRerankingMultilingual, RuBQReranking y StackOverflowDupQuestions a fecha de diciembre de 2026, y obtiene un nDCG@10 de 0.973 en un holdout multilingüe de 8 idiomas.

Es relevante ahora porque la compresión de contexto se ha convertido en un cuello de botella de coste en sistemas RAG: en lugar de enviar todos los pasajes recuperados al LLM generador, Chopper devuelve únicamente las frases relevantes (típicamente el 2-5% del texto), reduciendo tokens de entrada y mejorando la precisión de las citas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en `jhu-clsp/mmBERT-base` (transformer encoder) |
| Parametros totales | 0.31B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona lotes de 20 fragmentos, ~2.400 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (evaluado en inglés, ruso, japonés, francés, chino, polaco y holdout de 8 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chopper 0.31B es un cross-encoder derivado de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT. El modelo recibe la pregunta junto con un lote de pasajes y, en un solo forward pass, produce para cada pasaje una distribución sobre tokens que se interpreta de dos formas: la media de p(KEEP) de los 16 tokens más probables actúa como puntuación de relevancia (reranking), y la secuencia de tokens marcados como KEEP delimita las frases literales que responden a la pregunta (chops). No reescribe el texto: extrae subcadenas exactas del pasaje original.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque referencia el dataset `wiiiktor/chopper_demo` y el repositorio `wiiiktor/chopper_demo` con la receta de entrenamiento. Para listas de más de 50 candidatos, el pipeline `chopper-rag` (versión ≥ 0.1.11) aplica un reranking por rondas: bloques de 50, los mejores 25 de cada bloque leídos juntos y los mejores 10 releídos una vez más.

## Capacidades

- Reranking de pasajes: asigna una puntuación de relevancia a cada fragmento recuperado, con nDCG@10 de 0.973 en un holdout multilingüe de 8 idiomas.
- Compresión de contexto: extrae las frases exactas que responden a la pregunta (chops), típicamente el 2-5% del texto, sin reescritura.
- Multilingüe: evaluado en inglés, ruso, japonés, francés, chino y polaco, además de un holdout de 8 idiomas.
- Reranking de listas largas: soporta más de 50 candidatos mediante rondas de reranking en el pipeline `chopper-rag`.
- Integración RAG: API de Python (`Chopper.from_pretrained` y `ch.run`) orientada a pipelines de recuperación.
- No soporta tool calling, agentes ni generación de texto: es un modelo de ranking, no un LLM generativo.

## Casos de uso

- Compresión de contexto en RAG: dado un conjunto de pasajes recuperados, Chopper devuelve solo las frases relevantes, reduciendo los tokens enviados al LLM generador y el coste de inferencia.
- Reranking de segunda etapa: se coloca tras un retriever denso (por ejemplo, `uibk-embedding-v1`) para reordenar el top 100 de candidatos; en HotpotQAHardNegatives alcanza nDCG@10 de 0.876.
- Sistemas de citas verificables: al devolver citas literales (chops) en lugar de texto reescrito, facilita la trazabilidad y la auditoría de las respuestas generadas.
- Búsqueda multilingüe: adecuado para motores de búsqueda o asistentes que operan en varios idiomas, con resultados destacados en ruso, japonés y consultas multilingües de Wikipedia.
- Deduplicación de preguntas: útil en foros o sistemas de soporte para detectar preguntas duplicadas (StackOverflowDupQuestions, AskUbuntuDupQuestions).
- Atención al cliente con base documental: reduce el contexto enviado al modelo generador manteniendo las frases exactas de la documentación que responden a la consulta.
- Pipelines de búsqueda en producción de baja latencia: ~50 ms por consulta de 20 fragmentos en RTX 3090 permite integrarlo en flujos interactivos.

## Benchmarks y rendimiento

Reranking multilingüe (nDCG@10, holdout de 8 idiomas, 400 consultas):

| Modelo | nDCG@10 |
|---|---|
| Chopper 0.31B | 0.973 |
| bge-reranker-v2-m3 | 0.984 |
| Qwen3-Reranker-0.6B | 0.977 |

MTEB (rango entre todos los modelos con resultado en cada tarea, a 9 de diciembre de 2026):

| Tarea | Puntuación | Rango |
|---|---|---|
| WikipediaRerankingMultilingual | 0.964 | #1 de 249 |
| RuBQReranking (ruso) | 0.816 | #1 de 212 |
| StackOverflowDupQuestions | 0.687 | #1 de 200 |
| VoyageMMarcoReranking (japonés) | 0.766 | #4 de 201 |
| SyntecReranking (francés) | 0.840 | #49 de 151 |
| AskUbuntuDupQuestions | 0.652 | #54 de 260 |
| AlloprofReranking (francés) | 0.738 | #67 de 201 |
| T2Reranking (chino) | 0.668 | #72 de 235 |

Pipeline de dos etapas (no listado en el leaderboard):

| Tarea | Puntuación |
|---|---|
| HotpotQAHardNegatives nDCG@10 (reranking del top 100 de uibk-embedding-v1) | 0.876 |
| HotpotQA-PLHardNegatives | 0.757 |

Referencia: el mejor modelo único del board en HotpotQAHardNegatives es gemini-embedding-001 con 0.870.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0.6 GB en safetensors; en fp16 la inferencia requiere aproximadamente 0.7-1 GB de VRAM, más el espacio para activaciones y lotes de pasajes.
- GPU recomendadas: RTX 3090 (referencia de la model card, ~50 ms por consulta de 20 fragmentos), RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: el paquete `chopper-rag` (pip install chopper-rag) es la vía oficial; al ser un modelo safetensors de la familia transformers, también puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput: ~50 ms por consulta de 20 fragmentos (~2.400 tokens) en RTX 3090 según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper 0.31B | 0.31B | no disponible | 0.973 | MIT | Hugging Face |
| bge-reranker-v2-m3 | no disponible | no disponible | 0.984 | no disponible | Hugging Face |
| Qwen3-Reranker-0.6B | 0.6B | no disponible | 0.977 | no disponible | Hugging Face |

Chopper 0.31B ofrece un nDCG@10 ligeramente inferior a bge-reranker-v2-m3 y Qwen3-Reranker-0.6B en el holdout multilingüe, pero añade la capacidad de compresión de contexto (chops) en el mismo forward pass y tiene licencia MIT. En MTEB ocupa el primer puesto en tres tareas de reranking.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; solo puntúa y extrae frases.
- Riesgo de alucinación bajo en el sentido de reescritura (las chops son literales), pero puede seleccionar frases irrelevantes o incompletas si la recuperación inicial es deficiente.
- Sesgos: no documentados en la model card; al derivar de mmBERT-base hereda los sesgos del corpus multilingüe de entrenamiento.
- Limitaciones de contexto: la model card no especifica la longitud máxima de entrada; el pipeline está optimizado para lotes de 20 fragmentos (~2.400 tokens) y listas largas requieren rondas de reranking.
- Idiomas: aunque es multilingüe, el rendimiento varía notablemente por idioma (0.964 en Wikipedia multilingüe frente a 0.668 en T2Reranking chino).
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero conviene verificar las condiciones del modelo base `jhu-clsp/mmBERT-base`.
- Dependencia del pipeline `chopper-rag` (≥ 0.1.11) para el reranking de listas largas; sin él, el comportamiento con más de 50 candidatos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wiiiktor/chopper-0.31B
- Repositorio principal (variantes y resultados completos): https://huggingface.co/wiiiktor/chopper_mmbert
- Dataset de demo: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Código, receta de entrenamiento y benchmarks: https://github.com/wiiiktor/chopper_demo
- Detalles del pipeline: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- PR de MTEB results: https://github.com/embeddings-benchmark/results/pull/870
- PR de MTEB código: https://github.com/embeddings-benchmark/mteb/pull/5926
- PR de MTEB código: https://github.com/embeddings-benchmark/mteb/pull/5974
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
