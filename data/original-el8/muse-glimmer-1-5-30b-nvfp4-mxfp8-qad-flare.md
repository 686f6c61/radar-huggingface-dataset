# original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE es un paquete de pesos cuantizados y kernels CUDA precompilados para el runtime de inferencia nativo Flare, derivado del checkpoint original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD (revision b65c2b7376), a su vez cuantizado y recuperado mediante QAD desde meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario original-el8 y esta orientado a despliegue en hardware Blackwell de NVIDIA: DGX Spark GB10 (sm_121) y RTX PRO 6000 / RTX 5090 GB202 (sm_120).

El modelo resuelve la necesidad de servir un modelo multimodal de 30B con cuantizacion mixta NVFP4/MXFP8 a alta concurrencia (hasta 16 peticiones y chunks de prefill de 8.192 tokens) usando grafos CUDA capturados, decodificacion especulativa DFlash-2 de 5 capas y una torre de vision de 50 capas. Su relevancia radica en que ofrece rendimientos medidos en hardware consumer y de estacion de trabajo Blackwell, con pesos empaquetados de 23,36-25,39 GiB.

Es importante senalar que este repositorio no es un checkpoint estandar: solo puede cargarse con flare-inference >= 0.8.0 y no es compatible con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration: 52 capas de decoder (39 con sliding window de 2048 + 13 globales NoPE) y torre de vision de 50 capas; pipeline image-text-to-text |
| Parametros totales | 30B nominales segun nombre; cifra exacta no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (KV cache paginado global + KV circular de sliding window) |
| Tipos de cuantizacion | Decoder MLP: W4A4 NVFP4 con SwiGLU fusionado; atencion: W8A8 MXFP8; KV cache FP8 calibrado por capa; embeddings NVFP4; lm_head FP8 por tensor; torre de vision: MXFP8 en mlp.fc1 y W4A16 NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios Flare con kernels CUDA compilados y grafos de ejecucion CUDA capturados (25,39 GiB en gb10, 60 archivos, shard maximo de 1,35 GB; 23,36 GiB logicos en gb202) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal autorregresivo con 52 capas de decoder: 39 capas con atencion de ventana deslizante de 2.048 tokens y 13 capas globales sin positional encoding (NoPE), mas una torre de vision separable de 50 capas. El decoder combina MLP en W4A4 NVFP4 con proyeccion down de SwiGLU fusionada y atencion nativa W8A8 MXFP8 con Q/K RMSNorm fusionado en un solo kernel, RoPE NeoX y scatter de KV cache. El vocabulario del lm_head es de 202.048 tokens en FP8 por tensor.

El entrenamiento del modelo base (meta-models/Muse-Glimmer-1.5-30B) no se detalla en la informacion disponible: no se indican numero de tokens, composicion del dataset ni uso de RLHF o DPO. Lo que si documenta el paquete es el proceso de cuantizacion: cuantizacion a NVFP4/MXFP8 con recuperacion QAD sobre revision b65c2b7376, y la integracion de un asistente de borrador especulativo DFlash-2 de 5 capas (hasta 7 tokens de borrador, anchuras 1 y 8) con draft head en NVFP4 cuantizado por MSE y proyecciones de convolucion agrupada replicadas en NVFP4.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text con torre de vision de 50 capas.
- Razonamiento multi-paso y tareas largas: contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa DFlash-2 para reducir latencia de decodificacion.
- Soporte de concurrencia alta: hasta 16 peticiones simultaneas con chunks de prefill de 8.192 tokens.
- Muestreo con contrato fijo de referencia: temperature 1.0, top_p 0.95, top_k 64.
- Ejecucion con grafos CUDA capturados y kernels fusionados (RMSNorm, RoPE, scatter KV).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Thinking mode, audio u otras modalidades: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1.048.576 tokens permite introducir libros completos, expedientes o informes con figuras en una sola pasada; la torre de vision procesa las imagenes y las capas globales NoPE mantienen coherencia a largo alcance.
- Atencion al cliente multimodal en produccion: hasta 16 peticiones concurrentes con chunks de prefill de 8.192 tokens y KV cache FP8 calibrado permiten sostener conversaciones multi-turno con capturas o fotos adjuntas en un solo DGX Spark o una RTX PRO 6000.
- Generacion asistida en entornos de escritorio Blackwell: con 23,36 GiB logicos en gb202 cabe en una RTX 5090 (24 GB) o RTX PRO 6000, adecuado para asistentes de codigo o redaccion locales sin enviar datos a la nube.
- Verificacion de recuperacion de informacion a gran escala (needle-in-a-haystack): los benchmarks Needle Checksum (500/500 al 100% en gb202 a C8 y en gb10 TP=2 a C8) lo respaldan para pipelines de validacion de RAG y auditoria de contexto largo.
- Evaluacion interactiva de alto throughput: con 1.497,9 tok/s agregados a C16 en RTX PRO 6000 Blackwell y 692,0 tok/s a C8 en dos DGX Spark, sirve para laboratorios que necesitan servir cargas de evaluacion o generacion sintetica.
- Despliegue en cluster reducido sobre RoCE: la revision gb10 soporta TP=2 entre dos DGX Spark con RoCE de doble canal a 200 Gb/s, util para equipos que ya disponen de Spark y necesitan mas throughput (62,7 tok/s a C1 frente a 37,7 tok/s en TP=1).
- Prototipado de agentes con decodificacion especulativa: el asistente DFlash-2 de 5 capas reduce la latencia por token en tareas iterativas de generacion, aunque la ausencia de datos sobre tool calling obliga a validar esa integracion antes de produccion.

## Benchmarks y rendimiento

