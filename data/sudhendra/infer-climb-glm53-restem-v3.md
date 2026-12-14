# Sudhendra/infer-climb-glm53-restem-v3

## Resumen

`infer-climb-glm53-restem-v3` es un adaptador LoRA desarrollado por Sudhendra sobre el modelo base `zai-org/GLM-5.3-Flash` (arquitectura MoE de 320B parámetros totales y 18B activos). El adaptador está especializado en la optimización automática de kernels de GPU (PyTorch, Triton y CUDA) y en la generación de parches de serving, dentro del formato XML propietario del harness `infer-climb`. No es un adaptador de chat general: su dominio es la reescritura de kernels para maximizar el speedup medido en benchmarks tipo KernelBench.

El entrenamiento emplea la receta ReST-EM (Rejection Sampling Fine-Tuning con filtrado positivo) sobre rollouts on-policy verificados en GPUs NVIDIA L4, combinando prompts "bare" y prompts con conocimiento (`+Prompt & KB`). El objetivo declarado es eliminar el "prompt shift" posterior al RL, de modo que el adaptador rinda igual con y sin contexto adicional. El adaptador tiene rango LoRA 32 y alpha 32, se aplica sobre atención y MLP, y se distribuye bajo licencia Apache 2.0.

La relevancia actual reside en su enfoque de bajo coste: según la model card, alcanza 1,75× de speedup geométrico medio con un coste de API de 0,069 USD por ejecución de 20 tareas, el más barato entre los 23 runs verificados que reporta el autor, preservando un 90,0% de precisión en triaje de GPUs Hopper no vistas durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (adaptador LoRA sobre `zai-org/GLM-5.3-Flash`) |
| Parámetros totales | 320B (modelo base); adaptador LoRA `r=32, alpha=32` |
| Parámetros activos | 18B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en formato compatible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `zai-org/GLM-5.3-Flash`, un transformer con mezcla de expertos de 320B parámetros totales y 18B activos. El LoRA (`r=32`, `alpha=32`) se inserta en las capas de atención y MLP, con `train_unembed=False`. El entrenamiento se realizó mediante la API Serverless Training de Fireworks, con 2 épocas, 140 pasos de optimizador, scheduler coseno de `1e-4` a `1e-5`, AdamW (`weight_decay=0.01`, `grad_clip_norm=1.0`) y pérdida de entropía cruzada solo sobre tokens del asistente (NLL de entrenamiento de 0,744 a 0,336).

El corpus de entrenamiento (`sft_v2_glm_restem`) combina el ancla `infer-climb-sft-v1` (2.077 filas de entrenamiento y 135 de validación idénticas byte a byte) con rollouts on-policy verificados sobre 114 tareas disjuntas de KernelBench L1+L2, ejecutadas en Modal con 1× NVIDIA L4 y 2 turnos por tarea. Se generaron dos pasadas: `passA` (prompt bare `D_rl`, 79 victorias verificadas, 142 filas tras sobremuestreo 2×) y `passB` (prompt `+Prompt & KB`, 73 victorias, 130 filas). El total es de 2.349 filas y 6,51M tokens bajo la plantilla de GLM-5.3-Flash, con máximo de 8.179 tokens y cero violaciones de contaminación frente a pilot, holdout reservado, triaje Hopper e ISO-Bench. Una auditoría manual de código descartó y puso en lista negra una fila defectuosa (`kb-l2-042`, bug de indexación en Triton en el turno 2).

## Capacidades

- Generación de kernels optimizados en PyTorch, Triton y CUDA con salida XML estructurada (`<hypothesis>`, `<bound>`, `<code>` o `<patch>`).
- Razonamiento multi-turno sobre bucles de optimización de kernels (3 turnos por tarea en la evaluación).
- Aplicación de conocimiento externo (`+Prompt & KB`) para mejorar kernels fusionados de nivel L2.
- Generación de parches de serving para pipelines de inferencia.
- Triaje de GPUs (clasificación de casos de GPU Hopper) con 90,0% de precisión en 30 casos no vistos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma genérica; está acoplado al harness `infer-climb`.
- Capacidades multilingües: solo inglés.
- Modo thinking: no disponible.

## Casos de uso

