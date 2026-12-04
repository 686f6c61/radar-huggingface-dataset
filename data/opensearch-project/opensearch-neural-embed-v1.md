# opensearch-project/opensearch-neural-embed-v1

## Resumen

opensearch-neural-embed-v1 es un modelo de embeddings de texto denso (single-vector) desarrollado por el OpenSearch Project, la suite de busqueda y analitica open source bajo licencia Apache 2.0. Se inicializa a partir de Qwen3-Embedding-0.6B y se entrena mediante destilacion de dos modelos profesor de embeddings, sin usar ningun dato etiquetado. Genera vectores de 2048 dimensiones, normalizados en L2, sobre los que se calcula similitud coseno para tareas de recuperacion y similitud semantica. Esta pensado como pieza de infraestructura para busqueda vectorial sobre indices k-NN en OpenSearch, y es el primer modelo de embeddings con pesos abiertos publicado por el proyecto.

Su relevancia actual radica en la relacion calidad/tamano: con 598M parametros ocupa el primer puesto entre modelos densos de un solo vector por debajo de 1000M en MTEB BEIR (58,37 NDCG@10 medio sobre 15 tareas) y el segundo en MTEB(eng, v2) con 73,76, a 1,5 puntos de Qwen3-Embedding-8B, casi 13 veces mas grande y con el doble de dimensionalidad. Todo ello con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo es exclusivamente para ingles, con una longitud maxima de secuencia de 8192 tokens (entrenado sobre entradas de hasta 1024 tokens) y pooling por media. Se distribuye en formato safetensors y es compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Sentence Transformer denso, single-vector), inicializado desde Qwen3-Embedding-0.6B |
| Parametros totales | 598M (596M backbone + 2,1M cabeza de proyeccion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens maximos (entrenado con entradas de hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 2048 |
| Funcion de similitud | similitud coseno (vectores normalizados L2) |
| Pooling | mean pooling |
| Prompts | `Instruct: {descripcion de tarea}\nQuery:` para consultas; sin prompt para documentos |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso que produce un unico vector por texto. Sobre el backbone Qwen3-Embedding-0.6B se anade una cabeza de proyeccion de 2,1M parametros que mapea la representacion al espacio de 2048 dimensiones. La recuperacion se realiza por similitud coseno entre el vector de consulta y el vector de documento, ambos normalizados en L2.

El entrenamiento es por destilacion de dos modelos profesor especializados en recuperacion y similitud textual. El espacio profesor de 2048 dimensiones se construye concatenando las 1024 dimensiones principales del embedding de cada profesor. El estudiante se entrena en dos etapas con tres objetivos complementarios: alineamiento absoluto de representaciones (perdida coseno que acerca cada vector del estudiante al del profesor para el mismo texto), alineamiento de similitud por pares (perdida sobre la matriz de similitudes intra-batch, que transfiere la capacidad de similitud textual sin exigir una coincidencia exacta de salidas) y alineamiento de ranking relativo (perdida de ranking que usa las puntuaciones de los profesores como etiquetas suaves, preservando la capacidad de recuperacion). El pipeline completo no requiere datos etiquetados: usa unos 17M de textos en ingles sin etiquetas, sin mineria de negativos duros y sin fine-tuning contrastivo de recuperacion. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto densos de 2048 dimensiones para recuperacion (retrieval) y similitud semantica.
- Codificacion asimetrica de consultas y documentos: las consultas aceptan un prompt de instruccion por tarea; los documentos se codifican sin prompt.
- Recuperacion de pasajes (passage retrieval) con rendimiento lider en su rango de tamano en MTEB BEIR.
- Similitud textual y busqueda semantica en ingles.
- Soporte de instrucciones por tarea mediante el prefijo `Instruct: {descripcion}\nQuery:` para adaptar la consulta a dominios concretos.
- Compatible con text-embeddings-inference y con el ecosistema sentence-transformers.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda vectorial en OpenSearch: indexar documentos con `encode_document` en un indice k-NN y consultar con `encode_query` usando el prompt de instruccion; el modelo esta disenado especificamente para este flujo y su dimensionalidad de 2048 encaja con los indices densos de OpenSearch.
- Busqueda semantica en un buscador web o de documentacion: sustituir o complementar la busqueda lexica (BM25) con recuperacion densa para consultas en lenguaje natural como "que tiempo hace en Nueva York ahora", que no comparten terminos con el documento relevante.
- RAG (generacion aumentada por recuperacion): usar el modelo como recuperador de pasajes en un pipeline que alimente a un LLM; su buen rendimiento en BEIR lo hace adecuado para la fase de recuperacion.
- Deduplicacion y agrupacion de documentos: calcular similitud coseno entre embeddings de articulos, tickets o registros para detectar duplicados o near-duplicates en corpus en ingles.
- Clasificacion y clustering de textos por similitud: agrupar tickets de soporte, resenas o noticias usando los embeddings como caracteristicas en un modelo downstream o en un algoritmo de clustering.
- Motor de recomendacion de contenido textual: indexar articulos o productos descritos en ingles y recuperar los mas similares a un texto de referencia o al historial de un usuario.
- Filtrado de candidatos en pipelines de anotacion: pre-seleccionar pasajes relevantes para una consulta antes de un re-ranking mas costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion propia del autor para este modelo; el resto de puntuaciones provienen del leaderboard MTEB o de las model cards de cada modelo):

| Modelo | Parametros | Dim. embedding | BEIR-15 AVG NDCG@10 | MTEB(eng, v2) Mean (Task) |
|---|---|---|---|---|
| opensearch-neural-embed-v1 | 598M | 2048 | 58,37 | 73,76 |
| Jasper-Token-Compression-600M | 607M | no disponible | no disponible | 74,75 |
| Qwen3-Embedding-8B | ~8000M | 4096 | no disponible | 75,23 |
| jina-embeddings-v5-text-small | 596M | no disponible | 56,67 | 71,78 |
| Yuan-embedding-2.0-en | 596M | no disponible | no disponible | 71,74 |
| Qwen3-Embedding-0.6B | 596M | no disponible | 55,52 | 70,47 |
| stella_en_400M_v5 | 435M | no disponible | 57,86 | no disponible |
| snowflake-arctic-embed-l-v2.0 | 568M | no disponible | 55,22 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos (598M parametros), mas overhead de activaciones y batch; en la practica, entre 2 y 4 GB para batches moderados.
- Cabe en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, asi como en GPUs de datacenter A100, H100, L40S y A10G.
- Tambien puede ejecutarse en CPU para cargas de baja concurrencia, aunque con menor throughput.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiqueta `text-embeddings-inference` en el repo), y despliegue como modelo de embeddings en OpenSearch para indexacion y consulta k-NN.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 AVG NDCG@10 | MTEB(eng, v2) | Licencia |
|---|---|---|---|---|---|
| opensearch-neural-embed-v1 | 598M | 8192 | 58,37 | 73,76 | Apache 2.0 |
| Qwen3-Embedding-0.6B | 596M | no disponible | 55,52 | 70,47 | Apache 2.0 |
| jina-embeddings-v5-text-small | 596M | no disponible | 56,67 | 71,78 | no disponible |
| stella_en_400M_v5 | 435M | no disponible | 57,86 | no disponible | no disponible |
| snowflake-arctic-embed-l-v2.0 | 568M | no disponible | 55,22 | no disponible | no disponible |
| Qwen3-Embedding-8B | ~8000M | no disponible | no disponible | 75,23 | Apache 2.0 |

