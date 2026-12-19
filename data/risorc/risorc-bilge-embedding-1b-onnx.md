# risorc/risorc-Bilge-embedding-1B-ONNX

## Resumen

Bilge-embedding-1B-ONNX es una cuantización no oficial, creada por el usuario risorc, del modelo de embeddings Bilge-embedding-1B desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica e informática de Turquía). El modelo original es un modelo de text embedding de 1,27 billones de parámetros especializado en turco e inglés: convierte textos en vectores de 2048 dimensiones para tareas de búsqueda, RAG, similitud semántica, clasificación y clustering. Importante: no genera texto, solo produce representaciones vectoriales.

Esta versión ONNX exporta el pipeline completo en un único grafo (transformer, mean pooling y normalización L2) listo para ejecutar con ONNX Runtime, y ofrece cuatro variantes de precisión: fp32, fp16, int8 dinámico y q4 (4 bits, weight-only). Su relevancia actual radica en que es uno de los pocos modelos de embeddings de calidad con foco en turco, y la versión ONNX permite desplegarlo en CPU con un consumo de memoria muy reducido (desde 1,79 GB en q4). La licencia es bilge-community-1.0, una licencia comunitaria específica del proyecto Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama de 16 capas con atención bidireccional, mean pooling y normalización L2 |
| Parametros totales | 1,27 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada máximo (las mediciones publicadas usan hasta 512) |
| Tipos de cuantizacion | fp32, fp16, int8 dinámico (MatMul), q4 weight-only (MatMulNBits, bloque 32, simétrico) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | ONNX (con archivos de datos externos .onnx_data / .onnx.data) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con arquitectura estilo Llama, pero ejecutado con atención bidireccional: cada token atiende a todo el texto, como es habitual en modelos de embeddings. Tras el forward, se aplica mean pooling sobre todos los tokens (incluido el token inicial `<|begin_of_text|>`, que en la ficha aparece como etiqueta de texto especial) y una normalización L2, de modo que la similitud se calcula con producto escalar o coseno sobre vectores de 2048 dimensiones.

Sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), la información disponible no incluye detalles: no disponible. Esta versión concreta no implica entrenamiento ni fine-tuning alguno: risorc se limitó a convertir los pesos a ONNX y cuantizarlos, manteniendo los embeddings de tokens en float32 incluso en las variantes int8 y q4 para preservar fidelidad.

## Capacidades

- Extracción de características (feature extraction): genera embeddings de 2048 dimensiones, ya normalizados en L2, listos para similitud coseno.
- Similitud de frases (sentence-similarity) en turco e inglés, incluyendo pares cruzados en-tr (STS17 en-tr).
- Recuperación de información (retrieval): el README muestra un formato de consulta tipo instruct para búsqueda de pasajes ("Yönerge: Bir soru verildiğinde..." con prefijo "Sorgu: ").
- Clasificación de textos (XNLI-tr, sentimiento de películas y productos) y clustering (SIB200).
- Ideal como componente de RAG: no genera texto, pero sirve como codificador de consultas y documentos.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en corpus turcos: codificar documentos y consultas con el prefijo de consulta indicado en el README y recuperar pasajes por similitud coseno; alcanza 79,02-79,47 en la tarea de Retrieval de la batería MTEB evaluada.
- Sistemas RAG sobre documentación turca (por ejemplo, normativa, historial médico o soporte técnico): los embeddings de 2048 dimensiones con contexto de 8192 tokens permiten indexar documentos largos y recuperar fragmentos relevantes para un LLM generador.
- Detección de duplicados y deduplicación de datasets: la normalización L2 permite comparaciones masivas por producto escalar de forma eficiente.
- Clasificación zero-shot o con clasificador ligero: los embeddings alimentan tareas de intención (MassiveIntent, 70,02-70,78) y escenario (MassiveScenario, ~74) con una simple capa lineal.
- Clustering de textos multilingües tr/en: agrupar quejas de clientes, tickets de soporte o noticias por tema sin etiquetado previo.
- Búsqueda híbrida en motores vectoriales: integrar el modelo con bases vectoriales (Qdrant, Milvus, pgvector) ejecutando la inferencia en CPU barata gracias a la variante q4 de 1,79 GB.
- Análisis de sentimiento en turco vía embeddings + clasificador: MovieSent (85,5-85,6) y ProductSent (~70).

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización sobre una batería de 11 tareas (estilo MTEB, turco e inglés), comparando las variantes ONNX con la referencia float32 en transformers:

