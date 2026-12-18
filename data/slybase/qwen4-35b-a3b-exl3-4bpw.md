# slybase/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion EXL3 de 4,23 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. La publica el usuario slybase en Hugging Face bajo licencia Apache-2.0, con la libreria exllamav3 y un esquema mixto de codebooks (`mul24` y `mul1`) que asigna distinto numero de bits segun el rol de cada tensor.

El objetivo es reducir el peso en disco a unos 30 GiB (frente a los 31,8 GB del repositorio completo, que incluye la tabla de embeddings n-gram) manteniendo la calidad del modelo BF16 original: la divergencia KL medida frente a BF16 es de 0,04269 con un 92,44 % de acuerdo top-1 en WikiText-2. La cuantizacion preserva el patron de activacion dispersa de la arquitectura MoE.

Es relevante porque permite ejecutar un modelo MoE de 35B parametros totales (con 3B activos) en una GPU de 32 GB, dejando 8,04 GiB para cache KV paginada con contexto de 262K y un drafter DFlash2 de 4 bits. Las pruebas de velocidad se hicieron en una AMD Radeon AI PRO R9700 (RDNA 4, gfx1201) a 210 W, con 297,53 tok/s de decodificacion ponderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal GDN, atencion dispersa, vision tower, MTP head y tabla n-gram |
| Parametros totales | 35B (segun el nombre del modelo); metadatos del Hub: 10.562.625.152 parametros de pesos |
| Parametros activos | 3B (segun el nombre A3B) |
| Longitud de contexto | 262.144 tokens (configuracion de prueba) |
| Tipos de cuantizacion | EXL3 mixto: 4 bits (`mul24`), 6 bits (`mul24` y `mul1`), 4,23 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards `model-0000X-of-00003.safetensors` + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas (0-39) que combina atencion lineal GDN en 30 capas con atencion propia dispersa en 10 capas, mas un indexer, un vision tower, una cabeza MTP y una tabla de embeddings n-gram. La cuantizacion asigna codebooks por rol: los expertos enrutados de las capas 2-38 usan `mul24` a 4 bits (28.416 tensores) para decodificacion MoE rapida con WMMA `i8a8`; las capas 0, 1 y 39, los expertos compartidos, la atencion lineal, la atencion dispersa, el indexer, `lm_head`, el vision tower y la MTP head usan 6 bits con `mul1` o `mul24` segun el caso. La tabla n-gram se cuantiza a 4 bits (`K=4`) y ocupa 9,84 GiB en host.

La cuantizacion se construyo con exllamav3 v1.7.4 y una extension de codebook mixto, calibrada con un dataset propio de 384x2048 (96 filas usadas). No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). La innovacion destacable es el uso de anchos de bit uniformes en atencion dispersa para habilitar prefill disperso fusionado (`canFuseSparse`) y la asignacion de 6 bits en las capas criticas de entrada y salida para proteger la calidad.

## Capacidades

- Generacion de texto en dominios como codigo, matematicas, razonamiento y prosa (categorias medidas en el benchmark del autor).
- Razonamiento y matematicas: categorias `reasoning` y `math` evaluadas con medianas de 243,2 y 426,0 tok/s.
- Codigo y edicion de ficheros: categorias `code` (314,8 tok/s) y `file_edit` (354,7 tok/s).
- Vision: incluye vision tower de 6 bits verificado con embeddings finitos (0 NaN/Inf).
- MTP head (multi-token prediction) de 4 bits para decodificacion especulativa.
- Tabla de embeddings n-gram de 4 bits (`ngram_embedding.safetensors`) para modelado de n-gramas.
- Atencion dispersa con prefill fusionado (`canFuseSparse`) y contexto de hasta 262.144 tokens.
- Soporte de concurrencia: probado con 8 peticiones concurrentes de 2.331 tokens (4x paralelo) con HTTP 200 y 0 fallos de GPU.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo mantiene 314,8 tok/s en la categoria `code` y 354,7 tok/s en `file_edit`, con contexto de 262K para repositorios grandes; adecuado para autocompletado y edicion de ficheros en pipelines de CI/CD.
- Razonamiento multi-paso con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos en tareas de analisis, y la categoria `reasoning` rinde 243,2 tok/s en decodificacion.
- Matematicas y resolucion de problemas: la categoria `math` alcanza 426,0 tok/s, lo que la hace viable para generacion de soluciones paso a paso en entornos interactivos.
- Atencion al cliente automatizada: las pruebas de concurrencia (C4 con 415,1 tok/s agregados y 136,3 tok/s por peticion) demuestran que soporta varias conversaciones simultaneas con cache KV paginada.
- Resumen de documentos extensos: la categoria `summarization` rinde 296,9 tok/s y el contexto de 262K permite resumir documentos muy largos sin truncar.
- Generacion de JSON estructurado: la categoria `json` alcanza 336,2 tok/s, adecuada para extraccion de datos y respuestas estructuradas en APIs.
- Despliegue en GPU de consumo: con 4,23 bpw y ~30 GiB en disco, cabe en una GPU de 32 GB (probado en AMD Radeon AI PRO R9700) dejando 8,04 GiB para cache KV.
- Vision: el vision tower de 6 bits permite tareas de comprension de imagen, aunque no se detallan benchmarks especificos.

