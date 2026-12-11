# tardellirs/DoZero-Embed-PT-37.5M

## Resumen

DoZero-Embed-PT-37.5M es un modelo de embeddings para portugues (con enfasis en portugues de Brasil) desarrollado por el usuario tardellirs dentro de la familia DoZero. Se trata de un codificador pequeno, de 37,5 millones de parametros, entrenado desde cero (de ahi el nombre "do zero") y disenado especificamente para tareas de recuperacion de informacion, similitud semantica y clasificacion en portugues. Su principal particularidad es que expone dos vistas de embedding a partir de un unico codificador: una vista multi-vector estilo ColBERT (MaxSim, un vector de 128 dimensiones por token) y una vista de vector unico de 400 dimensiones obtenida por mean pooling.

El modelo se presenta como el miembro de mayor tamano de la familia DoZero y sirve como punto de datos de escalado del articulo asociado (arXiv 2612.13444). Segun la propia model card, el salto de rendimiento respecto al modelo de 7,5M es de solo +1,1 puntos macro en MTEB-BR a cambio de 5 veces mas parametros y aproximadamente 2,6 veces mas lentitud en CPU, por lo que el autor recomienda el modelo pequeno para la mayoria de usos y posiciona este como una "research preview" orientada a demostrar que la capacidad no es el factor limitante de la receta, sino el profesor de destilacion y los datos.

Con 37,5M de parametros y una puntuacion de 51,1 en MTEB-BR (49,2 usando solo la vista de vector unico), el modelo es relevante para quienes necesitan embeddings en portugues que quepan en entornos con recursos limitados, con licencia Apache 2.0 y soporte tanto en sentence-transformers como en ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert_hash_moe_hybrid (encoder transformer con mezcla de expertos y hashing) |
| Parametros totales | 37.588.528 (37,5M) |
| Parametros activos | ~10,7M por token |
| Longitud de contexto | Documentos hasta 512 tokens; consultas expandidas a 32 tokens (segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura etiquetada como `modernbert_hash_moe_hybrid`, un encoder de tipo transformer con componentes de mezcla de expertos (MoE) y hashing, organizado en 8 capas con dimension oculta de 400. Aunque el total de parametros es de 37,5M, solo aproximadamente 10,7M estan activos por token, lo que explica en parte su eficiencia en CPU. El codificador produce dos representaciones: una multi-vector (un vector de 128 dimensiones por token, para MaxSim/ColBERT) y una de vector unico de 400 dimensiones por mean pooling. Las consultas reciben el prefijo `[Q] ` y se expanden a 32 tokens, mientras que los documentos reciben `[D] ` y se limitan a 512 tokens.

El entrenamiento sigue una receta de dos etapas identica a la del modelo DoZero-Embed-PT-7.5M, basada en destilacion. Los datos incluyen los conjuntos tardellirs/DoZero-Distill-PT y tardellirs/DoZero-Queries-PT, ademas de HuggingFaceFW/fineweb-2 y PORTULAN/extraglue. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion precisa del dataset, ni especifica si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de embeddings). La innovacion principal es la doble vista desde un unico encoder y el uso de una arquitectura hibrida con MoE y hashing para maximizar la relacion capacidad/eficiencia en un modelo de muy bajo parametraje.

## Capacidades

- Generacion de embeddings de texto en portugues para recuperacion de informacion (retrieval) y reranking mediante la vista multi-vector (MaxSim/ColBERT).
- Embeddings de vector unico de 400 dimensiones para clasificacion, clustering, similitud semantica (STS), deduplicacion y almacenamiento en bases de datos vectoriales.
- Recuperacion densa y reranking de pasajes, con soporte de late interaction.
- Similitud semantica entre frases y pares de textos.
- Clasificacion multietiqueta y clasificacion de pares.
- Capacidades multilingues limitadas al portugues; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en portugues: la vista multi-vector permite indexar documentos y consultas con MaxSim, adecuada para motores de busqueda internos en corpus brasileños donde el contexto de 512 tokens por documento es suficiente.
- RAG (generacion aumentada por recuperacion) sobre documentacion en portugues: el modelo puede actuar como recuperador o reranker en pipelines que alimentan a un LLM, con la ventaja de su bajo coste computacional.
- Reranking de resultados de BM25: la model card muestra que el modelo supera a BM25 en la tarea de reranking (47,8 frente a 35,0 en macro de reranking), por lo que encaja como segunda etapa en un pipeline hibrido.
- Deduplicacion de documentos: la vista de vector unico de 400 dimensiones permite detectar near-duplicates en grandes corpus portugueses con un coste de almacenamiento reducido.
- Clustering y clasificacion de textos: util para organizar tickets de soporte, noticias o documentos legales en portugues, con puntuaciones de clasificacion de 66,4 y clustering de 41,5 en MTEB-BR.
- Despliegue en entornos con recursos limitados: con ~10,7M de parametros activos y 30 pasajes/s en CPU (AMD EPYC 7B12, 4 nucleos, fp32), es viable en servidores sin GPU o en dispositivos con CPU modesta.
- Similitud semantica para moderacion o agrupacion de consultas: la vista de vector unico alcanza 63,0 en STS en MTEB-BR, adecuada para emparejar preguntas de usuarios con respuestas predefinidas.

