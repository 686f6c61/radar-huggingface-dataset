# sync-strata/Melc-v2-S

## Resumen

Melc-v2-S es un paquete de expertos cuantizado en formato FITQ v2.0.0 (`1.75 bpw`) derivado de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el proyecto sync-strata y esta disenado exclusivamente para su runtime Sync-Strata v0.3.0 o superior, un fork de Strata. No es un GGUF independiente: no se puede cargar en llama.cpp ni en Strata upstream.

El modelo base emplea una arquitectura hibrida de Gated DeltaNet y atencion, con 40 capas, 256 expertos por capa, dimension de modelo D=2048 y dimension de feed-forward ff=512. Melc-v2-S actua como el tier mas ligero y rapido de la familia Melc v2: el paquete de expertos ocupa 7,86 GB (6,56 GiB para `experts.v3.bin`) y requiere un repositorio compartido adicional (`sync-strata/Melc-v2-shared`, 15,43 GB con vision opcional) que se reutiliza entre los tiers S, M, L y XL.

La relevancia practica reside en que reduce los requisitos de hardware hasta 16 GB de RAM y 8 GB de VRAM en GPU dedicadas, con soporte para Vulkan e iGPU (Intel Xe-LPG, AMD Radeon 680M). El autor reporta 182,3 tok/s de decodificacion en una RTX 3060 Ti de 8 GB y 370,7 tok/s en una RTX 3080 de 12 GB, a costa de una perdida de calidad medida en KLD (`kl_renorm` de 0,35009 frente a 0,09910 del tier XL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Gated DeltaNet + atencion (40 capas, 256 expertos, D=2048, ff=512) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible de forma explicita (benchmarks de prefill hasta 220k tras q4_0 a 64K en el caso de 3060 Ti) |
| Tipos de cuantizacion | FITQ v2.0.0 (`fitq2-v200`, 1.75 bpw, `srow_dtype=fp32`, `a8_block_size=128`) |
| Idiomas soportados | No disponible (el conjunto de evaluacion cubre english, ja_chat, ja_docs, ja_lit y multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete FITQ v2 propio (`experts.v3.bin`), no es GGUF independiente |
| Tamano del paquete | 7,86 GB (7,32 GiB) |
| Tamano del cuerpo (sin PLE) | 10,33 GB (con PLE: 21,85 GB) |
| Repositorio compartido requerido | `sync-strata/Melc-v2-shared` (15,43 GB) |
| Runtime requerido | Sync-Strata v0.3.0 o superior (`sync settings set model melc-v2-s`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos por token, 40 capas y 256 expertos por capa, con dimension de modelo 2048 y dimension de feed-forward 512. Combina Gated DeltaNet con atencion, una arquitectura hibrida que mezcla capas con estado recurrente lineal y capas de atencion. Melc-v2-S no es un modelo entrenado de cero: es una cuantizacion de los expertos enrutados del modelo base mediante FITQ v2.0.0 a 1,75 bits por peso, con escala `s_row` en FP32 y bloques de cuantizacion A8 de 128.

No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la documentacion proporcionada. La evaluacion de calidad se realizo con `val_v4`, un conjunto de 8 dominios con 320 ventanas y 327.360 posiciones de token evaluadas, usando un modelo profesor Q8_0 denominado `melc_val_v4_teacher.pt` y la metrica principal `kl_renorm`, donde valores mas bajos indican mayor fidelidad al modelo de referencia.

## Capacidades

- Generacion de texto autoregresiva en ingles, japones (chat, documentacion y literatura) y multilingue, segun los dominios del conjunto de evaluacion `val_v4`.
- Razonamiento y generacion de codigo, con evaluacion especifica en los dominios `code` y `agent`.
- Soporte de vision opcional mediante el modulo `mmproj` (0,90 GB) incluido en el repositorio compartido `Melc-v2-shared`.
- Ejecucion de tareas de agente, segun el dominio `agent` del conjunto de evaluacion (aunque es el dominio con mayor degradacion en este tier: `kl_renorm` de 0,65008).
- Capacidad de procesamiento de contexto largo: los benchmarks de prefill del pack incluyen ventanas de 4k, 32k, 120k y 220k tokens en GPUs de gama alta.
- Gestión de salida estructurada, evaluada en el dominio `json` de los benchmarks de velocidad.

## Casos de uso

- Despliegue en equipos de escritorio con 16 GB de RAM: el paquete ocupado de 7,86 GB mas el compartido de 15,43 GB permiten ejecutar un MoE de 35B en ordenadores sin GPU dedicada, usando el backend Vulkan o CPU con AVX2.
- Inferencia en GPU de gama media de 8 GB: el tier S esta disenado para tarjetas como la RTX 3060 Ti, con 182,3 tok/s reportados en decodificacion, suficiente para asistentes interactivos en local.
- Portatiles con iGPU y memoria unificada: el autor reporta funcionamiento en Ryzen 7 7735U con Radeon 680M (16 GB LPDDR5) a 12,4 tok/s en decodificacion, adecuado para usos no interactivos o por lotes.
- Procesamiento de documentos en japones e ingles: los dominios `docs` y `english` presentan las perdidas de calidad mas bajas del tier (0,25222 y 0,44199 respectivamente) frente a `agent` (0,65008), por lo que es mas fiable en tareas documentales que en automatizacion de agentes.
- Entornos de CI/CD o evaluacion automatica de codigo donde el presupuesto de memoria sea limitado: el dominio `code` obtiene `kl_renorm` de 0,15947, el mejor del tier y comparable a cuantizaciones de mayor bitrate.
- Despliegue con contexto muy largo: el rendimiento de prefill en 220k tokens (4.658 tok/s en RTX 3080 12 GB) permite procesar documentos extensos o conversaciones de muchas vueltas en local.
- Prototipado rapido de pipelines de agentes antes de pasar a tiers superiores (M, L o XL): el ejecutable y el repositorio compartido son los mismos, por lo que la migracion consiste en cambiar el pack seleccionado y los requisitos de memoria.

## Benchmarks y rendimiento

Calidad (`val_v4` KLD, 320 ventanas, 327.360 posiciones de token, profesor Q8_0 `melc_val_v4_teacher.pt`; menor es mejor):

| Modelo | BPW | Cuerpo GB (sin PLE) | Total GB (con PLE) | kl_renorm [IC 95%] | p99 KL | Top-1 | PPL |
|---|---:|---:|---:|---|---:|---:|---:|
| Melc-v2-XL | 4,00 | 19,39 | 30,91 | 0,09910 [0,08789, 0,11030] | 1,4627 | 89,38% | 10,773 |
| Melc-v2-L | 3,00 | 15,37 | 26,89 | 0,14726 [0,13391, 0,16060] | 2,1220 | 86,72% | 10,747 |
| Melc-v2-M | 2,25 | 12,35 | 23,87 | 0,23871 [0,22155, 0,25587] | 3,1950 | 82,86% | 10,828 |
| Melc-v2-S | 1,75 | 10,33 | 21,85 | 0,35009 [0,32842, 0,37177] | 4,1585 | 78,65% | 10,911 |

Desglose de Melc-v2-S por dominio (`kl_renorm`):

| agent | code | docs | english | ja_chat | ja_docs | ja_lit | multilingual |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,65008 | 0,15947 | 0,25222 | 0,44199 | 0,24820 | 0,31301 | 0,32354 | 0,41225 |

Referencias de cuantizacion del mismo modelo base Qwen4-35B-A3B en `val_v4`:

| Cuantizacion de referencia | Cuerpo GB (sin PLE) | kl_renorm | Notas |
|---|---:|---:|---|
| Upstream Strata Ultra (PLE-Q4) | 27,91 | 0,0755 | 0,0653 con PLE-Q8_0 |
| Unsloth UD-Q4_K_XL | 24,11 | 0,0842 | Referencia GGUF por defecto |
| Upstream Strata Balanced (PLE-Q4) | 22,47 | 0,1031 | 0,0977 con PLE-Q8_0 |
| Unsloth UD-IQ4_XS | 19,91 | 0,1064 | — |
| Basalt NVFP4 | 21,04 | 0,1115 | Solo RTX 50 series |
| Unsloth UD-IQ3_XXS | 16,72 | 0,1358 | — |
| Sync-Strata v0.2.0 Melc-L (legacy) | 14,64 | 0,1457 | Generacion anterior |
| GSQ-RCO IQ3_S (IQ4_NL PLE) | 16,12 | 0,1879 | 0,1851 con Q8_0 PLE |
| Upstream Strata Compact (PLE-Q4) | 11,32 | 0,6795 | 0,6785 con PLE-Q8_0 |

Velocidad (`jbench`):

| Hardware / SO | Backend | Rondas | Decode Gmean (tok/s) | en / ja / code / json / copy | Prefill 4k / 32k / 120k / 220k (tok/s) |
|---|---|---:|---:|---|---|
| RTX 3080 12 GB + 32 GB DDR5 (Win 11) | CUDA 13 (`5e2cb85`) | 3R | 370,7 | 280,0 / 237,4 / 369,1 / 426,1 / 669,6 | 4.650 / 5.739 / 5.240 / 4.658 |
| RTX 3060 Ti 8 GB + 16 GB DDR4 (Ubuntu 24.04) | CUDA 13 (`a413efa`, 64K q4_0) | 3R | 182,3 (AVX2: 187,1) | 126,1 / 117,8 / 166,5 / 212,1 / 384,1 | 2.354 / 2.588 / 2.032* / — |
| RTX 5090 32 GB (Linux) | CUDA 13 (`9a3cfb6`) | 3R | 648,5 | 484,9 / 424,3 / 667,8 / 728,9 / 1.144,9 | 10.047 / 15.657 / 11.937 / 11.538 |
| Ryzen 7 7735U + Radeon 680M iGPU (16 GB LPDDR5, Win 11) | Vulkan (`4caf77b`, `VkMtp --mtp-max-t 2`, `t=0`) | 1R | 12,4 (media 4 casos sin copy) | 11,4 / 10,9 / 13,3 / 14,1 / 23,1 | No disponible |

## Requisitos de hardware

- Memoria: 16 GB de RAM o mas; se recomienda 16-32 GB de VRAM o memoria unificada. El cuerpo ocupa 10,33 GB sin PLE y 21,85 GB con PLE; el pack ocupa 7,86 GB y el repositorio compartido 15,43 GB (unos 23,3 GB de almacenamiento total, 22,4 GB sin el `mmproj` de vision).
- GPU recomendadas: RTX 30/40/50 con CUDA 12 o 13, Radeon RDNA 2/3/4 con ROCm en Linux (incluye RX 9060 XT y R9700 con `gfx12-generic` nativo), y cualquier GPU NVIDIA, AMD o Intel con Vulkan (verificado en Intel Xe-LPG y Ryzen iGPU).
- GPU de consumo: si, el tier esta disenado para tarjetas de 8 GB como la RTX 3060 Ti (182,3 tok/s de decodificacion) y de 12 GB como la RTX 3080 (370,7 tok/s). Con 32 GB como la RTX 5090 alcanza 648,5 tok/s.
- Opciones de despliegue: exclusivamente Sync-Strata v0.3.0 o superior, mediante la aplicacion grafica o la CLI (`sync settings set model melc-v2-s` seguido de `sync up`). No es compatible con llama.cpp, Ollama, vLLM, TGI ni Strata upstream.
- Sistema operativo y CPU: Windows 10/11 o Linux de 64 bits; se requiere CPU con soporte AVX2.
- Almacenamiento: se recomienda SSD NVMe.
- Latencia y throughput: segun la tabla de `jbench`, entre 12,4 tok/s en iGPU Radeon 680M y 648,5 tok/s en RTX 5090 en decodificacion; el prefill a 220k tokens varia desde 4.658 tok/s en RTX 3080 hasta 11.538 tok/s en RTX 5090. No consta throughput para la iGPU en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | BPW | Cuerpo GB | kl_renorm (`val_v4`) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Melc-v2-S | 35B totales / 3B activos | 1,75 | 10,33 | 0,35009 | Apache 2.0 | Sync-Strata v0.3.0+ |
| Melc-v2-M | 35B totales / 3B activos | 2,25 | 12,35 | 0,23871 | Apache 2.0 | Sync-Strata v0.3.0+ |
| Upstream Strata Compact (PLE-Q4) | 35B totales / 3B activos | No disponible | 11,32 | 0,6795 | Apache 2.0 (heredada de Qwen4-35B-A3B) | Strata upstream |
| Unsloth UD-IQ3_XXS | 35B totales / 3B activos | No disponible | 16,72 | 0,1358 | Apache 2.0 (heredada) | llama.cpp / GGUF |

Comparativa de ventana de contexto: no disponible de forma explicita para Melc-v2-S ni para las alternativas en la informacion proporcionada; el pack reporta evaluaciones de prefill hasta 220k tokens.

Las metricas KL no son comparables entre familias: segun la propia documentacion, Melc v2 (Qwen4-35B-A3B), Balt v2 (Mistral-5-Nano) y Sync v2 (Qwen3.8-Flash-Next) usan modelos base, tokenizadores y conjuntos de evaluacion distintos.

## Limitaciones y advertencias

- Incompatibilidad de formato: es un paquete FITQ v2.0.0 especializado, no un GGUF independiente. No se puede cargar en llama.cpp, Ollama ni en Strata upstream; requiere Sync-Strata v0.3.0 o superior, y la aplicacion y el repositorio compartido asociados.
- Degradacion de calidad sustancial: `kl_renorm` de 0,35009 frente a 0,09910 del tier XL y 0,0755 de Upstream Strata Ultra. El dominio `agent` es el mas afectado (0,65008), seguido de `english` (0,44199) y `multilingual` (0,41225). No se recomienda para tareas de agente o de ingles exigentes sin validacion previa.
- Top-1 del 78,65% frente al 89,38% del tier XL, lo que implica una tasa de acierto del token siguiente notablemente menor.
- Riesgo de alucinacion incrementado por la cuantizacion a 1,75 bpw; los p99 KL de 4,1585 indican colas de error mas pronunciadas que en tiers superiores (1,4627 en XL).
- Sesgos conocidos: no se dispone de informacion sobre evaluaciones de sesgo del modelo base ni del pack cuantizado.
- Idioma: solo se documentan evaluaciones en ingles, japones y multilingue generico; no hay datos especificos de rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion derivada de Qwen4-35B-A3B conviene verificar las condiciones del modelo base. El archivo `LICENSE` esta enlazado en el repositorio.
- Dependencia del ecosistema: el runtime Sync-Strata es un fork de Strata mantenido por el autor; la disponibilidad futura del formato y de los repositorios compartidos no esta garantizada.
- Requiere almacenamiento de aproximadamente 23,3 GB (pack mas compartido) y AVX2 en CPU.
- Cifras de rendimiento medidas por el autor y con una sola ronda en el caso de la iGPU (1R), por lo que su reproducibilidad es menor que la de los benchmarks de 3 rondas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sync-strata/Melc-v2-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio compartido requerido: https://huggingface.co/sync-strata/Melc-v2-shared
- Licencia: https://huggingface.co/sync-strata/Melc-v2-S/blob/main/LICENSE
- Runtime Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata (proyecto upstream): https://github.com/Niko1221/Strata
