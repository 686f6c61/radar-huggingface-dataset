# sergeyzh/BERTA-uncased

## Resumen

BERTA-uncased es un modelo de embeddings de frases (sentence-transformers) derivado de sergeyzh/BERTA mediante destilación de los embeddings de ai-forever/FRIDA. Está orientado a la generación de representaciones vectoriales densas para tareas de similitud semántica, recuperación de información, clustering y clasificación, con soporte principal para ruso e inglés. El autor es sergeyzh y se distribuye bajo licencia MIT.

La particularidad del modelo es su naturaleza "uncased": el texto se normaliza a minúsculas antes de la tokenización, de modo que frases como "С Новым Годом!" y "С НОВЫМ ГОДОМ!" producen la misma secuencia de tokens y embeddings idénticos. Frente al modelo base BERTA (cased), esta variante reduce el tamaño del vocabulario y simplifica el preprocesamiento a costa de perder información de capitalización.

Arquitectura BERT de 12 capas con dimensión de embedding de 768 y 128.345.088 parámetros totales, hereda la ventana de contexto de 512 tokens de FRIDA. El modelo profesor FRIDA tiene 24 capas y dimensión 1536; la destilación reduce a la mitad ambos ejes. Es relevante para pipelines de búsqueda semántica en ruso donde el coste de inferencia y el tamaño del modelo importan, manteniendo un rendimiento cercano a FRIDA en la mayoría de tareas del benchmark ruMTEB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 12 capas, dimensión oculta 768 |
| Parametros totales | 128.345.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo BERT de 12 capas y dimensión 768, obtenido por destilación de embeddings del modelo ai-forever/FRIDA (24 capas, dimensión 1536). El pooling principal de FRIDA (CLS pooling) se sustituye por mean pooling. La destilación se realizó con transformación uncased del texto en la mayor medida posible, cubriendo embeddings de frases en ruso e inglés y el funcionamiento de los prefijos.

Los datasets citados en la model card son IlyaGusev/gazeta, zloelias/lenta-ru, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente a modelos de embeddings). El modelo hereda de FRIDA el conjunto de prefijos de tarea: search_query, search_document, paraphrase, categorize, categorize_sentiment, categorize_topic y categorize_entailment.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (pipeline sentence-similarity).
- Recuperación de información (retrieval) mediante prefijos search_query y search_document.
- Reranking de resultados de búsqueda.
- Clustering de textos (P2P) y clasificación multietiqueta.
- Clasificación de temas, sentimiento y entailment mediante prefijos categorize.
- Extracción de características (feature-extraction) para pipelines downstream.
- Soporte bilingüe ruso-inglés.
- Normalización uncased: insensible a mayúsculas y minúsculas en la tokenización.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de representaciones.

## Casos de uso

- Búsqueda semántica en ruso: indexar un corpus con el prefijo search_document y consultar con search_query; la ventana de 512 tokens cubre párrafos y fragmentos de documentación.
- Reranking en pipelines de recuperación: usar el modelo para reordenar los candidatos devueltos por un retriever léxico (BM25) aplicando el prefijo correspondiente, con coste bajo gracias a sus 128 M de parámetros.
- Deduplicación y clustering de noticias: agrupar titulares y artículos de medios rusos (gazeta, lenta-ru) por similitud de embeddings con V-measure competitivo en GeoreviewClusteringP2P (0,745).
- Moderación y clasificación de inapropiados: clasificar comentarios con el prefijo categorize_sentiment; obtiene 0,745 de accuracy en InappropriatenessClassification del ruMTEB.
- Clasificación temática de artículos científicos: usar RuSciBenchGRNTIClassification (0,695 de accuracy) para etiquetar publicaciones por área temática.
- Sistemas de recomendación de contenido: calcular similitud entre descripciones de ítems y perfiles de usuario en ruso e inglés con un único modelo bilingüe.
- Preprocesamiento para RAG: generar embeddings de chunks de documentación en un índice vectorial; el límite de 512 tokens obliga a trocear documentos, pero el coste de inferencia es reducido.

## Benchmarks y rendimiento

Resultados en ruMTEB (media por categoría de tarea), comparados con el modelo profesor y alternativas:

