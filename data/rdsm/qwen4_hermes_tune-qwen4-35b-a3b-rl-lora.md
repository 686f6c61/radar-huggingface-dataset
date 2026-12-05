# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora

## Resumen

Qwen4 Hermes Tune es un adaptador LoRA de reinforcement learning puro sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, desarrollado por el usuario rdsm. El adaptador no anade conocimiento nuevo: modifica unicamente 130 proyecciones de atencion y Gated DeltaNet que el modelo base mantiene en BF16 sin cuantizar, con un total de 28,51 millones de parametros entrenables (0,050% de los 56,82B de pesos almacenados y 0,75% de los 3,8B parametros activos). El objetivo es corregir tres problemas concretos del modelo base en flujos de agente interactivo: verbosidad excesiva del razonamiento (60K-150K+ tokens en tareas multi-fichero), fragilidad cuando se desactiva el modo thinking y latencia elevada por tarea.

La relevancia del release esta en su metodo de produccion: el autor declara que el adaptador fue disenado, entrenado, depurado, auditado y evaluado de forma autonoma mediante RL online multi-turno (GSPO/GRPO) en sandboxes Docker aislados con recompensas estrictamente verificables, sin demostraciones SFT escritas por humanos ni jueces LLM externos. El checkpoint publicado (`r2-soup-10-15`) es un soup SVD Eckart-Young en float64 con r=32 de los checkpoints 10 y 15 de la etapa 2.

