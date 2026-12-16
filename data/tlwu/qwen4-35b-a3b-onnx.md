# tlwu/Qwen4-35B-A3B-ONNX

## Resumen

`tlwu/Qwen4-35B-A3B-ONNX` es una coleccion de paquetes cuantizados en formato ONNX Runtime GenAI (`model.type = "qwen4_graph"`) del modelo Qwen4-35B-A3B, publicados por el usuario tlwu. El repositorio empaqueta el modelo base `Qwen/Qwen4-35B-A3B` junto con el modulo de decodificacion especulativa por difusion de bloques DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`), orientado a GPUs NVIDIA CUDA y con capacidad de contexto de 256K.

La propuesta no es un modelo nuevo, sino una distribucion optimizada para inferencia local: cada paquete combina cuantizacion del MoE (INT4 QMoE, NVFP4, GGUF UD-Q4_K_XL o CPTC_INT8 en distintos bitwidths), cache KV en INT8 y embeddings PLE cuantizados, con kernels especificos para SM80 y SM120. El objetivo es ejecutar un modelo MoE de gran tamano en GPUs de consumo (RTX 5090 de 32 GB y RTX 4090 de 24 GB) sin offload a CPU.

Es relevante porque demuestra la viabilidad de servir un MoE de ~35B parametros totales con 256K de contexto en hardware consumer, con throughput de decodificacion entre 400 y 527 tokens por segundo en RTX 5090 y metricas de calidad cuantificadas frente al modelo BF16 (KLD, Top-1 Match, MMLU-Pro y LiveCodeBench v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion GDN (gated delta net) y QSA, runtime `qwen4_graph` de ONNX Runtime GenAI; decodificacion especulativa DFlash2 por difusion de bloques |
| Parametros totales | no disponible (el nombre del modelo sugiere 35B-A3B, dato no verificado en la informacion proporcionada) |
| Parametros activos | no disponible (el nombre del modelo sugiere A3B, dato no verificado) |
| Longitud de contexto | 256K (capacidad configurada, `num_blocks = 1028`) |
| Tipos de cuantizacion | INT4 QMoE, NVFP4, GGUF UD-Q4_K_XL, CPTC_INT8 (4.1, 3.6, 3.1 y 2.6 bpw) y CPTC_INT8_VAR por experto; cache KV INT8; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_int8kv.onnx`, `dflash2.onnx`, `embedding.onnx`, `model.onnx.data`, `dflash2.onnx.data`, `embedding.onnx.data`, `ple_iq4_nl.data` / `ple_q8_0.data`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora atencion GDN (gated delta net) con fusion de `alpha + beta` en BF16 y proyecciones QSA (`index_qk_proj`) en BF16. Sobre esa base, los paquetes ONNX anaden DFlash2, un esquema de decodificacion especulativa por difusion de bloques con taps auxiliares `HyperConnectionPreMix` causales y un `lm_head` INT4 dedicado para SM80. El runtime fusiona el grafo completo en `qwen4_graph` y aplica kernels SM120 (`gated_delta_net_bf16_precision = "bf16"`, `hyper_connection_hc8 = "1"`, `router_gate_up_shexp_q8 = "1"`, `small_m_cluster_gemv = "1"`, `prefill.max_chunk = 4096`).