## Benchmarks y rendimiento

Resultados en MTEB-BR (21 tareas nativas de portugues de Brasil; macro = media de las 7 medias por tipo de tarea). "Single model" enruta las 8 tareas de busqueda a la vista multi-vector y las otras 13 a la vista de vector unico.

| Modelo | Parametros | Class | Clust | Multi | PairC | STS | Retr | Rerank | Macro |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo (single model) | 37,5M | 66,4 | 41,5 | 23,9 | 61,6 | 63,0 | 53,1 | 47,8 | 51,1 |
| Este modelo, solo vector unico | 37,5M | 66,4 | 41,5 | 23,9 | 61,6 | 63,0 | 46,9 | 41,4 | 49,2 |
| DoZero-Embed-PT-7.5M (single model) | 7,5M | 65,7 | 39,7 | 23,7 | 61,4 | 62,7 | 51,2 | 45,4 | 50,0 |
| BM25 (bm25s, stemmer portugues) | — | — | — | — | — | — | 53,8 | 35,0 | solo busqueda |
| multilingual-e5-small | 118M | 69,3 | 42,5 | 24,6 | 76,1 | 74,0 | 50,7 | 48,0 | 55,0 |

Rendimiento de la vista multi-vector por tarea de busqueda (nDCG@10 en retrieval, MAP en reranking):

| Quati | JurisTCU | BRTaxQA | FaQuAD | MedPT | FaqBacen | QuatiReranking | JurisTCUReranking |
|---|---|---|---|---|---|---|---|
| 50,0 | 58,5 | 20,3 | 87,2 | 49,1 | 53,7 | 44,3 | 51,3 |

Conjunto de desarrollo externo (tareas portuguesas fuera de MTEB-BR): MaxSim 64,94 (7,5M: 64,33); vector unico 56,77 (7,5M: 55,87).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 37,5M de parametros, los pesos en fp32 ocupan aproximadamente 150 MB; en fp16 unos 75 MB. La huella de memoria en inferencia es minima.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU. No requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers (con `MultiVectorEncoder` para la vista multi-vector y `SentenceTransformer` para la vista de vector unico), ONNX para inferencia optimizada, y potencialmente llama.cpp u Ollama no estan declarados en la informacion disponible.
- Latencia y throughput: ~30 pasajes/s en CPU (AMD EPYC 7B12, 4 nucleos, PyTorch 2.15 fp32, pasajes de ~130 tokens, batch 32). Para comparar, multilingual-e5-small codifica 22 pasajes/s en la misma maquina. En GPU no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-37.5M | 37,5M | 512 tokens/doc | 51,1 | Apache 2.0 | Hugging Face |
| DoZero-Embed-PT-7.5M | 7,5M | 512 tokens/doc | 50,0 | Apache 2.0 | Hugging Face |
| multilingual-e5-small | 118M | no disponible | 55,0 | MIT (segun modelo original) | Hugging Face |
| BM25 (bm25s) | — | — | solo busqueda (Retr 53,8 / Rerank 35,0) | — | libreria bm25s |

El modelo de 37,5M mejora al de 7,5M en +1,1 macro a cambio de 5 veces mas parametros y ~2,6 veces menos throughput en CPU. Frente a multilingual-e5-small (118M), este modelo queda por debajo en macro (51,1 frente a 55,0) pero es mucho mas pequeno y rapido en CPU, y esta especializado en portugues. La model card senala que la vista de vector unico de este modelo es la mejor por debajo de 97M de parametros en el leaderboard de MTEB-BR (49,2), por delante de F2LLM-v2-80M (48,5) y blink-latin-26M (47,9).

## Limitaciones y advertencias

- Modelo en estado de "research preview": el propio autor recomienda el modelo de 7,5M para la mayoria de usos por su mejor relacion coste/rendimiento.
- Rendimiento limitado en tareas multilingues: solo soporta portugues; no es adecuado para otros idiomas.
- El rendimiento en BRTaxQA es notablemente bajo (20,3 nDCG@10), lo que sugiere dificultades en dominios fiscales o de preguntas complejas.
- Contexto de documento limitado a 512 tokens; textos mas largos requieren troceado.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir similitudes erroneas en dominios fuera de distribucion.
- No se detallan sesgos conocidos en la model card; al entrenarse sobre fineweb-2 y extraglue, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero al ser una research preview conviene validar el rendimiento en el dominio concreto antes de produccion.
- No se han publicado datos sobre cuantizacion ni sobre rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-37.5M
- Modelo hermano 7.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Modelo hermano 1.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Articulo (arXiv): https://arxiv.org/abs/2612.13444
- Dataset de destilacion: https://huggingface.co/datasets/tardellirs/DoZero-Distill-PT
- Dataset de consultas: https://huggingface.co/datasets/tardellirs/DoZero-Queries-PT
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset extraglue: https://huggingface.co/datasets/PORTULAN/extraglue
