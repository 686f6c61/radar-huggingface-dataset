# shardiolabs/GLM-5.4-GGUF

## Resumen

GLM-5.4-GGUF es una colección de cuantizaciones en formato GGUF del modelo GLM-5.4 de zai-org, publicada por Shardio Labs y orientada a la inferencia en una sola GPU con llama.cpp. El modelo base es un transformer MoE de 754.000 millones de parámetros totales y 78 capas físicas, con un núcleo recursivo: las capas intermedias `blk.26..53` se ejecutan dos veces por token, lo que da lugar a 106 pasadas de atención y 103 pasadas MoE enrutadas. Incorpora atención dispersa DSA con IndexShare y predicción multi-token (MTP) en una capa 78 dedicada.

La relevancia del repositorio radica en el diseño de cuantización "loop-aware": como el núcleo repetido concentra el 54% de las pasadas MoE, la cuantización aplica políticas específicas para proteger esas capas críticas y evitar el deterioro acumulado de dos pasadas. Se ofrecen dos checkpoints principales —LoopAware-IQ2 (199,87 GiB, 2,3095 BPW) y Compact-IQ1M (162,51 GiB, 1,8778 BPW)— junto con matrices de importancia (imatrix) y borradores MTP independientes para decodificación especulativa.

El rango de despliegue abarca desde GPUs discretas de 16 GiB con offload a NVMe hasta una NVIDIA GB10 de 128 GiB, con un rendimiento medido de 2,58–4,87 token/s en generación según el tier de hardware. La licencia MIT facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa DSA (IndexShare) y capas recursivas: 78 capas fisicas, `blk.26..53` repetidas 2x (106 pasadas de atencion, 103 pasadas MoE enrutadas por token) |
| Parametros totales | 743.377.032.194 (~754B segun la model card; ~31B activos por token con 824 expertos enrutados) |
| Parametros activos | ~31B por token (103 pasadas MoE x 8 expertos activos = 824 enrutamientos por token) |
| Longitud de contexto | No especificada como limite maximo; se han validado pruebas con cache de prefijo de 8k y aguja de 19,4k; configuraciones de serving con KV de 2x32k |
| Tipos de cuantizacion | LoopAware-IQ2 (mixta, cero IQ1_S), Compact-IQ1M (mixta, IQ1_S solo en proyecciones gate/up externas no recursivas), Q8_0 (master), Q6_K, IQ2_S, IQ2_XS, IQ1_M, IQ4_XS, Q3_K_S, F32 (tensores sensibles) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo; 403,9 GB totales en 19 shards por checkpoint) |

## Arquitectura y entrenamiento

GLM-5.4 se basa en un transformer MoE con atención dispersa DSA e IndexShare. La peculiaridad estructural es la recursividad: el modelo tiene 78 capas físicas, pero las capas `blk.26..53` (28 capas) se ejecutan dos veces por token, de modo que representan el 37% de los pesos enrutados físicos pero el 54% de las pasadas MoE durante la inferencia. La capa 78 añade un módulo MTP (Multi-Token Prediction) que actúa como borrador especulativo independiente. Con 824 expertos enrutados por token, el tráfico de pesos por token es 3,6 veces superior al de DeepSeek-V4.1, lo que convierte la inferencia en un proceso fuertemente limitado por ancho de banda de memoria.

