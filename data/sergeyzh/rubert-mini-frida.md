# sergeyzh/rubert-mini-frida

## Resumen

rubert-mini-frida es un modelo de embeddings de frases para ruso e inglés desarrollado por el usuario sergeyzh, distribuido bajo licencia MIT. Se trata de una destilación del modelo ai-forever/FRIDA (1536 dimensiones de embedding, 24 capas) sobre la arquitectura de sergeyzh/rubert-mini-sts (312 dimensiones, 7 capas), lo que da como resultado un encoder BERT de solo 32,2 millones de parámetros y unos 0,1 GB de pesos. El objetivo es ofrecer una alternativa mucho más ligera y rápida a FRIDA manteniendo buena parte de su calidad en tareas de similitud semántica en ruso.

El modelo resuelve el problema de desplegar embeddings de calidad en entornos con recursos limitados: al reducir el tamaño en más de un orden de magnitud respecto a FRIDA, permite indexar y buscar en corpus grandes con CPU o GPU de consumo. Hereda de FRIDA el sistema de prefijos (search_query:, search_document:, categorize:, paraphrase:, etc.) y sustituye el CLS pooling original por mean pooling.

Es relevante ahora porque los embeddings rusos de alta calidad solían requerir modelos de cientos de millones de parámetros; esta destilación demuestra que un modelo tiny puede acercarse en varias tareas del benchmark ruMTEB a alternativas multilingües mucho mayores como multilingual-e5-large, a coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), destilado de FRIDA, mean pooling |
| Parametros totales | 32.262.504 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens recomendados (2048 heredados de la arquitectura base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 312 |
| Capas | 7 |
| Modelo base | sergeyzh/rubert-mini-sts (fine-tune) |
| Modelo profesor | ai-forever/FRIDA |
| Tamano del repositorio | 0,1 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 7 capas y 312 dimensiones de embedding, obtenido por destilación de embeddings del modelo FRIDA (24 capas, 1536 dimensiones). La destilación se realizó "en el máximo volumen posible": sobre embeddings de frases rusas e inglesas y sobre el comportamiento de los prefijos de FRIDA. El pooling pasa de CLS (usado por FRIDA) a mean pooling. No se aplicaron otras modificaciones de comportamiento: ni filtrado de embeddings ni modelos auxiliares.

Los datos de entrenamiento declarados en la model card incluyen los datasets IlyaGusev/gazeta, zloelias/lenta-ru, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. No se especifica el número exacto de tokens ni si hubo fases de RLHF o DPO (no aplicable en un modelo de embeddings). La innovación principal es la compresión agresiva de un modelo de embeddings de 1536 dimensiones a 312 manteniendo el sistema de prefijos de tarea del profesor.

## Capacidades

- Generación de embeddings de frases para similitud semántica (STS) en ruso e inglés.
- Identificación de paráfrasis (PI).
- Inferencia de lenguaje natural (NLI).
- Análisis de sentimiento (SA) mediante embeddings para clasificación.
- Identificación de toxicidad (TI).
- Soporte de prefijos de tarea heredados de FRIDA: search_query:, search_document:, paraphrase:, categorize:, categorize_sentiment:, categorize_topic:, categorize_entailment:.
- Uso como extractor de características (feature-extraction) en pipelines de transformers y sentence-transformers.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-step: es un encoder, no un modelo generativo.
- Capacidad multilingüe limitada a ruso e inglés.

## Casos de uso

- Búsqueda semántica en corpus rusos: indexar documentos con prefijo search_document: y consultas con search_query:, aprovechando el NDCG@10 de 0,721 en RiaNewsRetrieval y 0,654 en RuBQRetrieval; el reducido tamaño permite indexar millones de fragmentos en CPU.
- Deduplicación y clustering de noticias: usar el prefijo categorize: para agrupar titulares y artículos por temática, con V-measure de 0,698 en GeoreviewClusteringP2P.
- Clasificación de reseñas y opiniones: generar embeddings de reseñas y entrenar un clasificador ligero encima, con accuracy de 0,658 en RuReviewsClassification y 0,595 en KinopoiskClassification.
- Filtrado de contenido inapropiado: emplear el prefijo categorize_entailment: o categorize: para detectar toxicidad y contenido sensible, con accuracy de 0,698 en InappropriatenessClassification.
- Reranking en pipelines de recuperación: reordenar candidatos de un buscador léxico usando similitud coseno, con MAP@10 de 0,711 en RuBQReranking.
- Detección de paráfrasis y preguntas duplicadas: en foros o sistemas de soporte, con el prefijo paraphrase: que maximiza PI (0,764).
- Despliegue en dispositivos con recursos limitados: al ocupar 0,1 GB, cabe en contenedores pequeños y en CPU, sirviendo APIs de embeddings de bajo coste con TEI.

## Benchmarks y rendimiento

Resultados en ruMTEB según la model card (selección):

| Tarea | Metrica | FRIDA | rubert-mini-frida | multilingual-e5-large-instruct | multilingual-e5-large |
|---|---|---|---|---|---|
| CEDRClassification | Accuracy | 0,646 | 0,552 | 0,500 | 0,448 |
| GeoreviewClassification | Accuracy | 0,577 | 0,464 | 0,559 | 0,497 |
| GeoreviewClusteringP2P | V-measure | 0,783 | 0,698 | 0,743 | 0,605 |
| HeadlineClassification | Accuracy | 0,890 | 0,880 | 0,862 | 0,758 |
| InappropriatenessClassification | Accuracy | 0,783 | 0,698 | 0,655 | 0,616 |
| KinopoiskClassification | Accuracy | 0,705 | 0,595 | 0,661 | 0,566 |
| RiaNewsRetrieval | NDCG@10 | 0,868 | 0,721 | 0,824 | 0,807 |
| RuBQReranking | MAP@10 | 0,771 | 0,711 | 0,717 | 0,756 |
| RuBQRetrieval | NDCG@10 | 0,724 | 0,654 | 0,692 | 0,741 |
| RuReviewsClassification | Accuracy | 0,751 | 0,658 | 0,686 | 0,653 |
| RuSTSBenchmarkSTS | Pearson | 0,814 | 0,803 | 0,840 | 0,831 |
| RuSciBenchGRNTIClassification | Accuracy | 0,699 | 0,625 | 0,651 | 0,582 |
| RuSciBenchGRNTIClusteringP2P | V-measure | 0,670 | 0,586 | 0,622 | 0,520 |
| RuSciBenchOECDClassification | Accuracy | 0,546 | 0,493 | 0,502 | 0,445 |
| RuSciBenchOECDClusteringP2P | V-measure | 0,566 | 0,507 | 0,528 | 0,450 |
| SensitiveTopicsClassification | Accuracy | 0,398 | 0,373 | 0,323 | 0,257 |
| TERRaClassification | Average Precision | 0,665 | 0,606 | 0,639 | 0,584 |

Resultados en encodechka por prefijo (selección):

| Prefijo | STS | PI | NLI | SA | TI |
|---|---|---|---|---|---|
| (ninguno) | 0,839 | 0,762 | 0,475 | 0,801 | 0,972 |
| search_query: | 0,846 | 0,761 | 0,498 | 0,800 | 0,973 |
| search_document: | 0,830 | 0,748 | 0,468 | 0,794 | 0,972 |
| paraphrase: | 0,835 | 0,764 | 0,475 | 0,799 | 0,973 |
| categorize: | 0,850 | 0,761 | 0,516 | 0,802 | 0,973 |
| categorize_sentiment: | 0,755 | 0,656 | 0,427 | 0,798 | 0,959 |
| categorize_topic: | 0,734 | 0,523 | 0,389 | 0,728 | 0,959 |
| categorize_entailment: | 0,837 | 0,753 | 0,544 | 0,802 | 0,970 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (0,1 GB de pesos más activaciones); en fp16 o cuantizado, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona bien en T4, L4, RTX 3060 y superiores. Para lotes grandes conviene A10, L4 o A100.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, transformers, Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face; también puede exportarse a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (32 M de parámetros) se espera un throughput muy alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Rendimiento ruso |
|---|---|---|---|---|---|
| rubert-mini-frida | 32,3 M | 312 | 512 (2048 heredados) | MIT | Bueno en STS y clasificación; inferior a FRIDA en retrieval |
| ai-forever/FRIDA | no disponible | 1536 | 512 | no disponible | Superior en casi todas las tareas de ruMTEB |
| multilingual-e5-large | no disponible (modelo large) | no disponible | no disponible | MIT | Competitivo en retrieval y STS; peor en clasificación rusa |
| multilingual-e5-large-instruct | no disponible (modelo large) | no disponible | no disponible | MIT | Buen equilibrio; supera a rubert-mini-frida en retrieval y STS |

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Rendimiento claramente inferior a FRIDA en retrieval (RiaNewsRetrieval 0,721 frente a 0,868) y en clasificación; la compresión tiene coste.
- El contexto recomendado es de 512 tokens; aunque la arquitectura herede 2048, el autor advierte de que no se debe superar 512.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Los prefijos afectan de forma notable a los resultados: usar el prefijo inadecuado (por ejemplo categorize_sentiment: en tareas generales) degrada las métricas.
- Riesgo de sesgos heredados de los corpus de entrenamiento (gazeta, lenta-ru, fineweb), no evaluado por el autor.
- Licencia MIT permite uso comercial sin restricciones, pero no hay garantías del autor sobre el modelo.
- No hay datos publicados sobre cuantización, latencia ni throughput; conviene medir en el entorno objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergeyzh/rubert-mini-frida
- Modelo base: https://huggingface.co/sergeyzh/rubert-mini-sts
- Modelo profesor FRIDA: https://huggingface.co/ai-forever/FRIDA
- Benchmark encodechka: https://github.com/avidale/encodechka
- Articulo sobre ruMTEB (Habr, SberDevices): https://habr.com/ru/companies/sberdevices/articles/831150/
- Dataset IlyaGusev/gazeta: https://huggingface.co/datasets/IlyaGusev/gazeta
- Dataset zloelias/lenta-ru: https://huggingface.co/datasets/zloelias/lenta-ru
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
