# tlwu/Qwen4-35B-A3B-ONNX

## Resumen

Qwen4-35B-A3B-ONNX es un paquete de modelos cuantizados en formato ONNX Runtime GenAI (`model.type = "qwen4_graph"`) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario tlwu. Reempaqueta el modelo base junto con DFlash2, un mecanismo de decodificacion especulativa por difusion de bloques (RadixArk/Qwen4-35B-A3B-Dflash2), para su ejecucion sobre GPU NVIDIA CUDA con una capacidad de contexto de 256K.

El repositorio reune doce variantes de cuantizacion (QMoE INT4, NVFP4, GGUF UD-Q4_K_XL, CPTC_INT8 y EXL3 en distintos regimenes de bits por peso) con un runtime fusionado comun: KV cache INT8 calibrada por canal, atencion dispersa dinamica fusionada sobre las 10 capas QSA, embeddings compartidos dentro del grafo y diseno de tres ficheros de datos externos. La relevancia actual reside en que demuestra inferencia 100% residente en GPU (sin offload de MoE) de un modelo de 35B totales con 3B activos sobre una RTX 5090 de 32 GB, alcanzando hasta 536 tok/s de decodificacion en SPEED-Bench.

La licencia es Apache 2.0 y el repo ocupa 594,2 GB en total, al contener todas las variantes. El pipeline y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion dispersa dinamica; grafo `qwen4_graph` de ONNX Runtime GenAI |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | QMoE INT4 (`b32`), QMoE NVFP4 (`b16`), GGUF UD-Q4_K_XL, CPTC_INT8 (2,58 a 4,08 bpw), CPTC_INT8_VAR por experto, EXL3 (3,0 a 3,5 bpw); KV cache INT8; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime onnxruntime-genai) con datos externos en `model.onnx.data`, `dflash2.onnx.data` y `ple_iq4_nl.data` / `ple_q8_0.data` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 35B parametros totales y 3B activos, del que no se proporcionan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). El paquete ONNX mantiene una arquitectura de grafo fusionada y unificada para todas las variantes: KV cache INT8 calibrada por canal (`model_int8kv.onnx`), `DynamicSparseAttention` fusionada con `do_rotary = 1`, `qk_norm_epsilon = 1e-6` y `output_gate` de tipo `Sigmoid * Mul` aplicado sobre las 10 capas QSA, embeddings compartidos dentro del grafo y reutilizados sin copia entre `target` y `dflash2`, eliminacion de `attention_mask` no usado, y kernels especificos para SM120 (`gated_delta_net_bf16_precision = "bf16"`, `hyper_connection_hc8 = "1"`, `router_gate_up_shexp_q8 = "1"`, `small_m_cluster_gemv = "1"`, `prefill.max_chunk = 4096`).

La innovacion principal es la integracion de DFlash2, decodificacion especulativa por difusion de bloques con taps auxiliares `HyperConnectionPreMix` causales, un `lm_head` INT4 dedicado para SM80 y decodificacion greedy o muestreada sin perdida a traves de la API GenAI Engine. Algunas variantes incorporan optimizaciones adicionales: en `UD_Q4_K_XL` se reordena sin perdida el peso V-head de GDN en Q8_0 para eliminar 30 nodos `TransposeVHeads` y 30 `Reshape4D`; en las variantes CPTC se usa `CPTC_INT8_VAR` por experto con prefill canalizado; y en EXL3 se combinan pesos EXL3 de 3,0-3,5 bpw con densas a 7 bpw y `shared_expert.down_proj` a 7 bpw o INT8 SM80.

## Capacidades

- Generacion de texto y razonamiento, con decodificacion especulativa DFlash2 opcional.
- Codigo: la evaluacion con LiveCodeBench v6 a 256K alcanza entre 61,71% y 78,29% segun la variante.
- Conocimiento general y profesional: MMLU-Pro entre 83,50% y 90,50%.
- Contexto largo de hasta 256K tokens con KV cache INT8.
- Decodificacion greedy y muestreada sin perdida mediante la API GenAI Engine.
- Ejecucion 100% en GPU sin offload de MoE sobre RTX 5090 de 32 GB.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling, agentes, vision o audio: no disponibles en la informacion.

