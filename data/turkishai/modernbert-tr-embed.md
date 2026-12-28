# turkishai/modernbert-tr-embed

## Resumen

`modernbert-tr-embed` es un modelo de embeddings de frases en turco desarrollado por el usuario turkishai y derivado del modelo base `ytu-ce-cosmos/modernbert-tr-base`. Emplea la arquitectura ModernBERT, un transformer tipo encoder con mejoras de eficiencia (atención de ventana deslizante, rotary positional embeddings y kernels optimizados) orientada a modelos de la familia BERT. El modelo tiene 148,7 millones de parámetros y se publica como sentence-transformer para tareas de similitud semántica y extracción de características.

Su relevancia radica en cubrir específicamente el turco, un idioma con menos recursos que el inglés en el ecosistema de modelos de embeddings, y en hacerlo con una licencia permisiva Apache 2.0 y compatibilidad con el ecosistema MTEB (Turkish MTEB, referenciado en los tags como `mteb` y en los benchmarks con datasets `trmteb/*`). Además, se ofrece en formatos `safetensors` y `onnx`, con soporte declarado para Text Embeddings Inference (TEI) y encoderfile, lo que facilita su despliegue en servidores de embeddings.

El modelo está orientado a recuperación (retrieval), clasificación por pares, clustering y clasificación de sentimiento, tal y como reflejan los resultados oficiales declarados por el autor en el índice `model-index`. No es un modelo generativo: no produce texto, sino representaciones vectoriales que se usan para comparar y ordenar documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de ventana deslizante y RoPE; basado en `ytu-ce-cosmos/modernbert-tr-base`) |
| Parametros totales | 148.737.792 (≈148,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base ModernBERT está diseñado para contexto largo, pero no se especifica el valor exacto aquí) |
| Tipos de cuantizacion | no disponible explícitamente; el tag `base_model:quantized:ytu-ce-cosmos/modernbert-tr-base` indica una variante cuantizada del base |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` y `onnx`; repo de 1,6 GB |

Otros metadatos del Hub: pipeline `sentence-similarity`, librería `sentence-transformers`, etiquetas `feature-extraction`, `text-embeddings-inference` y `endpoints_compatible`. Fecha de creación: 2026-12-24; última actualización: 2026-12-27.

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que reformula la arquitectura BERT clásica para contextos más largos y mayor eficiencia en GPU. ModernBERT combina attention con ventana deslizante para las capas intermedias, alternándola con attention global, además de rotary positional embeddings (RoPE) y normalización Post-LayerNorm. El resultado es un encoder con 148,7 millones de parámetros, pensado para extraer representaciones densas de frases y documentos.

No se han proporcionado en la información disponible los detalles del dataset de entrenamiento (número de tokens, composición, técnica de pérdida como contrastiva o MultipleNegativesRankingLoss), ni si hubo destilación o fine-tuning sobre el base turco. El único dato disponible es que el modelo deriva de `ytu-ce-cosmos/modernbert-tr-base` y que fue adaptado en el contexto del Turkish MTEB (referencia al paper arXiv:2412.19048). Tampoco consta información sobre RLHF/DPO, ya que no es un modelo generativo.

## Capacidades

- Generación de embeddings de frases y documentos en turco, optimizados para similitud semántica.
- Recuperación de información (retrieval) sobre corpus turcos con métricas nDCG@10 reportadas en MTEB-TR.
- Clasificación por pares (pair classification) tipo MNLI/SNLI y detección de inferencia textual en turco.
- Clustering de documentos turcos (abstracts, columnas de opinión) con v_measure reportado.
- Clasificación por embeddings lineales: sentimiento, categoría de noticias, ironía, lenguaje ofensivo.
- Soporte de `sentence-transformers` (SentenceTransformer, encode de texto a vector).
- Exportación a ONNX y compatibilidad con Text Embeddings Inference (TEI) y encoderfile para despliegue en servidor.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Busqueda semantica en turco: indexar documentos con `sentence-transformers` y consultar por similitud coseno; el modelo ha sido evaluado en retrieval turco (MSMarcoTR, FiQA-TR, TQuad) con nDCG@10 entre 46 y 87.
- Atención al cliente con FAQ: embeber preguntas y respuestas frecuentes y usar búsqueda vectorial para redirigir la consulta del usuario a la respuesta más similar en turco.
- Moderacion de contenido: clasificar reseñas y comentarios como sentimiento positivo/negativo (8
- 9,34% de accuracy en TurkishMovieSentiment) o detectar lenguaje ofensivo mediante clasificadores lineales sobre los embeddings.
- Clustering de noticias y articulos: agrupar documentos por temática usando el embedding y un algoritmo de clustering; se han reportado v_measure de 62–64 en corpus de abstracts y columnas de opinión.
- Deduplicacion de corpus en pipeline de datos para entrenamiento de LLMs en turco, comparando embeddings entre documentos.
- Filtrado de pares en datasets NLI: usar la salida del encoder para implementar el componente de pair classification (MNLI-TR max_AP 65,92; SNLI-TR 67,29).
- Recuperacion de documentos legales o científicos en turco (SCIDOCS-TR, NFCorpus-TR) para sistemas RAG.
- Deteccion de duplicados y recomendacion de articulos relacionados en portales de noticias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`). Todos sobre el dataset indicado en su task:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Retrieval | ArguAnaTR | nDCG@10 | 50,01 |
| Retrieval | CQADupstackGamingRetrievalTR | nDCG@10 | 56,37 |
| Retrieval | FiQA2018TR | nDCG@10 | 46,20 |
| Retrieval | MSMarcoTRRetrieval | nDCG@10 | 57,87 |
| Retrieval | NFCorpusTR | nDCG@10 | 9,47 |
| Retrieval | QuoraRetrievalTR | nDCG@10 | 95,18 |
| Retrieval | SCIDOCSTR | nDCG@10 | 3,37 |
| Retrieval | SciFactTR | nDCG@10 | 77,06 |
| Retrieval | SquadTRRetrieval | nDCG@10 | 75,93 |
| Retrieval | TQuadRetrieval | nDCG@10 | 87,14 |
| PairClassification | MnliTr | max_ap | 65,92 |
| PairClassification | SnliTr | max_ap | 67,29 |
| STS | STSbTR | cosine_spearman | 77,62 |
| Classification | THYSentimentClassification | accuracy | 68,14 |
| Classification | TSTimelineNewsCategoryClassification | accuracy | 67,91 |
| Classification | Turkish75NewsClassification | accuracy | 93,33 |
| Classification | TurkishIronyClassification | accuracy | 57,67 |
| Classification | TurkishMovieSentimentClassification | accuracy | 89,34 |
| Classification | TurkishNewsCategoryClassification | accuracy | 93,64 |
| Clustering | TurkishAbstractCorpusClustering | v_measure | 62,22 |
| Clustering | TurkishColumnWritingClustering | v_measure | 64,42 |

