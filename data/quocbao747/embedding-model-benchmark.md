# quocbao747/embedding-model-benchmark

## Resumen

`quocbao747/embedding-model-benchmark` no es un modelo de embedding, sino un repositorio de benchmark que evalua 13 modelos de embedding open source sobre recuperacion de informacion en vietnamita. Lo desarrolla el usuario quocbao747 y se publica bajo licencia Apache 2.0. El problema que resuelve es la falta de evaluaciones rigurosas y reproducibles de embeddings en vietnamita, un idioma con pocos recursos comparado con el ingles. El repositorio incluye el harness de evaluacion, los resultados en bruto y los informes.

El benchmark cubre 13 conjuntos de datos: 9 escritos por humanos en vietnamita (legal, tablas, FAQ web, QA de Wikipedia, salud publica) y 4 traducidos automaticamente del ingles (SciFact, NFCorpus, ArguAna, FiQA). En total, aproximadamente 340.000 documentos y 80.000 consultas, con busqueda exacta y sin reranker. Las metricas principales son nDCG@10, P@1 y MRR@10.

El resultado mas relevante es que `bge-m3` lidera la media en los cuatro conjuntos nativos grandes (72,4 nDCG@10), seguido de `qwen3-8b` (70,7) y `openembed-2b` (69,7). El repositorio esta marcado como "run in progress" a fecha de su ultima actualizacion, con tres modelos aun pendientes de terminar (octen-0.6b, octen-4b, octen-8b).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de benchmark, no un modelo) |
| Parametros totales | no disponible (agrega 13 modelos de 97M a 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de cada modelo evaluado) |
| Tipos de cuantizacion | no disponible (la metodologia no especifica cuantizacion) |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo contiene resultados en CSV, HTML e imagenes; tamano 0,4 GB) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni publica pesos de un modelo. Es un artefacto de evaluacion: contiene un harness de codigo (`code/`), resultados en bruto (`results/scores.csv`, `results/per_query/`, `results/top10/`, `results/speed/`) e informes HTML (`reports/`). La metodologia detallada esta en `docs/methodology.md`, que describe formatos de entrada, pooling, precision, busqueda y metricas por modelo.

La evaluacion usa busqueda exacta sin reranker, con nDCG@10, P@1 y MRR@10 como metricas. Los conjuntos nativos se agregan en "Native-4" (Zalo Legal, TVPL, Table-Markdown, WebFAQ) y los traducidos en "Translated-4" (SciFact-VN, NFCorpus-VN, ArguAna-VN, FiQA-VN). Algunos modelos tienen puntuaciones de Zalo Legal y conjuntos traducidos procedentes de una primera ejecucion (run 1) y el resto de la segunda (run 2), con el mismo harness y metricas, segun la nota del autor.

## Capacidades

- Evaluacion comparativa de 13 modelos de embedding open source sobre recuperacion en vietnamita.
- Cobertura de dominios: legal (articulos y QA), tablas en Markdown, FAQ web, QA de Wikipedia, salud publica, ciencia, medicina, argumentacion y finanzas.
- Metricas de ranking: nDCG@10, P@1 y MRR@10.
- Analisis complementarios: ganancias con contexto largo, truncamiento Matryoshka (MRL) y comparativa entre recuperacion densa e hibrida (modos de bge-m3).
- Resultados por consulta y top-10 de documentos por consulta para analisis posterior.
- Medicion de velocidad (`results/speed/`).
- Datos en bruto en CSV y HTML para reproducibilidad.

## Casos de uso

- Seleccion de modelo de embedding para RAG en vietnamita: usar la tabla de leaderboard para elegir entre `bge-m3`, `qwen3-8b` u `openembed-2b` segun el equilibrio entre precision y coste de inferencia.
- Sistemas de busqueda legal en vietnamita: los conjuntos Zalo Legal y TVPL permiten estimar el rendimiento en recuperacion de articulos y QA juridico antes de desplegar un buscador.
- Recuperacion sobre tablas financieras y enciclopedicas: el conjunto Table-Markdown (44.678 documentos, 35.791 consultas) sirve para validar pipelines que indexan tablas convertidas a Markdown.
- Atencion al cliente y FAQ: el conjunto WebFAQ (vie) con 123.972 documentos y 10.000 consultas permite evaluar la calidad de recuperacion en preguntas frecuentes web.
- Investigacion en NLP de bajo recursos: el repositorio documenta la construccion de conjuntos traducidos y nativos, util para replicar evaluaciones en otros idiomas.
- Ajuste de truncamiento de embeddings: los analisis de Matryoshka permiten decidir que dimension de embedding usar segun la perdida aceptable de nDCG.
- Comparativa densa frente a hibrida: el analisis de modos de bge-m3 ayuda a decidir si combinar busqueda lexica y densa en produccion.

## Benchmarks y rendimiento

