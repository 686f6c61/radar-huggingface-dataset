# sergeyzh/rubert-mini-uncased

## Resumen

rubert-mini-uncased es un modelo de embeddings de frases (sentence-transformers) desarrollado por sergeyzh, obtenido mediante destilación de embeddings del modelo ai-forever/FRIDA (1536 dimensiones, 24 capas). El resultado es un modelo BERT diminuto de 37,1 millones de parámetros con embeddings de 384 dimensiones y 7 capas, especializado en ruso e inglés, que conserva los prefijos de tarea heredados de FRIDA.

El modelo resuelve el problema de generar embeddings de alta calidad para similitud semántica en ruso con un coste computacional muy reducido, lo que lo hace apto para despliegues en CPU, entornos con recursos limitados y aplicaciones de recuperación de información a gran escala. Es un modelo uncased: no distingue mayúsculas de minúsculas, de modo que textos como "С Новым Годом!" y "С НОВЫМ ГОДОМ!" producen exactamente la misma secuencia de tokens y embeddings idénticos.

Su relevancia actual radica en que ofrece, con 384 dimensiones y 7 capas, resultados competitivos en el benchmark ruMTEB frente a modelos mucho mayores como multilingual-e5-large (560M parámetros), superándolos en la mayoría de tareas de clasificación y recuperación en ruso, con una ventana de contexto de 512 tokens y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), destilado de FRIDA, con mean pooling |
| Parametros totales | 37.153.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con text-embeddings-inference) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embeddings | 384 |
| Numero de capas | 7 |
| Pooling | mean pooling (sustituye al CLS pooling de FRIDA) |
| Modelo base | sergeyzh/rubert-mini-sts |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 7 capas y 384 dimensiones de embedding, destilado a partir de las representaciones de ai-forever/FRIDA (24 capas, 1536 dimensiones). La destilación se realizó "en el máximo volumen posible": sobre embeddings de frases en ruso e inglés y sobre el funcionamiento de los prefijos de tarea. El autor sustituyó el CLS pooling característico de FRIDA por mean pooling, sin aplicar ninguna otra modificación ni filtrado de embeddings ni modelo auxiliar adicional.

Los datos de entrenamiento provienen de los datasets IlyaGusev/gazeta, zloelias/lenta-ru, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. El modelo hereda de FRIDA todos los prefijos de tarea (search_query:, search_document:, paraphrase:, categorize:, categorize_sentiment:, categorize_topic:, categorize_entailment:), que modulan el embedding según la tarea. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases para ruso e inglés con 384 dimensiones.
- Similitud semántica de textos (STS), con correlación Pearson de 0,795 en RuSTSBenchmarkSTS.
- Identificación de paráfrasis (PI) y inferencia de lenguaje natural (NLI).
- Análisis de sentimiento (SA) y detección de toxicidad (TI) mediante embeddings y clasificador externo.
- Clasificación temática y de géneros (noticias, reseñas, artículos científicos) mediante los prefijos categorize:.
- Recuperación de información y reranking (NDCG@10 de 0,791 en RiaNewsRetrieval y MAP@10 de 0,713 en RuBQReranking).
- Clustering de documentos (V-measure de 0,683 en GeoreviewClusteringP2P).
- Soporte de prefijos de tarea heredados de FRIDA para adaptar el embedding al caso de uso.
- Compatible con text-embeddings-inference y con la librería sentence-transformers.
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en ruso: indexar documentos con embeddings de 384 dimensiones y recuperar por similitud coseno usando el prefijo search_query: en las consultas y search_document: en los documentos, aprovechando el NDCG@10 de 0,791 en RiaNewsRetrieval.
- Deduplicación de contenidos: detectar noticias o reseñas duplicadas o casi duplicadas comparando embeddings, con un coste de inferencia mínimo gracias a los 37M de parámetros.
- Clasificación de reseñas y opiniones: generar embeddings y entrenar un clasificador ligero encima para categorizar reseñas de productos o películas (0,684 de accuracy en RuReviewsClassification).
- Moderación de contenido: usar el prefijo categorize_sentiment: o embeddings de toxicidad para filtrar comentarios inapropiados (0,705 de accuracy en InappropriatenessClassification).
- Reranking en pipelines RAG: reordenar los candidatos recuperados por un buscador léxico usando el prefijo search_query:, con MAP@10 de 0,713 en RuBQReranking.
- Clustering de corpus científicos y de noticias: agrupar artículos por temática con V-measure de 0,618 en RuSciBenchGRNTIClusteringP2P para organizar grandes volúmenes documentales.
- Despliegue en CPU o dispositivos con poca memoria: al ocupar 0,1 GB y tener 7 capas, es viable en entornos sin GPU para servicios de embeddings de alto volumen.
- Búsqueda bilingüe ruso-inglés: al soportar ambos idiomas, permite alinear consultas y documentos entre las dos lenguas.

## Benchmarks y rendimiento

Resultados en el benchmark ruMTEB (extraídos de la model card):

