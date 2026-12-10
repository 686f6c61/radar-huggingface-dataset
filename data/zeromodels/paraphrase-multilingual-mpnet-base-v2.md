# zeromodels/paraphrase-multilingual-mpnet-base-v2

## Resumen

`zeromodels/paraphrase-multilingual-mpnet-base-v2` es una conversión a Keras 3 del checkpoint `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, publicada por el proyecto ZeroModels. No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementación de los pesos originales en formato Keras (`model.weights.h5`) para permitir la ejecución de sentence embeddings dentro del ecosistema Keras 3, con backend Torch verificado. El modelo codifica texto en vectores densos de 768 dimensiones usando un backbone XLM-RoBERTa con pooling de media.

La relevancia de esta ficha radica en que el checkpoint subyacente es uno de los modelos de similitud semántica multilingüe más utilizados en recuperación de información y búsqueda semántica, y esta conversión facilita su integración en stacks basados en Keras sin depender de PyTorch directamente. La conversión mantiene la receta de embeddings del original: pooling de media, sin proyección densa, sin normalización L2 y puntuación por similitud coseno, con una longitud máxima de entrada de 128 tokens.

El repositorio tiene un tamaño de 1,1 GB, 20 descargas y ninguna interacción social en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (backbone de sentence-transformers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en `model.weights.h5`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | multilingüe (heredado del checkpoint fuente; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`model.weights.h5`), `zm_config.json`, `tokenizer.json` |
| Dimension de embedding | 768 |
| Pooling | media (mean) |
| Normalizacion L2 | no |
| Funcion de scoring | similitud coseno |
| Proyeccion densa | ninguna |
| Backend verificado | Keras 3 con backend Torch |
| Revision fuente fijada | `4328cf26390c98c5e3c738b4460a05b95f4911f5` |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer XLM-RoBERTa que produce representaciones contextuales de tokens; sobre estas se aplica pooling de media para obtener un único vector de 768 dimensiones por texto. No hay capa densa de proyección ni normalización L2 en la salida, por lo que la similitud entre embeddings debe calcularse con producto escalar normalizado (coseno), tal como expone el método `model.similarity()`. La longitud máxima de entrada está fijada en 128 tokens, coherente con el checkpoint fuente.

Esta publicación no introduce un entrenamiento nuevo: es una conversión de pesos. El autor declara que la conversión preserva la receta de embeddings del modelo original y que la verificación se realizó contra Sentence Transformers en la revisión fijada, con una diferencia absoluta máxima de embeddings de `8.9407e-08`, un coseno mínimo de `1.00000000` y una diferencia absoluta máxima en las puntuaciones de similitud de `1.19209e-07`. La paridad se comprobó en el backend Torch de Keras 3; el autor no reclama paridad completa en TensorFlow ni en JAX. Los detalles de datos de entrenamiento, número de tokens, composición del corpus y si hubo RLHF o DPO corresponden al checkpoint original y no se detallan en la información disponible.

## Capacidades

- Generación de embeddings de frases y párrafos en un espacio vectorial de 768 dimensiones.
- Similitud semántica entre textos mediante coseno, adecuada para detección de paráfrasis y duplicados.
- Recuperación semántica densa (dense retrieval) en pipelines de búsqueda.
- Clustering y agrupamiento de documentos por proximidad vectorial.
- Clasificación de texto por similitud con prototipos o ejemplos etiquetados.
- Soporte multilingüe heredado del backbone XLM-RoBERTa, lo que permite comparar textos en distintos idiomas en un espacio compartido.
- No soporta tool calling, function calling, agentes multi-paso ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.
- No soporta visión ni audio.
- Opción de normalización L2 a petición mediante `normalize=True` en `model.encode(...)`, con la advertencia de que altera la receta original y puede modificar las puntuaciones de recuperación.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de manuales y recuperar los más próximos a una consulta en lenguaje natural usando embeddings de 768 dimensiones y similitud coseno, con la ventaja de funcionar en varios idiomas sobre el mismo índice.
- Detección de duplicados y near-duplicates en corpus multilingües: comparar pares de textos con coseno y fijar un umbral para marcar candidatos a revisión, aprovechando que el modelo no normaliza y permite ajustar el umbral con precisión.
- Deduplicación de tickets de soporte: agrupar incidencias por similitud semántica para asignarlas a colas o bases de conocimiento existentes, reduciendo el trabajo manual de triaje.
- Clustering de reseñas o encuestas: generar embeddings de cada respuesta y aplicar k-means o HDBSCAN para descubrir temas recurrentes sin etiquetas previas.
- Filtrado previo en pipelines RAG: usar el modelo como retriever ligero de primera etapa sobre fragmentos de hasta 128 tokens, antes de un reranker más costoso, para reducir el número de candidatos.
- Moderación y clasificación por similitud: comparar mensajes entrantes con un conjunto de ejemplos de referencia de cada categoría y asignar la etiqueta de mayor similitud coseno, útil en entornos con recursos limitados.
- Alineación de catálogos multilingües: emparejar descripciones de productos en distintos idiomas calculando la matriz de similitud entre embeddings y resolviendo con asignación óptima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de verificación reportada es la paridad numérica con el checkpoint fuente: diferencia absoluta máxima de embeddings de `8.9407e-08`, coseno mínimo de `1.00000000` y diferencia absoluta máxima de similitud de `1.19209e-07`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,1 GB en disco; en FP32 los pesos del encoder caben holgadamente en GPUs de 8 GB o menos. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: cualquier GPU con al menos 8 GB para lotes pequeños; A100 o H100 no son necesarias para este tamaño, pero permiten lotes grandes y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Despliegue: la vía documentada es Keras 3 con backend Torch mediante `ZMSentenceTransformer.from_weights(repo)` y `ZMSentenceTransformerTokenizer.from_weights(repo)`. Para el checkpoint original sin conversión puede usarse `ZMSentenceTransformer.from_weights("hf:sentence-transformers/paraphrase-multilingual-mpnet-base-v2")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Dimension | Contexto | Normalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zeromodels/paraphrase-multilingual-mpnet-base-v2 | XLM-RoBERTa | 768 | 128 tokens | no | Apache 2.0 | Hugging Face (Keras 3) |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | XLM-RoBERTa | 768 | 128 tokens | no | Apache 2.0 | Hugging Face (PyTorch) |
| zeromodels/all-mpnet-base-v2 | MPNet | 768 | no disponible | sí | no disponible | Hugging Face (Keras 3) |
| zeromodels/paraphrase-multilingual-MiniLM-L12-v2 | BERT | no disponible | no disponible | sí | no disponible | Hugging Face (Keras 3) |

