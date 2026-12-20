# SajayR/Param2-Embedding-1.3B-Turbo

## Resumen

Param2-Embedding-1.3B-Turbo es un modelo de embeddings multilingüe derivado de bharatgenai/Param2-Embedding-1.4B, publicado por el usuario SajayR. No es un modelo reentrenado: se trata de una versión optimizada del checkpoint original que reduce el número de parámetros en 118,5 millones y el tamaño de los pesos en 474 MB, manteniendo embeddings idénticos (diferencia máxima de 7,7e-8) para todos los textos que no sean en escritura Meitei Mayek. Con 1.302,4 millones de parámetros, su propósito es la extracción de características y la recuperación de información (retrieval) sobre 22 idiomas, con especial énfasis en lenguas índicas.

La optimización principal consiste en plegar las matrices del pooler latente (`to_q`, `to_kv`, `to_out`, `latents` y `norm_ctx`) en dos tablas estáticas (`score` y `write`), lo que elimina el cálculo de `to_kv` y reduce aproximadamente 5 veces los FLOPs de atención por token. Además, se añade un normalizador de 123 reglas en el tokenizador que convierte Meitei Mayek a escritura bengalí antes de la tokenización, lo que mejora la recuperación en manipurí en 19,7 puntos en IN22-Conv y reduce el número de tokens manipuríes en un factor de 2,6.

El modelo es relevante porque demuestra que es posible obtener ganancias sustanciales de rendimiento y memoria en modelos de embeddings sin sacrificar calidad, mediante transformaciones algebraicas del pooler y sin necesidad de reentrenamiento. Se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code=True` para su carga en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pooler latente (Param2LatentPooler); detalles internos del backbone no disponibles |
| Parametros totales | 1.302.425.600 (1.302,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | 22: en, hi, as, bn, brx, doi, gu, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 2,74 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base bharatgenai/Param2-Embedding-1.4B, del que no se dispone de detalles completos en la información proporcionada. La innovación de esta versión Turbo reside en el pooler: el Param2LatentPooler original atiende sobre 512 latentes aprendidos constantes con `head_dim = 2048` en fp32, lo que fuerza SDPA en modo eager (expansión KV de aproximadamente 67 MB por fila) y recalcula `to_kv(latents)` en cada batch. La versión Turbo pliega `to_q`, `to_kv`, `to_out`, `latents` y `norm_ctx` en dos matrices estáticas (`pooler.score` y `pooler.write`), elimina `to_kv` y reduce 5 veces los FLOPs de atención por token. El pooler se mantiene en fp32 mediante `_keep_in_fp32_modules_strict = ["pooler"]` incluso cuando el modelo se carga con `dtype=torch.bfloat16`.

No se ha realizado reentrenamiento: los embeddings para textos no Meitei son idénticos a los del modelo base (diferencia máxima de 7,7e-8). La segunda modificación es un normalizador `Replace` de 123 reglas en `tokenizer.json` que mapea Meitei Mayek a escritura bengalí antes de la tokenización, con 0 diferencias sobre 69.762 textos no Meitei. Los cambios fueron propuestos upstream como PR #1 y PR #2 en el repositorio del modelo base; BharatGen optó por mantener el checkpoint original congelado, por lo que esta versión combinada se aloja en el repositorio de SajayR. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación (retrieval) y extracción de características (`feature-extraction`).
- Soporte multilingüe en 22 idiomas, con cobertura amplia de lenguas índicas: asamés, bengalí, bodo, dogri, guyaratí, kannada, cachemir, konkani, maithili, malayalam, manipurí, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, télugu y urdu, además de inglés.
- Codificación con instrucción opcional mediante el parámetro `instruction` de `model.encode(...)`.
- Truncamiento Matryoshka: permite reducir la dimensión del embedding a 1024, 512 o 256 mediante el parámetro `dimensions` de `model.encode(...)`.
- Normalización específica para manipurí en escritura Meitei Mayek, que mejora la recuperación en ese idioma.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento; el modelo está orientado exclusivamente a embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en corpus índicos: el modelo puede indexar documentos en cualquiera de los 22 idiomas soportados y recuperar pasajes relevantes mediante similitud de coseno entre embeddings de consulta y documento, con codificación con instrucción para ajustar el comportamiento de recuperación.
- Sistemas RAG (generación aumentada por recuperación) para aplicaciones en hindi, tamil, bengalí u otras lenguas índicas: se usaría como codificador del retriever, generando embeddings de fragmentos de documentos y de consultas de usuario para seleccionar el contexto que se pasa a un LLM generativo.
- Recuperación de documentos en manipurí: gracias al normalizador Meitei Mayek, el modelo logra 52,27 en IN22-Conv y 92,11 en IN22-Gen para los 38 pares manipuríes, lo que lo hace adecuado para búsqueda en corpus en esa escritura donde el modelo base obtenía resultados sensiblemente peores.
- Clasificación y agrupamiento de textos multilingües: los embeddings pueden alimentar clasificadores lineales o algoritmos de clustering para organizar grandes volúmenes de documentos en varios idiomas sin necesidad de modelos específicos por lengua.
- Deduplicación y detección de near-duplicates en corpus multilingües: la similitud entre embeddings permite identificar documentos casi idénticos en distintos idiomas o variantes ortográficas, útil en pipelines de curación de datos.
- Despliegue con restricciones de memoria: con 3,56 GB de VRAM pico a batch 16 y 4,35 GB a batch 32 (en una RX 7900 XTX), el modelo cabe en GPUs de consumo de gama alta y permite servir recuperación en entornos con presupuesto de memoria ajustado, con un throughput de 11.682 tok/s a batch 16 y 13.731 tok/s a batch 32.
- Indexación a gran escala con embeddings comprimidos: el truncamiento Matryoshka a 512 o 256 dimensiones reduce el coste de almacenamiento y la latencia de búsqueda en vectores manteniendo la utilidad semántica, adecuado para índices de millones de documentos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan esta versión con el modelo base bharatgenai/Param2-Embedding-1.4B. Las mediciones de huella, velocidad y paridad se realizaron con `AutoModel.from_pretrained(..., dtype=torch.bfloat16)` y `encode()` sobre 34.569 frases de IN22-Conv en una RX 7900 XTX.

| Metrica | Param2-Embedding-1.4B | 1.3B-Turbo | Delta |
|---|---:|---:|---:|
| Parametros totales | 1.420,9 M | 1.302,4 M | -118,5 M |
| Parametros del pooler | 185,6 M | 67,1 M | -63,8 % |
| Tamano de model.safetensors | 3,21 GB | 2,74 GB | -474 MB |
| Throughput (batch=16) | 7.663 tok/s | 11.682 tok/s | +52 % |
| Throughput (batch=32) | 8.782 tok/s | 13.731 tok/s | +56 % |
| VRAM pico (batch=16) | 5,35 GB | 3,56 GB | -33 % |
| VRAM pico (batch=32) | 7,38 GB | 4,35 GB | -41 % |

Recuperación en manipurí (MTEB(Indic, v1), 38 pares manipuríes; los otros 342 pares no cambian):

| Metrica | Param2-Embedding-1.4B | 1.3B-Turbo |
|---|---:|---:|
| IN22-Conv (38 pares manipuríes) | 32,59 | 52,27 |
| IN22-Gen (38 pares manipuríes) | 74,51 | 92,11 |
| MTEB(Indic) media de 20 tareas | 79,90 | 80,08 |
| FLORES-200 held-out top-1 | 48,5 | 89,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: 3,56 GB pico a batch 16 y 4,35 GB pico a batch 32, medidos en una RX 7900 XTX sobre 34.569 frases de IN22-Conv.
- Tamaño de pesos: 2,74 GB en safetensors (frente a 3,21 GB del modelo base).
- GPU recomendadas: la model card solo documenta mediciones en AMD RX 7900 XTX; no se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con 3,56 GB de VRAM pico a batch 16 y 4,35 GB a batch 32, lo que permite ejecutarlo en GPUs de gama alta con al menos 8 GB de VRAM.
- Opciones de despliegue: la model card indica que debe usarse mediante `transformers` con `trust_remote_code=True`. Advierte de que `bharatgenai/vllm-openai-param2-embedding` espera las claves del pooler sin plegar (`to_q`, `to_kv`, `to_out`, `latents`), por lo que este checkpoint no es compatible con esa integración de vLLM salvo que el pooler implemente las tablas plegadas `score`/`write`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11.682 tok/s a batch 16 y 13.731 tok/s a batch 32 en RX 7900 XTX, con `dtype=torch.bfloat16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SajayR/Param2-Embedding-1.3B-Turbo | 1.302,4 M | No disponible | MTEB(Indic) 20 tareas: 80,08; IN22-Conv manipurí: 52,27; throughput batch 32: 13.731 tok/s | Apache 2.0 | Hugging Face, requiere `trust_remote_code=True` |
| bharatgenai/Param2-Embedding-1.4B | 1.420,9 M | No disponible | MTEB(Indic) 20 tareas: 79,90; IN22-Conv manipurí: 32,59; throughput batch 32: 8.782 tok/s | Apache 2.0 (según el modelo derivado) | Hugging Face, con soporte de vLLM mediante `bharatgenai/vllm-openai-param2-embedding` |

