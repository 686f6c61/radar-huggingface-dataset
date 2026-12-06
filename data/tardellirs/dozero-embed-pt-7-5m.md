# tardellirs/DoZero-Embed-PT-7.5M

## Resumen

DoZero-Embed-PT-7.5M es un modelo de embeddings para portugues (con enfasis en portugues de Brasil) desarrollado por el usuario tardellirs bajo el proyecto DoZero. Con solo 7,5 millones de parametros, ofrece dos vistas de representacion a partir de un unico encoder: una vista multi-vector tipo ColBERT (MaxSim, late interaction) orientada a busqueda y reranking, y una vista de vector unico (mean pooling, 256 dimensiones) para clasificacion, clustering, STS y deduplicacion. El modelo se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados) y se destila a partir de Qwen3-Embedding-8B.

La relevancia del modelo reside en su relacion calidad/tamano: alcanza 49,9 en el macro de MTEB-BR con 7,5M de parametros, superando a modelos mucho mayores como all-MiniLM-L6-v2 (23M, 39,6), snowflake-arctic-embed-s (33M, 45,0) o e5-small-v2 (33M, 45,9), y quedando cerca de multilingual-e5-small (118M, 55,0) en tareas de recuperacion (nDCG@10 de 51,2 frente a 50,7). Esto lo hace atractivo para despliegues con recursos muy limitados, incluida CPU de portatil.

El modelo usa una arquitectura denominada modernbert_hash_moe_hybrid, con 6 capas y dimension oculta de 256, y emplea un esquema de mezcla de expertos con aproximadamente 4M de parametros activos por token. Esta publicado con licencia Apache 2.0 y esta pensado exclusivamente para portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert_hash_moe_hybrid (encoder tipo transformer con MoE hash; 6 capas, hidden 256) |
| Parametros totales | 7.544.704 (7,5M) |
| Parametros activos | ~4M por token (mezcla de expertos) |
| Longitud de contexto | Documentos: hasta 512 tokens; queries: expansion a 32 tokens (limite de contexto total no disponible) |
| Tipos de cuantizacion | no disponible (la model card recomienda ejecutar en fp32) |
| Idiomas soportados | Portugues (pt, con enfasis en pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, custom_code) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer compacto de 6 capas con dimension oculta de 256, etiquetado por el autor como modernbert_hash_moe_hybrid. Incorpora una mezcla de expertos basada en hash que activa aproximadamente 4M de los 7,5M de parametros por token. El entrenamiento parte de inicializacion aleatoria, sin pesos preentrenados, usando un tokenizador Unigram de 16k especifico para portugues, normalizado NFC, en minusculas y conservando acentos.

Los datos de entrenamiento provienen de HuggingFaceFW/fineweb-2 y PORTULAN/extraglue. El modelo se destila a partir de Qwen3-Embedding-8B. Un detalle practico del entrenamiento es que el 15% de las entradas se procesaron con los acentos eliminados, de modo que el modelo tolera texto sin tildes. El checkpoint ofrece dos cabezas/vistas: una multi-vector con un vector de 128 dimensiones por token (MaxSim/ColBERT) y una de vector unico de 256 dimensiones por texto (mean pooling). Las queries reciben el prefijo `[Q] ` y los documentos `[D] `.

## Capacidades

- Generacion de embeddings de texto para portugues, tanto en representacion densa unica como multi-vector.
- Recuperacion de informacion (retrieval) mediante late interaction (MaxSim/ColBERT) para busqueda y RAG.
- Reranking de resultados de busqueda con la vista multi-vector.
- Similitud semantica de frases (STS), deduplicacion y clustering con la vista de vector unico.
- Clasificacion de textos y otras tareas sobre embeddings de 256 dimensiones.
- Tolerancia a texto sin acentos (15% de las entradas de entrenamiento sin tildes).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en corpus en portugues: indexar documentos con la vista multi-vector y recuperar con MaxSim, aprovechando el nDCG@10 de 51,2 en MTEB-BR para obtener calidad de busqueda con un modelo de 7,5M de parametros.
- RAG sobre documentacion en portugues: usar la vista multi-vector para recuperar pasajes relevantes y alimentar un LLM generador, con un coste de inferencia minimo (unos 2,9 ms por query en CPU de portatil).
- Reranking de resultados de un buscador lexico: aplicar la vista multi-vector para reordenar los candidatos iniciales, con un MAP de 45,4 en las tareas de reranking de MTEB-BR.
- Deduplicacion de registros: generar embeddings de 256 dimensiones con la vista de vector unico y agrupar textos casi identicos por similitud coseno, util en limpieza de datasets o catalogos.
- Clasificacion y enrutado de tickets o documentos: entrenar un clasificador ligero sobre los embeddings de 256 dimensiones, con un rendimiento de clasificacion de 65,7 en MTEB-BR.
- Clustering de noticias o feedback de usuarios: agrupar textos por tematica usando la vista de vector unico y almacenarlos en cualquier base de datos vectorial estandar.
- Despliegue en entornos con recursos muy limitados: ejecutar en CPU (aproximadamente 164 pasajes por segundo en un Apple M2 con 4 hilos, fp32) para procesar lotes de documentos sin GPU.

## Benchmarks y rendimiento