| # | Modelo | Native-4 nDCG@10 | P@1 | MRR@10 | Zalo Legal | Translated-4 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | bge-m3-all | 72,4 | — | 69,0 | 74,7 | 45,2 |
| 2 | qwen3-8b | 70,7 | 59,5 | 67,3 | 75,1 | 54,2 |
| 3 | openembed-2b | 69,7 | 57,8 | 66,2 | 71,8 | 47,3 |
| 4 | bge-m3 | 69,3 | 57,6 | 65,6 | 71,6 | 44,4 |
| 5 | qwen3-4b | 68,4 | 57,3 | 65,1 | 76,7 | 52,8 |
| 6 | skill-venus-0.6b | 68,2 | 56,3 | 64,5 | 70,5 | 44,8 |
| 7 | embeddinggemma-300m | 66,8 | 54,1 | 63,1 | 67,9 | 47,1 |
| 8 | openembed-0.8b | 66,6 | 54,5 | 62,9 | 69,6 | 43,3 |
| 9 | embeddinggemma-2 | 65,1 | 53,2 | 61,5 | 69,6 | 45,9 |
| 10 | qwen3-0.6b | 62,9 | 51,3 | 59,3 | 67,1 | 46,9 |
| 11 | granite-97m-multi-r2 | 61,9 | 50,4 | 58,3 | 62,8 | 37,7 |
| 12 | mistral-embed-1b | 39,9 | 27,6 | 35,8 | 35,2 | 28,2 |
| 13 | para-multi-minilm-l12 | 39,4 | 28,6 | 35,7 | 41,3 | 28,1 |

Metricas multiplicadas por 100. Native-4 es la media de Zalo Legal, TVPL, Table-Markdown y WebFAQ.

## Requisitos de hardware

- No disponible: el repositorio no publica requisitos de hardware propios, ya que agrega resultados de 13 modelos distintos.
- Los modelos evaluados van de 97M parametros (granite-97m-multi-r2) a 8B (qwen3-8b), por lo que los requisitos de VRAM dependen del modelo elegido, no del benchmark.
- Opciones de despliegue: no disponibles en la informacion proporcionada.
- Latencia y throughput: el repositorio incluye `results/speed/`, pero no se detallan cifras en la model card.

## Comparativa con modelos similares

El propio repositorio es la comparativa. Alternativas de benchmark de embeddings:

| Benchmark | Idiomas | Modelos evaluados | Datasets | Licencia |
|---|---|---|---|---|
| Este repositorio | vi, en | 13 | 13 (9 nativos vi + 4 traducidos) | Apache 2.0 |
| MTEB | multilingue | cientos | decenas | Apache 2.0 |
| VN-MTEB | vi | no disponible | subconjunto traducido | no disponible |

## Limitaciones y advertencias

- No es un modelo: no se puede descargar ni usar para generar embeddings; es un conjunto de resultados y codigo de evaluacion.
- Ejecucion en curso: tres modelos (octen-0.6b, octen-4b, octen-8b) aun no tienen resultados; las conclusiones pueden cambiar.
- Mezcla de ejecuciones: algunas puntuaciones de Zalo Legal y conjuntos traducidos provienen de la run 1 y el resto de la run 2, lo que puede introducir inconsistencias menores.
- Sin reranker: los resultados reflejan recuperacion de primera fase; el rendimiento en produccion con reranking puede diferir.
- Conjuntos traducidos: los cuatro conjuntos traducidos automaticamente pueden no reflejar la distribucion real del vietnamita y penalizan a algunos modelos (bge-m3 obtiene 45,2 frente a 54,2 de qwen3-8b).
- Cobertura limitada a vietnamita e ingles: no extrapolable a otros idiomas.
- Fecha de creacion futura (2026-12-03): conviene verificar la vigencia de los datos antes de citarlos.
- Uso comercial: la licencia Apache 2.0 cubre el repositorio, pero cada modelo evaluado tiene su propia licencia, que debe revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/quocbao747/embedding-model-benchmark
- bge-m3: https://huggingface.co/BAAI/bge-m3
- Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- OpenEmbed-2B: https://huggingface.co/UCSC-VLAA/OpenEmbed-2B
- OpenEmbed-0.8B: https://huggingface.co/UCSC-VLAA/OpenEmbed-0.8B
- Skill-Venus-Embedding-0.6B: https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B
- embeddinggemma-300m: https://huggingface.co/google/embeddinggemma-300m
- granite-embedding-97m-multilingual-r2: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Mistral-Multimodal-Embed-1B: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset Zalo AI Legal: https://huggingface.co/datasets/GreenNode/zalo-ai-legal-text-retrieval-vn
- Dataset TVPL-Retrieval-VN: https://huggingface.co/datasets/GreenNode/TVPL-Retrieval-VN
- Dataset Table-Markdown-Retrieval-VN: https://huggingface.co/datasets/GreenNode/GreenNode-Table-Markdown-Retrieval-VN
- Dataset WebFAQRetrieval: https://huggingface.co/datasets/mteb/WebFAQRetrieval
- Dataset UIT-ViQuAD2.0: https://huggingface.co/datasets/taidng/UIT-ViQuAD2.0
- Dataset MLQARetrieval: https://huggingface.co/datasets/mteb/MLQARetrieval
- Dataset XQuADRetrieval: https://huggingface.co/datasets/mteb/XQuADRetrieval
- Dataset belebele: https://huggingface.co/datasets/mteb/belebele
- Dataset publichealth-qa: https://huggingface.co/datasets/xhluca/publichealth-qa
- Dataset scifact-vn: https://huggingface.co/datasets/GreenNode/scifact-vn
- Dataset nfcorpus-vn: https://huggingface.co/datasets/GreenNode/nfcorpus-vn
- Dataset arguana-vn: https://huggingface.co/datasets/GreenNode/arguana-vn
- Dataset fiqa-vn: https://huggingface.co/datasets/GreenNode/fiqa-vn
