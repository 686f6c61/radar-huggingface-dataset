# webtile/scavenge-270m

## Resumen

Webtile Scavenge 270M (`webtile/scavenge-270m`) es un modelo de embeddings de 271 millones de parámetros especializado en recuperación de código (code retrieval), desarrollado por webtile. Se obtiene por destilación y fine-tuning del backbone de texto de `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`), eliminando las torres de visión y audio. Genera un único vector por entrada, con similitud coseno y sin necesidad de `trust_remote_code`.

El modelo resuelve búsqueda local en repositorios, localización de símbolos de código relacionados con una issue y recuperación general de código en entornos con memoria limitada. Su relevancia radica en que, con 271M de parámetros, alcanza 80,37 de media en `MTEB(Code, v1)` (12 tareas) y 79,35 en `CoIR` (10 tareas), superando a modelos de 4B a 14B parámetros como `Qwen3-Embedding-4B` (80,07) o `F2LLM-v2-8B` (80,16).

Soporta contexto de 8.192 tokens, salida de 768 dimensiones con Matryoshka Representation Learning (768/512/256/128) y se distribuye bajo licencia Apache 2.0 en formato safetensors para `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado del backbone de texto de `google/embeddinggemma-2` (torres de visión y audio eliminadas) |
| Parametros totales | 271.002.648 (271,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (la model card solo indica ejecución en `bfloat16` o `float32`; `float16` no soportado por el backbone) |
| Idiomas soportados | Inglés y código (`en`, `code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`; tamaño del repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de `google/embeddinggemma-2`, un encoder transformer de 271M de parámetros, al que se le han retirado las torres de visión y audio para quedarse con una arquitectura puramente textual orientada a embeddings. Produce un vector único por entrada con normalización L2 y similitud coseno, y aplica Matryoshka Representation Learning para permitir truncar la salida a 512, 256 o 128 dimensiones sin reentrenar.

El fine-tuning se realizó sobre un conjunto de datasets de recuperación de código: `CoIR-Retrieval/apps`, `CoIR-Retrieval/codefeedback-mt`, `CoIR-Retrieval/codefeedback-st`, `CoIR-Retrieval/codetrans-contest`, `CoIR-Retrieval/codetrans-dl`, `CoIR-Retrieval/synthetic-text2sql`, `CoIR-Retrieval/CodeSearchNet`, `CoIR-Retrieval/CodeSearchNet-ccr`, `CoIR-Retrieval/stackoverflow-qa`, `lightonai/CodeEditSearchTrain`, `WeixiangYan/CodeTransOcean` y `nomic-ai/cornstack-python-v1`. La model card indica decontaminación de splits de entrenamiento (incluida decontaminación por commit SHA en `CodeEditSearchTrain`). No se detallan el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo usa un par de prompts fijo para todas las tareas: `task: code retrieval | query: ` para consultas y `title: none | text: ` para documentos.

## Capacidades

- Generación de embeddings de código y texto en inglés para recuperación (feature-extraction, pipeline `feature-extraction`).
- Recuperación de código con similitud coseno de vector único, sin necesidad de reranking ni múltiples vectores.
- Matryoshka Representation Learning: truncado de la salida a 768, 512, 256 o 128 dimensiones para reducir el tamaño del índice vectorial.
- Soporte de contexto largo de hasta 8.192 tokens, adecuado para funciones, ficheros y fragmentos de código extensos.
- Prompts diferenciados para consulta y documento (`query` y `document`), pensados para tareas de code retrieval.
- Capacidades multilingües limitadas: inglés y código; no se declaran otros idiomas naturales.
- No soporta tool calling, function calling ni comportamiento de agente: es un modelo de embeddings, no un modelo generativo.
- No dispone de modo de razonamiento ni capacidades de visión o audio (las torres correspondientes fueron eliminadas del backbone).

## Casos de uso

- Búsqueda local en repositorios: indexar todos los símbolos y fragmentos de un repositorio con embeddings de 768 dimensiones (o truncados a 256/128) y consultar con lenguaje natural o con una descripción de issue para localizar los ficheros y funciones relevantes. El contexto de 8.192 tokens permite indexar funciones completas sin trocear en exceso.
- Localización de código relacionado con una issue: usar el prompt de consulta `task: code retrieval | query: ` con el texto de la issue y recuperar los documentos de código más similares mediante similitud coseno, tal como se evalúa en `FocusBench` (485 issues reales de GitHub, NDCG@10 de 36,39).
- Búsqueda semántica de código en documentación técnica: indexar ejemplos de Stack Overflow y documentación junto con el código del proyecto para responder preguntas del tipo "cómo reconectar un cliente websocket", aprovechando el entrenamiento sobre `stackoverflow-qa` y `CodeSearchNet`.
- Recuperación texto-a-SQL: dado un esquema de base de datos y una pregunta en lenguaje natural, recuperar la consulta SQL o el fragmento de esquema más relevante; el modelo obtiene 97,59 en `WikiSQLRetrieval` en zero-shot.
- Sistemas de recomendación de ediciones de código: recuperar parches o commits previos similares a un cambio propuesto usando el entrenamiento sobre `CodeEditSearchTrain`, útil en herramientas de revisión de código y asistentes de PR.
- Búsqueda de código en pipelines de CI/CD o IDE: desplegar el modelo en local con `sentence-transformers` en `bfloat16` para autocompletar búsquedas en el editor o en un servidor de índice vectorial, con un coste de memoria muy inferior al de modelos de 4B o 8B parámetros.
- Detección de duplicados y agrupación de código: generar embeddings de funciones o ficheros y agrupar por similitud coseno para identificar código duplicado o casi duplicado en repositorios grandes, usando las dimensiones truncadas de 128 o 256 para acelerar la comparación.

## Benchmarks y rendimiento

Resultados publicados en la model card. Evaluación local con `mteb==2.28.2`, `torch==2.15.0`, `transformers==5.27.0`, `max_length=8192` y `bfloat16`; `SyntheticText2SQL` fijado a `float32` con batch size 32.

| Modelo | Parametros | `MTEB(Code, v1)` (12 tareas) | `MTEB` sin SQL (11 tareas) | `CoIR` (10 tareas) |
|---|---:|---:|---:|---:|
| `papr-ai/papr-embed-code-1-4b` | 4,02B | 81,13 | 81,94 | 80,12 |
| `codefuse-ai/F2LLM-v2-14B` | 13,99B | 80,75 | 82,27 | 79,94 |
| `codefuse-ai/C2LLM-7B` | 7,67B | 80,75 | 81,20 | 79,64 |
| `Bytedance/Seed1.6-embedding-1215` | Cerrado | 80,71 | 82,29 | 78,32 |
| `Qwen/Qwen3-Embedding-8B` | 7,57B | 80,69 | 80,87 | 79,86 |
| **`webtile-scavenge-270m`** | **271M** | **80,37** | **81,08** | **79,35** |
| `codefuse-ai/F2LLM-v2-8B` | 7,57B | 80,16 | 81,62 | 79,62 |
| `codefuse-ai/F2LLM-v2-4B` | 4,02B | 80,15 | 81,61 | 79,55 |
| `Qwen/Qwen3-Embedding-4B` | 4,02B | 80,07 | 80,24 | 79,20 |
| `mongodb/voyage-code-3` (11/12 tareas) | Cerrado | 79,94 | no disponible | 78,53 |
| `codefuse-ai/F2LLM-v2-1.7B` | 1,72B | 78,76 | 80,14 | 78,50 |
| `google/embeddinggemma-2` (base, LB / local fp32) | 271M | 77,88 / 78,35 | 79,41 | 76,33 |
| `papr-ai/papr-embed-code-1-0.6b` | 596M | 77,43 | 77,92 | 77,16 |
| `codefuse-ai/F2LLM-v2-0.6B` | 596M | 77,41 | 78,67 | 77,66 |
| `google/gemini-embedding-001` | Cerrado | 76,00 | 76,55 | 73,90 |
| `Qwen/Qwen3-Embedding-0.6B` | 596M | 75,42 | 75,30 | 74,96 |

Desglose por tarea de `MTEB(Code, v1)` (NDCG@10 × 100):

| Tarea | `embeddinggemma-2` (LB) | `Qwen3-Embedding-4B` | `papr-embed-code-1-4b` | **`scavenge-270m`** | Split de entrenamiento usado |
|---|---:|---:|---:|---:|:---:|
| `AppsRetrieval` | 89,29 | 89,18 | 92,56 | **90,42** | Sí (decontaminado) |
| `COIRCodeSearchNetRetrieval` | 86,91 | 87,93 | 89,84 | **86,71** | Sí (decontaminado) |
| `CodeEditSearchRetrieval` | 80,50 | 76,49 | 80,07 | **80,33** | Sí (decontaminado por commit SHA) |
| `CodeFeedbackMT` | 88,22 | 93,21 | 95,64 | **95,13** | Sí (decontaminado) |
| `CodeFeedbackST` | 82,12 | 89,51 | 90,10 | **89,41** | Sí (decontaminado) |
| `CodeSearchNetCCRetrieval` | 96,64 (paper 93,8) | 95,59 | 95,60 | **93,22** | Sí (decontaminado) |

Otros resultados declarados en la model card:

| Benchmark | Resultado |
|---|---|
| `FocusBench` (test bloqueado, 485 issues reales de GitHub en repos no vistos) | 36,39 NDCG@10 (37,52 en código sin docstrings); `BAAI/bge-code-v1` (2,18B): 23,03; `google/embeddinggemma-2` sin ajustar: 20,34 |
| `RTEB(Code)` (7 tareas públicas) | 68,57 de media; `Qwen3-Embedding-4B`: 68,45 |
| `WikiSQLRetrieval` (zero-shot) | 97,59 |
| `SWEbenchCodeRetrieval` | 9,76 (`Qwen3-Embedding-8B`: 9,63; `papr-embed-code-1-4b`: 7,89) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,55 GB en `bfloat16` para los pesos (271M × 2 bytes), más el overhead de activaciones y del tokenizador; en `float32` serían unos 1,1 GB. El tamaño del repo en el Hub es de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente. Modelos como A100, H100, L4, T4 o RTX 4090 pueden servir tanto para inferencia como para indexado a gran escala.
- Cabe en GPU de consumo: sí, en cualquier RTX con 4 GB o más (RTX 3050, 3060, 4060, 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers` (vía indicada en la model card), `transformers` con `AutoModel`, y servidores de embeddings compatibles con el formato de `sentence-transformers`. La model card no menciona soporte explícito de vLLM, llama.cpp u Ollama; al ser un modelo de embeddings en safetensors, las opciones habituales de despliegue de embeddings son las aplicables.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de precisión: ejecutar en `bfloat16` o `float32`; `float16` no está soportado por el backbone `google/embeddinggemma-2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `MTEB(Code, v1)` | `CoIR` | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `webtile/scavenge-270m` | 271M | 8.192 | 80,37 | 79,35 | Apache 2.0 | Abierto (Hugging Face) |
| `Qwen/Qwen3-Embedding-4B` | 4,02B | no disponible | 80,07 | 79,20 | no disponible | Abierto |
| `codefuse-ai/F2LLM-v2-1.7B` | 1,72B | no disponible | 78,76 | 78,50 | no disponible | Abierto |
| `google/embeddinggemma-2` (base) | 271M | no disponible | 77,88 (LB) / 78,35 (local fp32) | 76,33 | no disponible | Abierto |
| `papr-ai/papr-embed-code-1-0.6b` | 596M | no disponible | 77,43 | 77,16 | no disponible | Abierto |

Frente a `Qwen3-Embedding-4B`, el modelo de webtile consigue +0,30 puntos en `MTEB(Code, v1)` y +0,15 en `CoIR` con unas 15 veces menos parámetros. Frente a su modelo base `google/embeddinggemma-2`, la mejora es de +2,49 puntos en `MTEB(Code, v1)` (80,37 frente a 77,88 en el leaderboard) y +3,02 en `CoIR` (79,35 frente a 76,33).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre datos de código y Stack Overflow, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se traslada a la recuperación de fragmentos poco relevantes cuando la consulta es ambigua o el código no está representado en los datos de entrenamiento.
- Limitaciones de contexto e idioma: ventana máxima de 8.192 tokens; soporte declarado solo para inglés y código, sin cobertura de otros idiomas naturales.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar las licencias de los datasets de entrenamiento (CoIR-Retrieval, CodeSearchNet, Stack Overflow QA, etc.) si se redistribuye el modelo derivado.
- Precisión: `float16` no está soportado por el backbone; usar `bfloat16` o `float32`. La model card indica que `SyntheticText2SQL` es sensible al batch size (fijado a `float32` y batch 32 en la evaluación).
- Caveat de evaluación: varios splits de entrenamiento coinciden con tareas de evaluación (marcados como "decontaminated" en la model card); las cifras de `MTEB(Code, v1)` deben interpretarse teniendo en cuenta este solapamiento. El resultado en `SWEbenchCodeRetrieval` es bajo (9,76) pese a superar a los comparables.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 15 de diciembre de 2026; no hay evidencia de adopción en producción.
- No dispone de tool calling, agentes ni modo de razonamiento; no es apto para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webtile/scavenge-270m
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Revisión del modelo base: `f9972ac22e696a105c482202646979e33e4b5a1e`
- Datasets de entrenamiento: `CoIR-Retrieval/apps`, `CoIR-Retrieval/codefeedback-mt`, `CoIR-Retrieval/codefeedback-st`, `CoIR-Retrieval/codetrans-contest`, `CoIR-Retrieval/codetrans-dl`, `CoIR-Retrieval/synthetic-text2sql`, `CoIR-Retrieval/CodeSearchNet`, `CoIR-Retrieval/CodeSearchNet-ccr`, `CoIR-Retrieval/stackoverflow-qa`, `lightonai/CodeEditSearchTrain`, `WeixiangYan/CodeTransOcean`, `nomic-ai/cornstack-python-v1` (referenciados en la model card; no se han proporcionado URLs directas)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