## Casos de uso

- Analisis de repositorios completos: con 256K de contexto y KV cache INT8, el modelo puede ingerir varios ficheros fuente y responder preguntas de arquitectura o refactorizacion en una sola pasada.
- Asistente de programacion en local: las variantes de 2,58 a 3,58 bpw caben en 22,5-26,5 GiB y mantienen 61-78% en LiveCodeBench v6, adecuadas para un IDE con GPU de 32 GB.
- Generacion de codigo con verificacion: la decodificacion DFlash2 acelera la generacion de secuencias largas (hasta 536 tok/s en INT4) sin degradar la distribucion de salida.
- Procesado de documentos extensos: informes, contratos o expedientes de mas de 100K tokens pueden resumirse o consultarse con recuperacion de citas dentro del mismo contexto.
- Servicio de chat de baja latencia: con TTFT de 0,33-0,47 s y 3,0-3,2 tokens por paso de aceptacion en SPEED-Bench, es viable para atencion al cliente multi-turno en una unica GPU.
- Evaluacion comparativa de cuantizaciones: el repo incluye doce variantes con KLD y Top-1 Match frente a BF16, util para elegir el compromiso tamano/calidad en despliegues propios.
- Prototipado de agentes de codigo en entornos aislados: al ser Apache 2.0 y ejecutarse sin offload, se puede desplegar en estaciones de trabajo con una RTX 5090.

## Benchmarks y rendimiento

Mediciones de SPEED-Bench v1.1 (8/8 celdas, `c = 1`, 256K, greedy) sobre RTX 5090 32 GB, con ONNX Runtime PR #34638 + PR #34579 + `0bf985b890` y ONNX Runtime GenAI (`tlwu/qwen4_35b_bench` @ `7c74fefb`):