| Variante | Tamano (GB) | cos min | top-1 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Referencia float32 (transformers) | 2,54 | 1 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original (transformers) | 2,54 | 0,9997 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 |
| fp32 (ONNX) | 5,07 | 1,0000 | 100,0 | n/a | n/a | n/a | n/a | n/a | n/a |
| fp16 (ONNX) | 2,54 | 1,0000 | 99,8 | 79,45 | 74,54 | 81,93 | 75,41 | 54,56 | 75,05 |
| int8 (ONNX) | 2,15 | 0,9173 | 73,3 | 79,15 | 74,21 | 81,10 | 74,46 | 54,98 | 74,53 |
| q4 (ONNX) | 1,79 | 0,9690 | 83,4 | 79,02 | 74,25 | 82,27 | 75,40 | 54,36 | 74,89 |

Tareas por separado (referencia float32 / q4): TurHistQuad 50,18/49,16; XQuAD-tr 94,80/94,35; Belebele-tr 93,43/93,55; STS22-tr 67,78/67,37; STS17 en-tr 81,30/81,13; XNLI-tr 81,93/82,27; MassiveIntent 70,78/70,77; MassiveScenario 74,68/74,51; MovieSent 85,64/85,53; ProductSent 70,56/70,78; SIB200 clust 54,57/54,36.

Throughput en CPU (AMD EPYC 7C13, 32 hilos, pasajes de Wikipedia turca de ~93 tokens, máquina con carga de otros procesos, por lo que son cotas inferiores):

| Variante | Textos/s | Tokens/s |
|---|---:|---:|
| fp32 | 1,5 | 138 |
| int8 | 2,5 | 233 |
| q4 | 0,9 | 88 |

No hay comparativas publicadas frente a otros modelos de embeddings (MTEB leaderboard) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente el tamaño del archivo más 1-2 GB adicionales (no medido con precisión). En CPU: fp32 ~5,07 GB, fp16 ~2,54 GB (muy lento en CPU), int8 ~2,15 GB, q4 ~1,79 GB.
- CPU: cualquier CPU moderna con soporte de ONNX Runtime; la variante int8 es la más rápida en CPU (2,5 textos/s en una máquina saturada, más en idle). q4 es sorprendentemente más lenta que int8 en CPU (0,9 textos/s).
- GPU: fp16 y q4 se han validado en una RTX 5090 con el proveedor CUDA; fp32 y q4 también soportan CUDA EP. No se publicaron mediciones de velocidad en GPU.
- Cabe sobradamente en GPUs consumer y en CPUs de escritorio en todas las variantes; q4 cabe incluso en equipos con 8 GB de RAM.
- Despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider) con el tokenizador de Hugging Face Transformers. No hay evidencia de soporte directo en vLLM, llama.cpp, Ollama o TGI para esta exportación ONNX.
- Latencia: no disponible más allá del throughput de CPU indicado arriba; para RAG en producción se recomienda procesar por lotes ordenados por longitud (como en las mediciones del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bilge-embedding-1B (base) | 1,27 B | 2048 | 8192 | tr, en | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| multilingual-e5-large | 0,56 B | 1024 | 512 | 100+ | MIT | Hugging Face |
| BGE-M3 | 0,57 B | 1024 | 8192 | 100+ | MIT | Hugging Face |
| Turkish-embedding modelos dedicados | no disponible | no disponible | no disponible | tr | variadas | no disponible |

Bilge-embedding-1B destaca por su tamaño (1,27 B, mayor que e5-large o BGE-M3) y su especialización en turco, con contexto de 8192 tokens frente a los 512 de e5-large. Los modelos multilingües generales MIT son más ligeros y cubren más idiomas, pero los datos de comparación directa de calidad en turco no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo entrenado con datos turcos e ingleses, puede rendir peor en otros idiomas (solo soporta tr y en).
- Alucinación: no aplica directamente al ser un modelo de embeddings, pero en sistemas RAG la calidad de la recuperación limita la del sistema completo; en la variante int8 el top-1 de coincidencia cae al 73,3 % respecto a la referencia, lo que puede alterar los resultados de recuperación en casos límite.
- Contexto: el máximo teórico es 8192 tokens, pero todas las mediciones de calidad y velocidad se hicieron con secuencias de hasta 512; el rendimiento con entradas largas no está caracterizado.
- Licencia: bilge-community-1.0 es una licencia "other" vinculada al proyecto Bilge (bilge.gov.tr/license); hay que revisar sus términos antes de uso comercial. La cuantización es no oficial: no está creada, probada ni soportada por TÜBİTAK o TÜBİTAK BİLGEM.
- La variante fp16 es muy lenta en CPU; usar fp32, int8 o q4 en ese caso. La variante q4 es más lenta que int8 en CPU pese a pesar menos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: proyecto comunitario muy reciente, sin historial de adopción ni auditoría externa.
- Las mediciones de velocidad en CPU se tomaron con la máquina saturada por otros procesos: son cotas inferiores, no cifras de producción.

## Enlaces

- Repositorio de la cuantización ONNX: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-ONNX
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Web del cuantizador: https://risorc.com