El resultado declarado es una compresion del chain-of-thought del 52-74% sin perdida de precision, la eliminacion de timeouts en las cinco suites Hermes evaluadas y mejoras de entre +6,3 y +41,6 puntos porcentuales en tasas de exito. El adaptador pesa 54,41 MiB en BF16 y preserva intactos los expertos MoE en FP8, la tabla PLE de n-gramas y la capa MTP del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido MoE con atencion: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), expertos MoE congelados en FP8, tabla PLE de n-gramas y capa MTP |
| Parametros totales | 56,82B pesos almacenados en el modelo base (35B MoE + 20,5B tabla PLE + 0,86B MTP); adaptador de 28,51M parametros entrenables |
| Parametros activos | 3,8B en el modelo base (arquitectura MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base en FP8. Existe release MLX `oQ4e-mtp` (32,80 GiB) y pesos fusionados nativos FP8 (~56 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existen releases en FP8 fusionado y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido de 40 capas que combina 30 capas de Gated DeltaNet (atencion lineal) con 10 capas de Qwen Sparse Attention, sobre una arquitectura MoE con 3,8B parametros activos. Incluye ademas una tabla PLE de n-gramas de 20,5B parametros y una capa MTP (multi-token prediction) de 0,86B. El adaptador LoRA se aplica exclusivamente sobre las 130 proyecciones que el checkpoint FP8 mantiene en BF16 sin cuantizar: las 30 capas `linear_attn` de Gated DeltaNet y las proyecciones de atencion, con rango r=32 y alpha=64.

El entrenamiento es RL online multi-turno con GSPO (y GRPO como familia de algoritmos), ejecutado en sandboxes Docker aislados con recompensas verificables de forma estricta: sin SFT humano y sin jueces LLM. El curriculum mezcla esfuerzos (`high`/`low`/`off`), incorpora compresion de CoT con puerta de paso (solo se acepta si no degrada la tasa de exito) y modelado de recompensas contra antipatrones de shell. El checkpoint final es un soup SVD 50/50 en float64 de los checkpoints 10 y 15 de la etapa 2 (SHA-256 del adaptador: `fe9a3be9bb723b6567040525a476ee58bf10f6cc5b97b1c9a035754e3229f433`). Los expertos MoE, la tabla PLE y la capa MTP permanecen congelados al 100%.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable por esfuerzo (`high`, `low`, `off`).
- Ingenieria de software interactiva multi-fichero dentro de flujos de agente (parcheo, inspeccion de repositorio, edicion).
- Auditoria de seguridad sobre codigo, con un caso fuera de distribucion (`sec_audit_12`) evaluado explicitamente.
- Uso nativo de herramientas Hermes (tool calling estructurado) con disciplina medida del 50,4% en modo `effort=off` (frente al 28,9% del base).
- Razonamiento multi-paso y recuperacion de errores (95,7% de recuperacion declarada en `hard_dev_16` con thinking desactivado).
- Compresion de chain-of-thought: reduce el razonamiento verbose del base un 52-74% manteniendo precision.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Agentes de ingenieria de software en produccion: el adaptador reduce el consumo de tokens de razonamiento un 52-74%, lo que permite ejecutar tareas multi-fichero dentro de presupuestos interactivos de 10 minutos sin timeouts, algo que el modelo base incumple en el 25-33% de los casos.
- Pipelines de CI/CD con agentes autonomos: el soporte de tool calling Hermes y la mejora de disciplina (50,4% en `effort=off`) permiten encadenar inspeccion, parcheo y verificacion con menos derivas hacia workarounds de shell.
- Auditoria de seguridad automatizada: en la suite `sec_audit_12` el adaptador declara 83,3% de exito (+41,6 pp) y 3,06x menos latencia en Apple Silicon MLX, lo que lo hace viable para revisiones de codigo continuas.
- Iteracion rapida con thinking desactivado: para tareas de desarrollo de horizonte corto, el modo `effort=off` mejora de 75,0% a 87,5% en `hard_dev_16`, adecuado para asistentes de edicion en IDE donde la latencia importa.
- Despliegue en hardware Apple Silicon: el release MLX `oQ4e-mtp` (32,80 GiB) permite ejecutar el modelo cuantizado en equipos con memoria unificada suficiente, sin GPU dedicada.
- Servicio de inferencia con vLLM: el release de pesos fusionados FP8 (~56 GiB) es un drop-in para vLLM y para generar cuantizaciones downstream, util para equipos que ya sirven el modelo base.
- Evaluacion de investigacion en RL: al ser un adaptador de 54,41 MiB con receta reproducible (GSPO, recompensas verificables, soup SVD), sirve como referencia para estudiar RL puro sin SFT sobre modelos MoE grandes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Base | Adaptador | Delta |
|---|---|---|---|
| Phase A (interactivo Hermes) | 81,2% (52/64) | 90,6% (58/64) | +9,4 pp |
| blind_30 sellado, k=4 | no disponible | 100,0% (120/120), 100% pass^4 | no disponible |
| frontier_20, k=4 | no disponible | no disponible | +6,3 pp (+10,0 pp pass^4) |
| frontier_20 (Apple Silicon MLX) | no disponible | 90,0% | +15,0 pp, 3,16x mas rapido |
| sec_audit_12 (OOD, MLX) | 41,7% | 83,3% | +41,6 pp, 3,06x mas rapido |
| hard_dev_16 (`effort=off`) | 75,0% | 87,5% | +12,5 pp, 95,7% recuperacion de errores |
| Disciplina Hermes (`effort=off`) | 28,9% | 50,4% | +21,5 pp |
| SWE-bench Pro (`effort=off`, 40/51) | no disponible | no disponible | +5,0 pp pass rate pareado |
| Timeouts en 5 suites Hermes | 25-33% (hasta 41,7% y 75,0% en casos) | 0 | eliminados |

## Requisitos de hardware

- VRAM para el adaptador solo: 54,41 MiB en BF16, pero requiere cargar el modelo base completo.
- Modelo base en FP8: ~56 GiB, por lo que se necesitan GPUs con 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU para servirlo sin cuantizar mas.
- Release MLX `oQ4e-mtp`: 32,80 GiB, apto para Apple Silicon con memoria unificada de 48 GB o superior.
- GPU de consumo: el modelo base completo no cabe en una RTX 4090 (24 GB) en FP8; seria necesaria cuantizacion adicional a 4 bits o menos, no publicada en la informacion disponible.
- Despliegue: vLLM con los pesos fusionados FP8, MLX para Apple Silicon, y PEFT sobre transformers para cargar el adaptador sobre el base. llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor declara mejoras de 3,06x-3,16x en velocidad de tarea en Apple Silicon MLX; no se publican tokens por segundo ni latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE / 3,8B activos | 1M | Modelo base sin ajuste | Apache 2.0 |
| Qwen4 Hermes Tune (este) | Adaptador 28,51M sobre el base | 1M | RL puro para agentes Hermes | Apache 2.0 |
| Inkling 2 Mini Hermes Tune | no disponible | no disponible | RL puro para agentes Hermes (release hermana) | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada; las unicas comparaciones publicadas son contra el propio modelo base.

## Limitaciones y advertencias

- Release de investigacion autonoma: el autor advierte explicitamente que se evalue en tareas propias antes de usar en produccion.
- Tradeoff de horizonte largo: las ganancias en velocidad y tasa de exito en horizontes cortos y medios contrastan con una menor profundidad de chain-of-thought en tareas de 30 minutos con `effort=high` (PRs de GitHub), segun la seccion 5 de la model card.
- El adaptador solo toca 130 proyecciones (0,050% de los pesos): no anade conocimiento nuevo ni corrige limitaciones del modelo base fuera de las capacidades de agente.
- El modelo base es un Qwen4-35B-A3B-FP8; el adaptador no es utilizable sin el base y requiere cargar ~56 GiB en FP8.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; la evaluacion se limita a suites en ingles (Hermes, SWE-bench Pro).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios fuera de las suites evaluadas.
- Las cifras de benchmarks son declaradas por el autor sin verificacion externa independiente.

## Enlaces

- Adaptador LoRA (este repo): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Pesos fusionados FP8: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Release MLX oQ4e: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base sin cuantizar: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release hermana Inkling 2 Mini: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-lora
