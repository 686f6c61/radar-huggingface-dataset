# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora

## Resumen

El adaptador LoRA `qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora`, publicado por el usuario rdsm, es un ajuste fino por refuerzo (RL) sobre el modelo base Qwen4-35B-A3B-FP8 de Alibaba Qwen. No se trata de un modelo completo, sino de un adaptador PEFT de rango 32 (alpha 64) que anade 28,5 millones de parametros entrenables sobre las proyecciones BF16 no cuantizadas del modelo base, lo que representa un 0,050 % de los pesos almacenados. El objetivo declarado es mejorar el comportamiento agentico del modelo en tareas de terminal y razonamiento multi-paso dentro de entornos Docker aislados.

La version 2 incorpora dos mecanismos del trabajo Terminal-RSI (arXiv:2610.22192): un descuento multiplicativo de longitud con zona libre y un remuestreo en linea basado en fallos y autoregulado. Ademas, combina los pesos de la v1 y la v2 mediante un "souping" SVD de Eckart-Young en float64 con truncamiento a rango 32, conservando el 99,998 % de la energia. La relevancia de esta ficha es doble: por un lado documenta una receta de RL puramente en linea sin datos SFT ni jueces LLM externos; por otro, ilustra una tecnica de fusion de adaptadores de bajo rango poco habitual en la practica.

El modelo base sobre el que se aplica es un MoE hibrido de 35B parametros totales con 3,8B activos, que combina 30 capas de Gated DeltaNet con 10 capas de Qwen Sparse Attention, una tabla PLE de n-gramas de 20,5B y cabezas MTP de 0,86B, con una ventana de contexto de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE hibrido con Gated DeltaNet y Qwen Sparse Attention |
| Parametros totales | 28.508.160 entrenables en el adaptador (0,050 % de 56,82B pesos almacenados del base) |
| Parametros activos | 3,8B en el modelo base (adaptador: 0,75 % de los activos) |
| Longitud de contexto | 1M tokens (heredada del modelo base Qwen4-35B-A3B-FP8) |
| Tipos de cuantizacion | BF16 para el adaptador; el base se distribuye en FP8 (existen variantes merged y oQ4e-mlx en la familia v1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 54,41 MiB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre 130 proyecciones BF16 no cuantizadas del modelo base: en las 30 capas de Gated DeltaNet ajusta `in_proj_qkv`, `in_proj_z` y `out_proj` (90 proyecciones); en las 10 capas de Qwen Sparse Attention ajusta `q_proj`, `k_proj`, `v_proj` y `o_proj` (40 proyecciones). Permanecen congelados los 256 expertos MoE enrutados en FP8, la tabla PLE de n-gramas de 20,5B, las cabezas MTP, el codificador de vision y el indexador QSA. El entrenamiento se realizo con GSPO (Group Sequence Policy Optimization) en linea durante 25 pasos, partiendo de un checkpoint previo limpio (`qwen4_r1_clean_gspo/checkpoint-30`), sobre una unica GPU A100-SXM4 de 80 GB con rollouts de vLLM colocados y ciclos de sueno/despertar. La configuracion usa `max_turns=14`, `max_tokens_per_turn=3072` y `max_seq_length=18432`.

La innovacion principal es la receta de RL: no se usaron demostraciones SFT escritas por humanos ni jueces LLM externos. El descuento de longitud aplica penalizacion cero hasta 3.600 tokens de accion (1.200 en modo `effort=off`) y 5 turnos, con un techo de razonamiento de 12.000 caracteres por turno; mas alla se aplica un descuento multiplicativo suave de 1,0 a 0,55 hasta un tope de 10.000 tokens (3.200 en `effort=off`). El remuestreo FDR/SPR pondera cada tarea segun su tasa de exito empirica `p_hat`: peso maximo de 4,0x en `p_hat = 0,50`, 0,20x en `p_hat >= 0,85` y una rampa de enfriamiento de 3 pasos (0,15x a 0,85x) para tareas bloqueadas al 0 %. El "souping" final combina v1 y v2 con `ΔW = 0,5·B1A1 + 0,5·B2A2` en float64 y truncamiento SVD a rango 32.

## Capacidades

- Generacion de texto y razonamiento multi-paso en tareas de terminal, con horizonte de hasta 14 turnos por rollout.
- Ejecucion agentica en entornos Docker aislados (air-gapped), con shell y antipatrones de linea de comandos optimizados.
- Modo de razonamiento con etiquetas think, con un modo `effort=off` (sin razonamiento explicito) reforzado especificamente en la v2.
- Capacidad de diagnostico prolongado: la zona libre de 3.600 tokens evita truncar cadenas de diagnostico genuinas.
- Herencia del modelo base: soporte de contexto de 1M tokens, vision (codificador congelado) y cabezas MTP para decodificacion especulativa.
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card).
- No se documenta soporte explicito de tool calling o function calling mas alla del uso de shell en terminal.

## Casos de uso

