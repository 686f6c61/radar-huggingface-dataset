# quocbao747/embedding-model-benchmark

## Resumen

`quocbao747/embedding-model-benchmark` no es un modelo de lenguaje, sino un repositorio de benchmark que agrupa y evalua 64 modelos de embeddings (52 abiertos y 12 accesibles por API) en tareas de recuperacion de informacion en vietnamita. El autor, quocbao747, publica resultados sobre 9 conjuntos de datos escritos por humanos y 4 traducidos automaticamente (aproximadamente 320 000 documentos y 63 000 consultas), junto con una evaluacion de 39 rerankers y de todas las combinaciones embedding + reranker sobre una muestra de los mismos datos.

La relevancia del repositorio radica en que cubre un hueco poco atendido: la mayoria de leaderboards (MTEB, por ejemplo) estan dominados por ingles, mientras que este benchmark mide calidad real en vietnamita con metricas como nDCG@10, P@1, throughput (documentos/segundo y consultas/segundo) y memoria pico en GiB. Ademas, incluye una frontera calidad-rendimiento que permite identificar que modelos ofrecen el mejor compromiso entre precision y coste computacional, y un analisis especifico de cuantizacion NVFP4 sobre hardware con soporte nativo de FP4.

El repositorio ocupa 2,5 GB e incluye un explorador interactivo en Hugging Face Spaces para filtrar por memoria, metrica y conjuntos de datos. Se distribuye bajo licencia Apache 2.0 y esta etiquetado para vietnamita e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de benchmark; agrega 64 modelos de embeddings y 39 rerankers) |
| Parametros totales | No disponible (depende del modelo evaluado; los modelos del top van de 0,3B a 8B aproximadamente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluacion usa ventana de 512 tokens para throughput) |
| Tipos de cuantizacion | No disponible como dato del repo; se evaluan checkpoints en bf16, fp16 y NVFP4 W4A4 |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo contiene resultados en Markdown y datos en `results/`; los modelos evaluados se referencian por enlace) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni publica un modelo propio: es un marco de evaluacion. Los modelos evaluados son, en su mayoria, modelos de embeddings basados en transformers (familia BGE-M3, Nemotron Embed, Granite Embedding, entre otros), de los cuales se mide la calidad de recuperacion sobre cuatro conjuntos nativos (Zalo Legal, TVPL, Table-Markdown, WebFAQ) y cuatro traducidos (VN-MTEB SciFact, NFCorpus, ArguAna, FiQA).

La metodologia destaca por medir simultaneamente calidad (nDCG@10 y P@1), throughput (documentos/segundo y consultas/segundo sobre una RTX 4090 con batch 32 y ventana de 512 tokens) y memoria pico (pesos + activaciones). Se marca con el simbolo † a los modelos con aproximadamente ±0,5 nDCG@10 de ruido de ranking, de modo que diferencias menores deben tratarse como empates. Tambien se excluye de la frontera calidad-rendimiento a los modelos cuya model card declara datos de entrenamiento procedentes de algun dataset del benchmark, para evitar contaminacion.

## Capacidades

- Evaluacion de recuperacion de informacion (retrieval) en vietnamita e ingles mediante nDCG@10 y P@1.
- Comparativa de 64 modelos de embeddings, incluidos 52 abiertos y 12 accesibles por API.
- Evaluacion de 39 rerankers y de combinaciones embedding + reranker (hasta 8 primeros stages distintos).
- Analisis de cuantizacion NVFP4 en hardware con soporte nativo FP4 (NVIDIA GB10).
- Frontera calidad-rendimiento para seleccionar modelos segun restricciones de memoria y throughput.
- Explorador interactivo para filtrar por memoria, metrica y conjuntos de datos.
- Cobertura de conjuntos legales (Zalo Legal, TVPL), tabulares (Table-Markdown) y de preguntas frecuentes web (WebFAQ).

## Casos de uso