| Tarea | Metrica | FRIDA | rubert-mini-uncased | rubert-mini-frida | multilingual-e5-large-instruct | multilingual-e5-large |
|---|---|---|---|---|---|---|
| CEDRClassification | Accuracy | 0,646 | 0,586 | 0,552 | 0,500 | 0,448 |
| GeoreviewClassification | Accuracy | 0,577 | 0,485 | 0,464 | 0,559 | 0,497 |
| GeoreviewClusteringP2P | V-measure | 0,783 | 0,683 | 0,698 | 0,743 | 0,605 |
| HeadlineClassification | Accuracy | 0,890 | 0,884 | 0,882 | 0,862 | 0,758 |
| InappropriatenessClassification | Accuracy | 0,783 | 0,705 | 0,698 | 0,655 | 0,616 |
| KinopoiskClassification | Accuracy | 0,705 | 0,607 | 0,595 | 0,661 | 0,566 |
| RiaNewsRetrieval | NDCG@10 | 0,868 | 0,791 | 0,721 | 0,824 | 0,807 |
| RuBQReranking | MAP@10 | 0,771 | 0,713 | 0,711 | 0,717 | 0,756 |
| RuBQRetrieval | NDCG@10 | 0,724 | 0,640 | 0,654 | 0,692 | 0,741 |
| RuReviewsClassification | Accuracy | 0,751 | 0,684 | 0,658 | 0,686 | 0,653 |
| RuSTSBenchmarkSTS | Pearson | 0,814 | 0,795 | 0,803 | 0,840 | 0,831 |
| RuSciBenchGRNTIClassification | Accuracy | 0,699 | 0,653 | 0,625 | 0,651 | 0,582 |
| RuSciBenchGRNTIClusteringP2P | V-measure | 0,670 | 0,618 | 0,586 | 0,622 | 0,520 |
| RuSciBenchOECDClassification | Accuracy | 0,546 | 0,509 | 0,491 | 0,502 | 0,445 |
| RuSciBenchOECDClusteringP2P | V-measure | 0,566 | 0,525 | 0,507 | 0,528 | 0,450 |
| SensitiveTopicsClassification | Accuracy | 0,398 | 0,365 | 0,373 | 0,323 | 0,257 |

Resultados por prefijo en el benchmark encodechka (extraídos de la model card):

| Prefijo | STS | PI | NLI | SA | TI |
|---|---|---|---|---|---|
| (ninguno) | 0,817 | 0,734 | 0,448 | 0,799 | 0,971 |
| search_query: | 0,828 | 0,752 | 0,463 | 0,794 | 0,973 |
| search_document: | 0,794 | 0,730 | 0,446 | 0,797 | 0,971 |
| paraphrase: | 0,823 | 0,760 | 0,446 | 0,802 | 0,973 |
| categorize: | 0,820 | 0,753 | 0,482 | 0,805 | 0,972 |
| categorize_sentiment: | 0,604 | 0,595 | 0,431 | 0,798 | 0,955 |
| categorize_topic: | 0,711 | 0,485 | 0,391 | 0,750 | 0,962 |
| categorize_entailment: | 0,805 | 0,750 | 0,525 | 0,800 | 0,969 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precisión completa (37M parámetros, ~150 MB en fp32); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090 y superiores.
- Cabe en cualquier GPU de consumo e incluso en CPU: 7 capas y 384 dimensiones permiten inferencia por CPU con throughput alto.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (soportado explícitamente), Hugging Face Inference Endpoints (endpoints_compatible), ONNX Runtime y servidores propios basados en transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada; por su tamaño, se espera un coste por embedding muy bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | RuSTS (Pearson) | RiaNewsRetrieval (NDCG@10) | Licencia |
|---|---|---|---|---|---|---|
| rubert-mini-uncased | 37,1M | 384 | 512 | 0,795 | 0,791 | MIT |
| rubert-mini-frida | no disponible | no disponible | no disponible | 0,803 | 0,721 | no disponible |
| FRIDA (ai-forever) | no disponible | 1536 | 512 | 0,814 | 0,868 | no disponible |
| multilingual-e5-large | ~560M | 1024 | 512 | 0,831 | 0,807 | MIT |
| multilingual-e5-large-instruct | ~560M | 1024 | 512 | 0,840 | 0,824 | MIT |

rubert-mini-uncased ofrece un equilibrio entre calidad y tamaño: supera a multilingual-e5-large en la mayoría de tareas de clasificación y clustering en ruso con una décima parte de parámetros, aunque queda por detrás en recuperación (RuBQRetrieval, GeoreviewClassification) y en similitud semántica pura frente a FRIDA y a e5-large.

## Limitaciones y advertencias

- Ventana de contexto de solo 512 tokens: los textos más largos deben truncarse o dividirse en fragmentos.
- Modelo uncased: no distingue mayúsculas, lo que puede perder información en tareas sensibles a la capitalización (nombres propios, siglas).
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica directamente, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados de los datos de entrenamiento (noticias, reseñas, artículos científicos).
- Rendimiento inferior a FRIDA y a e5-large en recuperación (RuBQRetrieval 0,640 frente a 0,692 y 0,741) y en clasificación geográfica (GeoreviewClassification 0,485).
- El prefijo categorize_sentiment: degrada notablemente el rendimiento en STS (0,604) y PI (0,595); debe elegirse el prefijo adecuado a cada tarea.
- Idiomas limitados a ruso e inglés; no se garantiza calidad en otras lenguas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de destilación.
- El modelo base es sergeyzh/rubert-mini-sts, por lo que hereda sus posibles sesgos; no se documentan evaluaciones de sesgo específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergeyzh/rubert-mini-uncased
- Modelo base: https://huggingface.co/sergeyzh/rubert-mini-sts
- Modelo hermano rubert-mini-frida: https://huggingface.co/sergeyzh/rubert-mini-frida
- FRIDA (ai-forever): https://huggingface.co/ai-forever/FRIDA
- Benchmark encodechka: https://github.com/avidale/encodechka
- Artículo sobre ruMTEB (SberDevices): https://habr.com/ru/companies/sberdevices/articles/831150/
- Dataset IlyaGusev/gazeta: https://huggingface.co/datasets/IlyaGusev/gazeta
- Dataset zloelias/lenta-ru: https://huggingface.co/datasets/zloelias/lenta-ru
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
