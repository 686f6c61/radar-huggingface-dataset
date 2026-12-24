# turkishai/modernbert-tr-embed

## Resumen

modernbert-tr-embed es un modelo de embeddings de frases en turco desarrollado por turkishai, derivado del modelo base ytu-ce-cosmos/modernbert-tr-base. Utiliza una arquitectura ModernBERT (encoder transformer con atención eficiente) con 148,7 millones de parámetros, diseñado para tareas de similitud de frases y extracción de características semánticas en turco.

El modelo resuelve problemas de búsqueda semántica, recuperación de información y clasificación de texto en turco mediante la generación de vectores densos que capturan el significado de las frases. Su relevancia actual radica en la escasez de modelos de embeddings específicos para turco de calidad, y en su integración con el ecosistema moderno (sentence-transformers, ONNX, text-embeddings-inference), lo que facilita su despliegue en infraestructuras de producción.

Se distribuye bajo licencia Apache 2.0, es compatible con endpoints de inferencia y está optimizado para su uso con la librería sentence-transformers y MTEB (Massive Text Embedding Benchmark) en su variante turca.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención eficiente) |
| Parámetros totales | 148.737.792 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT, una evolución del transformer encoder estándar que incorpora atención lineal/eficiente (atención rotativa y mecanismos de atención optimizados) para manejar secuencias más largas con menor coste computacional. Con 148,7 millones de parámetros, se sitúa en la categoría de modelos base de tamaño medio, adecuado para tareas de embeddings y recuperación de información.

El modelo ha sido fine-tuneado desde el checkpoint ytu-ce-cosmos/modernbert-tr-base para tareas de similitud de frases y extracción de características. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La inclusión de tags como mteb y la evaluación en el benchmark MTEB turco sugieren un proceso de ajuste orientado específicamente a tareas de embeddings. Se mencionan referencias a papers (arXiv:2412.19048, arXiv:1807.03748, arXiv:2004.11362) en los tags, lo que indica el uso de métodos estándar de entrenamiento de embeddings como contrastive learning y enfoques de sentence-transformers.

## Capacidades

- Generación de embeddings densos de frases y párrafos en turco.
- Similitud semántica entre textos (sentence similarity).
- Extracción de características para clasificación de texto.
- Recuperación de información (retrieval) y búsqueda semántica.
- Clasificación de pares de frases (pair classification).
- Clustering de textos (clustering).
- Clasificación de textos en categorías (news, sentimiento, ironía, lenguaje ofensivo).
- Compatible con el pipeline de sentence-transformers y text-embeddings-inference.
- Exportación a ONNX para despliegue eficiente.
- Soporte para integración con MTEB en su variante turca.

## Casos de uso

- **Búsqueda semántica en documentación turca**: indexar documentos y recuperar los más relevantes ante consultas en turco mediante similitud coseno de embeddings, aprovechando su buen rendimiento en tareas de retrieval como TQuadRetrieval (87,14 nDCG@10).

- **Sistemas de recomendación de contenido**: calcular similitud entre noticias o artículos turcos para sugerir contenido relacionado, usando las capacidades de clustering y similitud del modelo.

- **Moderación de contenido**: clasificar textos turcos como ofensivos o no ofensivos, con soporte para detección de lenguaje ofensivo (Offenseval) e ironía (IronyClassification).

- **Análisis de sentimiento en reseñas**: clasificar reseñas de películas u opiniones en turco, con resultados de 89,34% de accuracy en TurkishMovieSentimentClassification.

- **Agrupación de documentos por temática**: clustering de artículos de noticias, columnas de opinión o resúmenes académicos en turco, con métricas V-measure superiores al 62% en los datasets evaluados.

- **Deduplicación de textos**: identificar frases o documentos duplicados o casi duplicados mediante similitud semántica, útil en pipelines de limpieza de datos.

