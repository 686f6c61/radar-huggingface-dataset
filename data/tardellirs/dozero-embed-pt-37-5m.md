# tardellirs/DoZero-Embed-PT-37.5M

## Resumen

DoZero-Embed-PT-37.5M es un modelo de embeddings para portugues (con enfasis en portugues de Brasil) desarrollado por el usuario tardellirs dentro de la familia DoZero. Se presenta como un modelo de 37,5 millones de parametros entrenado desde cero ("do zero") con una receta de dos etapas basada en destilacion, y ofrece dos vistas de representacion desde un mismo codificador: una vista multi-vector tipo ColBERT (MaxSim) orientada a busqueda y reranking, y una vista de vector unico (mean pooling) de 400 dimensiones orientada a clasificacion, clustering, STS y deduplicacion.

El modelo es relevante por su relacion tamano-rendimiento en el ecosistema portugues: alcanza 51,1 de macro en MTEB-BR (21 tareas nativas) combinando ambas vistas, y 49,2 usando solo el vector unico, lo que lo situa como el mejor resultado de vector unico por debajo de 97M de parametros en el leaderboard MTEB-BR segun el autor. La arquitectura declarada es un hibrido modernbert_hash_moe_hybrid con mezcla de expertos, y el modelo se distribuye como research preview bajo licencia Apache-2.0.

El propio autor advierte que la version de 7,5M es preferible para la mayoria de usos: el salto a 37,5M solo aporta +1,1 de macro a cambio de 5 veces mas parametros y aproximadamente 2,6 veces mas latencia en CPU. Este modelo se plantea, por tanto, como el punto de datos de escalado del paper de DoZero mas que como una opcion de produccion por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert_hash_moe_hybrid (hibrido con mezcla de expertos), dos vistas: multi-vector ColBERT/MaxSim y vector unico con mean pooling |
| Parametros totales | 37.588.528 |
| Parametros activos | ~9,7M por token (MoE) |
| Longitud de contexto | no disponible de forma explicita; queries expandidas a 32 tokens y documentos limitados a 512 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |
| Dimension del embedding | 128 dimensiones por token (multi-vector); 400 dimensiones por texto (vector unico) |
| Capas x hidden | 8 x 400 |
| Tamano del repositorio | 0,3 GB |
| Libreria | sentence-transformers (>= 6 para MultiVectorEncoder) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura declarada como modernbert_hash_moe_hybrid, un transformer hibrido con mezcla de expertos en el que solo se activan aproximadamente 9,7M de parametros por token sobre un total de 37,5M. Consta de 8 capas con dimension oculta de 400. El codificador produce dos tipos de representacion: una secuencia de vectores de 128 dimensiones por token (vista multi-vector, puntuada con MaxSim al estilo ColBERT) y un vector unico de 400 dimensiones obtenido por mean pooling.

El entrenamiento sigue una receta de dos etapas identica a la de DoZero-Embed-PT-7.5M, basada en destilacion a partir de un modelo profesor y en datos derivados de los datasets tardellirs/DoZero-Distill-PT y tardellirs/DoZero-Queries-PT, ademas de HuggingFaceFW/fineweb-2 y PORTULAN/extraglue. El autor enmarca el modelo como el punto de escalado de la familia DoZero y sostiene que, a la vista de los resultados, la capacidad no es lo que limita la receta, sino el profesor y los datos. Las queries reciben el prefijo `[Q] ` y se expanden a 32 tokens; los documentos reciben `[D] ` y se limitan a 512 tokens. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto en portugues para busqueda y recuperacion de informacion mediante la vista multi-vector (MaxSim/ColBERT).
- Reranking de resultados de busqueda mediante puntuacion multi-vector por token.
- Representacion de vector unico de 400 dimensiones para clasificacion, clustering, similitud semantica (STS), deduplicacion y almacenamiento en bases de datos vectoriales.
- Destilacion de conocimiento desde un modelo profesor, lo que permite un tamano reducido con rendimiento competitivo.
- Soporte de dos modos de inferencia desde un mismo checkpoint (rama `main` para multi-vector, rama `single-vector` para vector unico).
- Compatibilidad con la libreria sentence-transformers (MultiVectorEncoder y SentenceTransformer) y exportacion a ONNX.
- Capacidad multilingue limitada: el modelo esta entrenado y evaluado exclusivamente en portugues.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Busqueda semantica en portugues: la vista multi-vector con MaxSim permite indexar documentos y recuperar passages relevantes para consultas en pt-BR, con resultados de recuperacion de 53,1 en MTEB-BR, adecuados para motores de busqueda internos y portales de contenido.
- RAG (generacion aumentada por recuperacion) sobre corpus en portugues: el modelo actua como recuperador de passages que se inyectan en un LLM, aprovechando la vista multi-vector para mejorar la precision del contexto recuperado.
- Reranking de resultados de un buscador existente: la puntuacion MaxSim por token (47,8 de media en tareas de reranking) permite reordenar los candidatos devueltos por BM25 u otro recuperador de primera fase.
- Clustering y organizacion de documentos: el vector unico de 400 dimensiones (41,5 en clustering) sirve para agrupar noticias, tickets o documentos legales por tematica y facilitar la navegacion.
- Deduplicacion y near-duplicate detection: las representaciones de vector unico permiten detectar documentos casi identicos en grandes corpus en portugues, con un coste de almacenamiento reducido (400 dimensiones por texto).
- Clasificacion de textos y analisis de sentimiento: el vector unico (66,4 en clasificacion) se puede usar como entrada a clasificadores ligeros para moderacion, enrutado de tickets o etiquetado de contenido.
- Similitud semantica y emparejamiento de pares: util para sistemas de recomendacion de contenido, matching de curriculos o comparacion de preguntas frecuentes en atencion al cliente.
- Despliegue en entornos con recursos limitados: con 37,5M de parametros y ~30 passages/s en CPU (4 nucleos AMD EPYC 7B12, fp32), puede ejecutarse sin GPU en servicios de baja concurrencia.