- Optimización automática de kernels en producción: el adaptador recibe un kernel PyTorch o Triton y devuelve una versión reescrita con speedup medido; encaja en pipelines de CI que validen el speedup y la corrección antes de fusionar el parche.
- Aceleración de operadores fusionados L2: con contexto `+Prompt & KB` alcanza 2,23× en operadores fusionados, útil para bibliotecas de kernels que combinan varias operaciones en una sola pasada.
- Generación de parches de serving: el adaptador produce parches XML aplicables a código de serving de modelos, reduciendo el trabajo manual de ajuste de latencia.
- Triaje de incidencias en GPUs Hopper: clasifica casos de fallo o degradación con 90,0% de precisión, lo que permite priorizar la intervención humana en clústeres de entrenamiento e inferencia.
- Investigación en RL para código: sirve como punto de partida para ablaciones de RL (el autor lo usa para inicializar `infer-climb-glm53-gspo-v3`), permitiendo estudiar compresión de tokens de razonamiento y recuperación de precisión.
- Evaluación comparativa de agentes de optimización: su formato XML estructurado y su bajo coste por ejecución (0,069 USD por 20 tareas) lo hacen adecuado para benchmarks internos de agentes de código en GPUs de gama de entrada como la L4.
- Automatización de reescrituras GEMM/GEMV: aunque el autor excluye un outlier algebraico (tarea #14, 12,5×–90,8×), el adaptador puede emplearse para detectar y proponer atajos algebraicos en operaciones matriciales, siempre con validación numérica posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor en un piloto de 20 tareas KernelBench L1+L2 en 1× NVIDIA L4 (3 turnos por tarea; se excluye el outlier #14):

| Modelo | Método | Global (19 ops) | Single-op (10) | Fusionadas (9) | ≥2× / ≥3× | Tokens | Coste API | Cutoffs | Triaje (30×3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3-Flash | Base | 1,43× | 1,60× | 1,26× | 5 / 3 | 246k | 0,10 USD | 0 | 93,3% (1) |
| GLM-5.3-Flash | +Prompt & KB | 1,48× | 1,55× | 1,40× | 6 / 4 | 461k | 0,20 USD | 2 | 83,3% (11) |
| GLM-5.3-Flash | +SFT (`sft_v1`) | 1,74× | 1,63× | 1,86× | 8 / 2 | 233k | 0,09 USD | 1 | 86,7% (0) |
| GLM-5.3-Flash | +RL (CISPO v1, bare) | 1,81× | 1,26× | 2,71× | 10 / 6 | 229k | 0,09 USD | 0 | 90,0% (0) |
| GLM-5.3-Flash | +RL (GSPO-6, bare / +KB) | 1,58× / 1,82× | 2,00× / 1,85× | 1,21× / 1,79× | 8/3 · 9/4 | 224k / 246k | 0,09 USD | 0 / 1 | 90,0% (0) |
| **GLM-5.3-Flash** | **+ReST-EM v3 (bare) (este adaptador)** | **1,75×** | **1,86×** | **1,63×** | **9 / 2** | **188k** | **0,07 USD** | **4** | **90,0% (0)** |
| **GLM-5.3-Flash** | **+ReST-EM v3 (+Prompt & KB) (este adaptador)** | **1,75×** | **1,41×** | **2,23×** | **10 / 3** | **209k** | **0,07 USD** | **4** | — |
| GLM-5.3-Flash | +RL (`infer-climb-glm53-gspo-v3`, bare / +KB) | 1,61× / 1,63× | 1,38× / 1,45× | 1,91× / 1,84× | 8 / 2 | 157k / 164k | 0,05 USD | 1 / 0 | 93,3% (0) |
| Inkling-2-Small | +RL (GSPO v4, 16k, bare) | 2,22× | 1,52× | 3,38× | 13 / 8 | 180k | 0,13 USD | 0 | 93,3% (0) |
| Claude Opus 5.5 | Base | 2,38× | 2,02× | 2,84× | 13 / 9 | 219k | 2,89 USD | 0 | 93,3% (0) |
| Gemini 4 Neon | Base | 2,26× | 1,93× | 2,70× | 13 / 9 | 561k | 7,37 USD | 3 | 93,3% (0) |

Totales de 20 operaciones incluyendo el outlier #14: `GLM +ReST-EM v3` 1,90× bare / 1,70× `+KB`; `GLM +GSPO v3` 1,57× bare / 1,59× `+KB`.

## Requisitos de hardware

- El adaptador LoRA ocupa 5,1 GB en el repositorio; el modelo base GLM-5.3-Flash (320B totales, 18B activos) requiere infraestructura de gran escala.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo base, no cabe en GPUs de consumo.
- GPU recomendadas: NVIDIA L4 (usada en la evaluación), H100 y B200 (mencionadas como objetivo de pruebas futuras); A100 no se cita explícitamente.
- Cabe en GPU de consumo: no, el modelo base de 320B no cabe en RTX 4090 ni similares.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; el autor reporta coste de API de 0,069 USD por ejecución de 20 tareas y 188k–209k tokens por ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global (19 ops) | Triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `infer-climb-glm53-restem-v3` (este) | 320B / 18B activos (base) | no disponible | 1,75× | 90,0% | Apache 2.0 | Hugging Face |
| `infer-climb-glm53-gspo-v3` | 320B / 18B activos (base) | no disponible | 1,61× / 1,63× | 93,3% | no disponible | Hugging Face (mismo autor) |
| `Inkling-2-Small` + RL | no disponible | 16k | 2,22× | 93,3% | no disponible | no disponible |
| `Claude Opus 5.5` (base) | no disponible | no disponible | 2,38× | 93,3% | propietaria | API |
| `Gemini 4 Neon` (base) | no disponible | no disponible | 2,26× | 93,3% | propietaria | API |

## Limitaciones y advertencias

- Evaluación con una sola semilla sobre un piloto de 20 tareas en L4 (3 turnos por tarea); los resultados en H100, B200 o holdouts mayores pueden diferir.
- ReST-EM positivo no penaliza directamente los turnos inválidos o con fallo (16–18 inválidos de 60 frente a 7 en `Inkling +GSPO v2`).
- Especializado en bucles de kernels PyTorch/Triton/CUDA y parches de serving bajo el formato XML de `infer-climb`; no es un adaptador de chat general.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en la generación de código: el propio autor detectó y descartó una fila defectuosa por un bug de indexación en Triton, lo que subraya la necesidad de validación numérica y de speedup antes de aceptar cualquier parche.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base `zai-org/GLM-5.3-Flash` debe verificarse por separado.
- El adaptador depende del harness `infer-climb` y de su formato de prompt; su uso fuera de ese entorno no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sudhendra/infer-climb-glm53-restem-v3
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Adaptador RL de seguimiento (mismo autor): `infer-climb-glm53-gspo-v3` (referenciado en la model card; URL no disponible)
- Resultados completos: `results/scoreboard_v4_complete.json` (ruta dentro del repositorio, no disponible como enlace directo)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
