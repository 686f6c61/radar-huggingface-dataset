# tlwu/Qwen4-35B-A3B-ONNX

## Resumen

`tlwu/Qwen4-35B-A3B-ONNX` es una colección de paquetes cuantizados en formato ONNX Runtime GenAI (`model.type = "qwen4_graph"`) del modelo Qwen4-35B-A3B de Qwen, combinado con decodificación especulativa por difusión de bloques DFlash2. El autor, tlwu, publica 12 variantes unificadas con distintas estrategias de cuantización (QMoE INT4, NVFP4, GGUF UD-Q4_K_XL, CPTC INT8 y EXL3) dirigidas a GPUs NVIDIA CUDA con capacidad de contexto de 256K.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño (35B totales, 3B activos según la nomenclatura del ID) en una única GPU de consumo como la RTX 5090 de 32 GB, con residencia completa en GPU y sin offload de expertos. El paquete más pequeño ocupa 22,51 GiB totales (11,30 GiB excluyendo embeddings y PLE), lo que lo hace desplegable en hardware de gama alta de consumo con decodificación especulativa DFlash2 para acelerar la generación.

El repositorio tiene un tamaño de 594,1 GB porque agrupa las 12 variantes cuantizadas. La licencia es Apache 2.0 y la librería de inferencia es `onnxruntime-genai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención QSA y capas GDN; runtime `qwen4_graph` en ONNX Runtime GenAI |
| Parametros totales | 35B (según el ID del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | 3B (según el sufijo A3B del ID; recuento no verificado) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | QMoE INT4 (`b32`), NVFP4 (`b16`), GGUF `UD-Q4_K_XL`, CPTC INT8 (`4.08` / `3.58` / `3.08` / `2.58` bpw), CPTC_INT8_VAR per-expert, EXL3 (`3.5` / `3.0` bpw); KV cache INT8 calibrado por canal; PLE en `IQ4_NL` o `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout de 3 ficheros: `model.onnx.data`, `dflash2.onnx.data` y `ple_iq4_nl.data` / `ple_q8_0.data`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre ese modelo, esta publicación añade un runtime ONNX Runtime GenAI unificado y fusionado (`qwen4_graph`) que integra varias optimizaciones: KV cache INT8 calibrado por canal (`model_int8kv.onnx`), atención dispersa dinámica fusionada (`DynamicSparseAttention` con `do_rotary = 1`, `qk_norm_epsilon = 1e-6` y `output_gate` fusionado `Sigmoid * Mul` en las 10 capas QSA), embeddings compartidos dentro del grafo (`model.onnx.data`, compartidos zero-copy entre `target` y `dflash2` mediante `weights_pool.txt`), eliminación de `attention_mask` no utilizado, taps auxiliares causales `HyperConnectionPreMix` para DFlash2, `lm_head` INT4 dedicado para SM80 en DFlash2, GDN `alpha + beta` fusionado en BF16, `index_qk_proj` de QSA en BF16 y `shared_expert.down_proj` en INT8 SM80 o EXL3 a 7 bpw. Los kernels de runtime SM120 incluyen `gated_delta_net_bf16_precision = "bf16"`, `hyper_connection_hc8 = "1"`, `router_gate_up_shexp_q8 = "1"`, `small_m_cluster_gemv = "1"` y `prefill.max_chunk = 4096`.