- Seleccion de modelo de embeddings para un sistema RAG en vietnamita: el benchmark permite elegir el modelo con mejor nDCG@10 nativo bajo un limite de memoria (por ejemplo, bge-m3-all con 72,5 y 2,1 GiB, o aiteamvn-vn-v2 con 70,9 y 1,4 GiB) en lugar de asumir que un modelo optimizado para ingles funcionara igual.
- Dimensionamiento de infraestructura: las cifras de memoria pico y throughput (documentos/segundo y consultas/segundo) permiten estimar cuantas GPUs y que tipo de GPU se necesitan para indexar 320 000 documentos y atender 63 000 consultas.
- Eleccion de reranker en pipelines de busqueda: el benchmark muestra que 34 de 39 rerankers mejoran el primer stage, con ganancias de hasta +9,4 puntos (nemo-rr-8b) y un reranker rapido como mmarco-minilm-l12 con 70,5 a 1 060 pares/segundo.
- Evaluacion de cuantizacion para despliegue en produccion: el caso NVFP4 de nemotron35-8b (76,8 a 5,7 GiB frente a 76,9 en bf16 a 16,8 GiB) sirve para decidir si merece la pena cuantizar a FP4 en hardware compatible.
- Auditoria de contaminacion de benchmarks: la seccion de metodologia documenta que modelos declaran datos de entrenamiento procedentes de datasets del benchmark, util para investigadores que quieran evitar conclusiones sesgadas.
- Investigacion academica sobre multilingue y bajo recursos: el conjunto de 13 datasets (9 humanos y 4 traducidos) con 320 000 documentos y 63 000 consultas sirve como base para estudiar el rendimiento de embeddings en vietnamita frente a otros idiomas.
- Comparativa de modelos propietarios frente a abiertos: el ranking incluye API como gemini-embedding-2 (75,9, puesto 4) y pplx-embed-v2-context-0.6b (74,0, puesto 5), permitiendo contrastar el coste de API frente a modelos locales.

## Benchmarks y rendimiento

Top 5 de modelos de embeddings por calidad (nDCG@10 nativo-4):

| # | Modelo | nDCG@10 | P@1 | Traducido-4 | Docs/s | Queries/s | Memoria pico (GiB) | Precision |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | nemotron35-8b | 76,9 | 66,6 | 55,8 | 29 | 315 | 16,8 | bf16 |
| 2 | nemotron3-8b † | 76,9 | 66,5 | 55,7 | 26 | 254 | 16,8 | bf16 |
| 3 | nemotron35-8b-nvfp4 | 76,8 | 66,3 | 55,7 | — | — | 5,7 | NVFP4 W4A4 |
| 4 | gemini-embedding-2 | 75,9 | 66,0 | 59,2 | — | — | API | API |
| 5 | pplx-embed-v2-context-0.6b | 74,0 | 63,4 | 50,2 | — | — | API | API |

Top 5 en la frontera calidad-rendimiento:

| # | Modelo | nDCG@10 | P@1 | Traducido-4 | Docs/s | Queries/s | Memoria pico (GiB) | Precision |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | nemotron35-8b | 76,9 | 66,6 | 55,8 | 29 | 315 | 16,8 | bf16 |
| 11 | bge-m3-all † | 72,5 | 61,3 | 45,2 | 468 | 2 794 | 2,1 | fp16 |
| 18 | aiteamvn-vn-v2 † | 70,9 | 60,9 | 39,9 | 504 | 2 843 | 1,4 | bf16 |
| 27 | bge-m3 † | 69,3 | 57,6 | 44,4 | 504 | 3 056 | 1,4 | fp16 |
| 43 | granite-311m-multi-r2 | 67,1 | 55,9 | 43,0 | 601 | 2 531 | 1,0 | bf16 |

Resultados de rerankers: el mejor es nemo-rr-8b con 81,2 nDCG@10 nativo-4 (+9,4 sobre el primer stage sin reranker), empatado con mongodb-rerank-3. La mejor combinacion es bm25 + nemotron35-8b → nemo-rr-8b con 83,8 ± 1,7. El reranker mas rapido de la frontera es mmarco-minilm-l12 (70,5 a 1 060 pares/segundo). 34 de 39 rerankers mejoran el primer stage, con ganancias entre −13,4 (tyuanbao-rr-0.4b) y +9,4 puntos.

## Requisitos de hardware