| Paquete | bpw efectivo | Tamano total | KLD vs BF16 | Top-1 Match | MMLU-Pro 200 | LiveCodeBench v6 | Decode TPS (8K) | TTFT (8K) | AL | Geomean Out/Dec |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qmoe_int4_dflash2` | 4,88 | 31,74 GiB | 0,0423 | 93,04% | 90,50% | 78,29% | 536,73 | 0,355 s | 3,00 | 383,62 / 562,88 |
| `qmoe_nvfp4_dflash2` | 4,88 | 31,74 GiB | 0,0541 | 91,21% | 89,50% | 77,14% | 518,08 | 0,332 s | 2,95 | 379,32 / 545,45 |
| `UD_Q4_K_XL_dflash2` | 5,60 | 43,98 GiB | 0,0284 | 93,70% | 90,50% | 77,71% | 500,40 | 0,458 s | 2,94 | 350,39 / 532,55 |
| `cptc_4.1bpw_dflash2` | 4,08 | 28,54 GiB | 0,0393 | 93,29% | 86,50% | 78,29% | 454,09 | 0,457 s | 3,23 | 305,65 / 455,69 |
| `exl3_3.65bpw_dflash2` | 3,88 | 27,72 GiB | 0,0419 | 92,16% | 87,00% | 78,29% | 436,19 | 0,470 s | 3,04 | 307,62 / 459,89 |
| `cptc_3.6bpw_dflash2` | 3,58 | 26,53 GiB | 0,0561 | 91,50% | 88,50% | 76,57% | 433,50 | 0,461 s | 2,98 | 313,24 / 470,53 |
| `cptc_var_3.6bpw_dflash2` | 3,58 | 26,53 GiB | 0,0580 | 91,43% | 87,50% | 76,00% | 451,06 | 0,457 s | 3,08 | 317,88 / 470,25 |
| `exl3_3.17bpw_dflash2` | 3,39 | 25,79 GiB | 0,0640 | 89,97% | 87,00% | 76,00% | 455,23 | 0,461 s | 3,02 | 323,92 / 484,01 |
| `cptc_3.1bpw_dflash2` | 3,08 | 24,52 GiB | 0,0783 | 90,53% | 89,50% | 71,43% | 433,22 | 0,453 s | 3,01 | 315,34 / 465,50 |
| `cptc_var_3.1bpw_dflash2` | 3,08 | 24,52 GiB | 0,0886 | 89,06% | 89,50% | 70,29% | 468,85 | 0,452 s | 3,16 | 321,36 / 479,77 |
| `cptc_2.6bpw_dflash2` | 2,58 | 22,51 GiB | 0,1283 | 87,06% | 83,50% | 61,71% | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 22,51 GiB (variante `cptc_2.6bpw_dflash2`) y 43,98 GiB (`UD_Q4_K_XL_dflash2`) de tamano total; las variantes INT4 y NVFP4 ocupan 31,74 GiB y caben justas en 32 GB.
- GPU recomendadas: NVIDIA RTX 5090 32 GB para las variantes de hasta 31,74 GiB; para `UD_Q4_K_XL_dflash2` (43,98 GiB) se requiere una GPU con al menos 48 GB (A6000, L40S, A100 80 GB).
- Compatibilidad consumer: si, en RTX 5090 32 GB con las variantes INT4, NVFP4, CPTC y EXL3 de 2,58-4,08 bpw.
- Despliegue: exclusivamente ONNX Runtime GenAI con runtime CUDA; los pesos GGUF de origen estan disponibles por separado en unsloth/Qwen4-35B-A3B-GGUF y EXL3 en turboderp/Qwen4-35B-A3B-exl3.
- Latencia y throughput: TTFT de 0,332-0,470 s y 433-537 tok/s de decodificacion a 8K de contexto sobre RTX 5090.
- El recuento de parametros del repo no esta verificado; el tamano de pesos y la VRAM deben inferirse de los tamanos de paquete indicados, no del identificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tlwu/Qwen4-35B-A3B-ONNX | 35B totales / 3B activos | 256K | ONNX Runtime GenAI, 2,58-5,60 bpw | Apache 2.0 | Hugging Face, 2.581 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | GGUF | Apache 2.0 (modelo base) | Hugging Face, como base declarada |
| turboderp/Qwen4-35B-A3B-exl3 | 35B / 3B activos | no disponible | EXL3 | Apache 2.0 (modelo base) | Hugging Face, como base declarada |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B activos | no disponible | DFlash2 especulativo | Apache 2.0 (modelo base) | Hugging Face, como base declarada |

No se dispone de datos comparativos de rendimiento entre estas variantes mas alla de los benchmarks del propio repo.

## Limitaciones y advertencias

- El repo ocupa 594,2 GB por incluir doce paquetes; descargar el conjunto completo no es practico, conviene bajar solo la variante deseada.
- Las variantes de 2,58-3,1 bpw muestran degradacion medible: KLD de 0,0783-0,1283 y LiveCodeBench v6 de 61,71-71,43%, frente a 78,29% en las de mayor precision.
- La ejecucion esta atada a GPU NVIDIA CUDA con kernels SM80/SM120 y a versiones concretas de ONNX Runtime (PR #34638, PR #34579, `0bf985b890`) y de ONNX Runtime GenAI (`7c74fefb`); otras versiones pueden no reproducir los resultados.
- La variante `qmoe_int4_dflash2` ocupa 31,74 GiB, muy cerca del limite de 32 GB de la RTX 5090; cualquier carga adicional en GPU puede provocar fallos.
- Los datos de idiomas, tool calling, agentes y sesgos no estan documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; los benchmarks reportados se limitan a MMLU-Pro y LiveCodeBench v6.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (DFlash2, EXL3, GGUF) deben verificarse por separado.

## Enlaces

- https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- https://huggingface.co/tlwu/qwen4_35b_bench
