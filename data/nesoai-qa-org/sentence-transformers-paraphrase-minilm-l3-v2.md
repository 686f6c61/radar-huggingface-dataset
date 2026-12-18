# nesoai-qa-org/sentence-transformers-paraphrase-MiniLM-L3-v2

## Resumen

`nesoai-qa-org/sentence-transformers-paraphrase-MiniLM-L3-v2` es una réplica alojada en el Hub de un modelo sentence-transformers de la familia paraphrase-MiniLM-L3-v2, publicado originalmente por el equipo de Sentence-Transformers (UKP Lab). Se trata de un encoder basado en BERT de tipo MiniLM que proyecta frases y párrafos a un espacio vectorial denso de 384 dimensiones, pensado para tareas de similitud semántica, clustering y búsqueda semántica.

El modelo cuenta con 17.390.336 parámetros y una longitud máxima de secuencia de 128 tokens, lo que lo sitúa en la gama ultraligera de encoders de frases. Su relevancia práctica radica en su coste computacional muy bajo: puede ejecutarse en CPU y en GPU de consumo con latencias de milisegundos, lo que lo hace adecuado para indexación masiva de documentos y búsqueda semántica a gran escala.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card heredada del modelo original. No hay información adicional sobre el proceso de entrenamiento específico de esta réplica ni sobre evaluaciones propias del autor de la copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L3, 3 capas) |
| Parametros totales | 17.390.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors, PyTorch, TF, ONNX y OpenVINO) |
| Idiomas soportados | no disponibles (el modelo original está entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, ONNX, OpenVINO |

## Arquitectura y entrenamiento

La arquitectura es un `SentenceTransformer` compuesto por un `BertModel` (variante MiniLM-L3, 3 capas de transformer) seguido de una capa de pooling con `pooling_mode_mean_tokens` y una dimensión de embedding de 384. La longitud máxima de secuencia configurada es de 128 tokens. No utiliza pooling CLS ni pooling máximo.

La model card indica que el modelo fue entrenado por el equipo de Sentence-Transformers y cita el paper Sentence-BERT (Reimers y Gurevych, 2019). Los datasets listados en los metadatos incluyen `flax-sentence-embeddings/stackexchange_xml`, `s2orc`, `ms_marco`, `wiki_atomic_edits`, `snli`, `multi_nli`, `embedding-data/altlex`, `embedding-data/simple-wiki`, `embedding-data/flickr30k-captions`, `embedding-data/coco_captions`, `embedding-data/sentence-compression`, `embedding-data/QQP` y `yahoo_answers_topics`. No se especifica en la información proporcionada el número de pares de entrenamiento, la composición exacta de la mezcla ni si hubo fases de fine-tuning con objetivos de similitud o destilación.

## Capacidades

- Generación de embeddings de frases y párrafos en un espacio vectorial de 384 dimensiones.
- Similitud semántica entre pares de frases (pipeline `sentence-similarity`).
- Búsqueda semántica y recuperación de información por similitud coseno o producto escalar.
- Clustering y deduplicación de textos a partir de sus representaciones vectoriales.
- Extracción de características (`feature-extraction`) para pipelines posteriores.
- Compatible con `text-embeddings-inference` y con endpoints del Hub.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en bases documentales: el modelo indexa párrafos de hasta 128 tokens en vectores de 384 dimensiones y permite recuperar documentos por similitud coseno con coste de inferencia muy bajo, adecuado para corpus grandes en CPU.
- Deduplicación de registros: para detectar duplicados o casi duplicados en catálogos, tickets o bases de conocimiento, se calculan embeddings por registro y se agrupan por umbral de similitud; los 17,4 M de parámetros permiten procesar millones de filas por hora en una sola GPU de consumo.
- Clasificación zero-shot por prototipos: se generan embeddings de etiquetas y de documentos y se asigna la etiqueta más cercana; útil cuando no hay datos etiquetados y se necesita una línea base rápida.
- Enrutado de consultas en asistentes: para decidir a qué base de conocimiento o a qué herramienta enviar una pregunta del usuario, se compara el embedding de la consulta con embeddings de ejemplos por categoría.
- Filtrado de contenidos en pipelines de datos: para eliminar pasajes irrelevantes o repetidos antes de alimentar un modelo generativo, se aplica similitud contra un conjunto de referencia.
- Sistemas de recomendación basados en texto: para recomendar artículos, preguntas de foro o noticias similares, se indexan los títulos y resúmenes con este encoder y se sirven vecinos más cercanos con un índice ANN.
- Detección de paráfrasis en control de calidad: para validar si dos respuestas de un sistema son semánticamente equivalentes, se calcula la similitud entre sus embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 70 MB para los pesos (17,4 M de parámetros) más overhead de activaciones; en fp16 o int8 baja a decenas de MB.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650) y en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con `text-embeddings-inference` o TensorRT; para uso interactivo, cualquier GPU moderna.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `text-embeddings-inference`, ONNX Runtime, OpenVINO, TensorFlow y endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paraphrase-MiniLM-L3-v2 (original) | 17,4 M | 128 tokens | 384 | apache-2.0 | Hugging Face Hub |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | apache-2.0 | Hugging Face Hub |
| paraphrase-MiniLM-L6-v2 | ~22,7 M | 128 tokens | 384 | apache-2.0 | Hugging Face Hub |
| multi-qa-MiniLM-L6-cos-v1 | ~22,7 M | 512 tokens | 384 | apache-2.0 | Hugging Face Hub |

La réplica de `nesoai-qa-org` mantiene la misma arquitectura y dimensión de embedding que el original de Sentence-Transformers. Frente a `all-MiniLM-L6-v2`, este modelo tiene 3 capas en lugar de 6 y una ventana de 128 tokens en lugar de 256, por lo que es más rápido pero con menor capacidad de capturar contexto largo. No hay datos de rendimiento propios de esta réplica en la información disponible.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): los textos más largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- Modelo no generativo: no produce texto ni responde preguntas; solo genera representaciones vectoriales.
- Idiomas no declarados en los metadatos; el modelo original está orientado al inglés, por lo que su uso en castellano puede ser subóptimo.
- Riesgo de alucinación no aplica en sentido generativo, pero la similitud semántica puede producir falsos positivos en dominios muy especializados.
- La réplica tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los pesos frente al modelo original antes de usarla en producción.
- Licencia apache-2.0: permite uso comercial con atribución y sin obligación de compartir modificaciones, pero se recomienda revisar los términos de los datasets de entrenamiento citados en la model card.
- No se especifican sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nesoai-qa-org/sentence-transformers-paraphrase-MiniLM-L3-v2
- Modelo original: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
- Documentación de Sentence-Transformers: https://www.SBERT.net
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