## Benchmarks y rendimiento

Resultados en MTEB-BR (21 tareas nativas de portugues de Brasil, macro = media de las 7 medias por tipo de tarea). La fila "single model" enruta las 8 tareas de busqueda a la vista multi-vector y las otras 13 al vector unico.

| Modelo | Parametros | Class | Clust | Multi | PairC | STS | Retr | Rerank | Macro |
|---|---|---|---|---|---|---|---|---|---|
| DoZero-Embed-PT-37.5M (single model) | 37,5M | 66,4 | 41,5 | 23,9 | 61,6 | 63,0 | 53,1 | 47,8 | 51,1 |
| DoZero-Embed-PT-37.5M (solo vector unico) | 37,5M | 66,4 | 41,5 | 23,9 | 61,6 | 63,0 | 46,9 | 41,4 | 49,2 |
| DoZero-Embed-PT-7.5M (single model) | 7,5M | 65,7 | 39,7 | 23,7 | 61,4 | 62,7 | 51,2 | 45,4 | 50,0 |
| BM25 (bm25s, stemmer portugues) | — | — | — | — | — | — | 53,8 | 35,0 | solo busqueda |
| multilingual-e5-small | 118M | 69,3 | 42,5 | 24,6 | 76,1 | 74,0 | 50,7 | 48,0 | 55,0 |

Resultados de la vista multi-vector por tarea de busqueda (nDCG@10 para retrieval, MAP para reranking):

| Quati | JurisTCU | BRTaxQA | FaQuAD | MedPT | FaqBacen | QuatiReranking | JurisTCUReranking |
|---|---|---|---|---|---|---|---|
| 50,0 | 58,5 | 20,3 | 87,2 | 49,1 | 53,7 | 44,3 | 51,3 |

Conjunto de desarrollo externo (tareas portuguesas fuera de MTEB-BR, usadas para toda la seleccion): MaxSim 64,94 (7,5M: 64,33); vector unico 56,77 (7,5M: 55,87).

Rendimiento en CPU: ~30 passages/s en AMD EPYC 7B12, 4 nucleos, PyTorch 2.15 fp32 via sentence-transformers `encode`, passages de ~130 tokens, batch 32. Para comparar, multilingual-e5-small codifica 22 passages/s en la misma maquina.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 37,5M de parametros, los pesos en fp32 ocupan aproximadamente 150 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; no se publican requisitos especificos.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Throughput en CPU: ~30 passages/s en 4 nucleos AMD EPYC 7B12 con fp32 y batch 32; aproximadamente 2,6 veces mas lento que la version de 7,5M.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder para la vista multi-vector, SentenceTransformer para la vista de vector unico), ONNX Runtime, y cualquier backend compatible con modelos de sentence-transformers.
- Latencia y throughput en GPU: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-37.5M | 37,5M | docs 512 tokens | 51,1 | Apache-2.0 | Hugging Face |
| DoZero-Embed-PT-7.5M | 7,5M | no disponible | 50,0 | Apache-2.0 | Hugging Face |
| multilingual-e5-small | 118M | no disponible | 55,0 | no disponible en la informacion | Hugging Face |
| BM25 (bm25s) | — | — | solo busqueda (Retr 53,8, Rerank 35,0) | no aplica | libreria bm25s |

Frente a multilingual-e5-small, el modelo de DoZero es mas pequeno (37,5M vs 118M) pero obtiene un macro inferior en MTEB-BR (51,1 vs 55,0), aunque supera a e5-small en recuperacion (53,1 vs 50,7) y queda por debajo en el resto de tareas. Frente a su hermano de 7,5M, la mejora es de +1,1 de macro con 5 veces mas parametros y menor velocidad en CPU.

## Limitaciones y advertencias

- Modelo en estado de research preview: el autor recomienda la version de 7,5M para la mayoria de usos por su mejor relacion coste-rendimiento.
- Solo soporta portugues; no esta entrenado ni evaluado para otros idiomas, por lo que su uso multilingue no esta garantizado.
- El rendimiento en tareas de multilabel es bajo (23,9 en MTEB-BR), lo que limita su uso directo en clasificacion multietiqueta.
- La vista multi-vector requiere un codificador especifico (MultiVectorEncoder, sentence-transformers >= 6) y `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- Los documentos se truncan a 512 tokens y las queries se expanden a 32 tokens; textos mas largos pueden perder informacion.
- Riesgo de sesgos y alucinaciones no documentado en la informacion disponible; al ser un modelo de embeddings, el riesgo principal es la recuperacion de passages irrelevantes o sesgados segun los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un research preview conviene validar el rendimiento en el dominio concreto antes de desplegarlo en produccion.
- Solo 3 descargas y 0 likes en el momento de la ficha; ecosistema y soporte comunitario muy limitados.
- No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar la cobertura y los sesgos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-37.5M
- Modelo hermano DoZero-Embed-PT-7.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Modelo DoZero-Embed-PT-1.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Dataset DoZero-Distill-PT: https://huggingface.co/datasets/tardellirs/DoZero-Distill-PT
- Dataset DoZero-Queries-PT: https://huggingface.co/datasets/tardellirs/DoZero-Queries-PT
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset PORTULAN/extraglue: https://huggingface.co/datasets/PORTULAN/extraglue
