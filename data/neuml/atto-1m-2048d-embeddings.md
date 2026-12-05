# NeuML/atto-1m-2048d-embeddings

## Resumen

Atto-1m-2048d-embeddings es un modelo de embeddings de frases (sentence-transformers) desarrollado por NeuML, parte de la familia Atto de modelos contextuales compactos disenados para aprendizaje de representaciones linguisticas con parametros muy reducidos. El modelo base es NeuML/atto-1m-2048d, un transformer de aproximadamente 1,3 millones de parametros y 2048 dimensiones de embedding, afinado con sentence-transformers para tareas de similitud semantica y extraccion de caracteristicas. Su proposito es generar vectores densos de alta dimension para busqueda semantica y recuperacion aumentada por generacion (RAG) con un coste computacional minimo.

La relevancia de este modelo radica en su relacion tamano-rendimiento: con solo 1M de parametros y un vocabulario de 4K tokens, alcanza un promedio de ndcg@10 de 0,4453 en el subconjunto de BEIR evaluado (ArguAna, NFCorpus, SciFact), superando a modelos hash-based mas grandes como bert-hash-nano (953K parametros, 0,3807) y acercandose a all-MiniLM-L6-v2 (23M parametros, 0,4802). Esta pensado para entornos donde la huella de memoria y la latencia son criticos, como dispositivos edge, navegadores o pipelines de recuperacion a gran escala.

El modelo se distribuye bajo licencia Apache 2.0, soporta unicamente ingles y se integra de forma nativa con txtai y sentence-transformers. Su ventana de contexto y su arquitectura interna no estan detalladas en la informacion disponible mas alla de la configuracion de SentenceTransformer (transformer AttoModel + pooling maximo de 2048 dimensiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (AttoModel) + pooling maximo, sentence-transformers |
| Parametros totales | 1.326.720 (~1,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16 en entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 2048 |
| Vocabulario | 4K |
| Pooling | max |
| Prefijos de prompt | `query: ` / `document: ` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de sentence-transformers: un transformer base (AttoModel) que produce token embeddings, seguido de una capa de pooling maximo que colapsa la secuencia a un vector de 2048 dimensiones. La configuracion de SentenceTransformer indica `transformer_task: feature-extraction`, salida `last_hidden_state` y pooling con `include_prompt: True`. El modelo base es NeuML/atto-1m-2048d, un modelo Atto de 1M de parametros con vocabulario de 4K tokens y 2048 dimensiones.

El afinado se realizo con sentence-transformers usando los siguientes hiperparametros: batch size de 128 por dispositivo, 25 epocas, learning rate de 0,003, 1000 warmup steps, weight decay de 0,01, fp16 activado y 20 workers de dataloader. Se emplearon prefijos de prompt diferenciados para consultas (`query: `) y documentos (`document: `), lo que permite separar asimetricamente las representaciones en tareas de recuperacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplicable en un modelo de embeddings).

## Capacidades

- Generacion de embeddings densos de 2048 dimensiones para frases y documentos.
- Similitud semantica entre pares de textos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) a nivel de token y de frase.
- Busqueda semantica en bases de datos vectoriales mediante txtai.
- Recuperacion de documentos para RAG (retrieval augmented generation) como fuente de conocimiento.
- Soporte de prefijos de prompt para consultas y documentos, optimizando la recuperacion asimetrica.
- Integracion con sentence-transformers y txtai mediante `trust_remote_code=True`.
- Capacidades multilingues: limitadas al ingles.
- No soporta tool calling, agentes, vision ni audio (es un modelo exclusivamente de embeddings).

## Casos de uso

- Busqueda semantica en corpus pequenos o medianos: indexar documentos con txtai y recuperar por similitud coseno usando vectores de 2048 dimensiones; el bajo numero de parametros permite indexar millones de documentos en memoria modesta.
- RAG en entornos con recursos limitados: usar el modelo como retriever en pipelines de generacion aumentada donde el presupuesto de VRAM es minimo, dejando espacio para el modelo generador.
- Deduplicacion y clustering de textos: calcular embeddings de grandes volumenes de registros y agrupar por similitud para eliminar duplicados o categorizar contenido.
- Busqueda en dispositivos edge o navegador: al tener ~1,3M de parametros, cabe en CPU y en entornos sin GPU, permitiendo busqueda semantica local sin conexion.
- Filtrado previo en pipelines de recuperacion multi-etapa: usar el modelo como primera etapa de recall rapido antes de un re-ranker mas costoso.
- Clasificacion de texto por similitud a prototipos: comparar embeddings de entradas contra vectores de clases predefinidas para enrutamiento o etiquetado ligero.
- Sistemas de recomendacion basados en contenido: representar items y usuarios en el mismo espacio vectorial de 2048 dimensiones para calcular afinidad.

## Benchmarks y rendimiento