## Benchmarks y rendimiento

Calidad (divergencia KL frente a BF16, 8x2048 = 16.384 posiciones de WikiText-2, TensorFold `--policy exl3_int8=on,hc_i8=on,head_screen=on`):

| Metrica | Este modelo (mul24+mul1) | Baseline 4-bpw all-mul1 |
|---|---|---|
| KL Divergence | 0,04269 | 0,04551 |
| Top-1 agreement | 92,44 % | 92,65 % |
| \|dlogprob top-128\| mediana | 0,3307 | no disponible |
| \|dlogprob top-128\| max | 10,533 | 11,606 |

Velocidad (BetterBench v26.12.2.2, corpus `real`, AMD Radeon AI PRO R9700 32 GB, RDNA 4 gfx1201, 210 W, TensorFold + DFlash2 4-bit drafter, `--context 262144 --parallel 4`):

| Metrica | Este modelo | Baseline all-mul1 | Variacion |
|---|---|---|---|
| Decode ponderado (mediana) | 297,53 tok/s | 285,59 tok/s | +4,18 % |
| Concurrencia C1 | 272,7 tok/s | no disponible | +3,8 % |
| Concurrencia C2 | 362,3 tok/s | no disponible | +5,1 % |
| Concurrencia C4 | 415,1 tok/s | no disponible | +16,1 % |
| Latencia update p50 | 10,35 ms | no disponible | -2,1 % |
| Latencia update p99 | 18,07 ms | no disponible | -3,3 % |
| Wall time suite 116 peticiones | 8m 07s | 8m 46s | -7,4 % |
| TTFT p50 (prompts cortos) | 62,84 ms | 59,10 ms | +6,3 % |

Medianas por categoria en un solo flujo (tok/s): `code` 314,8; `file_edit` 354,7; `reasoning` 243,2; `math` 426,0; `summarization` 296,9; `prose` 259,0; `json` 336,2; `chat` 258,2 (-3,2 % frente al baseline). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~30 GiB de pesos en disco; en una GPU de 32 GB quedan 8,04 GiB para cache KV paginada con contexto de 262K y drafter DFlash2 de 4 bits.
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GB (RDNA 4, gfx1201), unica GPU con la que se han publicado pruebas.
- GPU de consumo: cabe en GPUs de 32 GB; no hay datos sobre GPUs de 24 GB o inferiores.
- Opciones de despliegue: exllamav3 (requerido, con soporte de codebooks mixtos `mul24`/`mul1`), TensorFold HIP en RDNA 4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 297,53 tok/s de decode ponderado (mediana); TTFT p50 de 62,84 ms en prompts cortos; latencia de update p50 10,35 ms y p99 18,07 ms.
- Requisito critico: motor de inferencia EXL3 que soporte codebooks mixtos `mul24` (0x00DCD12D, 4 y 6 bits) y `mul1` (0x83DCD12D) por tensor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 35B totales / 3B activos | 262.144 | 0,04269 | Apache-2.0 | Hugging Face (slybase) |
| Qwen4-35B-A3B-EXL3 4-bpw all-mul1 | 35B totales / 3B activos | 262.144 | 0,04551 | Apache-2.0 | Hugging Face (baseline del autor) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | referencia | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un motor EXL3 especifico con soporte de codebooks mixtos `mul24`/`mul1`; no funciona en motores de inferencia genericos ni en GGUF.
- La calidad se evaluo solo con divergencia KL en WikiText-2 (16.384 posiciones); no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- El acuerdo top-1 (92,44 %) es ligeramente inferior al del baseline all-mul1 (92,65 %), aunque la KL es menor.
- El TTFT en prompts cortos empeora un 6,3 % (62,84 ms frente a 59,10 ms).
- El rendimiento se midio unicamente en una AMD Radeon AI PRO R9700 a 210 W; no hay datos en NVIDIA ni en otras GPUs.
- La tabla de embeddings n-gram ocupa 9,84 GiB en host, lo que exige RAM adicional fuera de la VRAM.
- Las pruebas de velocidad se hicieron con un drafter DFlash2 de 4 bits; el rendimiento sin drafter no esta documentado.
- La licencia Apache-2.0 se hereda del modelo base; no hay restricciones adicionales conocidas.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponible en la informacion proporcionada.
- El modelo base es Qwen4-35B-A3B; las limitaciones de ese modelo (sesgos, alucinacion, idiomas) aplican, pero no se detallan aqui.

## Enlaces

- Hugging Face: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
