# slybase/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion independiente en formato EXL3 (exllamav3) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario slybase. Emplea una asignacion mixta de codebooks: `mul24` para las proyecciones de expertos enrutados (donde se concentra el computo de matrix-multiply) y `mul1` para atencion, indexer, `lm_head`, torre de vision, cabecera MTP y la tabla de embeddings n-gram. El bitrate efectivo del decodificador es de 4.23 bpw, con un tamano en disco de aproximadamente 30 GiB y un repo de 31.8 GB.

El objetivo es ofrecer una version de 4 bits del modelo base que mantenga el patron de activacion disperso del MoE y acelere el decode mediante `i8a8` WMMA en los expertos, protegiendo con 6 bits las capas criticas (capa 0, capa 1 con inyeccion PLE/n-gram y capa 39 previa al `lm_head`). Frente a una cuantizacion EXL3 estandar de 4 bpw todo-`mul1`, reduce la divergencia KL frente a BF16 (0.04269 frente a 0.04551) y mejora el throughput en un 4-5% a 210 W en una Radeon AI PRO R9700.

Es relevante para quienes despliegan modelos MoE de gran contexto (hasta 262.144 tokens) en GPU de 32 GB, ya que deja 8,04 GiB para cache KV paginada con un drafter DFlash2 de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion lineal/GDN y atencion dispersa, torre de vision y cabecera MTP |
| Parametros totales | 35B nominales del modelo base; 10.562.625.152 parametros en los pesos completos según metadatos del Hub |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (verificado en benchmark con `--context 262144`) |
| Tipos de cuantizacion | EXL3 mixta: 4 bits (`mul24` y `mul1`) y 6 bits (`mul24` y `mul1`); bitrate efectivo 4.23 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, exllamav3); `ngram_embedding.safetensors` aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que combina 30 capas de atencion lineal (GDN) con 10 capas de atencion propia dispersa con indexer, ademas de una torre de vision de 6 bits, una cabecera MTP (multi-token prediction) y una tabla de embeddings n-gram. Esta cuantizacion no modifica la arquitectura: redistribuye bits y codebooks por rol de tensor. Los expertos enrutados de las capas 2-38 (37 capas, 28.416 tensores) se cuantizan a 4 bits con codebook `mul24` para decode MoE rapido con WMMA `i8a8`; los expertos enrutados de las capas 0, 1 y 39 (2.304 tensores) suben a 6 bits para proteger la entrada de embeddings, la inyeccion PLE/n-gram y la capa previa al `lm_head`. Los expertos compartidos (40 capas, 120 tensores) se quedan en 6 bits `mul24`.

Las proyecciones q/k/v/o y el indexer de las 10 capas de atencion dispersa, la atencion lineal/GDN (30 capas, 90 tensores), el `lm_head`, la torre de vision (164 tensores) y la cabecera MTP (778 tensores) usan 6 bits con codebook `mul1`. La tabla de embeddings n-gram (`ngram_embedding.safetensors`, 9,84 GiB residente en host) se cuantiza a 4 bits (`K=4`) con `mul1`. La cuantizacion se construyo con `exllamav3` v1.7.4 y una extension de codebook mixto, calibrada con un dataset propio de 384x2048 (96 filas usadas). No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en dominios de codigo, matematicas, edicion de ficheros, resumen y prosa (categorias medidas en el benchmark del autor).
- Soporte de vision mediante torre de vision de 6 bits verificada (embeddings `(64, 2048)` finitos, sin NaN/Inf).
- Decodificacion especulativa mediante cabecera MTP y drafter DFlash2 de 4 bits.
- Atencion dispersa con indexer y prefill fusionado (`canFuseSparse`) en las capas de atencion dispersa.
- Contexto largo de hasta 262.144 tokens con cache KV paginada.
- Inyeccion n-gram mediante tabla de embeddings n-gram dedicada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo mantiene 314,8 tok/s medianos en la categoria `code` a 210 W, y su cabecera MTP permite decodificacion especulativa para reducir latencia en generacion de parches y edicion de ficheros (`file_edit` a 354,7 tok/s).
- Edicion de repositorios con contexto largo: con 262.144 tokens de contexto y 8,04 GiB de cache KV en una GPU de 32 GB, puede cargar ficheros completos o varios modulos en una sola pasada para tareas de refactorizacion.
- Razonamiento matematico asistido: la categoria `math` alcanza 426,0 tok/s medianos a 210 W, adecuado para generar cadenas de razonamiento largas en entornos interactivos.
- Procesamiento de documentos con vision: la torre de vision de 6 bits permite extraer informacion de imagenes y capturas dentro de flujos de resumen o clasificacion.
- Servicio multi-cliente concurrente: con `--parallel 4` el modelo sostiene 415,1 tok/s agregados a 210 W (16,1% mas que el baseline todo-`mul1`), util para endpoints de chat con varios usuarios simultaneos.
- Generacion de JSON estructurado: la categoria `json` rinde 336,2 tok/s a 210 W, apropiada para pipelines que requieren salidas estructuradas verificables.
- Despliegue en GPU de consumo o workstation de 32 GB: el bitrate de 4.23 bpw (~30 GiB en disco) permite ejecutar un MoE de 35B en una unica Radeon AI PRO R9700 o GPU equivalente de 32 GB.