- **Motor de preguntas y respuestas con recuperación**: combinar el modelo con un sistema RAG para recuperar pasajes relevantes de un corpus turco antes de generar respuestas con un LLM.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo en la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Retrieval | ArguAnaTR | nDCG@10 | 50,01 |
| Retrieval | CQADupstackGamingRetrievalTR | nDCG@10 | 56,37 |
| Retrieval | FiQA2018TR | nDCG@10 | 46,20 |
| Retrieval | MSMarcoTRRetrieval | nDCG@10 | 57,87 |
| PairClassification | MnliTr | max_AP | 65,92 |
| Retrieval | NFCorpusTR | nDCG@10 | 9,47 |
| Retrieval | QuoraRetrievalTR | nDCG@10 | 95,18 |
| Retrieval | SCIDOCSTR | nDCG@10 | 3,37 |
| STS | STSbTR | cosine_spearman | 77,62 |
| Retrieval | SciFactTR | nDCG@10 | 77,06 |
| PairClassification | SnliTr | max_AP | 67,29 |
| Retrieval | SquadTRRetrieval | nDCG@10 | 75,93 |
| Classification | THYSentimentClassification | accuracy | 68,14 |
| Retrieval | TQuadRetrieval | nDCG@10 | 87,14 |
| Classification | TSTimelineNewsCategoryClassification | accuracy | 67,91 |
| Classification | Turkish75NewsClassification | accuracy | 93,33 |
| Clustering | TurkishAbstractCorpusClustering | v_measure | 62,22 |
| Clustering | TurkishColumnWritingClustering | v_measure | 64,42 |
| Classification | TurkishIronyClassification | accuracy | 57,67 |
| Classification | TurkishMovieSentimentClassification | accuracy | 89,34 |
| Classification | TurkishNewsCategoryClassification | accuracy | 93,64 |

No se han proporcionado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 148,7 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 0,6 GB de VRAM; en fp16/bfloat16 alrededor de 0,3 GB; en int8 aproximadamente 0,15 GB. La memoria total dependerá del tamaño del batch y de la longitud de las secuencias.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente para inference en batch pequeño. Para alto throughput en producción se recomiendan GPUs como NVIDIA T4, L4, A10G o superiores.
- **Compatibilidad con consumer GPU**: sí, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU con tiempos de inferencia razonables para batches pequeños.
- **Opciones de despliegue**: sentence-transformers (nativo), text-embeddings-inference (TEI), ONNX Runtime, y potencialmente servidores compatibles con endpoints de inferencia. El tag encoderfile indica soporte para formatos de empaquetado de encoders.
- **Latencia y throughput estimados**: no disponible en la información proporcionada. Dado el tamaño del modelo (148M parámetros) y la arquitectura ModernBERT optimizada, se espera una latencia baja en GPU para batches estándar, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento en turco |
|---|---|---|---|---|---|
| modernbert-tr-embed | 148,7M | no disponible | tr | Apache 2.0 | Resultados MTEB turco disponibles (ver tabla) |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | tr | no disponible | Modelo base sin fine-tuning para embeddings |
| Alternativas multilingües (p. ej. paraphrase-multilingual-MiniLM) | ~118M | 128 tokens | multilingüe | Apache 2.0 | No disponible comparativa directa en la información |

No se dispone de datos comparativos directos con otros modelos de embeddings turcos en la información proporcionada. El principal punto de comparación es el modelo base ytu-ce-cosmos/modernbert-tr-base, del que este modelo deriva mediante fine-tuning para tareas de similitud y retrieval.

## Limitaciones y advertencias

- **Idioma**: el modelo está entrenado exclusivamente para turco (código `tr`). Su rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- **Sesgos**: no se han publicado análisis de sesgos en la información disponible. Como todo modelo entrenado con datos web y corpora turcos, puede heredar sesgos presentes en esos datos.
- **Riesgo de alucinación**: al ser un modelo de embeddings y no generativo, no produce texto ni alucina en el sentido tradicional; sin embargo, puede generar representaciones semánticas inexactas para dominios muy especializados o textos fuera de distribución.
- **Limitaciones de contexto**: no se ha especificado la longitud máxima de contexto. Los modelos ModernBERT suelen soportar contextos largos (hasta 8192 tokens en algunas variantes), pero este dato no está confirmado para esta versión.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones de atribución correspondientes. No obstante, el modelo base ytu-ce-cosmos/modernbert-tr-base podría tener condiciones adicionales que no se detallan en la información disponible.
- **Caveats para producción**: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`). Se recomienda validar el rendimiento en el dominio específico de aplicación antes de desplegar en producción. Además, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente o poco adoptado, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/modernbert-tr-embed
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Paper ModernBERT: https://arxiv.org/abs/2412.19048
- Paper sentence-transformers: https://arxiv.org/abs/1807.03748
- Paper relacionado: https://arxiv.org/abs/2004.11362
- MTEB turco (referencia en tags): https://huggingface.co/trmteb
