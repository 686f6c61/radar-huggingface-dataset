# webtile/scavenge-270m

## Resumen

`webtile/scavenge-270m` es un modelo de embeddings de vector unico especializado en recuperacion de codigo y documentacion tecnica, desarrollado por Webtile. Parte del backbone de texto de `google/embeddinggemma-2` (revision `f9972ac22e696a105c482202646979e33e4b5a1e`), al que se han eliminado las torres de vision y audio, y se ha destilado y afinado para tareas de recuperacion sobre repositorios, issues, simbolos y documentacion tecnica.

Con 271 millones de parametros, una ventana de contexto de 8.192 tokens y salidas de 768 dimensiones con Matryoshka Representation Learning (768/512/256/128), el modelo esta disenado para busqueda local en repositorios y pipelines de RAG sobre codigo sin los requisitos de memoria de los modelos de varios miles de millones de parametros. Su relevancia actual radica en que iguala o supera en `MTEB(Code, v1)` y `CoIR` a modelos entre 4 y 15 veces mas grandes, manteniendo una huella de despliegue muy reducida.

La revision v2 (28 de diciembre de 2026) sustituye a la version inicial del 15 de diciembre (etiquetada en Hugging Face como `v1.0`, commit `c8c1c6375cff4b308ed33c04d1d816a5b2678fb6`) y mejora los resultados en `MTEB(Code, v1)`, `CoIR`, `CoREB(v1)` y `CodeRAG`, ademas de incorporar una proyeccion QR ortogonal sin perdida de 512 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado del backbone de texto de `google/embeddinggemma-2` (torres de vision y audio eliminadas) |
| Parametros totales | 271.002.648 (271,0M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Dimension de salida | 768 dimensiones; Matryoshka a 768/512/256/128; proyeccion QR sin perdida de 512 dimensiones (`qr_512.safetensors`) |
| Tipos de cuantizacion | `bfloat16`, `float32` (nativo; `float16` no soportado por el backbone). GGUF: `BF16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`. ONNX: `FP32`, `Q8` (block-32), `Q4` |
| Idiomas soportados | Ingles (`en`) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors`, GGUF (`webtile/scavenge-270m-GGUF`), ONNX (`webtile/scavenge-270m-ONNX`) |
| Libreria | `sentence-transformers` |
| Pipeline | `feature-extraction` (embeddings, similitud coseno de vector unico) |
| Tamano del repositorio | 2,2 GB |
| `trust_remote_code` | No requerido (`False`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 271,0M de parametros obtenido por destilacion y afinado del backbone de texto de `google/embeddinggemma-2`, con las torres multimodales de vision y audio retiradas. Produce un embedding de vector unico de 768 dimensiones, normalizable, con similitud coseno como metrica. Incorpora Matryoshka Representation Learning para truncar la representacion a 512, 256 o 128 dimensiones sin reentrenar, y ofrece una proyeccion QR ortogonal opcional de 512 dimensiones (`qr_512.safetensors`) que el autor describe como sin perdida.

El ajuste se realizo sobre conjuntos de recuperacion de codigo: `CoIR-Retrieval/apps`, `coir/codefeedback-mt`, `codefeedback-st`, `codetrans-contest`, `codetrans-dl`, `synthetic-text2sql`, `CodeSearchNet`, `CodeSearchNet-ccr`, `stackoverflow-qa`, ademas de `lightonai/CodeEditSearchTrain` y `WeixiangYan/CodeTransOcean`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo utiliza prompts prefijados por tarea (`task: code retrieval | query: ` para consultas de codigo, `task: search result | query: ` para busqueda en documentacion tecnica e issues, y `title: none | text: ` para documentos).

## Capacidades

- Generacion de embeddings de textos y fragmentos de codigo para recuperacion semantica (similitud coseno de vector unico).
- Busqueda query-a-codigo (descripcion en lenguaje natural o issue a simbolo/funcion) y documento-a-consulta.
- Traduccion de codigo entre lenguajes como tarea de recuperacion (datasets `CodeTransOcean`, `codetrans-contest`, `codetrans-dl`).
- Recuperacion texto-a-SQL (`synthetic-text2sql`, evaluacion `WikiSQL`).
- Busqueda en documentacion tecnica, tutoriales, preguntas de Stack Overflow e issues de GitHub.
- Soporte de Matryoshka: truncado de la dimension del embedding a 512, 256 o 128 para reducir el indice vectorial.
- Prompts especificos por tarea (`query` / `document`) para separar el espacio de consultas y de documentos.
- Capacidades multilingues: solo ingles y codigo; no hay soporte declarado para otras lenguas naturales.
- No dispone de tool calling, modos de razonamiento ni generacion autoregresiva: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- Busqueda local en repositorios: indexar funciones y clases de un monorepo y recuperar simbolos relevantes a partir de una consulta en lenguaje natural o de un numero de issue, gracias a sus 8.192 tokens de contexto que permiten indexar archivos completos o fragmentos extensos.
- Asistente de resolucion de issues: dado el texto de una incidencia de GitHub, recuperar los archivos y funciones candidatos a modificar; el modelo fue evaluado en `FocusBench` con 485 issues reales de repositorios no vistos.
- RAG sobre codigo (`CodeRAG`): construir un pipeline de recuperacion aumentada para respuestas tecnicas sobre APIs, tutoriales y soluciones de librerias, alimentando a un LLM generativo con los fragmentos recuperados.
- Busqueda en documentacion tecnica: indexar manuales, guias y referencias de API y responder consultas con el prompt `task: search result | query: `, orientado a busqueda sobre documentacion e issues.
- Generacion asistida de SQL: recuperar consultas SQL de referencia a partir de una descripcion en lenguaje natural (`synthetic-text2sql`, `WikiSQL`), como paso previo a un modelo generador.
- Busqueda de ejemplos de traduccion entre lenguajes: recuperar fragmentos de codigo equivalentes entre lenguajes para tareas de migracion o portabilidad.
- Deduplicacion y clustering de fragmentos de codigo: usar los embeddings normalizados para detectar codigo duplicado o agrupar archivos similares en un repositorio.
- Despliegue en entornos con recursos limitados: al ser un modelo de 271M con cuantizaciones de 169-234 MiB, puede ejecutarse en portatiles y contenedores pequenos para indexacion on-premise sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion oficial con `mteb==2.28.2`, `sentence-transformers==6.3.0`, `torch==2.15.0`, `transformers==5.27.0`, `max_length=8192`, loader `bfloat16` registrado y `batch_size=4`):

| Modelo | Parametros | `MTEB(Code, v1)` (12 tareas) | `MTEB` sin SQL (11 tareas) | `CoIR` (10 tareas) |
|---|---:|---:|---:|---:|
| `papr-ai/papr-embed-code-1-4b` | 4,02B | 81,13 | 81,94 | 80,12 |
| `codefuse-ai/F2LLM-v2-14B` | 13,99B | 80,75 | 82,27 | 79,94 |
| `codefuse-ai/C2LLM-7B` | 7,67B | 80,75 | 81,20 | 79,64 |
| `Bytedance/Seed1.6-embedding-1215` | Cerrado | 80,71 | 82,29 | 78,32 |
| `Qwen/Qwen3-Embedding-8B` | 7,57B | 80,69 | 80,87 | 79,86 |
| `codefuse-ai/F2LLM-v2-8B` | 7,57B | 80,16 | 81,62 | 79,62 |
| `codefuse-ai/F2LLM-v2-4B` | 4,02B | 80,15 | no disponible | no disponible |
| `webtile/scavenge-270m` | 271,0M | 80,15 | 81,14 | 79,05 |
| `google/embeddinggemma-2` | no disponible | 77,88 | no disponible | no disponible |
| `google/gemini-embedding-001` | Cerrado | 76,00 | no disponible | no disponible |

Otros resultados reportados por el autor:

| Benchmark | Resultado |
|---|---|
| `CoIR` standalone (`coir-eval==0.7.0`) | 80,10 |
| `CoREB(v1)` (6 tareas, 100% zero-shot) | 57,78 de media (`CorebC2TRetrieval` 93,36; `CorebC2TReranking` 93,47; `CorebC2CRetrieval` 52,17; `CorebT2CRetrieval` 42,11; `CorebC2CReranking` 38,73; `CorebT2CReranking` 26,88) |
| `CodeRAG` (3 tareas publicas, 100% zero-shot) | 71,56 de media (`OnlineTutorials` 79,68; `ProgrammingSolutions` 75,41; `LibraryDocumentationSolutions` 59,59) |
| `FocusBench` (test bloqueado, 485 issues de GitHub) | 35,61 pooled / 34,28 repo-macro NDCG@10; 35,72 pooled / 34,62 macro con `512d-QR` |
| `RTEB(Code, beta)` (6 tareas, 5 zero-shot) | 78,25 de media (`HumanEval` 97,88; `WikiSQL` 97,55; `Apps` 90,43; `MBPP` 88,52; `DS1000` 60,53; `FreshStack` 34,59) |

Comparativas declaradas por el autor: en `FocusBench` supera a `google/embeddinggemma-2` sin ajustar (20,34) en 15,27 puntos y a `bm25-ident` (17,75) en 17,86 puntos (`p = 1.0000` en bootstrap emparejado). En `CoREB(v1)` queda a 2,24 puntos de `papr-embed-code-1-4b` (60,02), 15 veces mas grande. No se han publicado resultados de MMLU, HumanEval generativo ni GSM8K en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en `bfloat16`, aproximadamente 0,55 GB de pesos mas activaciones y el coste de atencion para secuencias de hasta 8.192 tokens; en `float32`, aproximadamente 1,1 GB de pesos.
- Cuantizaciones GGUF (`llama.cpp` / Ollama / LM Studio): `BF16` 532 MiB (paridad coseno 0,99998), `Q8_0` 296 MiB (0,99970), `Q6_K` 234 MiB, `Q5_K_M` 203 MiB, `Q4_K_M` 173 MiB.
- Cuantizaciones ONNX (ONNX Runtime): `FP32` 1.042 MiB, `Q8` block-32 235 MiB (paridad 0,99792 / 0,99870), `Q4` 169 MiB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM util puede ejecutar la version `bfloat16` para lotes pequenos; `A100`, `H100`, `L40S` o `RTX 4090` permiten lotes grandes y maximizar el throughput de indexacion. Para indexacion masiva, el autor no publica cifras de throughput ni latencia.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 2 GB o mas de VRAM (por ejemplo `RTX 3060`, `RTX 4060`, `RTX 4090`), y tambien en CPU en las versiones GGUF y ONNX.
- Opciones de despliegue: `sentence-transformers`, `Ollama`, `LM Studio`, `llama.cpp` (via los GGUF), ONNX Runtime (via los ONNX) y los frameworks de `sentence-transformers` sobre `transformers`. No se especifican integraciones oficiales con vLLM o TGI.
- Precaucion de precision: ejecutar en `bfloat16` o `float32`; `float16` no esta soportado por el backbone `google/embeddinggemma-2`.

## Comparativa con modelos similares

| Modelo | Parametros | `MTEB(Code, v1)` | `CoIR` | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `webtile/scavenge-270m` | 271,0M | 80,15 | 79,05 | Apache 2.0 | Hugging Face (safetensors, GGUF, ONNX) |
| `codefuse-ai/F2LLM-v2-4B` | 4,02B | 80,15 | no disponible | no disponible | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 7,57B | 80,69 | 79,86 | no disponible | Hugging Face |
| `codefuse-ai/F2LLM-v2-14B` | 13,99B | 80,75 | 79,94 | no disponible | Hugging Face |
| `papr-ai/papr-embed-code-1-4b` | 4,02B | 81,13 | 80,12 | no disponible | Hugging Face |
| `google/embeddinggemma-2` | no disponible | 77,88 | no disponible | no disponible | Hugging Face |
| `google/gemini-embedding-001` | Cerrado | 76,00 | no disponible | Propietaria | API de Google |

La ventaja competitiva del modelo es la relacion rendimiento/parametros: con 271M iguala a `F2LLM-v2-4B` (4,02B) en `MTEB(Code, v1)` y supera a `Qwen3-Embedding-8B` en `CoIR`, con una huella de repositorio de 2,2 GB y cuantizaciones por debajo de 300 MiB. Las licencias y disponibilidad de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ingles y codigo; las consultas en otros idiomas naturales pueden degradar el rendimiento.
- Al ser un modelo de recuperacion, no puede generar respuestas ni razonar: produce embeddings. Cualquier caso de uso conversacional exige acoplarlo a un LLM generativo.
- Las tareas de reranking en `CoREB(v1)` muestran un rendimiento sensiblemente menor que las de recuperacion (por ejemplo, `CorebT2CReranking` 26,88 frente a `CorebC2TRetrieval` 93,36), por lo que no es la opcion mas fuerte como reranker.
- `FreshStack` obtiene 34,59 en `RTEB(Code, beta)`, un resultado bajo comparado con otras tareas del mismo benchmark; el rendimiento sobre repositorios muy recientes o dominios poco representados puede ser debil.
- Los resultados son autoinformados por el autor; no se ha verificado de forma independiente su reproducibilidad.
- Riesgo de alucinacion bajo en sentido estricto (no genera texto), pero el modelo puede recuperar codigo semanticamente proximo y no funcionalmente equivalente, especialmente en consultas ambiguas.
- El modelo hereda los sesgos del corpus de entrenamiento de `google/embeddinggemma-2` y de los datasets de codigo empleados; no se documenta un analisis de sesgos.
- `float16` no esta soportado; desplegar en `float16` produce resultados no validos.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero los modelos comparados y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la ficha proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webtile/scavenge-270m
- Modelo base: https://huggingface.co/google/embeddinggemma-2 (revision `f9972ac22e696a105c482202646979e33e4b5a1e`)
- Cuantizaciones GGUF: https://huggingface.co/webtile/scavenge-270m-GGUF
- Cuantizaciones ONNX: https://huggingface.co/webtile/scavenge-270m-ONNX
- Commit v1.0: `c8c1c6375cff4b308ed33c04d1d816a5b2678fb6` (etiqueta `v1.0`)
- Datasets de entrenamiento: `CoIR-Retrieval/apps`, `CoIR-Retrieval/codefeedback-mt`, `CoIR-Retrieval/codefeedback-st`, `CoIR-Retrieval/codetrans-contest`, `CoIR-Retrieval/codetrans-dl`, `CoIR-Retrieval/synthetic-text2sql`, `CoIR-Retrieval/CodeSearchNet`, `CoIR-Retrieval/CodeSearchNet-ccr`, `CoIR-Retrieval/stackoverflow-qa`, `lightonai/CodeEditSearchTrain`, `WeixiangYan/CodeTransOcean`
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo, demos ni pagina del fabricante.