Shardio Labs no entrena el modelo: el repo son cuantizaciones y borradores MTP derivados del checkpoint `zai-org/GLM-5.4`. El proceso de cuantización incluye una matriz de importancia de dos pasadas recolectada sobre el master GGUF en Q8_0 (32 chunks, 65.536 tokens, mezcla de WikiText, UltraChat, GSM8K, Tools y Code; cobertura del 99,995% de los expertos enrutados; PPL del master Q8_0 = 2,2861 ± 0,0207). Se preservan en F32 todas las normas, routers, sesgos de corrección, puertas de bucle y los 21 tensores `indexer.proj.weight` de DSA (15,75 MiB en total). El objetivo de esta política es que el error de cuantización no se componga en las dos visitas a las capas recursivas.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (`thinking_on` y `thinking_off` con `always_on`).
- Tool calling y function calling con respuestas JSON válidas (probado en el conjunto Tools-30 con 29/30 y 30/30 de aciertos según el checkpoint).
- Salidas estructuradas con JSON schema.
- Razonamiento matemático (GSM8K-50: 50/50 con LoopAware-IQ2).
- Agentes de código con múltiples pasos (5/5 en sondas extendidas de coding-agent).
- Caché de prefijo (8k) con reutilización del 99,78% y aceleración de TTFT de 68,8x–131,8x.
- Recuperación en contexto largo (prueba de aguja en 19,4k tokens superada).
- Decodificación especulativa mediante los borradores MTP independientes (`mtp-GLM-5.4-Q3_K_S.gguf` y `mtp-GLM-5.4-IQ4_XS.gguf`), con una tasa de aceptación del 80,2%–97,9% a k=1.
- Modelo solo texto: la capacidad multimodal no está en este repo (se ofrece en el checkpoint MXFP4-FP8).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo gestiona conversaciones multi-turno con reutilización de caché de prefijo del 99,78% y contexto validado de hasta 8k en prefijo y 19,4k en recuperación, lo que reduce el coste de TTFT en entornos de producción con historial extenso.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y JSON schema, junto con la tasa de éxito del 100% en Tools-30 con Compact-IQ1M, permite integrarlo en agentes que consultan APIs y editan repositorios.
- Razonamiento matemático asistido: con 50/50 en GSM8K-50 en modo temperature=0, es utilizable para resolución de problemas de aritmética y lógica de forma determinista.
- Asistente de coding-agent multi-paso: las cinco sondas extendidas de agente superadas confirman la capacidad de encadenar herramientas y acciones en tareas de desarrollo.
- Despliegue en estaciones de trabajo con GPU de 16–32 GiB: la cuantización Compact-IQ1M (162,51 GiB, 1,8778 BPW) con offload a NVMe O_DIRECT permite servir el modelo en hardware de gama media a 2,65–4,00 token/s.
- Inferencia en un nodo GB10 de 128 GiB: el despliegue unificado en memoria con O_DIRECT alcanza 3,04–4,87 token/s según la longitud del contexto, adecuado para prototipado o entornos con presupuesto de memoria reducido.
- Decodificación especulativa acelerada: con un borrador MTP Q3_K_S (5,27 GiB) y una tasa de aceptación del 80–98%, se obtienen 5,70–6,45 token/s en hosts con 48 GiB + RAM.
- Evaluación de un modelo de 754B cuantizado a 2 bits: útil para investigación sobre cuantización con arquitecturas recursivas y aten ción dispersa.

## Benchmarks y rendimiento

| Metrica | Q8_0 Master | LoopAware-IQ2 (199,9 GiB) | Compact-IQ1M (162,5 GiB) |
|---|---:|---:|---:|
| PPL de calibracion (8 chunks, n_ctx=2048) | 2,0381 | 3,6495 ± 0,0780 | 4,8657 ± 0,1126 |
| GSM8K-50 (temperature=0) | no disponible | 50/50 (100%) | no disponible |
| Tools-30 (temperature=0) | no disponible | 29/30 (96,7%) | 30/30 (100%) |
| Contrato de serving (6 pruebas) | no disponible | 6/6 PASS | 6/6 PASS |
| Sondas extendidas de coding-agent | no disponible | 5/5 PASS | 5/5 PASS |