Resultados en MTEB-BR (21 tareas nativas de portugues de Brasil; macro = media de las medias de los 7 tipos de tarea). La fila "single model" enruta las 8 tareas de busqueda a la vista multi-vector y las otras 13 a la vista de vector unico.

| Modelo | Parametros | Class | Clust | Multi | PairC | STS | Retr | Rerank | Macro |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo (single model) | 7,5M | 65,7 | 39,7 | 23,6 | 61,4 | 62,7 | 51,2 | 45,4 | 49,9 |
| Este modelo, solo vector unico | 7,5M | 65,7 | 39,7 | 23,6 | 61,4 | 62,7 | 46,2 | 41,3 | 48,7 |
| DoZero-Embed-PT-1.5M | 1,5M | 65,0 | 38,6 | 22,8 | 59,1 | 59,5 | 50,2 | 45,0 | 48,6 |
| blink-latin-26M | 26,5M | - | - | - | - | - | - | - | 47,9 |
| e5-small-v2 | 33M | - | - | - | - | - | - | - | 45,9 |
| snowflake-arctic-embed-s | 33M | - | - | - | - | - | - | - | 45,0 |
| all-MiniLM-L6-v2 | 23M | - | - | - | - | - | - | - | 39,6 |
| potion-base-8M | 7,6M | - | - | - | - | - | - | - | 36,4 |
| paraphrase-multilingual-MiniLM-L12-v2 | 118M | - | - | - | - | - | - | - | 50,5 |
| multilingual-e5-small | 118M | 69,3 | 42,5 | 24,6 | 76,1 | 74,0 | 50,7 | 48,0 | 55,0 |

Rendimiento de la vista multi-vector por tarea de busqueda (nDCG@10 en retrieval, MAP en reranking): la model card incluye una tabla con las tareas Quati, JurisTCU, BRTaxQA, FaQuAD, MedPT, FaqBacen, QuatiReranking y JurisTCUReranking, pero los valores numericos por tarea no estan disponibles en la informacion proporcionada.

Velocidad en CPU (Apple M2, 4 hilos, PyTorch fp32, pasajes de ~130 tokens, batch 32): aproximadamente 164 textos por segundo y unos 2,9 ms por query.

## Requisitos de hardware

- VRAM estimada: minima; con 7,5M de parametros en fp32 el modelo ocupa del orden de 30 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 4090, o incluso integradas) es mas que suficiente. Para lotes grandes, una GPU de gama media acelera el procesamiento.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: sentence-transformers (>= 6 para la vista multi-vector con MultiVectorEncoder; 5.3 para PyLate) y PyLate (models.ColBERT). La vista multi-vector esta en la rama `main` y la de vector unico en la rama `single-vector`. Requiere trust_remote_code=True. No se mencionan integraciones con vLLM, llama.cpp u Ollama (no disponibles).
- Latencia y throughput: aproximadamente 164 pasajes/s y 2,9 ms por query en CPU (Apple M2, 4 hilos, fp32). En GPU el throughput seria considerablemente mayor, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-7.5M | 7,5M | 512 tokens (docs) | 49,9 | Apache 2.0 | Hugging Face |
| DoZero-Embed-PT-1.5M | 1,5M | no disponible | 48,6 | Apache 2.0 | Hugging Face |
| potion-base-8M | 7,6M | no disponible | 36,4 | no disponible | Hugging Face |
| multilingual-e5-small | 118M | no disponible | 55,0 | no disponible | Hugging Face |
| e5-small-v2 | 33M | no disponible | 45,9 | no disponible | Hugging Face |
| blink-latin-26M | 26,5M | no disponible | 47,9 | no disponible | Hugging Face |

Frente a potion-base-8M, de tamano casi identico, el modelo DoZero obtiene 13,5 puntos mas de macro en MTEB-BR. Frente a modelos de 26-33M de parametros, gana entre 2 y 4 puntos con una fraccion del tamano. Solo multilingual-e5-small (118M) lo supera en macro, pero con 16 veces mas parametros y un rendimiento en retrieval casi identico (50,7 frente a 51,2).

## Limitaciones y advertencias

- Solo soporta portugues; no es un modelo multilingue y su uso en otros idiomas degradara gravemente la calidad.
- Es un modelo de embeddings, no generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- El contexto de documentos esta limitado a 512 tokens; textos mas largos deben truncarse o dividirse.
- Requiere ejecutar en fp32 segun la model card; no se documentan opciones de cuantizacion.
- Requiere trust_remote_code=True y codigo personalizado (custom_code), lo que implica ejecutar codigo del autor del modelo.
- La vista multi-vector necesita sentence-transformers >= 6 o PyLate; la vista de vector unico esta en una rama separada (`single-vector`), lo que complica el despliegue unificado.
- El modelo es muy reciente y con muy pocas descargas (5) y ningun like en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir similitudes erroneas en dominios muy especializados no representados en fineweb-2 o extraglue.
- No se han publicado datos de sesgos; al entrenarse sobre fineweb-2, puede heredar sesgos presentes en la web en portugues.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Modelo hermano DoZero-Embed-PT-1.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- PyLate (LightOn): https://github.com/lightonai/pylate
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset PORTULAN/extraglue: https://huggingface.co/datasets/PORTULAN/extraglue