Medidos con flare-inference 0.8.0-1 y Astrolabe v0.1.5 bajo el muestreo fijado (T=1.0, top_p=0.95, top_k=64).

NVIDIA RTX PRO 6000 Blackwell Max-Q (gb202, TP=1, perfil Standard):

| Metrica | Resultado |
|---|---|
| Cold Prefill 4K / 8K / 16K / 32K / 64K | 10.217 / 10.461 / 10.523 / 9.671 / 8.102 tok/s |
| Decode C1 / C2 / C4 (media 4 dominios) | 192,3 / 349,1 / 660,1 tok/s (ITL p95: 16,3 / 17,8 / 19,7 ms) |
| Decode C8 / C16 (media 4 dominios) | 1.041,5 / 1.497,9 tok/s (131,5 / 96,7 tok/s por peticion) |
| Hotel Lights (30 ejecuciones a C16) | 30/30 (100,0%) a 1.565,5 tok/s agregados |
| Needle Checksum (500 ejecuciones a C8) | 500/500 (100,0%) a 1.963,1 tok/s agregados |

NVIDIA DGX Spark GB10 (gb10, TP=1 y TP=2 sobre RoCE 200 Gb/s, perfil Quick):

| Metrica | Spark TP=1 | Spark TP=2 |
|---|---:|---:|
| Cold Prefill 1K / 2K / 4K / 8K | 1.330 / 1.919 / 2.592 / 2.322 tok/s | 1.837 / 2.358 / 2.935 / 3.385 tok/s |
| Decode C1 medio (ITL p95) | 37,7 tok/s (89,8 ms) | 62,7 tok/s (49,2 ms) |
| Decode C2 medio (ITL p95) | 106,7 tok/s (91,7 ms) | 171,0 tok/s (51,9 ms) |
| Decode C4 medio (ITL p95) | 191,9 tok/s (97,6 ms) | 341,0 tok/s (57,0 ms) |
| Decode C8 medio (por peticion) | 329,7 tok/s (38,1/req) | 537,4 tok/s (62,1/req) |
| Needle Checksum (500 ejecuciones a C8) | no disponible | 500/500 (100,0%) a 692,0 tok/s agregados |
| Hotel Lights (30 ejecuciones a C8) | no disponible | 28/30 (93,3%, IC 95% 78,7-98,2%) a 440,3 tok/s agregados |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: 23,36 GiB logicos en gb202 y 25,39 GiB en gb10 (paquete de 60 archivos, shard maximo de 1,35 GB). En gb202 unos 20,50 GB de shards LCM se remapean via flare.locations a la revision gb10 y solo ~4,6 GB son locales.
- GPU compatibles: NVIDIA RTX PRO 6000 Blackwell, RTX 5090 (sm_120, revision gb202) y NVIDIA DGX Spark GB10 (sm_121, revision gb10). Otras GPUs no estan soportadas por estos kernels.
- Cabe en GPU consumer: si, en RTX 5090 (24 GB) con la revision gb202, y en DGX Spark unificado con gestion de memoria por defecto unified_dedicated, que selecciona 8 de los 16 slots concurrentes automaticamente.
- Opciones de despliegue: exclusivamente flare-inference >= 0.8.0 (comandos flare run con --revision gb202 o gb10, --tensor-parallel 1 o 2 y --hosts para el clúster). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: segun las tablas de benchmarks anteriores; en gb202 se alcanzan 1.497,9 tok/s agregados a C16 con ITL p95 de 19,7 ms a C4. En Spark TP=1 el ITL p95 a C1 es de 89,8 ms (37,7 tok/s).

## Comparativa con modelos similares

No hay datos en la informacion disponible sobre modelos comparables de la misma categoria con cuantizacion NVFP4/MXFP8 y runtime propietario. Se ofrecen como referencia los artefactos de la misma cadena:

| Modelo | Naturaleza | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE (este) | Pesos + kernels CUDA y grafos para Flare (gb10, gb202) | 1.048.576 tokens | Apache 2.0 | Hugging Face, descargas 0 y likes 0 en la fecha de consulta |
| original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD | Checkpoint cuantizado QAD del que deriva este paquete | no disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base upstream | no disponible | Apache 2.0 (segun herencia declarada) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | Asistente de borrador DFlash-2 de 5 capas | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad muy restringida: el paquete no se carga en Transformers, vLLM, SGLang ni llama.cpp; requiere flare-inference >= 0.8.0 y GPU Blackwell (sm_120 / sm_121). Cualquier otro hardware o runtime lo invalida.
- Restriccion efectiva de hardware: aunque la licencia es Apache 2.0 y permite uso comercial, los kernels compilados y los grafos CUDA capturados ligan el despliegue a DGX Spark GB10 o a RTX PRO 6000 / RTX 5090.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; no hay validacion independiente por parte de la comunidad.
- Ausencia de datos de entrenamiento: no se documentan tokens, composicion del dataset ni alineamiento (RLHF/DPO) del modelo base, lo que impide evaluar sesgos conocidos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; no hay benchmarks academicos publicados.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue especifico.
- Contrato de muestreo fijo: los resultados publicados usan temperature 1.0, top_p 0.95 y top_k 64; otros ajustes no han sido validados.
- Concurrencia en Spark: con la gestion de memoria unified_dedicated por defecto solo se usan 8 de los 16 slots concurrentes, por lo que el throughput real sera inferior al capturado en el core.
- Hotel Lights en Spark TP=2: 28/30 (93,3%, IC 95% 78,7-98,2%), no un 100%, a diferencia de gb202.
- Fechas del repositorio: creado y actualizado el 2026-12-29, con un unico dia de vida; calidad de mantenimiento desconocida.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE
- Checkpoint base: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime Flare: https://github.com/local-inference-lab/flare