| Modelo | Classification (Acc) | Clustering (V-measure) | MultiLabelClass (Acc) | PairClass (AP) | Reranking (MAP@10) | Retrieval (NDCG@10) |
|---|---|---|---|---|---|---|
| FRIDA | **0,707** | **0,673** | 0,522 | **0,665** | **0,771** | **0,796** |
| BERTA-uncased | 0,699 | 0,653 | 0,512 | 0,651 | 0,749 | 0,770 |
| BERTA | 0,697 | 0,648 | **0,565** | 0,657 | 0,752 | 0,763 |
| rubert-mini-frida | 0,631 | 0,597 | 0,463 | 0,606 | 0,711 | 0,687 |
| multilingual-e5-large-instruct | 0,654 | 0,631 | 0,412 | 0,639 | 0,717 | no disponible en el extracto |
| multilingual-e5-large | 0,588 | 0,525 | 0,353 | 0,584 | 0,756 | no disponible en el extracto |

Resultados destacados por tarea: RuSTSBenchmarkSTS (Pearson 0,816, superior a FRIDA con 0,814), SensitiveTopicsClassification (0,404, mejor que FRIDA con 0,398), RuSciBenchOECDClassification (0,553, mejor que FRIDA con 0,546) y HeadlineClassification (0,889, prácticamente empatado con FRIDA con 0,890). En el resto de tareas queda por debajo de FRIDA pero por encima de rubert-mini-frida en la mayoría.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (128 M de parámetros, ~0,5 GB de pesos); en fp16 aproximadamente 0,26 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, T4, L4, A10, A100 o H100 funcionan sin problema. También es viable en CPU para volúmenes moderados.
- Cabe holgadamente en cualquier GPU consumer, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers, transformers, Text Embeddings Inference (TEI, etiqueta text-embeddings-inference presente), endpoints compatibles, y exportación a ONNX u otros formatos mediante herramientas estándar.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión embedding | Licencia | Rendimiento ruMTEB |
|---|---|---|---|---|---|
| BERTA-uncased | 128 M | 512 | 768 | MIT | Classification 0,699; Retrieval 0,770 |
| FRIDA (ai-forever) | no disponible (24 capas, dim. 1536) | 512 | 1536 | no disponible | Classification 0,707; Retrieval 0,796 |
| BERTA (sergeyzh) | no disponible | 512 | no disponible | MIT (según repo base) | Classification 0,697; Retrieval 0,763 |
| rubert-mini-frida | no disponible | 512 | no disponible | no disponible | Classification 0,631; Retrieval 0,687 |
| multilingual-e5-large | no disponible | 512 | 1024 (estándar e5-large) | MIT | Classification 0,588; Clustering 0,525 |

BERTA-uncased se sitúa ligeramente por debajo de FRIDA y muy cerca de BERTA cased, con la ventaja de un vocabulario y preprocesamiento más simples. Frente a rubert-mini-frida es claramente superior en todas las categorías. Frente a multilingual-e5-large es superior en clasificación y clustering en ruso, aunque e5-large mantiene ventaja en RuBQRetrieval (0,741 frente a 0,710).

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- Ventana de contexto de 512 tokens: documentos más largos deben trocearse, lo que puede degradar la coherencia semántica en chunks largos.
- La normalización uncased elimina información de capitalización; puede perjudicar tareas donde las mayúsculas son señal (entidades, siglas, títulos).
- Rendimiento inferior a FRIDA en la mayoría de tareas del ruMTEB (entre 0,5 y 4 puntos porcentuales según tarea); si el presupuesto de cómputo lo permite, FRIDA es preferible.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse con corpus periodísticos rusos (gazeta, lenta-ru) puede heredar sesgos de esos medios.
- Riesgo de alucinación no aplica en sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de los datos de entrenamiento.
- Licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está evaluado.
- Modelo con pocas descargas (70) y 1 like en el momento de la consulta: ecosistema y validación comunitaria reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergeyzh/BERTA-uncased
- Modelo base BERTA: https://huggingface.co/sergeyzh/BERTA
- Modelo profesor FRIDA: https://huggingface.co/ai-forever/FRIDA
- Modelo comparable rubert-mini-frida: https://huggingface.co/sergeyzh/rubert-mini-frida
- Artículo sobre el benchmark ruMTEB: https://habr.com/ru/companies/sberdevices/articles/831150/
- Dataset IlyaGusev/gazeta: https://huggingface.co/datasets/IlyaGusev/gazeta
- Dataset zloelias/lenta-ru: https://huggingface.co/datasets/zloelias/lenta-ru
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
