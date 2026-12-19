# Sudhendra/infer-climb-inkling2s-v4-ceiling

## Resumen

`infer-climb-inkling2s-v4-ceiling` es un adaptador LoRA (r=32, alpha=32) publicado por el usuario Sudhendra sobre el modelo base `thinkingmachines/Inkling-2-Small`, un transformer MoE de 594B parametros totales y 17B activos. El adaptador esta especializado en la optimizacion de kernels de GPU: genera codigo CUDA/Triton que acelera operadores de KernelBench evaluados en GPU NVIDIA L4 reales.

El entrenamiento combina una fase SFT de una epoca sobre un corpus auditado de 2.383 filas (mezcla de respuestas sin contexto y con base de conocimiento) seguida de 10 pasos de RL con GSPO sobre GPU en vivo, con replay de SFT de alto razonamiento para evitar la compresion de tokens de pensamiento. El resultado es un adaptador que, segun la model card, alcanza un speedup geomean de 2,22x en 19 operadores (2,62x en los 20) y 3,38x en kernels fusionados, con 93,3% de acierto en triaje de casos Hopper no vistos.

Es relevante ahora porque demuestra un flujo de RL con verificacion en vivo sobre kernels reales (no simulados) con un coste de 0,13 USD por ejecucion de 20 tareas, muy inferior al de modelos frontera como Claude Opus 5.5 (2,89 USD) o Gemini 4 Neon (7,37 USD) segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `thinkingmachines/Inkling-2-Small`); adaptador LoRA sobre atencion y MLP |
| Parametros totales | 594B (modelo base) |
| Parametros activos | 17B (modelo base, MoE) |
| Longitud de contexto | no disponible (se menciona paridad de 16k tokens de salida en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 16,7 GB |
| Libreria | peft |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Dataset de entrenamiento | Sudhendra/infer-climb-sft-v1 |
| Rank / alpha LoRA | r=32, alpha=32 |
| Descargas / likes | 16 / 0 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `Inkling-2-Small`, un MoE de 594B parametros totales con 17B activos. El LoRA (r=32, alpha=32) se inserta en las capas de atencion y MLP, con `train_unembed=False`. El entrenamiento se divide en dos fases.

La fase 1 es un SFT de una epoca (85 pasos de optimizador) sobre un corpus auditado de 2.383 filas de entrenamiento y 135 de validacion byte-identicas, compuesto por 2.077 filas del ancla `Sudhendra/infer-climb-sft-v1` mas victorias verificadas en Modal L4 sobre 114 tareas L1+L2 disjuntas. La NLL de validacion baja de 0,603 a 0,443. Se detiene intencionadamente antes del colapso de entropia de la segunda epoca para preservar margen de exploracion en la fase RL.

La fase 2 aplica 10 pasos de GSPO RL multi-turno con GPU en vivo sobre 111 tareas KernelBench L1+L2 disjuntas (estratificadas 2 L1 + 2 L2 por paso). Cada paso ejecuta 4 tareas x 6 rollouts x 3 turnos (72 ensayos de GPU por paso, 720 datums entrenados, 1.192.774 tokens de completion). Se usa `mixed_kb_prob=0.5`, temperatura 0,8, top_p 0,95, `loss_fn="gspo"` con `sequence_ratio_mask=True`, credito por turno con gamma=0,4, `adv_std_floor=0,25`, `adv_clip=3,0` y LR coseno de 1,2e-5 a 4e-6. Cada 2 pasos RL se intercala replay de SFT de alto razonamiento (8 datums filtrados a >=1.400 tokens, pool de 1.904 filas) a 0,25x del LR de RL, lo que evita la compresion de tokens de pensamiento y eleva el triaje Hopper no visto al 93,3%.

El verificador `v4` ejecuta cada kernel en un contenedor Modal 1x NVIDIA L4 aislado (`block_network=True`, `restrict_modal_access=True`) con lint AST/CUDA-graph, huella de tensores de entrada, paridad estricta de forma y dtype, exactitud multi-semilla con sonda negativa auto-gated, control de VRAM pico y temporizacion ABBA emparejada con suelo de ruido del 0,5%.

## Capacidades

- Generacion de codigo CUDA y Triton para optimizacion de kernels de GPU.
- Razonamiento multi-turno con hasta 3 turnos por tarea en el flujo de entrenamiento.
- Modo de pensamiento extendido (etiquetas think), preservado mediante replay de SFT de alto razonamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a tareas de optimizacion iterativa con verificacion en vivo.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: verificacion anti-hack de 6 puertas (paridad de forma/dtype, exactitud multi-semilla, sonda negativa, control de VRAM, temporizacion ABBA).

## Casos de uso

- Optimizacion automatica de kernels CUDA en produccion: el adaptador genera y refina kernels fusionados que alcanzan 3,38x de speedup geomean en operadores fusionados de KernelBench, con verificacion de paridad de forma y dtype antes de integrar en un pipeline de compilacion.
- Generacion de kernels Triton para modelos de lenguaje: el modelo base MoE y el adaptador estan entrenados sobre tareas KernelBench L1+L2, por lo que son adecuados para reescribir operadores de atencion o normalizacion en Triton con verificacion en GPU real.
- Triaje de fallos en GPU Hopper: el adaptador alcanza 93,3% de acierto en 30 casos de triaje Hopper no vistos, util para clasificar errores de compilacion o de ejecucion en clusters de entrenamiento.
- Pipeline de RL con verificacion en vivo: el recipe (SFT + GSPO con verificador Modal L4) sirve como plantilla para entrenar adaptadores sobre otros modelos base con recompensas medidas en hardware real.
- Evaluacion comparativa de coste/rendimiento: con 0,13 USD por ejecucion de 20 tareas frente a 2,89 USD de Claude Opus 5.5, es adecuado para experimentos de optimizacion de kernels a gran escala con presupuesto limitado.
- Generacion de codigo con base de conocimiento: el modo `+Prompt & KB` mantiene 2,14x de speedup global y 2,87x en kernels fusionados, util cuando se dispone de documentacion tecnica de la GPU objetivo.
- Investigacion en compresion de tokens de pensamiento: el replay de SFT de alto razonamiento documentado en la model card permite estudiar como preservar cadenas de razonamiento largas durante RL.

## Benchmarks y rendimiento

Datos de la model card (evaluacion en Modal 1x NVIDIA L4, paridad exacta de 16k tokens de salida, 3 turnos por tarea):

| Modelo | Metodo | Overall (19 ops) | All 20 | Single-Op (10) | Fused Ops (9) | Kept / Invalid (de 60) | Tokens (Think) | Coste API | Cutoffs | Triage Acc (30x3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Inkling-2-Small | Base | 1,32x | 1,48x | 1,55x | 1,10x | 20 / 5 | 222k (116k) | 0,18 USD | 0 | 86,7% (5) |
| Inkling-2-Small | +Prompt & KB | 1,37x | 1,53x | 1,51x | 1,23x | 20 / 11 | 332k (169k) | 0,25 USD | 0 | 80,0% (12) |
| Inkling-2-Small | +SFT | 1,65x | 1,61x | 1,45x | 1,91x | 24 / 12 | 240k (94k) | 0,19 USD | 2 | 86,7% (0) |
| Inkling-2-Small | +RL (GSPO v2-12, bare) | 2,06x | 2,26x | 1,48x | 2,97x | 24 / 7 | 183k (45k) | 0,13 USD | 0 | 86,7% (0) |
| Inkling-2-Small | +RL (GSPO v4, 8k, bare) | 1,95x | 2,32x | 1,52x | 2,57x | 27 / 9 | 201k (65k) | 0,15 USD | 3 | no disponible |
| Inkling-2-Small | +RL (GSPO v4, 16k, bare) (este adaptador) | 2,22x | 2,62x | 1,52x | 3,38x | 34 / 3 | 180k (47k) | 0,13 USD | 0 | 93,3% (0) |
| Inkling-2-Small | +RL (GSPO v4, 16k, +Prompt & KB) (este adaptador) | 2,14x | 2,29x | 1,64x | 2,87x | 32 / 7 | 231k (78k) | 0,16 USD | 1 | no disponible |
| Claude Opus 5.5 | Base (original / fixed-tb) | 2,38x / 2,38x | 2,59x / 2,54x | 2,02x / 2,17x | 2,84x / 2,64x | 38 / 6 · 38 / 3 | 219k / 215k | 2,89 / 2,78 USD | 0 / 0 | 93,3% (0) |
| Claude Opus 5.5 | +Prompt & KB | 2,67x | 2,89x | 1,95x | 3,79x | 38 / 4 | 300k (72k) | 3,87 USD | 0 | 93,3% (0) |
| Gemini 4 Neon | Base | 2,70x (fused) | no disponible | no disponible | 2,70x | no disponible | no disponible | 7,37 USD | no disponible | no disponible |

Nota: la model card indica que el adaptador supera a Claude Opus 5.5 en +0,54x y a Gemini 4 Neon en +0,68x en kernels fusionados, usando menos tokens que Opus 5.5 (180k frente a 219k). Los resultados detallados de las 34 ejecuciones verificadas estan en `results/scoreboard_v4_complete.json` del repositorio GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es un MoE de 594B parametros totales y 17B activos; el adaptador LoRA ocupa 16,7 GB en safetensors. La inferencia requiere cargar el modelo base completo o su version cuantizada, por lo que la VRAM necesaria depende de la cuantizacion elegida (no especificada).
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion del autor) y NVIDIA Hopper (usada en el triaje). El modelo base MoE de 17B activos sugiere GPUs de centro de datos con al menos 80 GB de VRAM en precision completa; no se dispone de datos de despliegue en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: el adaptador es PEFT/LoRA sobre safetensors, compatible con vLLM, TGI y llama.cpp en la medida en que estos soporten el modelo base `thinkingmachines/Inkling-2-Small` y adaptadores PEFT. El autor proporciona un script de exportacion `scripts/download_tinker_checkpoint.py` para descargar el checkpoint desde Tinker.
- Latencia y throughput estimados: no disponible. La evaluacion reporta coste por ejecucion (0,13 USD por 20 tareas) y speedup de kernels generados, no latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (19 ops) | Fused Ops | Coste API | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `infer-climb-inkling2s-v4-ceiling` (este adaptador) | 594B total / 17B activos (base) | no disponible | 2,22x | 3,38x | 0,13 USD | Apache 2.0 | Hugging Face + Tinker |
| `Inkling-2-Small` base | 594B total / 17B activos | no disponible | 1,32x | 1,10x | 0,18 USD | no disponible | Hugging Face |
| `Inkling-2-Small` + SFT | 594B total / 17B activos | no disponible | 1,65x | 1,91x | 0,19 USD | no disponible | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | 2,38x | 2,84x | 2,89 USD | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | no disponible | 2,70x | 7,37 USD | propietaria | API |

La comparativa se limita a los datos publicados en la model card. No se dispone de informacion sobre otros adaptadores LoRA comparables para el mismo modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El adaptador esta especializado en generacion de kernels CUDA/Triton para KernelBench L1+L2; su rendimiento fuera de ese dominio no esta documentado.
- Los benchmarks provienen de una evaluacion en Modal 1x NVIDIA L4 con 3 turnos por tarea y paridad de 16k tokens de salida; no se han publicado resultados en otras GPUs (salvo el triaje Hopper) ni con otras configuraciones.
- Riesgo de alucinacion en codigo CUDA: el verificador anti-hack de 6 puertas existe precisamente para detectar kernels que parecen correctos pero no lo son; en produccion es necesario mantener verificacion de paridad de forma, dtype y exactitud multi-semilla.
- El adaptador se distribuye como PEFT/LoRA sobre un modelo base MoE de 594B parametros totales; el despliegue requiere cargar el modelo base completo o cuantizado, con el coste de VRAM asociado.
- La licencia Apache 2.0 aplica al adaptador; la licencia del modelo base `thinkingmachines/Inkling-2-Small` no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- El repositorio tiene solo 16 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto reciente sin validacion independiente de la comunidad.
- Los costes por ejecucion (0,13 USD) y los speedups reportados son mediciones del autor en su infraestructura; no se dispone de replicacion externa.
- El checkpoint se distribuye tambien como URI de Tinker (`tinker://d3141bb0-e597-5e59-9514-029a3b2c4894:train:0/sampler_weights/rl-final`); la disponibilidad a largo plazo de ese URI no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/infer-climb-inkling2s-v4-ceiling
- Repositorio GitHub (codigo y verificador anti-hack de 6 puertas): https://github.com/Sudhendra/infer-climb
- Write-up tecnico y ablaciones: https://sudhendrak.com/writing/infer-climb-live-gpu-rl-kernels/
- Dataset SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Checkpoint Tinker: `tinker://d3141bb0-e597-5e59-9514-029a3b2c4894:train:0/sampler_weights/rl-final`