Frente a su modelo base Qwen3-Embedding-0.6B, la destilacion aporta 2,85 puntos en BEIR y 3,29 puntos en MTEB(eng, v2) con el mismo orden de parametros. Frente a Qwen3-Embedding-8B queda a 1,47 puntos en MTEB(eng, v2) con 13 veces menos parametros y la mitad de dimensionalidad.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte multilingue; su uso con textos en castellano u otros idiomas no esta validado y probablemente degrade la calidad de recuperacion.
- Entrenado sobre entradas de hasta 1024 tokens aunque soporta secuencias de 8192; el rendimiento en entradas mucho mas largas que las vistas en entrenamiento no esta garantizado.
- Modelo de embeddings, no generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling; cualquier expectativa en ese sentido es un error de uso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperar pasajes irrelevantes con alta similitud coseno en dominios alejados de los datos de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible; al entrenarse sobre textos web en ingles, puede heredar sesgos de ese corpus.
- Las puntuaciones del modelo son de evaluacion propia del autor, no de un tercero independiente; conviene validar en el dominio concreto antes de produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- La dimensionalidad de 2048 implica mayor coste de almacenamiento e indexacion que modelos de 384 o 768 dimensiones; valorar el trade-off en indices k-NN grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opensearch-project/opensearch-neural-embed-v1
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio OpenSearch Project en GitHub: https://github.com/opensearch-project
- Documentacion de busqueda vectorial k-NN en OpenSearch: https://opensearch.org/docs/latest/vector-search/
- Sitio oficial de OpenSearch: https://opensearch.org/
- Documentacion de OpenSearch: https://docs.opensearch.org/latest/
- Introduccion a OpenSearch: https://docs.opensearch.org/latest/getting-started/intro/
- Descargas de OpenSearch: https://opensearch.org/downloads/
- Wikipedia, OpenSearch (software): https://en.wikipedia.org/wiki/OpenSearch_(software)
- Paper referenciado en los tags (arXiv:2412.19048): https://arxiv.org/abs/2412.19048