No se han publicado en la información disponible más resultados (por ejemplo MMLU, HumanEval o GSM8K, que por otro lado no aplican a un modelo de embeddings).

## Requisitos de hardware

- Inferencia en CPU: viable; con 148,7 M de parámetros, un encoder de este tamaño funciona en CPU con throughput suficiente para indexar corpus medianos.
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada; por tamaño, un modelo de 148,7 M en `fp32` ronda 0,6 GB de pesos y en `fp16`/`bf16` alrededor de 0,3 GB, aunque estos cálculos no constan en la model card.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU de consumo (por ejemplo RTX 3090/4090) o profesional (A10, A100, H100) puede ejecutarlo con margen.
- Opciones de despliegue: `sentence-transformers` (Python), `Text Embeddings Inference` (TEI, tag oficial `text-embeddings-inference`), `encoderfile` (tag `encoderfile`), `onnx` y endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Se enumeran las alternativas habituales de la categoría (embeddings multilingües o en turco) sin datos verificados en esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `turkishai/modernbert-tr-embed` | 148,7 M | no disponible | Apache 2.0 | Hub, ONNX, TEI |
| Alternativas multilingües tipo `paraphrase-multilingual-MiniLM` | no disponible aquí | no disponible | no disponible | no disponible |
| Alternativas turcas de la familia `ytu-ce-cosmos` | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de MTEB son declarados por el autor y están marcados como `verified: false`; no han sido validados por un tercero.
- El modelo solo admite turco (`tr`); el uso en otros idiomas producirá embeddings de baja calidad.
- En tareas de retrieval específicas como SCIDOCSTR (nDCG@10 = 3,37) y NFCorpusTR (9,47), los resultados son bajos, lo que sugiere dificultades con dominios muy especializados o documentos largos.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas de razonamiento directo, solo para representaciones.
- Al ser un encoder, la longitud máxima de contexto no está documentada aquí; textos muy largos deberán trocearse manualmente.
- Alucinación no aplicable (no genera texto); el riesgo está en la recuperación: un embedding mal calibrado puede devolver documentos irrelevantes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (`ytu-ce-cosmos/modernbert-tr-base`) antes de producción.
- El tag `base_model:quantized:ytu-ce-cosmos/modernbert-tr-base` indica cuantización del base, sin documentar el esquema concreto; verificar el comportamiento numérico antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/modernbert-tr-embed
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Paper ModernBERT (referenciado en tags): https://arxiv.org/abs/2412.19048
- Paper Sentence-BERT (referenciado en tags): https://arxiv.org/abs/1807.03748
- Paper SimCSE (referenciado en tags): https://arxiv.org/abs/2004.11362
- Turkish MTEB: no disponible en la información proporcionada (los datasets referenciados están en el namespace `trmteb/*` del Hub, por ejemplo https://huggingface.co/datasets/trmteb/msmarco-tr)
