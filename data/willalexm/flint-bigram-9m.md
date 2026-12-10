# willalexm/flint-bigram-9m

## Resumen

`flint-bigram-9m` es un modelo de embeddings estaticos de texto desarrollado por el autor independiente willalexm, publicado en Hugging Face bajo licencia Apache-2.0. No es un transformer generativo: es una tabla de consulta (lookup table) de embeddings estaticos que se usa para similitud semantica y recuperacion de informacion (retrieval), no para generar texto. Con 8.870.400 parametros y un peso de 9,0 MB en INT8, esta disenado para inferencia en CPU a velocidades de milisegundos por consulta.

La propuesta del modelo es destilar la geometria semantica de un transformer denso de 149M parametros (`gte-modernbert-base`) junto con un reranker cross-encoder, y comprimirla en una LUT cuantizada INT8 entrenada con quantization-aware training (QAT). El resultado es un modelo que no ejecuta self-attention en inferencia: cada token se resuelve con una busqueda en tabla, lo que reduce la latencia a unos 34 microsegundos por consulta en un solo hilo de CPU (unas 263.000 documentos por segundo en ONNX Runtime).

La variante `bigram` anade, respecto al modelo hermano `flint-8m` (unigram puro), una segunda LUT de bigramas de tokens adyacentes con proyeccion low-rank de 32.768 x 32, pensada para mejorar la recuperacion de frases y entidades multi-palabra. Soporta truncado Matryoshka a 128 y 64 dimensiones y empaquetado a 1 bit (32 bytes por documento) para busqueda por distancia de Hamming. Esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos por lookup table (unigram + bigram hasheado low-rank), destilados de un transformer denso; sin self-attention en inferencia |
| Parametros totales | 8.870.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con `max_length=8192` en el harness) |
| Tipos de cuantizacion | INT8 (QAT por fila), 1-bit binario empaquetado (32 bytes/doc), Matryoshka 256/128/64 dimensiones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo no es un transformer en inferencia. Se trata de una familia de embeddings estaticos construida desde cero, sin usar `model2vec` ni `potion`, que destila la geometria semantica y de retrieval de un transformer denso de 149M parametros (`gte-modernbert-base`) combinado con un reranker cross-encoder, y la vuelca en una tabla de consulta compacta. La variante `bigram` combina una LUT unigram con una LUT de bigramas de tokens adyacentes hasheados con proyeccion low-rank de 32.768 x 32, lo que anade 1,06M parametros respecto al modelo unigram puro (`flint-8m`, 7,81M).

El entrenamiento usa quantization-aware training INT8 por fila, lo que segun el autor preserva la similitud coseno por fila (1.0000 de preservacion) sin caida medible en NanoBEIR NDCG@10 (51,94 frente a 51,94). Los datos de entrenamiento declarados incluyen `lightonai/embeddings-pre-training-curated`, `lightonai/embeddings-fine-tuning-filtered-en` y los conjuntos de sentence-transformers: `all-nli`, `paq`, `gooaq`, `natural-questions`, `squad`, `trivia-qa` y `hotpotqa`. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (STS-B test, Spearman coseno 75,41).
- Recuperacion de informacion (retrieval) densa: NDCG@10 de 51,94 en la media de 13 tareas NanoBEIR y MRR@10 de 57,50.
- Extraccion de caracteristicas (`feature-extraction`) y `sentence-similarity` como pipeline principal.
- Truncado Matryoshka: primeros 128 dimensiones (48,91 NanoBEIR) y 64 dimensiones (42,64) con renormalizacion L2.
- Empaquetado a 1 bit para busqueda por Hamming (41,99 NanoBEIR, 32 bytes por documento).
- Inferencia en CPU a unos 34 microsegundos por consulta y unas 263.000 documentos por segundo en ONNX Runtime.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de embeddings, no un LLM.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en produccion de bajo coste: indexar y consultar corpus de documentos en CPU sin GPU, con latencia de decenas de microsegundos por consulta y throughput de cientos de miles de documentos por segundo en ONNX Runtime.
- Deduplicacion y agrupacion de documentos a gran escala: calcular embeddings de millones de registros y agrupar por similitud coseno o Hamming (1 bit) con un coste computacional minimo.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperacion barata y reordenar despues con un cross-encoder o un LLM, reduciendo el coste de la etapa densa.
- Busqueda de entidades multi-palabra y frases hechas: la LUT de bigramas mejora la recuperacion de nombres compuestos y expresiones frente al modelo unigram puro.
- Despliegue en dispositivos edge y moviles: 9,0 MB en INT8 caben en memoria de dispositivos con recursos muy limitados y permiten busqueda local sin conexion.
- Clasificacion y clustering de textos por similitud: usar los embeddings como caracteristicas para kNN, SVM o agrupamiento en tareas de moderacion, etiquetado o organizacion de tickets.
- Cache semantica de respuestas: detectar consultas equivalentes comparando embeddings de baja dimension (64 o 128) para reutilizar respuestas ya calculadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el mismo harness no contaminado (`max_length=8192`, similitud coseno normalizada):