La decodificación especulativa DFlash2 se basa en difusión de bloques y admite modo greedy y muestreo sin pérdida a través de la API GenAI Engine. El paquete `UD_Q4_K_XL` aplica además un reordenamiento sin pérdida de pesos V-head del GDN a `Q8_0` que elimina 30 nodos `TransposeVHeads` y 30 `Reshape4D`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 256K tokens.
- Razonamiento y matemáticas (evaluado en MMLU-Pro 200, con resultados de hasta 90,50% en las variantes de mayor precisión).
- Generación de código (evaluado en LiveCodeBench v6 con contexto de 256K, hasta 78,29%).
- Decodificación especulativa DFlash2 por difusión de bloques, con modo greedy y muestreo sin pérdida.
- Ejecución 100% residente en GPU en RTX 5090 32 GB sin offload de expertos.
- Atención dispersa dinámica (QSA) y capas GDN integradas en el grafo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en una RTX 5090 de 32 GB: las variantes `qmoe_int4_dflash2` (31,74 GiB totales) y `cptc_2.6bpw_dflash2` (22,51 GiB totales) caben en la GPU sin offload, lo que permite servir el modelo en hardware de consumo de gama alta.
- Generación de código en producción con contexto largo: LiveCodeBench v6 a 256K alcanza 78,29% en las variantes `qmoe_int4_dflash2`, `cptc_4.1bpw_dflash2` y `exl3_3.65bpw_dflash2`, lo que lo hace adecuado para tareas de edición y revisión de repositorios completos.
- Razonamiento de alta exigencia con presupuesto de VRAM ajustado: `qmoe_int4_dflash2` logra 90,50% en MMLU-Pro 200 con 31,74 GiB totales y 536,73 tok/s de decodificación, equilibrando calidad y velocidad.
- Servicio de inferencia de baja latencia: `qmoe_nvfp4_dflash2` ofrece el TTFT más bajo de la tabla (0,332 s) con 518,08 tok/s de decodificación, adecuado para aplicaciones interactivas.
- Despliegue en GPUs con menos de 24 GiB de VRAM: `cptc_2.6bpw_dflash2` ocupa 22,51 GiB totales (11,30 GiB excluyendo embeddings y PLE), lo que permite ejecutarlo en GPUs de consumo de gama alta con margen para el KV cache INT8.
- Evaluación comparativa de estrategias de cuantización: el repositorio publica KLD frente a BF16, Top-1 Match y métricas de SPEED-Bench v1.1 para 12 variantes, lo que sirve para elegir el punto de operación según tolerancia a pérdida de calidad.
- Prellenado de prompts largos con `prefill.max_chunk = 4096`: útil en pipelines de análisis de documentos extensos o resúmenes sobre ventanas cercanas a 256K.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RTX 5090 32 GB con SPEED-Bench v1.1 (`8/8` celdas, `c = 1`, capacidad 256K, greedy) sobre ONNX Runtime PR #34638 + PR #34579 + `0bf985b890` y ONNX Runtime GenAI `tlwu/qwen4_35b_bench` @ `7c74fefb`:

| Paquete | bpw efectivo | Tamano total | KLD vs BF16 | Top-1 Match | MMLU-Pro 200 | LiveCodeBench v6 (256K) | Decode TPS (8k) | TTFT (8k) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `qmoe_int4_dflash2` | 4,88 | 31,74 GiB | 0,0423 | 93,04% | 90,50% (181/200) | 78,29% (137/175) | 536,73 | 0,355 s |
| `qmoe_nvfp4_dflash2` | 4,88 | 31,74 GiB | 0,0541 | 91,21% | 89,50% (179/200) | 77,14% (135/175) | 518,08 | 0,332 s |
| `UD_Q4_K_XL_dflash2` | 5,60 | 43,98 GiB | 0,0284 | 93,70% | 90,50% (181/200) | 77,71% (136/175) | 500,40 | 0,458 s |
| `cptc_4.1bpw_dflash2` | 4,08 | 28,54 GiB | 0,0393 | 93,29% | 86,50% (173/200) | 78,29% (137/175) | 454,09 | 0,457 s |
| `exl3_3.65bpw_dflash2` | 3,88 | 27,72 GiB | 0,0419 | 92,16% | 87,00% (174/200) | 78,29% (137/175) | 436,19 | 0,470 s |
| `cptc_3.6bpw_dflash2` | 3,58 | 26,53 GiB | 0,0561 | 91,50% | 88,50% (177/200) | 76,57% (134/175) | 433,50 | 0,461 s |
| `cptc_var_3.6bpw_dflash2` | 3,58 | 26,53 GiB | 0,0580 | 91,43% | 87,50% (175/200) | 76,00% (133/175) | 451,06 | 0,457 s |
| `exl3_3.17bpw_dflash2` | 3,39 | 25,79 GiB | 0,0640 | 89,97% | 87,00% (174/200) | 76,00% (133/175) | 455,23 | 0,461 s |
| `cptc_3.1bpw_dflash2` | 3,08 | 24,52 GiB | 0,0783 | 90,53% | 89,50% (179/200) | 71,43% (125/175) | 433,22 | 0,453 s |
| `cptc_var_3.1bpw_dflash2` | 3,08 | 24,52 GiB | 0,0886 | 89,06% | 89,50% (179/200) | 70,29% (123/175) | 468,85 | 0,452 s |
| `cptc_2.6bpw_dflash2` | 2,58 | 22,51 GiB | 0,1283 | 87,06% | 83,50% (167/200) | 61,71% (108/175) | no disponible | no disponible |

