# Sudhendra/infer-climb-inkling2s-gspo-v2

## Resumen

`infer-climb-inkling2s-gspo-v2` es un adaptador LoRA de PEFT sobre el modelo base `thinkingmachines/Inkling-2-Small`, un transformer MoE de 594B parámetros totales y 17B activos. Lo desarrolla el usuario Sudhendra y está especializado en una tarea muy concreta: la optimización multi-turno de kernels CUDA y Triton en GPUs NVIDIA, dentro del pipeline denominado `infer-climb`. El adaptador se entrena en dos fases: un SFT supervisado y después un RL con GSPO (Group Sequence Policy Optimization) ejecutado contra GPUs reales (Modal 1× L4) con verificación automática de correctitud y tiempos.

La relevancia del modelo no está en capacidades generales, sino en el coste y la eficiencia: según la model card, alcanza un speedup geomean de 2,06× en 19 operadores de KernelBench con un coste de 0,13 USD por ejecución de 20 tareas, frente a 2,89 USD de Claude Opus 5.5 y 7,37 USD de Gemini 4 Neon para resultados comparables. Es, por tanto, un ejemplo de adaptación por RL de un modelo open source para una tarea de ingeniería de rendimiento muy vertical.

El adaptador tiene 8,3 GB de pesos, licencia Apache 2.0, soporte únicamente en inglés y está pensado para integrarse en pipelines de generación y evaluación de kernels, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `thinkingmachines/Inkling-2-Small`) con adaptador LoRA `r=32, alpha=32` sobre atención y MLP |
| Parametros totales | 594B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | 17B (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador se distribuye en precisión de entrenamiento) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Small`, un MoE de 594B parámetros totales con 17B activos. El LoRA se inserta en las capas de atención y MLP con rango 32 y alpha 32, con `train_unembed=False`. El entrenamiento se hizo en dos etapas. La primera es un SFT sobre el dataset `Sudhendra/infer-climb-sft-v1` (2.077 filas de entrenamiento, 135 de validación, 6,04M tokens, sin violaciones de contaminación), con 2 épocas, 154 pasos de optimizador, LR coseno de 1e-4 a 1e-5, AdamW con weight decay 0,01 y grad clip 1,0, y pérdida de entropía cruzada solo sobre el turno del asistente (NLL de 0,618 a 0,363).

La segunda etapa es un RL GSPO multi-turno con GPUs reales en el bucle. Se usan 153 tareas disjuntas de KernelBench estratificadas por nivel L1/L2/L3, 12 pasos con 4 tareas por paso y 6 rollouts por tarea, 3 turnos por tarea, lo que da 72 ensayos reales de GPU por paso (804 datums entrenados, 1.447.799 tokens de completado). El objetivo es GSPO a nivel de secuencia con crédito por turno (`gamma=0.4`), `adv_std_floor=0.25`, `adv_clip=3.0`, `reward_cap=6.0` y LR coseno de 2e-5 a 1e-5. El verificador en vivo corre en un subproceso aislado en Modal 1× L4 con lint estático AST y de CUDA graph, guardas de mutación de entrada e idempotencia, exactitud multi-semilla, puerta de VRAM pico y temporización ABBA emparejada con vaciado de L2 y suelo de ruido del 0,5%.

La innovación principal es precisamente ese bucle de RL con verificación física: el modelo recibe recompensa solo si el kernel compila, es correcto y mejora el tiempo medido en hardware real, no en un simulador.

## Capacidades

- Generación de código CUDA y Triton para kernels de GPU, con estructura de salida XML (`<hypothesis>`, `<bound>`, `<code>` o `<patch>`).
- Razonamiento multi-turno sobre el mismo kernel: propone hipótesis, cota de rendimiento, implementación y parche iterativo.
- Optimización de rendimiento medida: el objetivo de entrenamiento es el speedup geométrico verificado en GPU.
- Triage de casos de GPU Hopper (`sm_90a`): clasificación `keep` / `fix_bug` / `reject` sobre 30 casos no vistos, con 86,7% de acierto en la versión v2-12.
- Razonamiento interno extenso (45k tokens de razonamiento en la ejecución de referencia de 183k tokens totales).
- No soporta tool calling genérico, agentes de propósito general, visión, audio ni otros idiomas distintos del inglés según la información disponible.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Optimización automática de kernels en producción: dado un kernel CUDA o Triton de referencia, el adaptador itera hasta 3 turnos proponiendo versiones más rápidas y verificables, con speedups medidos de 2,06× de media en el piloto de 19 operadores. Es adecuado porque el entrenamiento RL se hizo contra un verificador de correctitud y tiempo real.
- Mejora de kernels fusionados multi-operador: en las 9 operaciones fusionadas del piloto alcanza 2,97× de geomean, por lo que encaja en pipelines de fusión de operadores (por ejemplo, cadenas elementwise + reducción) donde el margen de mejora es mayor.
- Triage de incidencias en GPUs Hopper: clasificar casos de serving y kernels en `keep`, `fix_bug` o `reject` con 86,7% de acierto sobre 30 casos no vistos; útil como primer filtro en un pipeline de revisión de PRs de kernels.
- Reducción de coste frente a APIs propietarias: sustituir llamadas a Claude Opus 5.5 o Gemini 4 Neon en la fase de generación de kernels por este adaptador, con un coste declarado de 0,13 USD por ejecución de 20 tareas frente a 2,89 y 7,37 USD respectivamente.
- Generación de parches incrementales: el formato de salida admite `<patch>`, lo que permite integrar el adaptador en un bucle de reparación sobre código existente en lugar de reescribir el kernel completo.
- Investigación en RL para código: el adaptador y su receta (SFT + GSPO con verificador físico) sirven como punto de partida reproducible para estudiar recompensas basadas en rendimiento medido, con métricas por paso y por turno documentadas.
- Evaluación comparativa de métodos de RL: la model card publica resultados de CISPO, DAPO, GSPO y ReST-EM sobre el mismo base y holdout, lo que permite usar el adaptador como referencia en estudios de algoritmos de RL.

## Benchmarks y rendimiento

Resultados del piloto en Modal 1× NVIDIA L4, 20 tareas de KernelBench con 3 turnos por tarea (se excluye un outlier algebraico en la tarea #14; los totales con outlier se indican aparte en la model card):

| Modelo | Método | Overall (19 ops) | Single-op (10) | Fusionadas (9) | ≥2× / ≥3× | Tokens | Coste API | Cutoffs | Triage (30×3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Inkling-2-Small | Base | 1,32× | 1,55× | 1,10× | 4 / 2 | 222k | 0,18 USD | 0 | 86,7% |
| Inkling-2-Small | +Prompt & KB | 1,37× | 1,51× | 1,23× | 5 / 2 | 332k | 0,25 USD | 0 | 80,0% |
| Inkling-2-Small | +SFT | 1,65× | 1,45× | 1,91× | 7 / 3 | 240k | 0,19 USD | 2 | 86,7% |
| Inkling-2-Small | +RL (CISPO v1) | 1,94× | 1,52× | 2,55× | 10 / 5 | 224k | 0,17 USD | 0 | 90,0% |
| Inkling-2-Small | +RL (DAPO v2) | 1,87× | 1,42× | 2,54× | 10 / 2 | 194k | 0,14 USD | 0 | 90,0% |
| **Inkling-2-Small** | **+RL (GSPO v2-12, este adaptador)** | **2,06×** | **1,48×** | **2,97×** | **13 / 7** | **183k** | **0,13 USD** | **0** | **86,7%** |
| Inkling-2-Small | +RL (GSPO v2-12, +Prompt & KB) | 1,95× | 1,60× | 2,42× | 11 / 4 | 223k | 0,15 USD | 1 | no disponible |
| Inkling-2-Small | +RL (GSPO v2-24, sin KL) | 1,50× | 1,49× | 1,51× | 7 / 1 | 169k | 0,11 USD | 0 | no disponible |
| Inkling-2-Small | +RL (GSPO v4, 16k) | 2,22× | 1,52× | 3,38× | 13 / 8 | 180k | 0,13 USD | 0 | 93,3% |
| GLM-5.3-Flash | +RL (CISPO v1) | 1,81× | 1,26× | 2,71× | 10 / 6 | 229k | 0,09 USD | 0 | 90,0% |
| Claude Opus 5.5 | Base | 2,38× | 2,02× | 2,84× | 13 / 9 | 219k | 2,89 USD | 0 | 93,3% |
| Claude Opus 5.5 | +Prompt & KB | 2,67× | 1,95× | 3,79× | 15 / 11 | 300k | 3,87 USD | 0 | 93,3% |
| Gemini 4 Neon | Base | 2,26× | 1,93× | 2,70× | 13 / 9 | 561k | 7,37 USD | 3 | 93,3% |
| Gemini 4 Neon | +Prompt & KB | 2,93× | 1,98× | 4,54× | 15 / 13 | 715k | 8,96 USD | 1 | 93,3% |

Notas: la línea base de triage es 46,7% (mayoría). Los totales con el outlier #14 incluido son 2,26× para este adaptador, 2,59×/2,89× para Opus base/+Prompt y 2,47×/3,16× para Neon base/+Prompt. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 8,3 GB en el repositorio; el modelo base de 594B parámetros totales con 17B activos requiere despliegue multi-GPU en el rango de cientos de GB de VRAM en precisión de entrenamiento, aunque el número exacto no está disponible en la información proporcionada.
- GPU recomendadas para servir el modelo base: clústeres con A100 80GB o H100; el adaptador por sí solo no cabe en una GPU de consumo junto con el base completo.
- GPU de consumo: no es viable cargar el base de 594B en una RTX 4090 o similar; el adaptador no está pensado para ejecutarse de forma aislada sin el base.
- El bucle de entrenamiento y evaluación usó Modal 1× NVIDIA L4 como verificador de kernels, no como hardware de inferencia del modelo.
- Opciones de despliegue: la model card no documenta integración con vLLM, llama.cpp, Ollama o TGI; al ser PEFT/LoRA sobre un base MoE de gran tamaño, se requiere un stack que soporte carga de adaptadores sobre el base (por ejemplo, PEFT + transformers o un servidor compatible con LoRA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (overall 19 ops) | Coste por run de 20 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| infer-climb-inkling2s-gspo-v2 | 594B totales / 17B activos (base) + LoRA r=32 | no disponible | 2,06× | 0,13 USD | Apache 2.0 | Hugging Face (adaptador) |
| Claude Opus 5.5 | no disponible | no disponible | 2,38× base / 2,67× con prompt | 2,89 / 3,87 USD | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | 2,26× base / 2,93× con prompt | 7,37 / 8,96 USD | propietaria | API |
| GLM-5.3-Flash + RL (CISPO v1) | no disponible | no disponible | 1,81× | 0,09 USD | no disponible | Hugging Face (adaptador) |

El adaptador no supera a Opus 5.5 en speedup bruto (2,06× frente a 2,38×), pero lo hace con un coste 22 veces menor y con menos tokens (183k frente a 219k). Frente a Gemini 4 Neon la ventaja de coste es de 57×. El adaptador GSPO v4 del mismo autor, mencionado en la model card, alcanza 2,22× overall y 3,38× en fusionadas, pero no forma parte de esta ficha.

## Limitaciones y advertencias

- Evaluación de una sola semilla sobre un piloto de 20 tareas en L4 con 3 turnos por tarea; los resultados en H100 o B200 y en holdouts mayores pueden diferir.
- Continuar el GSPO sin regularización KL hasta el paso 24 provoca sobreajuste (de 2,97× a 1,51× en fusionadas); el release se limita al checkpoint del paso 12.
- El adaptador está entrenado exclusivamente en inglés y para kernels CUDA/Triton; no es un modelo de propósito general.
- La inyección de prompt y base de conocimiento (`+Prompt & KB`) en inferencia reduce el speedup fusionado de 2,97× a 2,42×, por lo que debe usarse sin KB externa.
- Riesgo de alucinación en APIs de CUDA/Triton y en la semántica de los kernels; el verificador en vivo del pipeline mitiga el problema, pero no lo elimina fuera de él.
- El triage de Hopper baja de 93,3% (Opus 5.5, Gemini 4 Neon, GSPO v4) a 86,7% en este adaptador v2-12; no es la mejor opción si el triage es el objetivo principal.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Small` tiene sus propias condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Sudhendra/infer-climb-inkling2s-gspo-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset de SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Adaptador GSPO v4 mencionado en la model card: https://huggingface.co/Sudhendra/infer-climb-inkling2s-v4-ceiling
- Resultados completos (`results/scoreboard_v4_complete.json`): referenciado en la model card, sin URL directa disponible
