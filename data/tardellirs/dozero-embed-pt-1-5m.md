# tardellirs/DoZero-Embed-PT-1.5M

## Resumen

DoZero-Embed-PT-1.5M es un modelo de embeddings en portugues (con enfasis en portugues de Brasil) desarrollado por el usuario tardellirs bajo el proyecto DoZero. Se trata de un encoder de 1,5 millones de parametros entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) y destilado a partir de Qwen3-Embedding-8B. Su proposito es ofrecer recuperacion de informacion y similitud semantica de calidad "search-grade" en un tamano extremadamente reducido, apto para CPU y dispositivos modestos.

La arquitectura es un transformer hibrido con mezcla de expertos (MoE) y hashing, con solo 2 capas y dimension oculta de 128, lo que da unos 0,9 millones de parametros activos por token. Un mismo checkpoint ofrece dos vistas: una multi-vector tipo ColBERT (MaxSim, un vector de 128 dimensiones por token) para busqueda y reranking, y una de vector unico (mean pooling) para clasificacion, clustering, STS y deduplicacion.

Su relevancia radica en la relacion calidad/tamano: alcanza 48,6 en el macro de MTEB-BR con solo 1,5M de parametros, por delante de modelos entre 15 y 22 veces mas grandes como e5-small-v2 (33M) o blink-latin-26M, y con un rendimiento de unos 677 pasajes por segundo en CPU de portatil. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con hashing (modernbert_hash_moe_hybrid), 2 capas x 128 de dimension oculta |
| Parametros totales | 1.502.144 (1,5M) |
| Parametros activos | ~0,9M por token (mezcla de expertos) |
| Longitud de contexto | 512 tokens para documentos; consultas expandidas a 32 tokens (no se especifica contexto maximo del encoder) |
| Tipos de cuantizacion | no disponible (la model card recomienda ejecutar en fp32) |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer hibrido con mezcla de expertos y hashing, de solo 2 capas y 128 dimensiones ocultas, con aproximadamente 0,9M de parametros activos por token sobre un total de 1,5M. Se entreno desde cero con inicializacion aleatoria, sin partir de pesos preentrenados, y utiliza un tokenizador Unigram propio de portugues de 16k vocabulario, normalizado en NFC, en minusculas y conservando acentos. Un 15% de las entradas de entrenamiento se procesaron sin acentos para dar robustez a texto sin tildes.

El entrenamiento combina datos de HuggingFaceFW/fineweb-2 y PORTULAN/extraglue, y se basa en destilacion desde Qwen3-Embedding-8B. El modelo expone dos cabezas de salida sobre el mismo encoder: una vista multi-vector (MaxSim/ColBERT) que produce un vector de 128 dimensiones por token, y una vista de vector unico mediante mean pooling. Las consultas reciben el prefijo `[Q] ` y los documentos el prefijo `[D] `. No requiere instruccion ni prompt adicional.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion.
- Recuperacion multi-vector tipo ColBERT (late interaction, MaxSim) para busqueda y reranking.
- Embeddings de vector unico (mean pooling) para clasificacion, clustering, STS y deduplicacion.
- Reranking de resultados de busqueda.
- Soporte de busqueda y RAG sobre corpus en portugues.
- Manejo de texto con y sin acentos gracias al entrenamiento mixto.
- Compatible con sentence-transformers (>= 6 para multi-vector, 5.3 para PyLate) y con PyLate.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en portugues sobre CPU: indexar grandes volumenes de documentos con la vista multi-vector y recuperar con MaxSim; los ~677 pasajes por segundo en CPU permiten indexar sin GPU.
- RAG ligero en produccion: usar la vista multi-vector para recuperar pasajes y alimentar un LLM generador, con latencia de ~0,8 ms por consulta.
- Reranking de resultados: reordenar candidatos de un motor de busqueda lexico con la puntuacion MaxSim (nDCG@10 de 50,2 en recuperacion y MAP de 45,0 en reranking en MTEB-BR).
- Deduplicacion de corpus: generar un vector unico por texto y agrupar por similitud coseno para eliminar duplicados en pipelines de datos.
- Clustering y clasificacion de documentos: usar la vista de vector unico para agrupar noticias, tickets o registros legales en portugues.
- Despliegue en dispositivos con recursos limitados: al tener 1,5M de parametros en fp32, cabe en entornos sin GPU, incluidos dispositivos embebidos o navegador.
- Busqueda en dominios especializados de Brasil: los benchmarks incluyen tareas de dominio juridico (JurisTCU), fiscal (BRTaxQA) y medico (MedPT), utiles para asistentes verticales.

## Benchmarks y rendimiento

Resultados en MTEB-BR (21 tareas nativas de portugues de Brasil; macro = media de las 7 medias por tipo de tarea). La fila "single model" enruta las 8 tareas de busqueda a la vista multi-vector y las otras 13 a la de vector unico.

