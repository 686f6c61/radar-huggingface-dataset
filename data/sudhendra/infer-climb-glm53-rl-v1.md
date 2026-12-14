# Sudhendra/infer-climb-glm53-rl-v1

## Resumen

`infer-climb-glm53-rl-v1` es un adaptador LoRA desarrollado por Sudhendra sobre el modelo base `zai-org/GLM-5.3-Flash`, un transformer de tipo Mixture of Experts con 320.000 millones de parametros totales y 18.000 millones activos. El adaptador se ha entrenado mediante un proceso en dos etapas (SFT seguido de RL con CISPO sobre GPUs reales) para una tarea muy concreta: la optimizacion iterativa de kernels CUDA y Triton en PyTorch dentro del bucle de agente `infer-climb`. No es un adaptador de chat generalista, sino una especializacion orientada a la generacion y reparacion de codigo de bajo nivel con verificacion en hardware.

La relevancia del modelo reside en su enfoque de evaluacion: no se limita a generar codigo, sino que se entrena con rollouts ejecutados en una GPU NVIDIA L4 aislada (con lint AST, comprobacion de exactitud multi-semilla, control de VRAM pico y cronometraje ABBA con ruido minimo del 0,5 %). Sobre un piloto de 20 tareas en L4 alcanza un speedup geomean global de 1,81x (2,71x en kernels fusionados multi-operacion) con un coste de API de 0,09 USD por ejecucion de 20 tareas, frente a los 2,89 USD de Claude Opus 5.5 o los 7,37 USD de Gemini 4 Neon. El adaptador pesa 5,1 GB y se distribuye bajo licencia Apache-2.0.

