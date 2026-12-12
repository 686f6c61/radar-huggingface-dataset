# Shmuma/gte-q2

## Resumen

Shmuma/gte-q2 es un modelo de embeddings de frases (sentence transformer) publicado por el usuario Shmuma en Hugging Face. Su funcion es transformar texto en vectores densos de 1536 dimensiones que permiten medir similitud semantica entre fragmentos, lo que lo hace util para busqueda semantica, mineria de parafrasis, clasificacion y clustering. Se distribuye bajo licencia Apache 2.0 y con la libreria sentence-transformers.

El modelo se construye sobre una arquitectura Qwen2 (Qwen2Model) como codificador y aplica un pooling de tipo lasttoken para producir el embedding final. Con 1.543.268.864 parametros totales (aproximadamente 1,54 mil millones) y una longitud maxima de secuencia de 32768 tokens, esta pensado para manejar documentos largos en una sola pasada sin truncar, algo que muchos modelos de embeddings de menor contexto no permiten.

Es relevante ahora porque combina un contexto muy amplio, una dimensionalidad de salida estandar (1536, compatible con indices vectoriales habituales) y una licencia permisiva, lo que facilita su integracion en sistemas RAG y pipelines de recuperacion. No obstante, la informacion publicada es escasa: la model card no detalla el dataset de entrenamiento, los idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2Model (codificador) + pooling lasttoken |
| Parametros totales | 1.543.268.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de salida | 1536 |
| Funcion de similitud | similitud coseno |
| Modalidades | texto y mensaje (message) |
| Libreria | sentence-transformers 6.3.0 |
| Tamano del repositorio | 19,5 GB |

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de sentence-transformers: un modulo Transformer que extrae el estado oculto de la ultima capa (feature-extraction, arquitectura Qwen2Model) seguido de un modulo de Pooling con pooling_mode "lasttoken", embedding_dimension 1536 e include_prompt activado. La configuracion de modalidad admite entrada de texto y de mensaje, con formato "flat" para este ultimo. El contexto maximo declarado es de 32768 tokens, lo que sugiere que el codificador base conserva la ventana extendida de la familia Qwen2.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los pares o tripletas, ni sobre si se aplicaron tecnicas de RLHF, DPO o destilacion. La model card no documenta el modelo base exacto (aparece como "Unknown" en el campo comentado) ni la estrategia de entrenamiento. Las versiones de framework declaradas son Python 3.14.10, Sentence Transformers 6.3.0, Transformers 5.15.1, PyTorch 2.15.0, Accelerate 1.16.0 y Tokenizers 0.22.2.

## Capacidades

- Generacion de embeddings densos de 1536 dimensiones para texto y para mensajes con formato estructurado.
- Similitud semantica entre textos (semantic textual similarity) mediante similitud coseno.
- Busqueda semantica sobre documentos largos gracias a la ventana de 32768 tokens.
- Mineria de parafrasis: deteccion de reformulaciones y duplicados semanticos.
- Clasificacion de texto por similitud con prototipos o etiquetas de referencia.
- Clustering de documentos y agrupacion semantica sin etiquetas.
- Soporte de integracion con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio ni tool calling; es un modelo exclusivamente de representacion.

## Casos de uso

- Busqueda semantica en bases documentales: indexar fragmentos de hasta 32768 tokens y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando el contexto largo para no fragmentar en exceso.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de los pasajes de una base de conocimiento y de la pregunta del usuario para alimentar un LLM con el contexto recuperado.
- Deduplicacion de contenido: comparar embeddings de articulos, tickets o registros para detectar duplicados y near-duplicates, util en limpieza de datasets.
- Clustering de feedback de usuarios: agrupar encuestas, resenas o tickets por tematica sin etiquetas previas, usando los vectores de 1536 dimensiones y un algoritmo como HDBSCAN o k-means.
- Clasificacion zero-shot de documentos: comparar el embedding de un texto con los de descripciones de categoria para asignar etiquetas sin entrenamiento especifico.
- Mineria de parafrasis en corpus legales o cientificos: identificar secciones equivalentes entre documentos extensos aprovechando la ventana de contexto amplia.
- Motor de recomendacion de contenido: calcular similitud entre articulos o productos para sugerir elementos relacionados a partir de sus representaciones vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, BEIR ni de tareas de similitud semantica, por lo que no es posible comparar su calidad de recuperacion con otros modelos de embeddings sin una evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1,54 mil millones de parametros), mas memoria para activaciones que crece con la longitud de secuencia; con 32768 tokens la huella puede superar los 10-12 GB segun el lote.
- VRAM estimada en FP32: aproximadamente 6,2 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y secuencias largas; RTX 4090 (24 GB) y RTX 3090 (24 GB) son adecuadas para uso en produccion moderada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para secuencias cortas y lotes pequenos; con contexto completo de 32768 tokens se recomienda 16-24 GB.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TGI para embeddings), integracion con endpoints compatibles; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| Shmuma/gte-q2 | 1,54 B | 32768 | 1536 | Apache 2.0 | Basado en Qwen2, pooling lasttoken |
| BAAI/bge-large-en-v1.5 | 335 M | 512 | 1024 | MIT | Referencia en recuperacion en ingles, contexto corto |
| intfloat/multilingual-e5-large | 560 M | 512 | 1024 | MIT | Multilingue, contexto corto |
| jina-embeddings-v3 | 570 M | 8192 | 1024 | CC BY-NC 4.0 (no comercial) | Contexto largo, licencia restrictiva para uso comercial |

La comparativa se basa en caracteristicas publicas de modelos de embeddings ampliamente conocidos; no se dispone de resultados de benchmark del modelo Shmuma/gte-q2 que permitan contrastar su calidad frente a estas alternativas. Su principal ventaja diferencial es la combinacion de contexto de 32768 tokens y licencia Apache 2.0.

## Limitaciones y advertencias

- No se documentan los sesgos conocidos del modelo ni la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo demografico o linguistico.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si de representaciones pobres para dominios o idiomas no vistos en entrenamiento.
- Idiomas soportados no disponibles: no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion previa.
- La longitud de contexto de 32768 tokens incrementa el coste computacional y la memoria; para recuperacion de fragmentos cortos puede ser mas eficiente un modelo de contexto menor.
- La model card esta incompleta (campos de dataset, idioma y licencia comentados) y el modelo tiene muy pocas descargas y cero likes, lo que reduce la evidencia empirica sobre su calidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2 subyacente y de los datos de entrenamiento, no documentados.
- No se ofrecen variantes cuantizadas ni ONNX, lo que limita el despliegue en entornos sin GPU o con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shmuma/gte-q2
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos de Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Guia de entrenamiento de modelos de embeddings: https://huggingface.co/blog/train-sentence-transformers
- Introduccion a modelos Matryoshka: https://huggingface.co/blog/matryoshka
- Cuantizacion binaria y escalar de embeddings: https://huggingface.co/blog/embedding-quantization
- Embeddings y rerankers multimodales: https://huggingface.co/blog/multimodal-sentence-transformers
- Entrenamiento de embeddings y rerankers multimodales: https://huggingface.co/blog/train-multimodal-sentence-transformers
