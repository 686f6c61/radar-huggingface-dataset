# Sudhendra/infer-climb-glm53-gspo6-v2

## Resumen

`infer-climb-glm53-gspo6-v2` es un adaptador LoRA (no un modelo completo) publicado por el usuario Sudhendra sobre el modelo base `zai-org/GLM-5.3-Flash`, un Mixture-of-Experts de 320.000 millones de parámetros totales y 18.000 millones activos. El adaptador se entrena mediante una receta de dos etapas: un ajuste supervisado (SFT) sobre un conjunto de datos propio de 2.077 filas y 6,04 millones de tokens, seguido de seis pasos de aprendizaje por refuerzo GSPO (Group Sequence Policy Optimization) con verificación en GPU real.

El objetivo del adaptador no es conversacional general, sino la optimización de kernels de GPU: generar y refinar código PyTorch/Triton/CUDA y parches de serving que superen una verificación automática de correctitud y midan la aceleración real sobre una NVIDIA L4. En la evaluación del autor alcanza un `2,00×` de geomean en operaciones únicas (single-op) del nivel L1 de KernelBench, con cero truncamientos por longitud y un 90,0 % de acierto en 30 casos de triaje sobre GPU Hopper.

Es relevante porque documenta de forma inusualmente detallada una receta de RL con verificación en hardware real (rollouts ejecutados en subprocesos aislados en Modal con GPU L4), algo poco frecuente en adaptadores abiertos, y porque compara directamente contra modelos propietarios como Claude Opus 5.5 y Gemini 4 Neon en la misma tarea. El adaptador tiene un tamaño de repositorio de 5,1 GB, licencia Apache-2.0 y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base GLM-5.3-Flash) |
| Parametros totales | 320.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | 18.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango y alpha LoRA | r=32, alpha=32, sobre atención y MLP (`train_unembed=False`) |
| Modelo base | `zai-org/GLM-5.3-Flash` |
| Tamano del repositorio | 5,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `zai-org/GLM-5.3-Flash`, un MoE de 320.000 millones de parámetros totales con 18.000 millones activos por token. El adaptador LoRA tiene rango 32 y alpha 32, y se inserta en las capas de atención y MLP, dejando la capa de desembebido sin entrenar (`train_unembed=False`). El entrenamiento se realizó en dos etapas sobre la API de entrenamiento serverless de Fireworks.

La etapa 1 (SFT) usó el dataset `Sudhendra/infer-climb-sft-v1` (2.077 filas de entrenamiento, 135 de validación, 6,04 millones de tokens, sin violaciones de contaminación declaradas), con 2 épocas, 126 pasos de optimizador, AdamW (`weight_decay=0.01`, `grad_clip_norm=1.0`), schedule coseno de `1e-4` a `1e-5` y pérdida de entropía cruzada solo sobre el turno del asistente (NLL de entrenamiento de 0,719 a 0,461). La etapa 2 aplicó GSPO (objetivo a nivel de secuencia) con calentamiento desde el estado del optimizador de la etapa 1, sobre 153 tareas disjuntas de KernelBench estratificadas por nivel (L1/L2/L3), 6 pasos completados con 4 tareas por paso, 6 rollouts por tarea y 3 turnos por rollout (72 ensayos reales en GPU por paso, 708.244 tokens de finalización entrenados), `temperature=0.8`, `top_p=0.95`, `max_tokens=4096`, crédito por turno `gamma=0.4`, `adv_std_floor=0.25`, `adv_clip=3.0`, `reward_cap=6.0` y schedule coseno de `2e-5` a `1e-5` con objetivo de 12 pasos, detenido en el paso 6 (`1.57e-5`) por una caída del muestreador de entrenamiento de Fireworks. El verificador en vivo ejecuta cada rollout en un subproceso aislado con GPU NVIDIA L4 en Modal, con lint estático de AST y grafos CUDA, comprobaciones de mutación de entrada e idempotencia, exactitud multi-semilla, límite de VRAM pico y temporización ABBA emparejada con vaciado de caché L2 y suelo de ruido del 0,5 %.

## Capacidades