- Memoria pico medida en los modelos del top: 16,8 GiB para nemotron35-8b y nemotron3-8b en bf16; 5,7 GiB para nemotron35-8b-nvfp4 (medido en NVIDIA GB10 con kernels FP4 nativos); 2,1 GiB para bge-m3-all en fp16; 1,4 GiB para aiteamvn-vn-v2 y bge-m3; 1,0 GiB para granite-311m-multi-r2.
- GPU de referencia para throughput: NVIDIA GeForce RTX 4090 (24 GB), un modelo a la vez, batch 32, ventana de 512 tokens, 2 048 documentos de Zalo Legal y 818 consultas.
- Cabe en GPU de consumo: si, los modelos de la frontera calidad-rendimiento caben en tarjetas de 2-3 GiB de VRAM (bge-m3-all, aiteamvn-vn-v2, bge-m3, granite-311m-multi-r2). Los modelos de 8B en bf16 requieren al menos 16,8 GiB, por encima de una RTX 4090 de 24 GB solo con margen limitado; en NVFP4 bajan a 5,7 GiB en hardware GB10.
- Opciones de despliegue: no disponible en la informacion proporcionada (el repo no documenta backends de inferencia; los modelos enlazados se pueden desplegar con sus propios repos).
- Latencia y throughput: los modelos de la frontera alcanzan entre 468 y 601 documentos/segundo y entre 2 531 y 3 056 consultas/segundo; nemotron35-8b alcanza 29 documentos/segundo y 315 consultas/segundo. Los modelos API y los checkpoints NVFP4 no tienen cifra de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | nDCG@10 | Memoria pico | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| quocbao747/embedding-model-benchmark | Benchmark (agrega 64 modelos) | No aplica | No aplica | Apache 2.0 | Hugging Face |
| MTEB (Massive Text Embedding Benchmark) | Benchmark multilingue | No disponible | No disponible | No disponible | Publico |
| VN-MTEB | Benchmark vietnamita | No disponible | No disponible | No disponible | Publico |
| BEIR | Benchmark de recuperacion en ingles | No disponible | No disponible | No disponible | Publico |

La comparativa anterior es cualitativa: no se dispone de cifras homogeneas de MTEB, VN-MTEB o BEIR en la informacion proporcionada, por lo que no se pueden contrastar numericamente con este benchmark.

## Limitaciones y advertencias

- El repositorio es un benchmark, no un modelo desplegable: no genera texto, no hace tool calling ni razonamiento; solo agrega y publica resultados de terceros.
- La evaluacion se centra en vietnamita e ingles; los resultados no son extrapolables a otros idiomas.
- Cuatro de los trece datasets son traducciones automaticas (VN-MTEB SciFact, NFCorpus, ArguAna, FiQA), lo que introduce sesgo de traduccion frente a los nueve conjuntos humanos.
- Los resultados de rerankers se calculan sobre una muestra de hasta 300 consultas por dataset (3 370 consultas en 13 datasets) y top-50 candidatos, y el propio autor advierte que no son comparables con el leaderboard completo de embeddings.
- Los modelos marcados con † tienen aproximadamente ±0,5 nDCG@10 de ruido de ranking; diferencias menores deben tratarse como empates.
- La memoria NVFP4 se midio en una NVIDIA GB10 con kernels FP4 nativos, no en la misma maquina que el resto de modelos, por lo que las cifras de memoria no son directamente comparables.
- El throughput se midio en una RTX 4090 con batch 32 y ventana de 512 tokens; otros entornos y longitudes de contexto daran cifras distintas.
- La fecha de actualizacion indicada en la model card (2026-12-06) es posterior a la fecha de creacion del repo (2026-12-03); conviene verificar la vigencia de los datos antes de citarlos.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su adopcion y validacion externa son limitadas.
- Licencia Apache 2.0 permite uso comercial del contenido del repositorio, pero cada modelo evaluado tiene su propia licencia que debe revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quocbao747/embedding-model-benchmark
- Explorador interactivo: https://huggingface.co/spaces/quocbao747/embedding-model-benchmark
- Resultados completos de embeddings: https://huggingface.co/quocbao747/embedding-model-benchmark/blob/main/results/embedding.md
- Resultados completos de rerankers: https://huggingface.co/quocbao747/embedding-model-benchmark/blob/main/results/rerankers.md
- Metodologia: https://huggingface.co/quocbao747/embedding-model-benchmark/blob/main/docs/methodology.md
- Modelo nemotron35-8b: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo nemotron3-8b: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Modelo nemotron35-8b-nvfp4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo aiteamvn-vn-v2: https://huggingface.co/AITeamVN/Vietnamese_Embedding_v2
- Modelo granite-311m-multi-r2: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- API gemini-embedding-2: https://openrouter.ai/google/gemini-embedding-2
- API pplx-embed-v2-context-0.6b: https://openrouter.ai/perplexity/pplx-embed-v2-context-0.6b