Rendimiento medido en llama.cpp (PR #35707 + parche de sparse-gather Q8_0 KV de Shardio Labs):

| Tier de hardware | Checkpoint | Modo | VRAM pico | Tok/s (C1 caliente) | Tok/s (pico / C2) |
|---|---|---:|---:|---:|---:|
| 16 GiB discreta | Compact-IQ1M | NVMe O_DIRECT (512 MiB LRU, 1x16k Q4_0) | 15,14 GiB | 2,65 | 2,72 |
| 24 GiB discreta | Compact-IQ1M | NVMe O_DIRECT (7,5 GiB LRU, 1x32k Q8_0) | 23,63 GiB | 3,35 | 3,41 |
| 32 GiB discreta | Compact-IQ1M | NVMe O_DIRECT (15 GiB LRU, 1x32k Q8_0) | 30,95 GiB | 4,00 | 4,12 |
| 48 GiB discreta | LoopAware-IQ2 | NVMe O_DIRECT (20,5 GiB LRU, 2x32k Q8_0) | 44,18 GiB | 2,58-2,91 (3,35 1-slot) | 2,93 C2 agg |
| 48 GiB + RAM + MTP k=1 | LoopAware-IQ2 + mtp-Q3_K_S | Host RAM L2 (16 GiB GPU LRU, cpu-share 1.0) | 42,66 GiB | 5,70 (80-98% acc) | 6,45 pico |
| 48 GiB + RAM | Compact-IQ1M | Host RAM L2 (31 GiB GPU LRU) | 46,59 GiB | 6,67 | 7,44 pico |
| 1x NVIDIA GB10 (128 GiB) | Compact-IQ1M | Unified O_DIRECT (86 GiB LRU, 2x32k Q8_0) | 113-117 GiB | 3,94-4,87 (0,5k-24k) | 5,28 C2 agg |
| 1x NVIDIA GB10 (128 GiB) | LoopAware-IQ2 | Unified O_DIRECT (80 GiB LRU, 2x32k Q8_0) | 113,09 GiB | 3,04 | 3,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del checkpoint. Compact-IQ1M necesita entre 15,14 GiB (con LRU de 512 MiB) y 46,59 GiB (con LRU de 31 GiB); LoopAware-IQ2, entre 42,66 GiB y 44,18 GiB en modo discreto con offload, y 113,09 GiB en GB10 unificado.
- GPU recomendadas: NVIDIA GB10 (128 GiB) para el despliegue unificado con LoopAware-IQ2 o Compact-IQ1M; GPUs discretas de 48 GiB o más para LoopAware-IQ2; GPUs de 16, 24 y 32 GiB para Compact-IQ1M con offload a NVMe O_DIRECT.
- Cabe en GPU consumer: sí, en GPUs de 16–48 GiB con almacenamiento NVMe rápido. En GPUs de 16 GiB el rendimiento cae a 2,65 token/s, lo que limita su uso a entornos offline o pruebas.
- Opciones de despliegue: llama.cpp (requiere PR #35707 y el parche de sparse-gather Q8_0 KV de Shardio Labs hasta que se fusione el PR); para despliegue multimodal con MTP nativo en vLLM y SGLang se enlaza el checkpoint MXFP4-FP8 (384,20 GiB). Ollama y TGI no están mencionados en la documentación.
- Latencia y throughput estimados: 2,65–6,67 token/s en generación según configuración; reutilización de caché del 99,78%; aceleración de TTFT de 68,8x–131,8x con caché de prefijo de 8k.
- RAM anónima adicional: hasta ~0,9 GiB en los modos NVMe.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|---|
| GLM-5.4-GGUF (este repo) | 754B | ~31B | validado hasta 19,4k | MIT | GGUF | 199,9 GiB / 162,5 GiB |
| zai-org/GLM-5.4 (base) | 754B | ~31B | no disponible | no disponible | safetensors | modelo completo |
| shardiolabs/GLM-5.4-MXFP4-FP8 | misma arquitectura | ~31B | no disponible | no disponible | MXFP4-FP8 | 384,20 GiB, solo vLLM/SGLang |
| DeepSeek-V4.1 (mencionado) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los comparables directos del repo son el modelo base y la versión MXFP4-FP8, pensada para despliegue multi-GPU con multimodalidad y MTP nativo. La cifra de 3,6x más de expertos enrutados por token respecto a DeepSeek-V4.1 aparece en la documentación, pero no se ofrecen especificaciones detalladas de ese modelo en la información disponible.

## Limitaciones y advertencias

- Requiere una versión específica de llama.cpp (PR #35707, commit `24cc58d7fc4d`) más un parche de sparse-gather Q8_0 KV de Shardio Labs; sin ellos no se recomienda producción.
- Modelo solo texto: las capacidades multimodales del modelo base no están disponibles en este repo.
- El checkpoint Compact-IQ1M degrada notablemente la perplejidad (4,8657 frente a 2,0381 del Q8_0 master) y usa IQ1_S en algunas proyecciones externas, lo que puede afectar tareas que dependan de proyecciones gate/up no recursivas.
- Con 824 expertos enrutados por token, el rendimiento es fuertemente limitado por ancho de banda; en GPUs de 16 GiB se obtienen 2,65 token/s, insuficiente para aplicaciones interactivas.
- Risk de alucinación y sesgos: no hay evaluación de sesgos ni datos de seguridad disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no hay datos de cobertura multilingüe.
- Los borradores MTP exigen configurar `k=1` con el `mtp-Q3_K_S` o `mtp-IQ4_XS`; la tasa de aceptación (80,2–97,9%) es dependiente del hardware y la longitud de contexto.
- Licencia MIT sobre el repo de cuantizaciones; la licencia del modelo base `zai-org/GLM-5.4` no se especifica en la información disponible y podría imponer condiciones adicionales.
- La cuantización a IQ2/IQ1M está pensada para hosts con memoria limitada; no sustituye a los pesos originales en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Checkpoint multimodal/MTP nativo: https://huggingface.co/shardiolabs/GLM-5.4-MXFP4-FP8
- llama.cpp PR #35707: no disponible enlace directo en la información proporcionada (commit `24cc58d7fc4d`)
