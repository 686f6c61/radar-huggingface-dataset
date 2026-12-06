# vennyvirtuoso/bge-base-scirepeval-biencoder

## Resumen

bge-base-scirepeval-biencoder es un modelo de embeddings de frases (bi-encoder denso) desarrollado por el usuario vennyvirtuoso, obtenido mediante fine-tuning de BAAI/bge-base-en-v1.5 sobre el conjunto de datos allenai/scirepeval. Su proposito es la recuperacion densa de literatura cientifica: convierte consultas y pasajes tecnicos en vectores de 768 dimensiones para busqueda semantica, recomendacion de citas y construccion de pipelines RAG en dominios de investigacion.

El modelo parte de una arquitectura BERT-base con 109.482.240 parametros y se entrena con Multiple Negatives Ranking Loss (MNRL) sobre grafos de citas cientificas. El autor reporta una mejora sustancial frente al checkpoint base sin adaptar en el split de test held-out, con un triplet accuracy de 0,9430 y un MRR de 0,7846, manteniendo un rendimiento de 155,7 muestras por segundo en la evaluacion reportada.

Es relevante para desarrolladores que necesitan un encoder ligero, con licencia Apache 2.0 y compatible con sentence-transformers y Text Embeddings Inference, para indexar y recuperar documentos cientificos en bases de datos vectoriales como FAISS, Qdrant, Milvus o Weaviate sin depender de modelos de embedding de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), bi-encoder denso |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bfloat16/fp16; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo base en ingles, BAAI/bge-base-en-v1.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un bi-encoder denso basado en la arquitectura BERT-base de BAAI/bge-base-en-v1.5, con 109,5 millones de parametros. El modelo produce embeddings normalizados de 768 dimensiones para consultas y pasajes, que se comparan mediante similitud coseno. La tarea declarada es feature-extraction y sentence-similarity, orientada a recuperacion de primer nivel (first-stage retrieval).

El fine-tuning se realiza sobre allenai/scirepeval, un conjunto de datos de recuperacion cientifica construido a partir de grafos de citas, usando Multiple Negatives Ranking Loss (MNRL). El autor indica que el entrenamiento empleo precision mixta (bfloat16/fp16) y que la evaluacion se hizo sobre un split de test group-disjoint para evitar fuga de datos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para consultas y pasajes, con normalizacion opcional para similitud coseno.
- Recuperacion semantica y ranking de documentos cientificos y tecnicos.
- Recomendacion de citas y descubrimiento de literatura a partir de titulo y abstract.
- Busqueda de similitud entre frases (sentence-similarity) en dominios academicos.
- Integracion con bases de datos vectoriales (FAISS, Qdrant, Milvus, Weaviate, Pinecone) para indexacion y recuperacion.
- Compatibilidad con sentence-transformers, transformers, peft y Text Embeddings Inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un encoder, no un modelo generativo).
- Capacidades multilingues: no disponibles; el modelo base es en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en repositorios cientificos: indexar titulos y abstracts en una base vectorial y recuperar los pasajes mas relevantes para una consulta tecnica, aprovechando el triplet accuracy de 0,9430 reportado.
- RAG sobre literatura academica: usar el modelo como retriever de primer nivel en un pipeline de generacion aumentada, alimentando un LLM con los pasajes cientificos recuperados.
- Recomendacion de citas: dado el abstract de un articulo, recuperar trabajos relacionados a partir de los grafos de citas de SciRepEval, adecuado por el entrenamiento especifico en ese dataset.
- Deduplicacion y agrupacion de documentos tecnicos: calcular embeddings de un corpus y agrupar por similitud coseno para detectar articulos duplicados o casi duplicados.
- Microservicio de embeddings de baja latencia: el autor reporta 155,7 muestras por segundo y 12,84 segundos de runtime en la evaluacion, lo que permite desplegarlo con Text Embeddings Inference o Infinity para alto throughput.
- Filtrado previo en revision sistematica: recuperar candidatos relevantes de grandes volumenes de publicaciones antes de una revision manual, reduciendo el coste de cribado.
- Clasificacion y clustering de temas cientificos: usar los embeddings como features para agrupar publicaciones por area tematica o alimentar clasificadores downstream.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test held-out:

| Metrica | Valor |
|---|---|
| test_triplet_accuracy | 0,9430 |
| test_cosine_margin | 0,4045 |
| test_mean_pos_similarity | 0,5951 |
| test_mean_neg_similarity | 0,1905 |
| test_recall_at_1 | 0,6935 |
| test_mrr | 0,7846 |
| test_runtime_sec | 12,8439 |
| test_samples_per_sec | 155,7161 |

No se han publicado resultados en benchmarks estandar como MTEB o BEIR en la informacion disponible; las metricas anteriores corresponden a la evaluacion propia del autor sobre SciRepEval.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en fp16 (109,5 M de parametros) y menos de 1 GB en cuantizacion de 8 bits; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o L4 para despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; tambien puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), Infinity, ONNX Runtime, y exportacion a formatos compatibles con llama.cpp no aplicable (no es un modelo generativo).
- Latencia y throughput: el autor reporta 155,7 muestras por segundo y 12,84 segundos para el conjunto de evaluacion; el throughput real dependera del lote y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vennyvirtuoso/bge-base-scirepeval-biencoder | 109,5 M | no disponible | Apache 2.0 | Fine-tuned en SciRepEval; MRR 0,7846 en test propio |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 tokens (segun model card del base) | MIT | Modelo base sin adaptar; el autor indica mejoras sustanciales del fine-tuned frente a el |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | MIT | Alternativa mas ligera y rapida, menor capacidad de representacion |
| allenai/specter2 | no disponible | no disponible | Apache 2.0 | Encoder cientifico especializado en citas, comparable en dominio |

Los datos de contexto y rendimiento de los modelos comparables no estan confirmados en la informacion proporcionada; verificar en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo base es en ingles; el soporte multilingue no esta declarado y probablemente sea limitado.
- Entrenado exclusivamente en SciRepEval (grafos de citas cientificas); el rendimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion no aplica directamente (es un encoder), pero los rankings pueden ser erroneos en consultas ambiguas o fuera de distribucion.
- No se han publicado evaluaciones en MTEB o BEIR, por lo que la comparabilidad con otros embeddings es limitada.
- La longitud maxima de contexto no esta declarada en la model card; asumir la del modelo base (512 tokens) es una precaucion razonable, pero debe verificarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset allenai/scirepeval y del modelo base.
- El modelo tiene muy pocas descargas (88) y ningun like, por lo que la validacion por la comunidad es escasa.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/bge-base-scirepeval-biencoder
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset SciRepEval: https://huggingface.co/datasets/allenai/scirepeval
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Sentence-Transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Infinity: https://github.com/michaelfeil/infinity
- ONNX Runtime: https://github.com/microsoft/onnxruntime
