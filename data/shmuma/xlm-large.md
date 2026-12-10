# Shmuma/xlm-large

## Resumen

Shmuma/xlm-large es un modelo de embeddings de frases (sentence transformer) obtenido mediante fine-tuning de FacebookAI/xlm-roberta-large. Lo publica el usuario Shmuma en Hugging Face y su proposito es transformar frases y parrafos en vectores densos de 1024 dimensiones, utiles para similitud semantica, busqueda semantica, mineria de parafrasis, clasificacion de texto y clustering. No es un modelo generativo: es un encoder que produce representaciones vectoriales.

Tecnicamente se compone de un backbone XLM-RoBERTa large (transformer encoder multilingue de 24 capas y 559.890.432 parametros) seguido de una capa de pooling de media de tokens que colapsa la salida en un unico vector de 1024 dimensiones. La longitud maxima de secuencia es de 512 tokens y la similitud recomendada es coseno. El repositorio ocupa 2,3 GB y los pesos se distribuyen en safetensors.

Su relevancia practica es la de un encoder multilingue de gran tamano listo para integrarse en pipelines de recuperacion (RAG), deduplicacion semantica o motores de busqueda vectorial. No obstante, la model card no documenta el dataset de entrenamiento, los idiomas soportados ni la licencia, lo que limita su adopcion en produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) + pooling de media de tokens |
| Parametros totales | 559.890.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo base XLM-RoBERTa, multilingue por herencia, sin lista confirmada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un SentenceTransformer con dos modulos: un `XLMRobertaModel` configurado con `max_seq_length` de 512 y `do_lower_case` desactivado, y una capa `Pooling` con `word_embedding_dimension` de 1024 que aplica pooling de media de tokens (`pooling_mode_mean_tokens: True`), con `include_prompt: True`. No se emplean pooling por token CLS, maximo, media con raiz de longitud, media ponderada ni last-token. La similitud entre embeddings se calcula con distancia coseno.

El modelo parte de FacebookAI/xlm-roberta-large (revision c23d21b0620b635a76227c604d44e43a9f0ee389) y se ha afinado con la libreria sentence-transformers 5.3.0 sobre Transformers 5.15.1, PyTorch 2.15.0, Accelerate 1.16.0 y Tokenizers 0.22.2, en Python 3.14.10. La model card no especifica el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO o contrastive learning. Tampoco documenta innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.), lo que es coherente con un encoder de similitud.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para frases y parrafos.
- Similitud semantica entre textos (semantic textual similarity) mediante coseno.
- Busqueda semantica y recuperacion de informacion sobre indices vectoriales.
- Mineria de parafrasis y deteccion de duplicados semanticos.
- Clasificacion de texto y clustering no supervisado a partir de embeddings.
- Extraccion de caracteristicas (feature extraction) para pipelines downstream.
- Capacidad multilingue heredada del backbone XLM-RoBERTa (no confirmada en la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un encoder, no un modelo generativo.
- No dispone de vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de 512 tokens o menos con este encoder y recuperar los mas cercanos a una consulta mediante similitud coseno; adecuado por su representacion de 1024 dimensiones y su entrenamiento para sentence-similarity.
- RAG (retrieval-augmented generation): usar el modelo como retriever en un pipeline que alimente a un LLM generativo; su ventana de 512 tokens obliga a trocear los documentos en fragmentos pequenos.
- Deduplicacion de registros: calcular embeddings de titulos o descripciones y agrupar los que superen un umbral de similitud coseno; util en catalogos, CRM o bases de conocimiento.
- Clustering de tickets de soporte: agrupar incidencias por tematica sin etiquetas previas, aprovechando el espacio vectorial de 1024 dimensiones para tecnicas como k-means o HDBSCAN.
- Clasificacion de texto con pocas etiquetas: entrenar un clasificador ligero (regresion logistica, SVM) sobre los embeddings para moderacion de contenido o enrutamiento de correos.
- Mineria de parafrasis en corpus multilingues: detectar frases equivalentes en distintos idiomas, apoyandose en el backbone XLM-RoBERTa, aunque la cobertura idiomatica no esta documentada y debe validarse.
- Motor de recomendacion de contenido: representar articulos o productos como vectores y calcular vecinos mas cercanos para sugerencias basadas en similitud textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2-2,5 GB para los 559,9 millones de parametros, mas overhead de activaciones y batch.
- VRAM estimada en fp16/bf16: aproximadamente 1,1-1,3 GB de pesos, mas activaciones.
- GPU recomendadas: A100, H100 o L40S para alto throughput en produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y despliegues de volumen medio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16 (por ejemplo RTX 3050, RTX 4060, GTX 1660 Super en cuantizacion o fp16 con batches pequenos).
- Opciones de despliegue: sentence-transformers (nativo), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente), Transformers con `AutoModel`, y servidores compatibles con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware, del tamano de batch y de la longitud de las secuencias (hasta 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shmuma/xlm-large | 559,9 M | 512 tokens | 1024 | no disponible | Hugging Face |
| intfloat/multilingual-e5-large | 560 M aprox. | 512 tokens | 1024 | MIT | Hugging Face |
| BAAI/bge-m3 | 568 M aprox. | 8192 tokens | 1024 | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 278 M aprox. | 384 tokens | 768 | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto, dimension y licencia; no se dispone de resultados de benchmarks de Shmuma/xlm-large que permitan contrastar calidad de recuperacion frente a estas alternativas. La ventaja principal de los competidores citados es una licencia explicita y, en el caso de bge-m3, una ventana de contexto mucho mayor.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos conocidos ni la composicion del corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en similitud: textos distintos pueden obtener puntuaciones altas por sesgos del encoder.
- Ventana de 512 tokens: los documentos largos deben trocearse, con la consiguiente perdida de contexto global.
- Idiomas soportados no confirmados: aunque el backbone XLM-RoBERTa es multilingue, el fine-tuning puede haber degradado el rendimiento en idiomas no representados en el corpus de entrenamiento.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor; tratar como restriccion bloqueante para produccion hasta aclararlo.
- Sin datos de benchmarks: no hay evidencia publicada de calidad en tareas estandar (MTEB, STS), por lo que se recomienda evaluacion propia antes de adoptarlo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No es un modelo generativo: no debe usarse para chat, razonamiento, codigo ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Shmuma/xlm-large
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos con sentence-transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
