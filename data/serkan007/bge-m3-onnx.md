# Serkan007/BGE-M3-ONNX

## Resumen

BGE-M3-ONNX es una conversión a formato ONNX del modelo de embeddings BGE-M3, desarrollado originalmente por el BAAI (Beijing Academy of Artificial Intelligence) dentro del proyecto FlagEmbedding y publicado en este repositorio por el usuario Serkan007. Se trata de un modelo de recuperación de información que resuelve el problema de generar representaciones vectoriales de texto para búsqueda semántica y sistemas RAG, y destaca por combinar tres funcionalidades de recuperación en un único modelo: dense retrieval, sparse retrieval y multi-vector retrieval (ColBERT).

El modelo original se basa en una arquitectura XLM-RoBERTa con contexto extendido a 8192 tokens y soporte para más de 100 idiomas. Esta versión ONNX mantiene las capacidades del original pero facilita el despliegue en entornos de producción sin dependencia de PyTorch, con compatibilidad con Text Embeddings Inference y endpoints compatibles. Su relevancia actual radica en que permite construir pipelines de búsqueda híbrida (densa + léxica) con un solo modelo, reduciendo la complejidad y el coste de infraestructura en sistemas de recuperación multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (XLM-RoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | más de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Dimension del embedding | 1024 |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa-large, cuya longitud máxima de secuencia se extendió a 8192 tokens y se preentrenó adicionalmente mediante RetroMAE (bge-m3-retromae). Sobre esa base se aplicó aprendizaje contrastivo (bge-m3-unsupervised) y posteriormente un ajuste unificado (unified fine-tuning) que entrena simultáneamente las tres modalidades de recuperación: dense, sparse y ColBERT (multi-vector). El resultado es un único encoder capaz de producir un embedding denso de 1024 dimensiones, pesos léxicos dispersos similares a BM25 y representaciones multi-vector por token.

El entrenamiento utiliza datos multilingües de recuperación, incluyendo el dataset MLDR (13 idiomas) y el conjunto de datos de ajuste bge-m3-data. La innovación técnica principal es la unificación de tres paradigmas de recuperación en un solo modelo, lo que permite obtener pesos léxicos sin coste adicional al generar el embedding denso, y combinar recuperación híbrida con re-ranking en pipelines RAG. La versión ONNX de este repositorio es una conversión del modelo original, por lo que hereda íntegramente su arquitectura y entrenamiento.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para similitud semántica y recuperación.
- Recuperación dispersa (sparse retrieval) con pesos por token similares a BM25.
- Recuperación multi-vector (ColBERT) para matching a nivel de token.
- Procesamiento de entradas de hasta 8192 tokens, desde frases cortas hasta documentos largos.
- Soporte multilingüe para más de 100 idiomas.
- Compatibilidad con sentence-transformers y Text Embeddings Inference.
- Compatibilidad con endpoints compatibles (endpoints_compatible).
- Integración en pipelines de búsqueda híbrida con Vespa y Milvus.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multilingüe: el modelo genera embeddings densos de 1024 dimensiones para indexar y recuperar documentos en más de 100 idiomas, permitiendo consultas en un idioma y recuperación en otro gracias a su entrenamiento multilingüe.
- Sistemas RAG con recuperación híbrida: al producir simultáneamente embeddings densos y pesos dispersos, se puede combinar búsqueda semántica y léxica (BM25) en un solo paso de inferencia, mejorando la precisión de recuperación sin necesidad de un segundo modelo.
- Recuperación de documentos largos: con 8192 tokens de contexto, el modelo puede indexar y recuperar fragmentos extensos de documentación técnica, contratos o artículos sin necesidad de truncar agresivamente.
- Re-ranking en pipelines de búsqueda: las representaciones multi-vector (ColBERT) permiten un matching más fino a nivel de token, útil como etapa intermedia entre la recuperación inicial y un cross-encoder re-ranker.
- Clasificación y clustering de textos: los embeddings densos pueden alimentar modelos de clasificación, agrupamiento o detección de duplicados en corpus multilingües.
- Despliegue en producción sin PyTorch: el formato ONNX permite servir el modelo con Text Embeddings Inference o runtimes ONNX, reduciendo la huella de memoria y las dependencias en entornos containerizados.
- Búsqueda en bases de conocimiento internas: integración con Milvus o Vespa para construir índices híbridos sobre documentación corporativa, con soporte de consultas en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversión ONNX concreta. La model card original de BGE-M3 menciona que el modelo alcanza rendimiento superior a modelos como OpenAI en benchmarks multilingües (según resultados experimentales de terceros citados en la card), y que se actualizaron los resultados de MIRACL en julio de 2024, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2.3 GB en formato ONNX; la VRAM necesaria depende de la precisión del modelo ONNX y del tamaño de batch, pero se estima en torno a 2-4 GB para inferencia en GPU con batches moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; A100, H100 o RTX 4090 para alto throughput con batches grandes.
- Cabe en GPU consumer: sí, en GPUs con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: Text Embeddings Inference (TEI), runtime ONNX (onnxruntime), sentence-transformers con backend ONNX, integración con Milvus y Vespa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| BGE-M3-ONNX (este) | no disponible | 8192 | 1024 | más de 100 | MIT | ONNX |
| BAAI/bge-m3 | no disponible | 8192 | 1024 | más de 100 | MIT | safetensors |
| BAAI/bge-large-en-v1.5 | no disponible | 512 | 1024 | inglés | MIT | safetensors |
| BAAI/bge-base-en-v1.5 | no disponible | 512 | 768 | inglés | MIT | safetensors |

La diferencia principal frente a los modelos bge-en-v1.5 es el soporte multilingüe y el contexto extendido a 8192 tokens. Frente al BGE-M3 original, la única diferencia es el formato de pesos (ONNX en lugar de safetensors), lo que facilita el despliegue sin PyTorch.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no puede responder preguntas ni generar texto, solo producir representaciones vectoriales.
- El repositorio tiene solo 20 descargas y 0 likes, lo que indica que es una conversión de terceros sin validación comunitaria extensa; se recomienda verificar la fidelidad de la conversión ONNX frente al modelo original.
- No se dispone de información sobre los parámetros totales ni sobre la precisión de la cuantización ONNX utilizada.
- Los sesgos del modelo original XLM-RoBERTa y de los datos de entrenamiento de BGE-M3 se heredan en esta conversión.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo original BAAI/bge-m3.
- El rendimiento en benchmarks de esta conversión ONNX concreta no está documentado; los resultados del modelo original pueden no trasladarse exactamente.
- La longitud de contexto de 8192 tokens puede requerir gestión cuidadosa de memoria en despliegues con batches grandes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serkan007/BGE-M3-ONNX
- Modelo original BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Paper BGE-M3: https://arxiv.org/pdf/2402.03216.pdf
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Código BGE-M3: https://github.com/FlagOpen/FlagEmbedding/tree/master/FlagEmbedding/BGE_M3
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR
- Dataset bge-m3-data: https://huggingface.co/datasets/Shitao/bge-m3-data
- Ejemplo híbrido en Milvus: https://github.com/milvus-io/pymilvus/blob/master/examples/hello_hybrid_sparse_dense.py
- Notebook híbrido en Vespa: https://github.com/vespa-engine/pyvespa/blob/master/docs/sphinx/source/examples/mother-of-all-embedding-models-cloud.ipynb
- Ejemplo de fine-tuning unificado: https://github.com/FlagOpen/FlagEmbedding/tree/master/examples/unified_finetune
- Pipeline de evaluación MLDR: https://github.com/FlagOpen/FlagEmbedding/tree/master/C_MTEB/MLDR
- Benchmark de terceros (Towards Data Science): https://towardsdatascience.com/openai-vs-open-source-multilingual-embedding-models-e5ccb7c90f05
