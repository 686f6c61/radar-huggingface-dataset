# shak3008/PilotEmbed-BQ

## Resumen

PilotEmbed-BQ es un modelo de embeddings de frases publicado por el usuario shak3008 en Hugging Face, con identificador `shak3008/PilotEmbed-BQ`. Se distribuye en formato `safetensors` con arquitectura BERT y está orientado a tareas de `feature-extraction` y `sentence-similarity`, lo que lo hace apto para sistemas de recuperación de información, búsqueda semántica y clasificación de texto. El repositorio ocupa 0,1 GB y los metadatos del Hub declaran 33.360.000 parámetros de pesos completos.

La model card declara una `model-index` con resultados MTEB bajo el nombre de referencia `bge-small-en-v1.5`, lo que sugiere que el modelo se presenta como una variante o derivado de la familia BGE-small. Es relevante para desarrolladores que necesitan un encoder compacto, de licencia MIT, desplegable en CPU o en GPUs de consumo para indexar y comparar textos en inglés.

El contexto y la dimensión del embedding no están detallados en la información disponible; no obstante, el tamaño de parámetros y la arquitectura BERT son coherentes con un encoder de la familia small de BGE. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT |
| Parametros totales | 33.360.000 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT, según los tags del repositorio, y se integra en el ecosistema `sentence-transformers` para generar embeddings de frases. La tarea principal es `feature-extraction` y la aplicación declarada es `sentence-similarity`. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco se describen innovaciones técnicas concretas como atención lineal o decodificación especulativa.

La model card incluye una `model-index` con el nombre `bge-small-en-v1.5` y resultados MTEB, lo que apunta a una inicialización o ajuste a partir de la familia BGE-small. Sin embargo, la información disponible no confirma el procedimiento exacto de entrenamiento ni las diferencias respecto al modelo base.

## Capacidades

- Generación de embeddings de frases para similitud semántica.
- Extracción de características (`feature-extraction`) mediante `transformers`.
- Clasificación de texto en tareas MTEB como AmazonCounterfactual, AmazonPolarity, AmazonReviews y Banking77.
- Recuperación de información y ranking en tareas como ArguAna y CQADupstack.
- Agrupamiento (clustering) en ArxivClustering y BiorxivClustering.
- Reranking en AskUbuntuDupQuestions.
- Evaluación de similitud semántica en BIOSSES (STS).
- Soporte para `text-embeddings-inference` y endpoints compatibles.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar párrafos en inglés y recuperar los más relevantes mediante similitud coseno, aprovechando el tamaño reducido del encoder para generar embeddings en CPU.
- Clasificación de tickets de soporte: usar los embeddings como entrada de un clasificador ligero para categorías como las de Banking77, donde el modelo declara 85,74 % de accuracy.
- Deduplicación de contenidos: calcular similitud entre pares de textos para detectar duplicados o near-duplicates en corpus en inglés.
- Reranking en pipelines RAG: emplear el modelo como reranker ligero sobre candidatos recuperados por un retriever inicial, usando los resultados de AskUbuntuDupQuestions como referencia.
- Análisis de reseñas: agrupar reseñas de Amazon por similitud semántica y detectar polaridad o temas recurrentes.
- Moderación y filtrado semántico: comparar mensajes contra listas de referencia para detectar contenido similar a patrones conocidos.
- Sistemas de recomendación basados en contenido: representar ítems y consultas en el mismo espacio vectorial para sugerir elementos afines.

## Benchmarks y rendimiento

Resultados declarados por el autor en la `model-index` de la model card (no verificados):

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| AmazonCounterfactualClassification (en) | accuracy | 73,79 |
| AmazonCounterfactualClassification (en) | ap | 37,22 |
| AmazonCounterfactualClassification (en) | f1 | 68,09 |
| AmazonPolarityClassification | accuracy | 92,75 |
| AmazonPolarityClassification | ap | 89,47 |
| AmazonPolarityClassification | f1 | 92,74 |
| AmazonReviewsClassification (en) | accuracy | 46,99 |
| AmazonReviewsClassification (en) | f1 | 46,56 |
| ArguAna (Retrieval) | ndcg_at_10 | 59,55 |
| ArguAna (Retrieval) | map_at_10 | 51,39 |
| ArguAna (Retrieval) | recall_at_10 | 85,42 |
| ArxivClusteringP2P | v_measure | 47,40 |
| ArxivClusteringS2S | v_measure | 40,02 |
| AskUbuntuDupQuestions (Reranking) | map | 62,59 |
| AskUbuntuDupQuestions (Reranking) | mrr | 74,42 |
| BIOSSES (STS) | cos_sim_spearman | 83,75 |
| BIOSSES (STS) | cos_sim_pearson | 85,19 |
| Banking77Classification | accuracy | 85,74 |
| Banking77Classification | f1 | 85,71 |
| BiorxivClusteringP2P | v_measure | 38,47 |
| BiorxivClusteringS2S | v_measure | 34,72 |
| CQADupstackAndroidRetrieval | map_at_10 | 41,11 |
| CQADupstackAndroidRetrieval | mrr_at_10 | 46,76 |
| CQADupstackAndroidRetrieval | ndcg_at_1 | 36,34 |

No se han publicado en la información disponible resultados adicionales fuera de los declarados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 33,36 M de parámetros en `safetensors`, la inferencia en FP32 requiere aproximadamente 130 MB de pesos; en FP16, unos 67 MB. La memoria adicional depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: no se especifican. Por tamaño, el modelo puede ejecutarse en GPUs de consumo como RTX 3060, RTX 4090 o superiores, así como en CPU.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `text-embeddings-inference` y endpoints compatibles según los tags del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PilotEmbed-BQ | 33,36 M | no disponible | MIT | Hugging Face |
| bge-small-en-v1.5 | no disponible en la información | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

La única referencia comparable explícita en la información disponible es `bge-small-en-v1.5`, citada en la `model-index` de la propia model card. No se dispone de datos suficientes para comparar parámetros, contexto o licencia de esa referencia.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés (`en`); no se garantiza rendimiento en castellano u otros idiomas.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se dispone de información sobre sesgos, datos de entrenamiento ni composición del corpus.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de embeddings, pero los resultados de similitud pueden verse afectados por dominios fuera de distribución.
- La longitud de contexto y la dimensión del embedding no están documentadas, lo que dificulta planificar pipelines de producción.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia de los pesos si derivan de `bge-small-en-v1.5`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.
- No se documentan cuantizaciones disponibles ni compatibilidad verificada con motores de inferencia distintos de `sentence-transformers` y `text-embeddings-inference`.

## Enlaces

- Hugging Face: https://huggingface.co/shak3008/PilotEmbed-BQ
- Paper arXiv 2401.03462: https://arxiv.org/abs/2401.03462
- Paper arXiv 2312.15503: https://arxiv.org/abs/2312.15503
- Paper arXiv 2311.13534: https://arxiv.org/abs/2311.13534
- Paper arXiv 2310.07554: https://arxiv.org/abs/2310.07554
- Paper arXiv 2309.07597: https://arxiv.org/abs/2309.07597