- Agentes de operaciones en terminal: el adaptador esta entrenado sobre rollouts reales en Docker con hasta 14 turnos, por lo que encaja en pipelines de diagnostico y reparacion de sistemas donde el agente debe inspeccionar logs, ejecutar comandos y corregir errores de forma iterativa.
- Automatizacion de tareas de ingenieria de larga duracion: la zona libre de 3.600 tokens y el techo de 12.000 caracteres por turno permiten cadenas de razonamiento extensas sin que el modelo colapse en bucles, util para refactorizaciones o migraciones guiadas.
- Evaluacion de recetas de RL: sirve como referencia reproducible (receta completa, hiperparametros y linaje de checkpoints documentados) para equipos que investigan GSPO, GRPO o RLVR sin SFT.
- Fusion de adaptadores: el "souping" SVD en float64 es un ejemplo practico para combinar adaptadores de bajo rango y recuperar capacidades complementarias (ejecucion precisa de v1 y profundidad de razonamiento de v2).
- Modo de baja latencia: el modo `effort=off` esta reforzado en la v2, adecuado para agentes interactivos donde se prioriza la respuesta rapida sobre el razonamiento extendido.
- Investigacion sobre antipatrones de shell: la reduccion declarada del 40 % en antipatrones sobre el conjunto `apex_12` lo hace util como punto de partida para estudiar calidad de comandos generados.

## Benchmarks y rendimiento

Los resultados proceden de las evaluaciones internas del autor sobre tareas Docker propias; no son benchmarks publicos estandarizados.

| Evaluacion | v2 hibrido (soup) | v1 Champion | Notas |
|---|---|---|---|
| 106 tareas Docker | 89/106 (84,0 %) | 87/106 (82,1 %) | Mejora absoluta de 1,9 pp |
| Modo `effort=off` (zero-thinking) | no disponible | no disponible | +12,5 pp frente a v1 |
| `blind_30` (held-out) | 30/30 (100,0 %) | no disponible | Conjunto ciego de 30 tareas |
| Barrido dual `val_high` + `val_off` | 80/80 (100,0 %) | no disponible | Durante el entrenamiento |
| `apex_12` (antipatrones de shell) | no disponible | no disponible | -40 % de antipatrones frente a v1 |
| Fase A (`v2-soup-10-25`) | 53/64 | 51/64 | Timeouts reducidos de 5 a 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: 54,41 MiB en BF16, despreciable frente al modelo base.
- El modelo base Qwen4-35B-A3B-FP8 requiere el grueso de la memoria: al ser MoE con 3,8B activos, la inferencia en FP8 necesita aproximadamente 35 GB de pesos mas overhead de KV cache para el contexto de 1M tokens.
- GPU recomendadas: A100-SXM4 de 80 GB (usada en el entrenamiento), H100 de 80 GB, o multiples GPU consumer con suficiente VRAM agregada.
- En GPU consumer: el modelo base en FP8 no cabe en una RTX 4090 de 24 GB; las variantes cuantizadas a 4 bits de la familia v1 (oQ4e-mlx) apuntan a hardware Apple Silicon.
- Despliegue: PEFT sobre transformers, vLLM (usado en los rollouts de entrenamiento con ciclos de sueno/despertar), llama.cpp/Ollama para variantes GGUF del base, y MLX para las variantes oQ4e.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta mejoras de latencia en v1 por la compresion de CoT, pero no cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v2 LoRA) | 28,5M entrenables sobre 35B MoE | 1M | RL agentico en terminal | apache-2.0 | Hugging Face |
| v1 LoRA (`qwen4_hermes_tune-qwen4-35b-a3b-rl-lora`) | mismo esquema | 1M | RL con compresion agresiva de CoT | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3,8B activos | 1M | Modelo generalista MoE hibrido | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de investigacion autonoma: el autor advierte explicitamente que el adaptador fue disenado, entrenado y evaluado de forma autonoma, sin demostraciones humanas ni jueces externos; recomienda evaluar en tareas propias antes de produccion.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste de RL sobre tareas de terminal, puede generalizar mal fuera de ese dominio.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue depende del modelo base.
- Contexto: aunque el base soporta 1M tokens, el entrenamiento uso `max_seq_length=18432`, por lo que el rendimiento mas alla de esa longitud no esta validado para el adaptador.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B-FP8, que no se detalla en la informacion disponible.
- Dependencia del base: el adaptador solo funciona sobre la version FP8 del base y sobre las 130 proyecciones especificas; no es portable a otras variantes sin revalidacion.
- Resultados: las cifras de benchmark son internas y sobre conjuntos propios (106 tareas Docker, `blind_30`, `apex_12`), no comparables con evaluaciones publicas estandarizadas.

## Enlaces

- Adaptador LoRA v2: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Pesos fusionados v2: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- LoRA v1: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Pesos fusionados v1: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Variante oQ4e-mlx v1: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Terminal-RSI (paper): arXiv:2610.22192
- GSPO (paper): arXiv:2507.18071
- GRPO (paper): arXiv:2402.03300
- Otros papers citados en los tags: arXiv:2503.14476, arXiv:2503.20783, arXiv:2203.05482
