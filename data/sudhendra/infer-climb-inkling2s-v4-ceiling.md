# Sudhendra/infer-climb-inkling2s-v4-ceiling

## Resumen

`infer-climb-inkling2s-v4-ceiling` es un adaptador LoRA de tipo PEFT desarrollado por el usuario Sudhendra sobre el modelo base `thinkingmachines/Inkling-2-Small`, un transformer MoE de 594B parametros totales y 17B activos. El adaptador no es un modelo de proposito general: esta especializado en la optimizacion automatica de kernels de GPU (generacion de codigo CUDA/Triton) y se entrena mediante una receta de dos etapas que combina SFT supervisado con RL (GSPO) sobre tareas de KernelBench.

La relevancia del adaptador radica en su enfoque de "inference optimization": el modelo aprende a reescribir kernels de referencia para maximizar el speedup medido en hardware real (NVIDIA L4), con verificacion estricta de correccion (paridad de forma, dtype, multi-seed y lint AST). Segun la model card, alcanza un speedup geomean de 2.22x en 19 operaciones de kernel y 3.38x en kernels fusionados multi-operacion, superando a modelos cerrados de referencia como Claude Opus 5.5 y Gemini 4 Neon en esa metrica concreta.

El adaptador se distribuye con licencia Apache 2.0, esta etiquetado unicamente para ingles y su repo ocupa 16.7 GB. No incluye pesos completos del modelo base: es un adaptador LoRA (`r=32, alpha=32`) que debe cargarse junto con `thinkingmachines/Inkling-2-Small`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base `Inkling-2-Small`) |
| Parametros totales | 594B (modelo base; adaptador LoRA de rango 32) |
| Parametros activos | 17B (modelo base MoE) |
| Longitud de contexto | no disponible (la evaluacion usa salida de 16k tokens por turno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Small`, un modelo MoE con 594B parametros totales y 17B activos. El LoRA se inserta en las capas de atencion y MLP con `r=32, alpha=32` y `train_unembed=False`. El entrenamiento se realiza en la infraestructura Tinker y consta de dos etapas.

La etapa 1 es un SFT de 1 epoca (85 pasos de optimizador) sobre un corpus ReST-EM auditado de 2.383 filas de entrenamiento y 135 de validacion, con validacion NLL que baja de 0.603 a 0.443. Se detiene intencionadamente antes de la segunda epoca para evitar el colapso de entropia y preservar margen de exploracion para la etapa 2. La etapa 2 es RL con GSPO (sequence-level, `sequence_ratio_mask=True`) durante 10 pasos sobre 111 tareas de KernelBench L1+L2, con 6 rollouts por tarea y 3 turnos, `temperature=0.8`, `top_p=0.95`, credito por turno (`gamma=0.4`), LR coseno de 1.2e-5 a 4e-6 y replay de SFT de alta razon cada 2 pasos para evitar la compresion de tokens de razonamiento. La verificacion en vivo se ejecuta en contenedores aislados de Modal con GPU NVIDIA L4, con lint AST/CUDA-graph, fingerprinting de tensores de entrada, paridad estricta de forma y dtype, exactitud multi-seed y medicion ABBA con suelo de ruido del 0.5%.

## Capacidades

- Generacion de codigo CUDA y Triton para optimizacion de kernels de GPU.
- Razonamiento multi-turno con hasta 3 turnos por tarea y salida de 16k tokens por turno.
- Razonamiento de alto nivel (thinking tokens) preservado mediante replay de SFT de alta razonamiento.
- Reescritura de kernels con fusion de operaciones (fused multi-op kernels).
- Triage de casos en GPUs Hopper (clasificacion de errores y diagnostico).
- Cumplimiento de restricciones de correccion: paridad de forma y dtype, exactitud multi-seed, limites de VRAM pico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, via razonamiento multi-turno y creditos por turno.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento (thinking) y verificacion en GPU en vivo.

## Casos de uso

- Optimizacion automatica de kernels en produccion: el adaptador reescribe kernels de referencia (PyTorch/CUDA) para maximizar speedup medido en L4, integrándose en pipelines de CI que validan correccion con paridad de forma, dtype y multi-seed antes de aceptar el cambio.
- Aceleracion de capas de atencion y MLP en modelos grandes: el entrenamiento sobre KernelBench L1+L2 cubre operaciones elementales y fusionadas, adecuado para reescribir bloques de atencion y matmul en stacks de inferencia.
- Triage y diagnostico de fallos en GPUs Hopper: el adaptador alcanza 93.3% de exactitud en 30 casos de triage no vistos (3 turnos por caso), util para clasificar errores de kernel en entornos H100.
- Reduccion de coste de inferencia: el adaptador opera a 0.13 USD por ejecucion de 20 tareas, frente a 2.89 USD de Claude Opus 5.5, lo que lo hace viable para iteraciones masivas de optimizacion.
- Generacion de kernels fusionados multi-operacion: con 3.38x de speedup en kernels fusionados, sirve para fusionar cadenas de operaciones (por ejemplo, normalizacion + activacion + matmul) en un solo kernel.
- Investigacion en RL para generacion de codigo: la receta SFT+GSPO con verificador en vivo es replicable para estudiar recompensas basadas en rendimiento medido en hardware real.
- Evaluacion comparativa de modelos de codigo en tareas de sistemas: el adaptador y su scoreboard permiten comparar modelos cerrados y abiertos bajo la misma metrica de speedup y coste.

## Benchmarks y rendimiento

Resultados de la model card (pilot Modal 1x L4, paridad exacta de 16k tokens de salida):

| Modelo | Metodo | Overall (19 ops) | All 20 | Single-Op (10) | Fused Ops (9) | Kept / Invalid (de 60) | Tokens (Think) | Coste API | Cutoffs | Triage Acc (30x3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Inkling-2-Small | Base | 1.32x | 1.48x | 1.55x | 1.10x | 20 / 5 | 222k (116k) | 0.18 USD | 0 | 86.7% |
| Inkling-2-Small | +SFT | 1.65x | 1.61x | 1.45x | 1.91x | 24 / 12 | 240k (94k) | 0.19 USD | 2 | 86.7% |
| Inkling-2-Small | +RL (GSPO v2-12, bare) | 2.06x | 2.26x | 1.48x | 2.97x | 24 / 7 | 183k (45k) | 0.13 USD | 0 | 86.7% |
| **Inkling-2-Small** | **+RL (GSPO v4, 16k, bare) (este adaptador)** | **2.22x** | **2.62x** | **1.52x** | **3.38x** | **34 / 3** | **180k (47k)** | **0.13 USD** | **0** | **93.3%** |
| **Inkling-2-Small** | **+RL (GSPO v4, 16k, +Prompt & KB) (este adaptador)** | **2.14x** | **2.29x** | **1.64x** | **2.87x** | **32 / 7** | **231k (78k)** | **0.16 USD** | **1** | — |
| Claude Opus 5.5 | Base (original) | 2.38x | 2.59x | 2.02x | 2.84x | 38 / 6 | 219k | 2.89 USD | 0 | 93.3% |
| Claude Opus 5.5 | +Prompt & KB | 2.67x | 2.89x | 1.95x | 3.79x | 38 / 4 | 300k (72k) | 3.87 USD | 0 | 93.3% |
| Gemini 4 Neon | Base | 2.26x | 2.47x | 1.93x | 2.70x | 30 / 7 | 561k (380k) | 7.37 USD | 3 | 93.3% |
| Gemini 4 Neon | +Prompt & KB | 2.93x | 3.16x | 1.98x | 4.54x | 38 / 4 | 715k (466k) | 8.96 USD | 1 | 93.3% |

Nota de la model card: los totales de 19 operaciones excluyen 1 atajo algebraico atipico.

## Requisitos de hardware

- El adaptador es un LoRA: requiere cargar el modelo base `thinkingmachines/Inkling-2-Small` (594B parametros totales, 17B activos) ademas de los pesos del adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 594B parametros totales, la inferencia en precision completa no cabe en GPUs consumer; requiere cuantizacion o sharding multi-GPU.
- GPU recomendadas: la evaluacion se realiza en NVIDIA L4 (24 GB) para verificacion y en GPUs Hopper (H100) para triage. El modelo base, por su tamano, requiere configuraciones multi-GPU o cuantizacion agresiva.
- Cabe en consumer GPU: no disponible; improbable con el modelo base a 594B parametros sin cuantizacion extrema.
- Opciones de despliegue: PEFT (carga de adaptador LoRA), Tinker (checkpoint URI incluido), vLLM/llama.cpp/Ollama/TGI: no confirmado en la informacion proporcionada.
- Latencia y throughput: no disponible. Coste de API reportado: 0.13 USD por ejecucion de 20 tareas (bare) y 0.16 USD (con Prompt & KB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Speedup fused | Coste 20 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **este adaptador (Inkling-2-Small + RL v4)** | 594B total / 17B activo | no disponible | 3.38x | 0.13 USD | Apache 2.0 | Hugging Face (adaptador LoRA) |
| Claude Opus 5.5 | no disponible | no disponible | 2.84x | 2.89 USD | propietaria | API cerrada |
| Gemini 4 Neon | no disponible | no disponible | 2.70x | 7.37 USD | propietaria | API cerrada |
| Inkling-2-Small base | 594B total / 17B activo | no disponible | 1.10x | 0.18 USD | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especializado exclusivamente en optimizacion de kernels de GPU; no es un modelo de proposito general ni sustituye al modelo base para otras tareas.
- Solo soporta ingles; sin capacidades multilingues declaradas.
- Evaluacion limitada a KernelBench L1+L2 y pilotos en NVIDIA L4 y triage en Hopper; el rendimiento en otras arquitecturas de GPU no esta documentado.
- El adaptador reporta 3 turnos invalidos de 60 en configuracion bare y 7 en +Prompt & KB; no garantiza correccion en todos los casos.
- Riesgo de alucinacion en la generacion de codigo CUDA/Triton: la model card enfatiza la verificacion estricta en GPU, lo que implica que sin verificador los kernels pueden ser incorrectos.
- Los benchmarks comparan contra modelos cerrados (Claude Opus 5.5, Gemini 4 Neon) con configuraciones no reproducibles; la comparacion de coste depende de precios de API externos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base `thinkingmachines/Inkling-2-Small` (no confirmada en la informacion proporcionada).
- El repo ocupa 16.7 GB; el adaptador requiere el modelo base completo para inferencia.
- Los datos de benchmarks provienen de la propia model card del autor; no hay verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/infer-climb-inkling2s-v4-ceiling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset de SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Checkpoint Tinker: `tinker://d3141bb0-e597-5e59-9514-029a3b2c4894:train:0/sampler_weights/rl-final`
- Script de descarga: `python scripts/download_tinker_checkpoint.py --tinker-path tinker://d3141bb0-e597-5e59-9514-029a3b2c4894:train:0/sampler_weights/rl-final --out-dir artifacts/infer-climb-inkling2s-v4-ceiling`
- Scoreboard de resultados: `results/scoreboard_v4_complete.json` (referenciado en la model card)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