El modelo esta pensado para ingenieros que trabajan en optimizacion de inferencia y necesitan un agente capaz de proponer, medir y corregir kernels de forma autonoma y economica, manteniendo ademas una precision del 90,0 % en tareas de triaje sobre casos de servicio en GPU Hopper no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base `zai-org/GLM-5.3-Flash`) |
| Parametros totales | 320.000 millones (modelo base); adaptador LoRA de 5,1 GB |
| Parametros activos | 18.000 millones (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | r=32, alpha=32, sobre atencion y MLP (`train_unembed=False`) |
| Libreria | peft |
| Modelo base | zai-org/GLM-5.3-Flash |
| Dataset de entrenamiento | Sudhendra/infer-climb-sft-v1 (2.077 filas train / 135 val; 6,04 M tokens) |
| Region | us |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre las capas de atencion y MLP del modelo base GLM-5.3-Flash, que es un transformer MoE de 320B totales y 18B activos. El entrenamiento se realizo en dos etapas. La primera, SFT, se ejecuto mediante la API Fireworks Serverless Training sobre el dataset `Sudhendra/infer-climb-sft-v1` (2.077 filas de entrenamiento, 135 de validacion, 6,04 M tokens, sin violaciones de contaminacion), con 2 epocas, 126 pasos de optimizador, LR coseno de 1e-4 a 1e-5, AdamW con weight decay 0,01 y grad clip 1,0, usando perdida cross-entropy solo sobre el turno del asistente (NLL de entrenamiento de 0,719 a 0,461).

La segunda etapa es un RL multi-turno con CISPO ejecutado sobre GPUs reales (live-GPU). Se parte del estado de optimizador y pesos de la etapa SFT y se entrenan 153 tareas disjuntas de KernelBench, con 20 pasos de 4 tareas x 4 rollouts x 2 turnos (32 ensayos reales en GPU por paso, 1.109.963 tokens de completado), temperatura 0,8, top_p 0,95 y max_tokens 4.096. El objetivo CISPO usa normalizacion de ventaja relativa por grupo, warmup de LR de 1e-5 a 2e-5 y decaimiento coseno hasta 5e-6. El verificador en vivo corre en Modal sobre una NVIDIA L4 en subproceso aislado, con lint AST/CUDA-graph, exactitud multi-semilla, puerta de VRAM pico, cronometraje ABBA con flush de L2 (suelo de ruido del 0,5 %) y bonificaciones por recuperacion de bugs en el turno 2 (+0,35) y por apilamiento de optimizaciones.

## Capacidades

- Generacion y optimizacion de kernels CUDA y Triton para PyTorch, con salida estructurada en XML (`<hypothesis>`, `<bound>`, `<code>` o `<patch>`).
- Razonamiento multi-turno orientado a la reparacion de errores: el modelo propone un kernel, recibe el resultado de la verificacion y corrige en el turno 2.
- Triaje de casos de servicio en GPU: clasificacion en `keep`, `fix_bug` o `reject` sobre casos de kernel y serving (precision del 90,0 % en 30 casos Hopper no vistos).
- Generacion de parches de codigo para infraestructura de serving e inferencia.
- Capacidad de apilamiento de optimizaciones (aplicar varias mejoras sobre un mismo kernel y medir el efecto combinado).
- Capacidades multilingues: solo ingles.
- No incluye tool calling generico ni function calling fuera del formato XML de `infer-climb`; no es un adaptador de chat generalista.

## Casos de uso

- Optimizacion automatica de kernels de inferencia: el adaptador se integra en el bucle `infer-climb` para proponer variantes de kernels Triton o CUDA, medirlas en una GPU real y quedarse con la de mayor speedup. Es adecuado porque el entrenamiento RL se realizo precisamente contra un verificador en hardware con cronometraje de bajo ruido.
- Reduccion de coste en pipelines de optimizacion: con un coste de 0,09 USD por ejecucion de 20 tareas frente a 2,89-7,37 USD de modelos frontera, permite iterar muchas mas veces sobre el mismo presupuesto. Util para equipos con ciclos de experimentacion largos.
- Triaje de incidencias en produccion de serving: clasificar automaticamente casos de kernel o serving como mantener, corregir o rechazar antes de escalar a un ingeniero, con una precision del 90,0 % en casos Hopper no vistos.
- Generacion de parches para kernels fusionados: el adaptador destaca en kernels multi-operacion fusionados (2,71x geomean), por lo que encaja en la optimizacion de pipelines de atencion, normalizacion o GEMM fusionados.
- Formacion y evaluacion de agentes de codigo: sirve como referencia reproducible para investigar RL sobre entornos de ejecucion reales (live-GPU RL) y comparar objetivos CISPO, GSPO o ReST-EM.
- Automatizacion de la recuperacion de bugs en codigo de bajo nivel: el bono de recuperacion en el turno 2 entrena al modelo para diagnosticar y corregir fallos de compilacion o de exactitud numerica sin intervencion humana.
- Benchmarking interno de modelos de codigo: el arnes y el verificador de `infer-climb` permiten comparar adaptadores y modelos frontera bajo las mismas condiciones de medicion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un piloto de 20 tareas en NVIDIA L4 (3 turnos por tarea, 19 operaciones tras excluir un outlier algebraico). La columna de triaje corresponde a 30 casos Hopper (`sm_90a`) no vistos, 3 repeticiones cada uno, con baseline mayoritario del 46,7 %.

| Modelo | Metodo | Global (19 ops) | Single-op (10) | Fusionadas (9) | >=2x / >=3x | Tokens | Coste API | Cutoffs | Triaje (30x3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3-Flash | Base | 1,43x | 1,60x | 1,26x | 5 / 3 | 246k | 0,10 USD | 0 | 93,3 % (1) |
| GLM-5.3-Flash | +Prompt & KB | 1,48x | 1,55x | 1,40x | 6 / 4 | 461k | 0,20 USD | 2 | 83,3 % (11) |
| GLM-5.3-Flash | +SFT | 1,74x | 1,63x | 1,86x | 8 / 2 | 233k | 0,09 USD | 1 | 86,7 % (0) |
| **GLM-5.3-Flash** | **+RL (CISPO v1, bare) (este adaptador)** | **1,81x** | **1,26x** | **2,71x** | **10 / 6** | **229k** | **0,09 USD** | **0** | **90,0 % (0)** |
| GLM-5.3-Flash | +RL (CISPO v1, bare, verificador v4) | 1,78x | 1,82x | 1,74x | 10 / 1 | 200k | 0,08 USD | 3 | no disponible |
| GLM-5.3-Flash | +RL (CISPO v1, +Prompt & KB) | 1,71x | 1,57x | 1,88x | 9 / 1 | 229k | 0,08 USD | 0 | no disponible |
| GLM-5.3-Flash | +RL (GSPO-6, bare) | 1,58x | 2,00x | 1,21x | 8 / 3 | 224k | 0,09 USD | 0 | 90,0 % (0) |
| GLM-5.3-Flash | +RL (GSPO-6, +Prompt & KB) | 1,82x | 1,85x | 1,79x | 9 / 4 | 246k | 0,09 USD | 1 | no disponible |
| GLM-5.3-Flash | +ReST-EM v3 (mixed SFT, bare) | 1,75x | 1,86x | 1,63x | 9 / 2 | 188k | 0,07 USD | 4 | 90,0 % (0) |
| GLM-5.3-Flash | +ReST-EM v3 (mixed SFT, +Prompt & KB) | 1,75x | 1,41x | 2,23x | 10 / 3 | 209k | 0,07 USD | 4 | no disponible |
| GLM-5.3-Flash | +RL (GSPO v3 + Replay, bare / +KB) | 1,61x / 1,63x | 1,38x / 1,45x | 1,91x / 1,84x | 8 / 2 | 157k / 164k | 0,05 USD | 1 / 0 | 93,3 % (0) |
| Inkling-2-Small | +RL (GSPO v4, 16k, bare) | 2,22x | 1,52x | 3,38x | 13 / 8 | 180k | 0,13 USD | 0 | 93,3 % (0) |
| Claude Opus 5.5 | Base | 2,38x | 2,02x | 2,84x | 13 / 9 | 219k | 2,89 USD | 0 | 93,3 % (0) |
| Claude Opus 5.5 | +Prompt & KB | 2,67x | 1,95x | 3,79x | 15 / 11 | 300k | 3,87 USD | 0 | 93,3 % (0) |
| Gemini 4 Neon | Base | 2,26x | 1,93x | 2,70x | 13 / 9 | 561k | 7,37 USD | 3 | 93,3 % (0) |
| Gemini 4 Neon | +Prompt & KB | 2,93x | 1,98x | 4,54x | 15 / 13 | 715k | 8,96 USD | 1 | 93,3 % (0) |

Totales de 20 tareas incluyendo el outlier `#14` (reescritura GEMM a GEMV, 12,5x-90,8x): GLM +CISPO v1 1,76x; GLM +GSPO-6 +Prompt & KB 1,97x; Inkling +GSPO v2-12 2,26x; Opus Base/+Prompt 2,59x/2,89x; Neon Base/+Prompt 2,47x/3,16x.

## Requisitos de hardware

- El adaptador LoRA ocupa 5,1 GB, pero la inferencia requiere cargar el modelo base GLM-5.3-Flash completo (320B totales, 18B activos). No es viable en GPUs de consumo.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; por el tamano (320B) se requiere un despliegue multi-GPU o cuantizacion agresiva, pero no se han publicado cifras concretas.
- GPU recomendadas: el autor evalua sobre NVIDIA L4 (verificador) y casos Hopper `sm_90a` (triaje). Para servir el modelo base se necesitarian GPUs de clase A100/H100 o superiores; no se especifica configuracion exacta.
- No cabe en GPUs de consumo (RTX 4090, etc.) por el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; no se documentan opciones de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. El coste de API reportado (0,09 USD por 20 tareas, 229k tokens) corresponde a la evaluacion del autor, no a un despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (global 19 ops) | Coste API | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **infer-climb-glm53-rl-v1** (este) | 320B totales / 18B activos (base) + LoRA | no disponible | 1,81x (2,71x fusionadas) | 0,09 USD | Apache-2.0 | Hugging Face (adaptador) |
| GLM-5.3-Flash +SFT (mismo autor) | 320B / 18B activos | no disponible | 1,74x | 0,09 USD | Apache-2.0 | Hugging Face |
| GLM-5.3-Flash +RL (GSPO-6, +Prompt & KB) | 320B / 18B activos | no disponible | 1,82x | 0,09 USD | Apache-2.0 | Hugging Face |
| Inkling-2-Small +RL (GSPO v4) | no disponible | no disponible | 2,22x | 0,13 USD | no disponible | no disponible |
| Claude Opus 5.5 (base) | no disponible | no disponible | 2,38x | 2,89 USD | propietaria | API Anthropic |
| Gemini 4 Neon (base) | no disponible | no disponible | 2,26x | 7,37 USD | propietaria | API Google |

El adaptador es competitivo en coste (hasta 82 veces mas barato que Gemini 4 Neon y 32 veces mas barato que Claude Opus 5.5) y en kernels fusionados, aunque cede en rendimiento global frente a los modelos frontera y frente a Inkling-2-Small. Frente a otras variantes del mismo autor (GSPO-6, ReST-EM), el CISPO v1 destaca en fusionadas y en ausencia de cutoffs.

## Limitaciones y advertencias

- Evaluacion con una sola semilla sobre un piloto de 20 tareas en L4 con 3 turnos por tarea; los resultados en H100/B200 o en conjuntos mayores pueden diferir.
- Bajo la mezcla de tareas centrada en kernels fusionados, el adaptador sacrifica rendimiento en operaciones sueltas (single-op baja de 1,63x a 1,26x); para cargas L1 de una sola operacion el autor recomienda `infer-climb-glm53-gspo6-v2` (2,00x en L1).
- Especializado en el formato XML de `infer-climb` para bucles de kernel y parches de serving en PyTorch/Triton/CUDA; no es un adaptador de chat general.
- Solo soporta ingles.
- Anadir `+Prompt & KB` en inferencia reduce el speedup en fusionadas (de 2,71x a 1,88x); el autor recomienda no inyectar KB externa.
- El adaptador depende del modelo base GLM-5.3-Flash, cuyo acceso y condiciones de despliegue no se detallan en la informacion disponible.
- Riesgo de alucinacion en la generacion de codigo CUDA/Triton: el propio diseno del entrenamiento asume verificacion en hardware, por lo que no debe usarse sin un verificador que ejecute y mida los kernels propuestos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no especificadas.
- El adaptador no incluye los pesos del modelo base; hay que descargarlo por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Sudhendra/infer-climb-glm53-rl-v1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset de SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Resultados archivados: `results/scoreboard_v4_complete.json` (referenciado en la model card, sin URL publica en la informacion disponible)
- Codigo del arnes y verificador `infer-climb` (Apache-2.0): sin URL publica en la informacion disponible
- Paper, blog o demo: no disponible