## Benchmarks y rendimiento

Calidad frente a BF16 (teacher-forced KL, 16.384 posiciones de WikiText-2, TensorFold con `--policy exl3_int8=on,hc_i8=on,head_screen=on`):

| Metrica | Este modelo | Baseline 4 bpw todo-`mul1` |
|---|---:|---:|
| KL divergence | 0.04269 | 0.04551 |
| Top-1 agreement | 92.44% | 92.65% |
| \|dlogprob top-128\| mediana | 0.3307 | no disponible |
| \|dlogprob top-128\| max | 10.533 | 11.606 |

Velocidad a 210 W (Radeon AI PRO R9700 32 GB, RDNA 4 `gfx1201`, TensorFold + DFlash2 4-bit, contexto 262.144, paralelo 4, corpus `real`, BetterBench v26.12.2.2):

| Metrica (210 W) | Este modelo | Baseline todo-`mul1` |
|---|---:|---:|
| Decode ponderado (mediana) | 297.53 tok/s | 285.59 tok/s |
| Concurrencia C1 / C2 / C4 | 272.7 / 362.3 / 415.1 tok/s | no disponible / no disponible / no disponible |
| Latencia de update p50 / p99 | 10.35 / 18.07 ms | no disponible |
| TTFT p50 (prompts cortos) | 62.84 ms | 59.10 ms |

Velocidad a 300 W (mismo artefacto y flags):

| Metrica (300 W) | Este modelo | Baseline todo-`mul1` |
|---|---:|---:|
| Decode ponderado (mediana) | 318.21 tok/s | 331.13 tok/s |
| Update p50 / p99 | 9.86 / 16.31 ms | 9.55 / 16.47 ms |
| TTFT p50 | 56.98 ms | 53.60 ms |
| Concurrencia C1 / C2 / C4 | 312.2 / 371.4 / 478.7 tok/s | 322.4 / 406.0 / 451.6 tok/s |

Mediana de decode por categoria a 210 W (tok/s): `code` 314,8; `file_edit` 354,7; `reasoning` 243,2; `math` 426,0; `summarization` 296,9; `prose` 259,0; `json` 336,2; `chat` 258,2. A 300 W: `chat` 249,6; `code` 347,4; `file_edit` 372,3; `json` 382,9; `math` 443,1; `prose` 242,9; `reasoning` 254,1; `summarization` 320,6. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GiB de pesos en disco y 8,04 GiB de cache KV paginada en una GPU de 32 GB con contexto de 262.144 tokens y drafter DFlash2 de 4 bits.
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GB (RDNA 4, `gfx1201`) es la unica verificada en la informacion proporcionada. Para otras GPU no hay datos.
- Cabe en GPU de consumo: si, en GPUs de 32 GB o superiores con soporte EXL3; no hay datos para GPUs de 24 GB o menos.
- Opciones de despliegue: exllamav3 / TensorFold HIP (RDNA 4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 297,53 tok/s de decode ponderado y 62,84 ms de TTFT p50 (prompts cortos) a 210 W; 318,21 tok/s y 56,98 ms a 300 W.
- Requisito de runtime: motor EXL3 con soporte de codebooks mixtos `mul24` (`0x00DCD12D`, 4 y 6 bits) y `mul1` (`0x83DCD12D`) por tensor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 35B MoE (A3B) | 262.144 | 0.04269 | Apache-2.0 | Hugging Face, 37 descargas |
| Qwen4-35B-A3B-EXL3-4bpw todo-`mul1` (baseline del autor) | 35B MoE (A3B) | 262.144 | 0.04551 | Apache-2.0 | Referenciado en la model card |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (A3B) | no disponible | referencia | Apache-2.0 | Hugging Face |

El baseline todo-`mul1` es mas rapido a 300 W (331,13 frente a 318,21 tok/s), mientras que este artefacto rinde mejor a 210 W (297,53 frente a 285,59 tok/s) y a mayor concurrencia (C4: 415,1 frente a 451,6 tok/s a 300 W, pero 16,1% mejor a 210 W). No se dispone de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la model card; la cuantizacion introduce una divergencia KL de 0.04269 frente a BF16 y un 7,56% de desacuerdo en top-1, lo que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 262.144 tokens con 8,04 GiB de cache KV; no hay datos sobre idiomas soportados ni sobre degradacion a contextos extremos.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, sin restricciones adicionales indicadas por el autor de la cuantizacion.
- Dependencia de runtime: requiere un motor EXL3 con codebooks mixtos `mul24` y `mul1` por tensor; no funciona en motores que solo soporten `mul1` o GGUF.
- Rendimiento dependiente de la potencia: a 300 W el modelo rinde un 3,9% menos que el baseline todo-`mul1`; el punto de operacion favorable es 210 W.
- TTFT ligeramente peor que el baseline: 62,84 ms frente a 59,10 ms (+6,3%) en prompts cortos.
- La tabla de embeddings n-gram ocupa 9,84 GiB residentes en host, lo que exige RAM suficiente en el servidor.
- Verificacion limitada: los tests de calidad se hicieron sobre 16.384 posiciones de WikiText-2 y un corpus propio `real`; no hay evaluaciones estandar publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