La cuantizacion es calibrada por canal para la cache KV (INT8) y por experto en las variantes CPTC_INT8_VAR (141 expertos). El repositorio incluye datos externos normalizados para cada componente y perfiles de ejecucion especificos para GPU de 24 GB (`consumer-gpu-24gb`, con `expert-profile.bin` balanceado por capas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa DFlash2 (greedy y muestreo sin perdida via GenAI Engine API).
- Razonamiento con modo thinking activable (`thinking = on`, `reasoning_effort = 'xhigh'` en las evaluaciones publicadas).
- Generacion de codigo, evaluada en LiveCodeBench v6 sobre ventana de 256K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking y el contexto de 256K lo permiten tecnicamente.
- Ejecucion 100% en GPU con cero offload de MoE en RTX 5090 32 GB, y ejecucion con zero-offload mas streaming de KV en RTX 4090 24 GB.

## Casos de uso

- Asistencia de programacion en local: el paquete `qmoe_int4_dflash2` obtiene 78,29% en LiveCodeBench v6 con 256K de contexto y 526 tokens por segundo en RTX 5090, lo que permite autocompletado y generacion de parches en un flujo de desarrollo sin depender de la nube.
- Analisis de repositorios completos: la ventana de 256K y el rendimiento estable de 231 a 257 tokens por segundo entre 1K y 100K de contexto en RTX 4090 permiten razonar sobre codebases extensos en una sola pasada.
- Razonamiento de largo alcance con modo thinking: el perfil `reasoning_effort = 'xhigh'` y la decodificacion especulativa sin perdida hacen viable ejecutar tareas de analisis complejo con presupuesto de tokens alto en una GPU consumer.
- Despliegue en estaciones de trabajo con RTX 4090: el perfil `consumer-gpu-24gb` de `cptc_3.6bpw_dflash2` usa 21,63 GiB de VRAM pico y 14,83 GiB de RSS, adecuado para entornos Windows 11 con 32 GB de RAM.
- Servicio de inferencia con ONNX Runtime GenAI: la integracion nativa con la GenAI Engine API permite exponer el modelo como endpoint con cache KV INT8 y cuantizacion calibrada, manteniendo KLD de 0,0225 a 0,0366 frente a BF16 en los paquetes de mayor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece diez paquetes con metricas uniformes (KLD, Top-1 Match, MMLU-Pro 200, LiveCodeBench v6, throughput y TTFT), util para seleccionar el compromiso tamano-calidad adecuado a cada GPU.
- Investigacion en decodificacion especulativa: DFlash2 con taps `HyperConnectionPreMix` y `lm_head` INT4 sirve como banco de pruebas para estudiar difusion de bloques en modelos MoE.

## Benchmarks y rendimiento

Resultados en RTX 5090 32 GB, SPEED-Bench v1.1 (`8/8` celdas, `c = 1`, capacidad 256K, greedy), medidos con ONNX Runtime (`tlwu/cptc-per-expert-bitwidth` @ `c9075b211c`) y ONNX Runtime GenAI (`tlwu/qwen4_35b_bench` @ `7c74fefb`):

| Paquete | Tamano total | KLD vs BF16 | Top-1 Match | MMLU-Pro 200 | LiveCodeBench v6 | Decode TPS (8K) | TTFT (8K) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `qmoe_int4_dflash2` | 31,88 GiB | 0,0366 | 92,97% | 90,50% (181/200) | 78,29% (137/175) | 526,37 | 0,364 s |
| `qmoe_nvfp4_dflash2` | 31,88 GiB | 0,0541 | 91,21% | 89,50% (179/200) | 77,14% (135/175) | 527,32 | 0,346 s |
| `UD_Q4_K_XL_dflash2` | 43,98 GiB | 0,0225 | 94,41% | 90,50% (181/200) | 77,71% (136/175) | 457,49 | 0,532 s |
| `cptc_4.1bpw_dflash2` | 28,54 GiB | 0,0325 | 93,82% | 86,50% (173/200) | 78,29% (137/175) | 403,88 | 0,568 s |
| `cptc_3.6bpw_dflash2` | 26,53 GiB | 0,0525 | 90,97% | 88,50% (177/200) | 76,57% (134/175) | 437,20 | 0,573 s |
| `cptc_3.1bpw_dflash2` | 24,52 GiB | 0,0747 | 90,33% | 89,50% (179/200) | 71,43% (125/175) | 402,30 | 0,565 s |
| `cptc_2.6bpw_dflash2` | 22,51 GiB | 0,1251 | 87,16% | 83,50% (167/200) | 61,71% (108/175) | 443,41 | 0,559 s |

Resultados en RTX 4090 24 GB, SPEED-Bench v1.1 (`batch_size = 1`, 3 peticiones por split, salida limitada a 1024 tokens, greedy, `thinking = on`, `reasoning_effort = 'xhigh'`, capacidad 256K):

| Paquete | Modo de ejecucion | 1K Decode / TTFT | 8K Decode / TTFT | 32K Decode / TTFT | 100K Decode / TTFT | Geomean Decode | Peak VRAM | Peak RSS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `cptc_3.6bpw_dflash2` | Zero-offload + 10/10 KV stream (`hot=32768`, `chunk=4096`) | 256,02 tok/s / 0,28 s | 231,97 tok/s / 1,05 s | 257,38 tok/s / 3,68 s | 254,15 tok/s / 13,17 s | 249,66 tok/s | 21,63 GiB | 14,83 GiB |
| `cptc_3.1bpw_dflash2` | Zero-offload, KV completo en GPU (`chunk=4096`) | 226,04 tok/s / 0,32 s | 251,90 tok/s / 1,09 s | 250,29 tok/s / 3,57 s | 267,43 tok/s / 12,22 s | 248,47 tok/s | 21,55 GiB | 12,26 GiB |

## Requisitos de hardware

- VRAM estimada: entre 22,51 GiB (`cptc_2.6bpw_dflash2`) y 43,98 GiB (`UD_Q4_K_XL_dflash2`) de tamano total de paquete; en RTX 4090 los perfiles de 24 GB miden 21,55-21,63 GiB de VRAM pico.
- GPU recomendadas: RTX 5090 32 GB (ejecucion 100% GPU con todos los paquetes INT4, NVFP4 y CPTC), RTX 4090 24 GB (perfiles `consumer-gpu-24gb` con `cptc_3.6bpw_dflash2` y `cptc_3.1bpw_dflash2`). No se proporcionan datos para A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, en RTX 5090 32 GB y RTX 4090 24 GB con los paquetes CPTC de 3,6 bpw o menos. Los paquetes de 31,88 GiB y el GGUF de 43,98 GiB no caben en 24 GB sin offload.
- Opciones de despliegue: ONNX Runtime (`tlwu/cptc-per-expert-bitwidth` @ `c9075b211c`) y ONNX Runtime GenAI (`tlwu/qwen4_35b_bench` @ `7c74fefb`), con `model.type = "qwen4_graph"` y la GenAI Engine API. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 5090, 526,37-527,32 tokens por segundo en decodificacion a 8K con TTFT de 0,346-0,364 s en los paquetes QMoE; en RTX 4090, geomean de 249,66 tok/s entre 1K y 100K con TTFT de 0,28 s (1K) a 13,17 s (100K).

## Comparativa con modelos similares

La informacion proporcionada no incluye modelos comparables externos. La comparativa disponible es interna entre los propios paquetes cuantizados:

| Aspecto | `qmoe_int4_dflash2` | `UD_Q4_K_XL_dflash2` | `cptc_2.6bpw_dflash2` |
|---|---:|---:|---:|
| Tamano total | 31,88 GiB | 43,98 GiB | 22,51 GiB |
| KLD vs BF16 | 0,0366 | 0,0225 | 0,1251 |
| MMLU-Pro 200 | 90,50% | 90,50% | 83,50% |
| LiveCodeBench v6 | 78,29% | 77,71% | 61,71% |
| Decode TPS (8K, RTX 5090) | 526,37 | 457,49 | 443,41 |
| Cabe en RTX 4090 24 GB | no | no | si |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el nombre sugiere 35B totales y 3B activos, pero no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; los benchmarks publicados miden calidad de cuantizacion, no factualidad.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue mas alla del ingles implicito en MMLU-Pro y LiveCodeBench.
- La licencia Apache 2.0 del repositorio de paquetes ONNX no necesariamente cubre el modelo base `Qwen/Qwen4-35B-A3B` ni el modulo DFlash2; conviene verificar las licencias de ambos antes de uso comercial.
- Los paquetes de 31,88 GiB y 43,98 GiB no caben en GPUs de 24 GB; solo los CPTC de 3,6 bpw o menos tienen perfiles de 24 GB documentados.
- Las variantes `cptc_var_*` tienen metricas marcadas con asterisco y sin datos de throughput; su comportamiento en produccion no esta caracterizado.
- Los resultados de RTX 4090 se midieron en Windows 11 con 32 GB de RAM y un perfil especifico; el rendimiento puede variar en otros sistemas operativos o configuraciones.
- El repositorio ocupa 390,6 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todos los paquetes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modulo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime ONNX Runtime: https://github.com/tlwu/cptc-per-expert-bitwidth (referencia `c9075b211c`)
- Benchmark GenAI: https://github.com/tlwu/qwen4_35b_bench (referencia `7c74fefb`)