La comparación con los otros modelos de la misma familia ZeroModels se basa en la tabla de variantes publicada en la model card; los datos de rendimiento comparativo entre ellos no están disponibles.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo reentrenado: cualquier sesgo o limitación del checkpoint original se hereda sin cambios.
- La ventana de 128 tokens trunca textos largos; para documentos extensos hay que fragmentar antes de codificar.
- Los embeddings no están normalizados; usar producto escalar directo en lugar de coseno produce puntuaciones no comparables con la receta original.
- La paridad numérica solo se verificó en el backend Torch de Keras 3; no se reclama paridad en TensorFlow ni en JAX.
- El tokenizador debe cargarse del mismo repositorio que el modelo para respetar la truncación a 128 tokens.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos cortos o con vocabulario muy genérico.
- Licencia Apache 2.0 heredada del checkpoint fuente, según declara el autor; conviene verificar los términos del proyecto ZeroModels para el código de carga.
- El repositorio presenta muy baja adopción (20 descargas, 0 likes) y fue creado en octubre de 2026, por lo que la validación comunitaria es limitada.
- No se publican variantes cuantizadas ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue fuera de Keras 3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeromodels/paraphrase-multilingual-mpnet-base-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Revisión fuente fijada: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2/tree/4328cf26390c98c5e3c738b4460a05b95f4911f5
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante all-mpnet-base-v2: https://huggingface.co/zeromodels/all-mpnet-base-v2
- Variante multi-qa-mpnet-base-dot-v1: https://huggingface.co/zeromodels/multi-qa-mpnet-base-dot-v1
- Variante all-distilroberta-v1: https://huggingface.co/zeromodels/all-distilroberta-v1
- Variante all-MiniLM-L12-v2: https://huggingface.co/zeromodels/all-MiniLM-L12-v2
- Variante multi-qa-distilbert-cos-v1: https://huggingface.co/zeromodels/multi-qa-distilbert-cos-v1
- Variante all-MiniLM-L6-v2: https://huggingface.co/zeromodels/all-MiniLM-L6-v2
- Variante multi-qa-MiniLM-L6-cos-v1: https://huggingface.co/zeromodels/multi-qa-MiniLM-L6-cos-v1
- Variante paraphrase-albert-small-v2: https://huggingface.co/zeromodels/paraphrase-albert-small-v2
- Variante paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/zeromodels/paraphrase-multilingual-MiniLM-L12-v2
- Variante paraphrase-MiniLM-L3-v2: https://huggingface.co/zeromodels/paraphrase-MiniLM-L3-v2
- Variante distiluse-base-multilingual-cased-v1: https://huggingface.co/zeromodels/distiluse-base-multilingual-cased-v1
- Variante distiluse-base-multilingual-cased-v2: https://huggingface.co/zeromodels/distiluse-base-multilingual-cased-v2