No se han publicado resultados de benchmarks para otras métricas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 22,51 GiB y 43,98 GiB totales según la variante; excluyendo embeddings y PLE, entre 11,30 GiB y 23,45 GiB.
- GPU objetivo declarada: NVIDIA RTX 5090 de 32 GB, con residencia 100% en GPU y sin offload de expertos en las variantes `qmoe_int4_dflash2`, `qmoe_nvfp4_dflash2`, `cptc_4.1bpw_dflash2`, `exl3_3.65bpw_dflash2`, `cptc_3.6bpw_dflash2`, `cptc_var_3.6bpw_dflash2`, `exl3_3.17bpw_dflash2`, `cptc_3.1bpw_dflash2`, `cptc_var_3.1bpw_dflash2` y `cptc_2.6bpw_dflash2` (todas por debajo de 32 GiB). La variante `UD_Q4_K_XL_dflash2` ocupa 43,98 GiB totales, por encima de 32 GB, por lo que no cabe entera en RTX 5090.
- GPUs recomendadas: RTX 5090 32 GB (objetivo de los benchmarks); para `UD_Q4_K_XL_dflash2` se requiere una GPU con al menos 44 GiB de VRAM, como A6000 48 GB, L40S 48 GB o H100 80 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 32 GB para las 11 variantes por debajo de 32 GiB. No se dispone de datos para GPUs de consumo con menos VRAM.
- Opciones de despliegue: ONNX Runtime GenAI (librería declarada en la model card) con kernels SM80 y SM120; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: decodificación entre 433,22 y 536,73 tok/s a 8k en RTX 5090 32 GB; TTFT entre 0,332 s y 0,470 s; AL entre 2,94 y 3,23.

## Comparativa con modelos similares

La model card referencia otros repositorios del mismo modelo base en formatos alternativos: `RadixArk/Qwen4-35B-A3B-Dflash2` (versión con DFlash2), `unsloth/Qwen4-35B-A3B-GGUF` (cuantizaciones GGUF) y `turboderp/Qwen4-35B-A3B-exl3` (cuantizaciones EXL3). No se dispone de datos comparativos de rendimiento de esos repositorios en la información proporcionada.

| Repositorio | Formato | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|
| `tlwu/Qwen4-35B-A3B-ONNX` | ONNX Runtime GenAI | Apache 2.0 | 256K | Hugging Face, 2304 descargas |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| `unsloth/Qwen4-35B-A3B-GGUF` | GGUF | no disponible | no disponible | Hugging Face (referenciado) |
| `turboderp/Qwen4-35B-A3B-exl3` | EXL3 | no disponible | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) no está verificado por Hugging Face; el aviso de la plataforma indica explícitamente que no se infiera tamaño de pesos ni VRAM a partir de él.
- El rendimiento está medido únicamente en RTX 5090 32 GB con ONNX Runtime en una build concreta (PR #34638 + PR #34579 + `0bf985b890`) y ONNX Runtime GenAI `tlwu/qwen4_35b_bench` @ `7c74fefb`; otras GPUs o versiones de runtime pueden diferir.
- Las métricas de KLD y Top-1 Match son relativas a BF16 y no sustituyen a evaluaciones de seguridad, sesgo o robustez.
- La variante `cptc_2.6bpw_dflash2` muestra la mayor degradación (KLD 0,1283, Top-1 Match 87,06%, MMLU-Pro 83,50%, LiveCodeBench 61,71%), por lo que no es adecuada para tareas sensibles a calidad.
- La variante `UD_Q4_K_XL_dflash2` no cabe en una RTX 5090 32 GB (43,98 GiB totales).
- No hay información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni restricciones de licencia más allá de Apache 2.0.
- El repositorio ocupa 594,1 GB por agrupar 12 variantes; la descarga completa no es necesaria para desplegar una sola variante.
- Los datos de la model card están en inglés y algunos campos (idiomas, pipeline) no están declarados en Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantizaciones GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Repositorio de benchmarks referenciado: `tlwu/qwen4_35b_bench` @ `7c74fefb` (no se proporciona URL directa en la información disponible)
- ONNX Runtime PR #34638 y PR #34579 (referenciados en la model card, sin URL directa en la información disponible)