- Generación y optimización de kernels de GPU en PyTorch, Triton y CUDA, con foco en operaciones de KernelBench (L1, L2 y L3).
- Refinamiento multi-turno (3 turnos por tarea) mediante hipótesis estructuradas en XML: etiquetas `hypothesis`, `bound` y `code` o `patch`.
- Razonamiento sobre cotas de rendimiento (bounds) y estimación de aceleración antes de escribir código.
- Generación de parches de serving, no solo kernels aislados.
- Autocorrección guiada por verificación: el bucle de RL premia código que pasa lint, guards de idempotencia, exactitud multi-semilla y límites de VRAM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: limitadas al bucle de optimización de kernels bajo el formato XML de `infer-climb`.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo de razonamiento estructurado vía XML; no se documenta visión ni audio.

## Casos de uso

- Optimización automática de kernels de inferencia: el adaptador recibe una operación de referencia y devuelve una implementación Triton o CUDA que se verifica y mide contra la línea base; su `2,00×` en single-op L1 lo hace adecuado cuando el cuello de botella está en operaciones sueltas.
- Sustitución de kernels en pipelines de serving: con `+Prompt & KB` alcanza `1,82×` global (`1,97×` sobre las 20 operaciones), útil para parchear capas de atención o normalización en un servidor de inferencia existente.
- Generación de parches de serving en producción: el formato de salida `patch` permite aplicar cambios sobre código existente en lugar de reescribir ficheros completos, lo que encaja en revisiones de CI.
- Triaje de incidencias en GPU: el autor reporta un 90,0 % de acierto en 30 casos de triaje sobre Hopper con cero truncamientos, por lo que sirve para clasificar y diagnosticar fallos de kernels en clústeres con H100.
- Investigación en RL con verificación en hardware: la receta GSPO con verificación en GPU real y temporización ABBA es reproducible y sirve como base para experimentos de RL sobre código que requieren señal de recompensa fiable.
- Generación de kernels para operaciones fusionadas: aunque su punto fuerte es single-op (`1,21×` en fusionadas), sigue siendo utilizable para proponer fusiones que luego se validan con el verificador.
- Construcción de datasets de kernels optimizados: los 708.244 tokens de finalización entrenados y el formato XML permiten reutilizar las trayectorias como datos de entrenamiento para otros adaptadores.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un piloto de 20 tareas en una NVIDIA L4 (3 turnos por tarea), excluyendo un outlier algebraico (tarea #14):

| Modelo | Metodo | Overall (19 ops) | Single-op (10) | Fusionadas (9) | >=2x / >=3x | Tokens | Coste API | Truncamientos | Triaje (30x3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3-Flash | Base | 1,43x | 1,60x | 1,26x | 5 / 3 | 246k | $0,10 | 0 | 93,3 % |
| GLM-5.3-Flash | +Prompt & KB | 1,48x | 1,55x | 1,40x | 6 / 4 | 461k | $0,20 | 2 | 83,3 % |
| GLM-5.3-Flash | +SFT | 1,74x | 1,63x | 1,86x | 8 / 2 | 233k | $0,09 | 1 | 86,7 % |
| GLM-5.3-Flash | +RL (CISPO v1) | 1,81x | 1,26x | 2,71x | 10 / 6 | 229k | $0,09 | 0 | 90,0 % |
| GLM-5.3-Flash | +RL (GSPO-6) (este adaptador) | 1,58x | 2,00x | 1,21x | 8 / 3 | 224k | $0,09 | 0 | 90,0 % |
| GLM-5.3-Flash | +RL (GSPO-6) +Prompt & KB | 1,82x | 1,85x | 1,79x | 9 / 4 | 246k | $0,09 | 1 | no disponible |
| GLM-5.3-Flash | +ReST-EM v3 | 1,75x | 1,86x | 1,63x | 9 / 2 | 188k | $0,07 | 4 | 90,0 % |
| GLM-5.3-Flash | +RL (GSPO v3 + Replay) | 1,61x | 1,38x | 1,91x | 8 / 2 | 157k | $0,05 | 1 | 93,3 % |
| Inkling-2-Small | +RL (GSPO v4, 16k) | 2,22x | 1,52x | 3,38x | 13 / 8 | 180k | $0,13 | 0 | 93,3 % |
| Claude Opus 5.5 | Base | 2,38x | 2,02x | 2,84x | 13 / 9 | 219k | $2,89 | 0 | 93,3 % |
| Gemini 4 Neon | Base | 2,26x | 1,93x | 2,70x | 13 / 9 | 561k | $7,37 | 3 | 93,3 % |

Totales de 20 operaciones incluyendo el outlier #14: `GLM +GSPO-6` `1,72×` sin prompt y `1,97×` con `+Prompt & KB`; `GLM +ReST-EM v3` `1,90×` sin prompt y `1,70×` con `+KB`; `GLM +CISPO v1` `1,76×`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 5,1 GB en safetensors, pero requiere cargar el modelo base completo `zai-org/GLM-5.3-Flash` (320.000 millones de parámetros totales, 18.000 millones activos).
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del modelo base. Con 18.000 millones de parámetros activos, el peso completo en BF16 excede con holgura cualquier GPU de consumo.
- GPU recomendadas: el autor evalúa sobre NVIDIA L4 (24 GB) para el verificador y menciona Hopper (H100) para triaje; para servir el modelo base se requiere hardware de clase A100/H100 o superior en configuraciones multi-GPU.
- GPU de consumo: el adaptador no cabe en una RTX 4090 (24 GB) si se carga el modelo base en precisión completa; se necesitaría cuantización agresiva del base, no documentada.
- Opciones de despliegue: PEFT sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponible. El coste reportado es de `$0,09` por ejecución de 20 tareas en el piloto, con 224.000 tokens en el caso sin prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (19 ops) | Single-op | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| infer-climb-glm53-gspo6-v2 | 320B totales / 18B activos (base) | no disponible | 1,58x | 2,00x | Apache-2.0 | Hugging Face |
| infer-climb-glm53-rl-v1 (hermano) | 320B totales / 18B activos (base) | no disponible | 1,81x | 1,26x | Apache-2.0 | Hugging Face |
| infer-climb-glm53-restem-v3 (hermano) | 320B totales / 18B activos (base) | no disponible | 1,75x | 1,86x | Apache-2.0 | Hugging Face |
| Inkling-2-Small +RL (GSPO v4) | no disponible | 16k | 2,22x | 1,52x | no disponible | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | 2,38x | 2,02x | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | 2,26x | 1,93x | propietaria | API |

## Limitaciones y advertencias

- El entrenamiento se detuvo en el paso 6 por una caída persistente del muestreador de entrenamiento de Fireworks en el paso 7; las ganancias en kernels fusionados de nivel L2 (`1,21×` sin prompt) quedan por debajo del adaptador de 20 pasos `infer-climb-glm53-rl-v1` (`2,71×`).
- Evaluación con una sola semilla sobre un piloto de 20 tareas en L4 y 3 turnos por tarea; los resultados en H100, B200 o conjuntos de validación mayores diferirán.
- Está especializado en bucles de parcheo de kernels PyTorch/Triton/CUDA y serving bajo el formato XML de `infer-climb`; no es un adaptador de chat general.
- Solo declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: el adaptador puede generar código que parezca correcto pero falle el verificador; el propio autor lo mitiga con verificación en GPU real y no reporta tasas de alucinación fuera de ese bucle.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base `zai-org/GLM-5.3-Flash` tiene su propia licencia que debe verificarse por separado antes de desplegar en producción.
- El coste reportado (`$0,09` por ejecución de 20 tareas) corresponde al piloto en L4 y no incluye el coste de servir el modelo base de 320.000 millones de parámetros.
- El repositorio no registra descargas ni interacciones (0 descargas, 0 likes en el momento de la consulta), por lo que no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/infer-climb-glm53-gspo6-v2
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset de SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Adaptador hermano `infer-climb-glm53-rl-v1`: no disponible como enlace directo en la información proporcionada
- Adaptador hermano `infer-climb-glm53-restem-v3`: no disponible como enlace directo en la información proporcionada
- Repositorio del harness `infer-climb` (Apache-2.0): no disponible como enlace directo en la información proporcionada
- Resultados completos (`results/scoreboard_v4_complete.json`): no disponible como enlace directo en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