Resultados de ndcg@10 en el subconjunto de BEIR (ArguAna, NFCorpus, SciFact) segun el script de benchmarks de txtai:

| Modelo | Parametros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Promedio |
|---|---:|---:|---:|---:|---:|---:|---:|
| atto-36k-384d | 36K | 384 | 1K | 0,3249 | 0,2286 | 0,4920 | 0,3485 |
| atto-50k-768d | 50K | 768 | 1K | 0,3264 | 0,2430 | 0,5334 | 0,3676 |
| atto-90k-2048d | 90K | 2048 | 1K | 0,4021 | 0,2676 | 0,6074 | 0,4257 |
| bert-hash-femto | 243K | 128 | 30K | 0,1964 | 0,1402 | 0,2830 | 0,2065 |
| bert-hash-pico | 442K | 128 | 30K | 0,2853 | 0,2075 | 0,3912 | 0,2947 |
| bert-hash-nano | 953K | 128 | 30K | 0,3828 | 0,2562 | 0,5032 | 0,3807 |
| **atto-1m-2048d** | **1M** | **2048** | **4K** | **0,4189** | **0,2941** | **0,6229** | **0,4453** |
| atto-1m-4096d | 1M | 4096 | 4K | 0,4223 | 0,3044 | 0,6417 | 0,4561 |
| atto-2m-8192d | 2M | 8192 | 4K | 0,4343 | 0,3125 | 0,6653 | 0,4707 |
| atto-14m-384d | 14M | 384 | 30K | 0,4874 | 0,3329 | 0,6472 | 0,4892 |
| atto-17m-8192d | 17M | 8192 | 30K | 0,4963 | 0,3455 | 0,6909 | 0,5109 |
| all-MiniLM-L6-v2 | 23M | 384 | 30K | 0,4789 | 0,3089 | 0,6527 | 0,4802 |
| atto-25m-384d | 25M | 384 | 30K | 0,4879 | 0,3426 | 0,6600 | 0,4968 |
| atto-28m-8192d | 28M | 8192 | 30K | 0,5111 | 0,3461 | 0,6843 | 0,5138 |
| DenseOn | 110M | 768 | 50K | 0,5408 | 0,3915 | 0,7591 | 0,5638 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (1,3M parametros x 4 bytes), practicamente despreciable; el cuello de botella es el almacenamiento de los vectores de 2048 dimensiones.
- GPU recomendadas: cualquier GPU moderna funciona; no requiere GPU dedicada. Una RTX 4090 o A100 estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer, e incluso en CPU y en dispositivos edge; el modelo se ejecuta en CPU sin problemas de latencia para lotes pequenos.
- Opciones de despliegue: sentence-transformers, txtai, Hugging Face Transformers con `trust_remote_code=True`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de embeddings de este tipo, aunque podrian usarse via Transformers).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Promedio BEIR (3 datasets) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| atto-1m-2048d-embeddings | 1,3M | 2048 | no disponible | 0,4453 | Apache 2.0 | Hugging Face |
| all-MiniLM-L6-v2 | 23M | 384 | 256 tokens (tipico) | 0,4802 | Apache 2.0 | Hugging Face |
| atto-2m-8192d | 2M | 8192 | no disponible | 0,4707 | Apache 2.0 | Hugging Face |
| DenseOn | 110M | 768 | no disponible | 0,5638 | no disponible | Hugging Face |

El modelo ofrece un rendimiento cercano a all-MiniLM-L6-v2 con 18 veces menos parametros, a costa de una dimension de embedding mucho mayor (2048 vs 384), lo que incrementa el coste de almacenamiento de vectores. Frente a atto-2m-8192d, sacrifica algo de rendimiento a cambio de la mitad de dimensiones.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Riesgo de alucinacion no aplicable directamente (no genera texto), pero los embeddings pueden producir similitudes espurias en dominios fuera de distribucion.
- La longitud de contexto no esta documentada; textos largos pueden truncarse o degradar la representacion.
- La dimension de 2048 incrementa el coste de almacenamiento y memoria de los indices vectoriales frente a modelos de 384 o 768 dimensiones.
- El vocabulario de solo 4K tokens puede limitar la cobertura lexica en dominios especializados o con jerga tecnica.
- Requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de rendimiento en dominios especificos.
- Los benchmarks cubren solo tres datasets de BEIR; el rendimiento en otros corpus puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/atto-1m-2048d-embeddings
- Modelo base: https://huggingface.co/NeuML/atto-1m-2048d
- Articulo "Introducing Atto": https://hf.co/blog/neuml/introducing-atto
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- Sentence-Transformers: https://www.SBERT.net
- Modelo comparable atto-2m-8192d: https://hf.co/neuml/atto-2m-8192d-embeddings
- Modelo comparable all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo comparable DenseOn: https://huggingface.co/lightonai/denseon