| Modelo | Parametros | Class | Clust | Multi | PairC | STS | Retr | Rerank | Macro |
|---|---|---|---|---|---|---|---|---|---|
| DoZero-Embed-PT-1.5M (single model) | 1,5M | 65,0 | 38,6 | 22,8 | 59,1 | 59,5 | 50,2 | 45,0 | 48,6 |
| DoZero-Embed-PT-1.5M (solo vector unico) | 1,5M | 65,0 | 38,6 | 22,8 | 59,1 | 59,5 | 40,0 | 36,8 | 46,0 |
| DoZero-Embed-PT-7.5M (single model) | 7,5M | 65,7 | 39,7 | 23,6 | 61,4 | 62,7 | 51,2 | 45,4 | 49,9 |
| blink-latin-26M | 26,5M | - | - | - | - | - | - | - | 47,9 |
| e5-small-v2 | 33M | - | - | - | - | - | - | - | 45,9 |
| snowflake-arctic-embed-s | 33M | - | - | - | - | - | - | - | 45,0 |
| all-MiniLM-L6-v2 | 23M | - | - | - | - | - | - | - | 39,6 |
| potion-base-8M | 7,6M | - | - | - | - | - | - | - | 36,4 |
| paraphrase-multilingual-MiniLM-L12-v2 | 118M | - | - | - | - | - | - | - | 50,5 |
| multilingual-e5-small | 118M | 69,3 | 42,5 | 24,6 | 76,1 | 74,0 | 50,7 | 48,0 | 55,0 |

Detalle de la vista multi-vector por tarea de busqueda (nDCG@10 para recuperacion, MAP para reranking):

| Quati | JurisTCU | BRTaxQA | FaQuAD | MedPT | FaqBacen | QuatiReranking | JurisTCUReranking |
|---|---|---|---|---|---|---|---|
| 43,4 | 56,9 | 19,6 | 84,5 | 46,6 | 50,2 | 39,5 | 50,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; 1,5M de parametros en fp32 ocupan unos 6 MB de memoria, por lo que cabe en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo sin problema.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU.
- Opciones de despliegue: sentence-transformers (>= 6 para multi-vector, 5.3 con PyLate), PyLate; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~677 pasajes por segundo y ~0,8 ms por consulta en CPU Apple M2 con 4 hilos, PyTorch fp32, pasajes de ~130 tokens y batch 32. El modelo hermano de 7,5M es ~4 veces mas lento (164 textos/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-1.5M | 1,5M | 512 tokens (docs) | 48,6 | Apache 2.0 | Hugging Face |
| DoZero-Embed-PT-7.5M | 7,5M | no disponible | 49,9 | no disponible | Hugging Face |
| blink-latin-26M | 26,5M | no disponible | 47,9 | no disponible | no disponible |
| e5-small-v2 | 33M | no disponible | 45,9 | no disponible | no disponible |
| multilingual-e5-small | 118M | no disponible | 55,0 | no disponible | no disponible |

El modelo supera en macro de MTEB-BR a blink-latin-26M, e5-small-v2, snowflake-arctic-embed-s, all-MiniLM-L6-v2 y potion-base-8M, pese a ser entre 15 y 22 veces mas pequeno que varios de ellos. Queda por debajo de multilingual-e5-small (118M) y de paraphrase-multilingual-MiniLM-L12-v2 (118M) en la metrica global, aunque en recuperacion (Retr) iguala a multilingual-e5-small (50,2 frente a 50,7).

## Limitaciones y advertencias

- Solo soporta portugues; no esta disenado para otros idiomas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Los resultados en tareas de clustering (38,6) y clasificacion multiple (22,8) son los mas bajos del conjunto, lo que limita su uso en esas tareas frente a modelos mayores.
- El rendimiento en BRTaxQA (19,6 nDCG@10) es notablemente inferior al de otras tareas de recuperacion, lo que sugiere debilidad en dominios fiscales especializados.
- Riesgo de alucinacion no aplica en sentido generativo, pero la recuperacion puede devolver pasajes poco relevantes en dominios fuera de distribucion.
- La model card recomienda ejecutar en fp32; no se documentan opciones de cuantizacion.
- Requiere `trust_remote_code=True` y versiones concretas de sentence-transformers, lo que anade dependencia del codigo personalizado del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- Licencia Apache 2.0, que permite uso comercial con atribucion; conviene revisar los terminos de los datasets de entrenamiento (fineweb-2 y extraglue) para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Modelo hermano DoZero-Embed-PT-7.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- PyLate (LightOn): https://github.com/lightonai/pylate
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset PORTULAN/extraglue: https://huggingface.co/datasets/PORTULAN/extraglue
