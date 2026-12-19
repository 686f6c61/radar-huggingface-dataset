# webtile/scavenge-270m

## Resumen

`webtile/scavenge-270m` es un modelo de recuperación de código (*code retrieval*) de 271 millones de parámetros desarrollado por webtile, obtenido por destilación y ajuste fino del backbone de texto de `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`), con las torres de visión y audio eliminadas. Genera un único vector por entrada mediante similitud coseno, con contexto de 8.192 tokens y salida de 768 dimensiones con Matryoshka Representation Learning.

Su propósito es la búsqueda local en repositorios de código, la identificación de símbolos relacionados con una incidencia (*issue*) y la recuperación general de código sin requerir memoria de modelos de miles de millones de parámetros. Destaca por alcanzar 79,90 en `MTEB(Code, v1)` (12 tareas) con solo 271M de parámetros, superando a modelos de 1,7B, 4B y cerrados como `gemini-embedding-001` (76,00), y por su rendimiento en `FocusBench` (36,39 NDCG@10 frente a 23,03 de `BAAI/bge-code-v1` de 2,18B).

Es relevante ahora porque demuestra que un modelo de menos de 300M puede competir con alternativas de 4B a 14B en recuperación de código, lo que reduce drásticamente los requisitos de hardware y permite indexación y búsqueda local en máquinas de consumo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de texto de `google/embeddinggemma-2` (transformer encoder) con torres de visión y audio eliminadas; salida single-vector con Matryoshka Representation Learning |
| Parámetros totales | 271.002.648 (271,0M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | bfloat16, float32 (float16 no soportado por el backbone); GGUF: BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M; ONNX: FP32, Q8 (block-32), Q4 |
| Idiomas soportados | inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, ONNX |
| Dimensiones de embedding | 768 (Matryoshka: 768 / 512 / 256 / 128) |
| Librería | sentence-transformers |
| Pipeline | feature-extraction |
| Tamaño del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de `google/embeddinggemma-2` (271M de parámetros), al que se han retirado las torres de visión y audio para quedarse únicamente con la parte textual. Se trata de un encoder tipo transformer que produce embeddings de 768 dimensiones mediante similitud coseno de un solo vector, con soporte de truncado Matryoshka a 512, 256 y 128 dimensiones para reducir el tamaño de los índices vectoriales. La inferencia debe ejecutarse en `bfloat16` o `float32`; el backbone no soporta `float16`. El modelo no requiere `trust_remote_code=True`.

El ajuste fino se realizó sobre un conjunto de datasets orientados a recuperación de código: `CoIR-Retrieval/apps`, `codefeedback-mt`, `codefeedback-st`, `codetrans-contest`, `codetrans-dl`, `synthetic-text2sql`, `CodeSearchNet`, `CodeSearchNet-ccr`, `stackoverflow-qa`, `lightonai/CodeEditSearchTrain`, `WeixiangYan/CodeTransOcean` y `nomic-ai/cornstack-python-v1`. Se emplea un único par de prompts para todas las tareas de recuperación de código: `task: code retrieval | query: ` para consultas y `title: none | text: ` para documentos. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings de código y texto en inglés para recuperación (*retrieval*) mediante similitud coseno de vector único.
- Recuperación de código a nivel de símbolo, función y fichero, orientada a búsqueda en repositorios locales.
- Vinculación de incidencias (*issues*) con fragmentos de código relacionados, evaluada en `FocusBench` (485 incidencias reales de GitHub en repositorios no vistos).
- Soporte de Matryoshka Representation Learning: truncado de embeddings a 512, 256 o 128 dimensiones para índices más pequeños con degradación controlada.
- Manejo de contexto largo de hasta 8.192 tokens, adecuado para ficheros de código extensos y consultas con contexto.
- Recuperación multilingüe de código (tareas de traducción de código en los datasets de entrenamiento, como `codetrans-contest`, `codetrans-dl`, `CodeTransOcean`), aunque los idiomas declarados son inglés y código.
- Recuperación text-to-SQL (`SyntheticText2SQL`) y respuestas de Stack Overflow (`stackoverflow-qa`).
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento (*thinking*) ni procesamiento de visión o audio.

## Casos de uso

- Búsqueda en repositorios locales: indexar los embeddings de todos los símbolos y ficheros de un repositorio y consultar con lenguaje natural para localizar la función o clase relevante; el modelo cabe en memoria de consumo y procesa ficheros de hasta 8.192 tokens.
- Vinculación de incidencias con código: dado un *issue* de GitHub, recuperar los ficheros y funciones candidatos a ser modificados; el modelo fue evaluado específicamente en esta tarea con `FocusBench` (36,39 NDCG@10), superando a modelos de 2,18B.
- Asistente de código en IDE: integrar el modelo como backend de búsqueda semántica para autocompletado contextual o localización de definiciones, con embeddings truncados a 256 o 128 dimensiones para reducir latencia y memoria del índice.
- Recuperación text-to-SQL: mapear preguntas en lenguaje natural a consultas SQL sobre esquemas de bases de datos, aprovechando el entrenamiento en `SyntheticText2SQL`.
- Búsqueda de respuestas técnicas: indexar preguntas y respuestas de Stack Overflow y recuperar soluciones relevantes para errores o patrones de código concretos.
- Deduplicación y clustering de código: generar embeddings de fragmentos de código para detectar duplicados, agrupar funciones similares o construir mapas de similitud entre módulos de un proyecto.
- Recuperación de código entre lenguajes: localizar implementaciones equivalentes en distintos lenguajes aprovechando los datasets de traducción de código usados en el entrenamiento.
- Despliegue en entornos sin Python: usar las versiones GGUF (Q4_K_M de 182 MB) o ONNX (Q4 de 177 MB) para integrar la búsqueda semántica en aplicaciones locales mediante llama.cpp, Ollama, LM Studio u ONNX Runtime.

## Benchmarks y rendimiento

Resultados oficiales con `mteb==2.28.2`, `sentence-transformers==6.3.0`, `torch==2.15.0`, `transformers==5.27.0`, `max_length=8192`, loader `bfloat16` registrado y `batch_size=4`.

| Modelo | Parámetros | MTEB(Code, v1) (12 tareas) | MTEB sin SQL (11 tareas) | CoIR (10 tareas) |
|---|---:|---:|---:|---:|
| `papr-ai/papr-embed-code-1-4b` | 4,02B | 81,13 | 81,94 | 80,12 |
| `codefuse-ai/F2LLM-v2-14B` | 13,99B | 80,75 | 82,27 | 79,94 |
| `codefuse-ai/C2LLM-7B` | 7,67B | 80,75 | 81,20 | 79,64 |
| `Bytedance/Seed1.6-embedding-1215` | Cerrado | 80,71 | 82,29 | 78,32 |
| `Qwen/Qwen3-Embedding-8B` | 7,57B | 80,69 | 80,87 | 79,86 |
| `codefuse-ai/F2LLM-v2-8B` | 7,57B | 80,16 | 81,62 | 79,62 |
| `codefuse-ai/F2LLM-v2-4B` | 4,02B | 80,15 | 81,61 | 79,55 |
| `Qwen/Qwen3-Embedding-4B` | 4,02B | 80,07 | 80,24 | 79,20 |
| `mongodb/voyage-code-3` (11/12 tareas) | Cerrado | 79,94* | — | 78,53 |
| **`webtile/scavenge-270m`** | **271M** | **79,90** | **80,84** | **78,79** |
| `codefuse-ai/F2LLM-v2-1.7B` | 1,72B | 78,76 | 80,14 | 78,50 |
| `google/embeddinggemma-2` (base) | 271M | 77,88 / 78,35 | 79,41 | 76,33 |
| `papr-ai/papr-embed-code-1-0.6b` | 596M | 77,43 | 77,92 | 77,16 |
| `codefuse-ai/F2LLM-v2-0.6B` | 596M | 77,41 | 78,67 | 77,66 |
| `google/gemini-embedding-001` | Cerrado | 76,00 | 76,55 | 73,90 |
| `Qwen/Qwen3-Embedding-0.6B` | 596M | 75,42 | 75,30 | 74,96 |

\*En las 11 tareas compartidas con `voyage-code-3`, `webtile/scavenge-270m` promedia 79,86 (loader `bf16` registrado, `batch_size=4`) frente a 79,94. En la suite independiente `coir-eval==0.7.0` (10 tareas), `webtile/scavenge-270m` obtiene 80,02.

Otros resultados reportados:

| Benchmark | Resultado |
|---|---|
| `FocusBench` (test bloqueado, 485 incidencias reales de GitHub) | 36,39 NDCG@10 (37,52 sin docstrings); frente a 23,03 de `BAAI/bge-code-v1` (2,18B) y 20,34 de `google/embeddinggemma-2` sin ajustar (`p >= 0,9999`, bootstrap emparejado) |
| `RTEB(Code)` (7 tareas públicas) | 68,57 de media, ligeramente por delante de `Qwen3-Embedding-4B` (68,45) |
| `WikiSQLRetrieval` (zero-shot) | 97,59 |
| `SWEbenchCodeRetrieval` | 9,76 (frente a 9,63 de `Qwen3-Embedding-8B` y 7,89 de `papr-embed-code-1-4b`) |

La sensibilidad de `SyntheticText2SQL` a `batch_size` y precisión (`float32` frente a `bfloat16`) se reporta por separado en la model card, pero los valores concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en `bfloat16` (558 MB de pesos BF16 en GGUF) o 1,1 GB en `float32`; las cuantizaciones reducen el peso a 310 MB (Q8_0), 245 MB (ONNX Q8) y 182 MB (Q4_K_M) o 177 MB (ONNX Q4).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es lo bastante pequeño para ejecutarse en CPU con latencias razonables y en GPU de consumo como RTX 3060, RTX 4060 o superiores. En GPU de datacenter (A100, H100) el cuello de botella será el rendimiento del indexado y la latencia de red, no la memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers` (principal), llama.cpp, Ollama y LM Studio mediante la versión GGUF (`webtile/scavenge-270m-GGUF`), ONNX Runtime mediante la versión ONNX (`webtile/scavenge-270m-ONNX`). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La model card indica paridad de coseno de 0,9997 para GGUF Q8_0 y 0,9982 para ONNX Q8 (block-32) respecto al modelo original, pero no publica cifras de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB(Code, v1) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `webtile/scavenge-270m` | 271M | 8.192 | 79,90 | Apache 2.0 | Abierto (HF) |
| `google/embeddinggemma-2` (base) | 271M | no disponible | 77,88 / 78,35 | no disponible en la información | Abierto (HF) |
| `codefuse-ai/F2LLM-v2-1.7B` | 1,72B | no disponible | 78,76 | no disponible en la información | Abierto (HF) |
| `papr-ai/papr-embed-code-1-0.6b` | 596M | no disponible | 77,43 | no disponible en la información | Abierto (HF) |
| `Qwen/Qwen3-Embedding-0.6B` | 596M | no disponible | 75,42 | no disponible en la información | Abierto (HF) |
| `google/gemini-embedding-001` | Cerrado | no disponible | 76,00 | Propietaria | API |

Frente a alternativas del mismo orden de tamaño (271M-600M), `webtile/scavenge-270m` supera a `google/embeddinggemma-2` en 2,02 puntos, a `papr-embed-code-1-0.6b` en 2,47 puntos y a `Qwen3-Embedding-0.6B` en 4,48 puntos en `MTEB(Code, v1)`. Frente a modelos de 1,7B a 14B, se queda a 0,25-1,23 puntos de los mejores (81,13 de `papr-embed-code-1-4b`), con una diferencia de parámetros de 15 a 50 veces.

## Limitaciones y advertencias

- Idiomas: el modelo declara soporte de inglés y código; no se garantiza un rendimiento equivalente en consultas en castellano u otros idiomas naturales.
- `float16` no está soportado por el backbone `google/embeddinggemma-2`; debe usarse `bfloat16` o `float32`, lo que puede limitar el despliegue en hardware sin soporte nativo de `bfloat16`.
- El modelo es un encoder de embeddings: no genera texto, no hace razonamiento multi-paso, no soporta tool calling ni agentes, y no procesa visión ni audio (esas torres fueron eliminadas).
- La evaluación se centra en recuperación de código; el comportamiento en tareas de recuperación de texto general no está documentado en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la recuperación puede devolver fragmentos semánticamente próximos que no sean la respuesta correcta; conviene validar los resultados en pipelines de producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `google/embeddinggemma-2` puede tener condiciones adicionales que no se detallan en la información proporcionada; conviene revisar la licencia del modelo base antes de desplegar en producción.
- El rendimiento en `SWEbenchCodeRetrieval` es bajo (9,76), lo que indica que la recuperación de código para tareas de resolución de incidencias complejas de tipo SWE-bench sigue siendo un punto débil.
- La sensibilidad de `SyntheticText2SQL` a `batch_size` y precisión (`float32` frente a `bfloat16`) se reporta por separado, pero los valores concretos no están disponibles; conviene validar la configuración de inferencia en producción para esa tarea.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webtile/scavenge-270m
- Versión GGUF: https://huggingface.co/webtile/scavenge-270m-GGUF
- Versión ONNX: https://huggingface.co/webtile/scavenge-270m-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Resultados de evaluación MTEB (PR): https://github.com/embeddings-benchmark/results/pull/928
- Datasets de entrenamiento (CoIR-Retrieval): https://huggingface.co/datasets/CoIR-Retrieval
- Dataset `lightonai/CodeEditSearchTrain`: https://huggingface.co/datasets/lightonai/CodeEditSearchTrain
- Dataset `WeixiangYan/CodeTransOcean`: https://huggingface.co/datasets/WeixiangYan/CodeTransOcean
- Dataset `nomic-ai/cornstack-python-v1`: https://huggingface.co/datasets/nomic-ai/cornstack-python-v1
