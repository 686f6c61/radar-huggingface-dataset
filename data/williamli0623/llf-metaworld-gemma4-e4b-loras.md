# williamli0623/llf-metaworld-gemma4-e4b-loras

## Resumen

`williamli0623/llf-metaworld-gemma4-e4b-loras` es un repositorio de 24 adaptadores LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-E4B-it` en el marco del proyecto *"One Feedback Program, Three Uses: Action-Withholding Guidance, Distillation, and RL in Meta-World"* (CommE5069-Team19). Los adaptadores están orientados a tareas de robótica simulada (Meta-World y LLF-Bench) y se entrenaron con GRPO (reinforcement learning) y SFT con destilación desde un profesor programático.

El repositorio no contiene un modelo completo, sino deltas de bajo rango (r=16/alpha=32 en la mayoría y r=32/alpha=64 en la composición SFT→RL) que se aplican sobre Gemma 4 E4B, un modelo base con capacidades de texto e imagen. El tamaño total del repo es de 3,5 GB, de los cuales 1745,9 MB corresponden a los pesos LoRA en BF16. La relevancia radica en su enfoque de "programa de retroalimentación única" que reutiliza la misma señal para guiado por retención de acciones, destilación y RL, algo inusual en adaptadores robóticos de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B (texto e imagen) |
| Parametros totales | No disponible (adaptadores de bajo rango; el modelo base no se distribuye en este repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (adaptadores exportados en BF16); cuantización del modelo base no especificada |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (derivados de `google/gemma-4-E4B-it`) |
| Formato de pesos | safetensors (PEFT LoRA); librería `peft` |

## Arquitectura y entrenamiento

Los 24 adaptadores se dividen en dos bloques. Los 19 adaptadores de RL se exportaron directamente desde `lora_state.pt` a PEFT BF16 con r=16 y alpha=32, entrenados con GRPO sobre variantes de LLF-8 y MT3 con distintas señales de retroalimentación (`facts`, `hint`, `hn`, `hn_prog`, `none`, `static_only`) y semillas (42, 102, 202). El adaptador `rl/llf8-e4b-grpo-s42-sft2rl-none` usa r=32/alpha=64 y se construye como composición exacta de un adaptador SFT más su delta RL (`max_abs=1.95e-03`, exactitud del 73,7% en la recomposición).

Los 4 adaptadores SFT (`expert32`, `matched32`, `mt`, `teacher27b`) se recuperaron mediante SVD sin pérdidas de rango 16 contra `google/gemma-4-E4B-it`, con verificación bit-idéntica en 832 tensores no objetivo (`max_abs <= 9.77e-04`, 1 ULP BF16). Los datos de entrenamiento provienen de 315 a 640 demos por adaptador (entre 9,8M y 21,4M tokens); destaca la destilación desde un profesor programático y desde Qwen3.8-27B en el adaptador `teacher27b`. Los checkpoints destilados de Claude Opus 5.5 se excluyeron por cumplimiento de términos del proveedor. No se especifican detalles arquitectónicos internos (atención, número de capas) del modelo base en la información disponible.

## Capacidades

- Razonamiento secuencial orientado a decisiones en entornos Meta-World y LLF-Bench.
- Generación de acciones condicionada a observaciones y retroalimentación (facts, hint, hn, hn_prog).
- Aprendizaje por refuerzo con GRPO (recompensas conformadas y binarias; MT3 `facts-binrew` alcanza 60/60).
- Capacidades multimodales heredadas del modelo base `google/gemma-4-E4B-it` (carga con `AutoModelForImageTextToText`).
- Composición de adaptadores SFT + RL mediante LoRA concatenado (r=32).
- Ejecución en vLLM y `transformers` con `peft`.
- No se documentan capacidades de tool calling, agentes multi-turno ni multilingüismo específicas.

## Casos de uso

- **Evaluación de políticas robóticas en Meta-World**: aplicar un adaptador GRPO concreto para medir la tasa de éxito (0–60) y el AUC de una política entrenada con una señal de retroalimentación específica (`facts-binrew` logra 60/60 y AUC 93,1%).
- **Estudio comparativo de señales de retroalimentación**: usar los 24 adaptadores como ablación para comparar cómo `facts`, `hint`, `hn`, `hn_prog`, `none` y `static_only` afectan el rendimiento en LLF-8 y MT3 con la misma base.
- **Pipeline de destilación a modelos pequeños**: emplear el adaptador `teacher27b` (destilado desde Qwen3.8-27B) como punto de partida para producir políticas compactas con 238/540 de éxito en 540 tareas.
- **Enseñanza e investigación de RL aplicado a robótica**: replicar el flujo GRPO con adaptadores r=16/alpha=32 para reproducir experimentos y semillas 42/102/202.
- **Integración en servicios de inferencia**: cargar el adaptador sobre Gemma 4 E4B en vLLM para desplegar decisiones de política en bucle de simulación, aprovechando BF16 y baja huella de adaptador (69,8 MB por adaptador).
- **Preentrenamiento SFT→RL progresivo**: utilizar `sft/gemma-4-e4b-matched32` como inicialización y luego `rl/llf8-e4b-grpo-s42-sft2rl-none` (r=32) para obtener 123/160 y AUC 74,9%, el mejor rendimiento documentado en LLF-8.

## Benchmarks y rendimiento

| Adaptador | Tarea / Arm | Puntuación | AUC |
|---|---|---|---|
| `rl/llf8-e4b-grpo-s42-sft2rl-none` | LLF-8 SFT→RL `none` (s42) | 123/160 | 74,9% |
| `rl/llf8-e4b-grpo-s42-facts` | LLF-8 `facts` (s42) | 112/160 | 55,9% |
| `rl/llf8-e4b-grpo-s202-facts` | LLF-8 `facts` (s202) | 110/160 | 56,4% |
| `rl/llf8-e4b-grpo-s102-facts` | LLF-8 `facts` (s102) | 100/160 | 53,4% |
| `rl/llf8-e4b-grpo-s42-hnprog` | LLF-8 `hn_prog` (s42) | 99/160 | 52,0% |
| `rl/llf8-e4b-grpo-s42-hn` | LLF-8 `hn` (s42) | 51/160 | 31,3% |
| `rl/llf8-e4b-grpo-s42-none` | LLF-8 `none` (s42) | 44/160 | 27,1% |
| `rl/llf8-e4b-grpo-s42-static` | LLF-8 `static_only` (s42) | 94/160 | 45,9% |
| `rl/mt3-e4b-grpo-s42-facts-binrew` | MT3 `facts` binario | 60/60 | 93,1% |
| `rl/mt3-e4b-grpo-s42-facts` | MT3 `facts` shaped | 53/60 (peak 60) | 90,8% |
| `rl/mt3-e4b-grpo-s42-hn` | MT3 `hn` shaped | 31/60 | 48,8% |
| `sft/gemma-4-e4b-matched32` | 32 tareas (640 demos) | 399/540 (73,9%) | No disponible |
| `sft/gemma-4-e4b-expert32` | 32 tareas (555 demos) | 357/540 (66,1%) | No disponible |
| `sft/gemma-4-e4b-teacher27b` | Destilado Qwen3.8-27B | 238/540 (44,1%) | No disponible |
| `sft/gemma-4-e4b-mt` | 8 tareas (315 demos) | 205/540 (38,0%) | No disponible |

## Requisitos de hardware

- Los adaptadores LoRA son ligeros (69,8 MB por adaptador, 139,6 MB el r=32); la VRAM está dominada por el modelo base `google/gemma-4-E4B-it` en BF16.
- En BF16, el modelo base E4B requiere del orden de 8–10 GB de VRAM (cálculo estimado por el tamaño nominal de E4B; no especificado por el autor).
- GPU recomendadas: NVIDIA A100/H100 para cargas de investigación; RTX 4090 (24 GB) apta con holgura para un adaptador en BF16.
- Cabe en GPUs consumer de 16 GB o más con BF16; con cuantización del base a 8/4 bit no se documenta, pero reduciría la huella.
- Despliegue: `transformers` + `peft`, vLLM (descarga local de la subcarpeta) y opciones PEFT estándar; llama.cpp/Ollama no están documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento LLF-8 | Licencia |
|---|---|---|---|---|
| `williamli0623/llf-metaworld-gemma4-e4b-loras` | LoRA sobre Gemma 4 E4B | No disponible | Hasta 123/160 (AUC 74,9%) | Gemma Terms of Use |
| `williamli0623/llf-metaworld-qwen-loras` | LoRA complementario (Qwen) | No disponible | No disponible | Apache-2.0 |
| `google/gemma-4-E4B-it` (base) | Transformer multimodal E4B | No disponible | No disponible | Gemma Terms of Use |
| `sft/gemma-4-e4b-matched32` (mismo repo) | LoRA SFT r=16 | No disponible | 399/540 (73,9%) | Gemma Terms of Use |

No se dispone de modelos externos comparables publicados con benchmarks específicos de LLF-Bench/Meta-World en la información proporcionada.

## Limitaciones y advertencias

- **Licencia Gemma**: los adaptadores son derivados modificados de `google/gemma-4-E4B-it` y están sujetos a Gemma Terms of Use, con requisitos de uso prohibido y distribución; verificar antes de uso comercial.
- **Exclusión de datos**: los checkpoints destilados desde Claude Opus 5.5 se excluyeron deliberadamente; no se distribuyen.
- **Especialización estrecha**: los adaptadores están entrenados para Meta-World/LLF-Bench y no se ha validado su uso fuera de esos entornos.
- **Dependencia del modelo base**: es imprescindible descargar `google/gemma-4-E4B-it`; los adaptadores solos no son funcionales.
- **Verificación de recomposición**: el adaptador concatenado r=32 (`sft2rl-none`) no es idéntico bit a bit a la referencia (`max_abs=1.95e-03`, exactitud 73,7%).
- **Riesgo de alucinación y sesgos**: no documentados; con contextos de decisión secuencial pueden aparecer acciones no válidas, especialmente en `none` y `static_only`, con AUC inferior al 50%.
- **Contexto e idioma**: no se especifica longitud de contexto ni idiomas soportados por encima de los heredados de Gemma 4.
- **Repo sin descargas ni likes**: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/williamli0623/llf-metaworld-gemma4-e4b-loras
- Repositorio complementario Qwen: https://huggingface.co/williamli0623/llf-metaworld-qwen-loras
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos Gemma: https://ai.google.dev/gemma/terms