| Modelo | Parametros | Tamano INT8 | STS-B (test) | NanoBEIR NDCG@10 | NanoBEIR MRR@10 | MRL d128 | MRL d64 | INT8 NB | 1-bit Bin | CPU ORT p50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `minishlab/potion-base-8M` (baseline) | 7,56M | — | 75,40 | 44,23 | 49,90 | — | — | — | — | ~22 us |
| `minishlab/blink-8M` (baseline) | 7,68M | — | 76,41 | 51,82 | 56,29 | — | — | — | — | ~24 us |
| `willalexm/flint-8m` | 7,81M | 7,9 MB | 75,62 | 51,84 | 57,63 | 48,81 | 42,49 | 51,84 | 43,21 | ~19 us |
| `willalexm/flint-bigram-9m` | 8,87M | 9,0 MB | 75,41 | 51,94 | 57,50 | 48,91 | 42,64 | 51,94 | 41,99 | ~34 us |

Desglose por tarea de retrieval (NanoBEIR, NDCG@10) declarado por el autor:

| Tarea | NDCG@10 |
|---|---:|
| NanoQuoraRetrieval | 92,95 |
| NanoHotpotQA | 71,51 |
| NanoFEVER | 71,33 |
| NanoSciFact | 59,18 |
| NanoTouche2020 | 57,10 |
| NanoDBPedia | 55,43 |
| NanoNQ | 49,59 |
| NanoMSMARCO | 48,30 |
| NanoClimateFEVER | 35,54 |
| NanoFiQA2018 | 35,19 |
| NanoArguAna | 33,10 |
| NanoSCIDOCS | 33,08 |
| NanoNFCorpus | 32,98 |

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo pesa 9,0 MB en INT8 y puede residir integramente en memoria de CPU o en cache L2/L3 de un procesador moderno.
- GPU recomendadas: no aplica; el diseno esta optimizado para CPU. Cualquier GPU (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja frente a la CPU para este tamano.
- Cabe en cualquier GPU consumer y en dispositivos edge, moviles y sistemas embebidos con unos pocos MB de memoria libre.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), safetensors, y como drop-in de `SentenceTransformer` en la variante unigram (`flint-8m`). Compatible con pipelines de retrieval que usen FAISS, hnswlib o busqueda por Hamming para el modo 1-bit.
- Latencia y throughput declarados: unos 34 microsegundos por consulta en un solo hilo de CPU y unas 263.000 documentos por segundo en ONNX Runtime (variante bigram). La variante unigram `flint-8m` baja a unos 19 microsegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NanoBEIR NDCG@10 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `willalexm/flint-bigram-9m` | 8,87M | no disponible | 51,94 | Apache-2.0 | Hugging Face |
| `willalexm/flint-8m` | 7,81M | no disponible | 51,84 | Apache-2.0 | Hugging Face |
| `minishlab/blink-8M` | 7,68M | no disponible | 51,82 | no disponible | Hugging Face |
| `minishlab/potion-base-8M` | 7,56M | no disponible | 44,23 | no disponible | Hugging Face |

Frente a `flint-8m`, la variante bigram gana 0,10 puntos de NDCG@10 en NanoBEIR y 0,10 en MRL d128, pero pierde en velocidad (34 us frente a 19 us) y en modo 1-bit (41,99 frente a 43,21). Frente a `blink-8M`, la mejora en NDCG@10 es marginal (51,94 frente a 51,82) y la latencia es mayor (34 us frente a 24 us). Frente a `potion-base-8M`, la mejora es sustancial (51,94 frente a 44,23), aunque la latencia tambien es superior (34 us frente a 22 us).

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: no soporta otros idiomas y su uso en castellano producira embeddings de baja calidad.
- No es un modelo generativo: no puede responder preguntas, razonar ni ejecutar tool calling; solo produce vectores de embedding.
- Riesgo de alucinacion no aplicable en el sentido de generacion, pero si de recuperacion: el modelo puede devolver documentos semanticamente proximos pero irrelevantes, especialmente en tareas con NDCG@10 bajo (NanoNFCorpus 32,98, NanoSCIDOCS 33,08, NanoArguAna 33,10).
- Los benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no hay validacion independiente en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios fuera de los datasets de entrenamiento.
- El modo 1-bit (32 bytes por documento) reduce la calidad (41,99 NDCG@10 frente a 51,94 en INT8) y debe validarse en la tarea concreta antes de usarlo en produccion.
- El truncado Matryoshka a 64 dimensiones baja el NDCG@10 a 42,64; util solo si la latencia o el almacenamiento son criticos.
- No se dispone de informacion sobre sesgos demograficos o culturales del corpus de entrenamiento ni sobre su composicion exacta.
- La fecha de creacion del repositorio (2026-12-10) y el numero de descargas (0) indican que el modelo es muy reciente y sin adopcion verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willalexm/flint-bigram-9m
- Variante unigram hermana: https://huggingface.co/willalexm/flint-8m
- Baseline `minishlab/potion-base-8M`: https://huggingface.co/minishlab/potion-base-8M
- Baseline `minishlab/blink-8M`: https://huggingface.co/minishlab/blink-8M
- Dataset de preentrenamiento: https://huggingface.co/datasets/lightonai/embeddings-pre-training-curated
- Dataset de fine-tuning: https://huggingface.co/datasets/lightonai/embeddings-fine-tuning-filtered-en
- Transformer base destilado (`gte-modernbert-base`): https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Benchmark NanoBEIR: https://huggingface.co/datasets/zeta-alpha-ai/NanoMSMARCO
- Paper de referencia sobre embeddings estaticos (model2vec): no disponible en la informacion proporcionada
- Repositorio de codigo del autor: no disponible en la informacion proporcionada