No se dispone de información sobre otros modelos comparables de la misma categoría (embeddings multilingües índicos de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero la calidad de recuperación depende del dominio y del idioma; los resultados de MTEB(Indic) son medias de 20 tareas y pueden variar por tarea.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la documentación.
- Cobertura lingüística: aunque soporta 22 idiomas, la mejora documentada sobre el modelo base se limita al manipurí; para el resto de idiomas los embeddings son idénticos al modelo base.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial con atribución y cumplimiento de las condiciones de la licencia. Los archivos modificados (`model.safetensors`, `modeling_param2_embedding.py` y `tokenizer.json`) derivan del modelo base bajo Apache 2.0.
- Compatibilidad de despliegue: requiere `trust_remote_code=True` en `transformers`. No es compatible con `bharatgenai/vllm-openai-param2-embedding` sin adaptar el pooler para aceptar las tablas plegadas `score`/`write`.
- El modelo no fue validado upstream: las mejoras se propusieron como PR #1 y PR #2 en el repositorio de BharatGen, que mantuvo el checkpoint original congelado; esta versión combinada se aloja en el repositorio de SajayR.
- El truncamiento Matryoshka a 1024, 512 o 256 dimensiones reduce la calidad de los embeddings; no se proporcionan métricas de rendimiento para cada dimensión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SajayR/Param2-Embedding-1.3B-Turbo
- Modelo base: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B
- PR #1 en el modelo base: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B/discussions/1
- PR #2 en el modelo base: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B/discussions/2
- Integración vLLM del modelo base (no compatible con este checkpoint sin adaptación): `bharatgenai/vllm-openai-param2-embedding`
