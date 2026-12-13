# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora

## Resumen

El modelo `rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora` es un adaptador LoRA de tipo PEFT publicado por el usuario rdsm sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. No se trata de un modelo completo, sino de un ajuste fino de bajo rango orientado a reforzar el comportamiento de agente autónomo en entornos de terminal, mediante aprendizaje por refuerzo online (GSPO/GRPO) sin demostraciones humanas de SFT.

El adaptador se ha entrenado con una receta denominada Terminal-RSI, que combina un descuento multiplicativo de longitud en zona libre y un remuestreo adaptativo basado en fallos (FDR/SPR), sobre rollouts multi-turno en contenedores Docker aislados. El resultado se fusiona con la versión v1 del mismo autor mediante un "souping" SVD de Eckart-Young en float64, truncado de nuevo a rango 32.

Es relevante porque ejemplifica una línea de trabajo emergente: ajustes de agente puramente por RL, sin supervisión humana, sobre modelos MoE híbridos de contexto largo. El adaptador ocupa solo 54,41 MiB en BF16 y se puede servir junto al modelo base mediante multi-LoRA, lo que reduce el coste de despliegue frente a un modelo fusionado completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base MoE híbrida Qwen4-35B-A3B-FP8: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention) |
| Parametros totales | 35B en el modelo base; adaptador LoRA de 28,51M parametros entrenables |
| Parametros activos | 3,8B en el modelo base MoE (mas 20,5B de tabla PLE n-gram y 0,86B de MTP) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | LoRA en BF16; el base en FP8; variantes publicadas en GGUF Q4_K_M, Q6_K, Q8_0 y MLX oQ4e/oQ4h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes GGUF y MLX en la familia de releases |

## Arquitectura y entrenamiento

El adaptador se aplica sobre 130 proyecciones BF16 no cuantizadas del modelo base (`qwen4_core`), incluyendo las 30 capas Gated DeltaNet (`linear_attn`) con sus proyecciones `in_proj_qkv` y las 10 capas de Qwen Sparse Attention. La configuración LoRA es `r=32`, `alpha=64`, lo que supone 28,51M parámetros entrenables (0,050% de los pesos almacenados y 0,75% de los 3,8B activos), con un tamaño de 54,41 MiB en BF16.

El entrenamiento se realizó con RL online multi-turno (GSPO/GRPO) sobre rollouts en Docker aislados, con `max_turns=14`, `max_tokens_per_turn=3072` y `max_seq_length=18432`, partiendo de un checkpoint limpio de la etapa 1 (`qwen4_r1_clean_gspo/checkpoint-30`) y ejecutando 25 pasos en una única A100-SXM4 de 80 GB con vLLM colocalizado en modo sleep/wake. La receta incorpora una zona libre de 3.600 tokens de acción (1.200 en `effort=off`) sin penalización de longitud, un descuento multiplicativo de 1,0 a 0,55 solo por encima de 10.000 tokens (3.200 en `effort=off`), y un remuestreo FDR/SPR que pondera tareas según su tasa de éxito empírica (peso 4,0× en `p_hat=0,50`, 0,20× en `p_hat>=0,85`, cooldown de 3 pasos en tareas al 0%). Posteriormente se aplica un souping SVD exacto en float64 entre los checkpoints 10 y 25 de v2, y un souping 50/50 con el campeón v1, truncado a rango 32 con retención de energía media de 0,999979 (mínima 0,999788).

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos de terminal y línea de comandos.
- Ejecución de tareas de agente autónomo con hasta 14 turnos de interacción.
- Diagnóstico y resolución de fallos en shell, con reducción declarada del 40% en antipatrones de shell en el conjunto `apex_12`.
- Modo `effort=off` (sin pensamiento extendido) con mejora declarada de 12,5 puntos porcentuales frente a v1.
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Capacidades multimodales parciales: la familia de releases incluye un `mmproj-BF16` para GGUF, lo que sugiere soporte de visión en el base, aunque el adaptador en sí es de texto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Etiquetas think para razonamiento extendido, gestionadas por el modelo base.

## Casos de uso

- Automatización de operaciones en terminal: el adaptador está entrenado específicamente para resolver tareas de shell en contenedores Docker, por lo que encaja en pipelines de administración de sistemas donde el modelo debe inspeccionar estado, ejecutar comandos y corregir errores en varios turnos.
- Agentes de CI/CD: con soporte de tool calling y hasta 14 turnos, puede integrarse como paso de diagnóstico automático de fallos de build, leyendo logs y proponiendo parches acotados.
- Asistencia a desarrolladores en depuración: el modo `effort=off` permite respuestas rápidas en tareas cortas, mientras que el modo con razonamiento extendido sirve para diagnóstico de fallos complejos de infraestructura.
- Servicio multi-LoRA: al ser un adaptador de 54,41 MiB, se puede cargar junto al base FP8 en vLLM con `enable_lora`, permitiendo alternar entre el comportamiento de agente y el base sin duplicar pesos.
- Evaluación de recetas de RL: útil como referencia reproducible para investigadores que quieran replicar el pipeline Terminal-RSI con GSPO/GRPO sobre un MoE híbrido.
- Despliegue en Apple Silicon: la familia incluye variantes MLX `oQ4e-mtp` y `oQ4h-mtp` de aproximadamente 32,8 GiB, adecuadas para estaciones de trabajo con memoria unificada amplia.
- Investigación en agentes autónomos: el checkpoint y la receta documentada permiten estudiar el efecto del souping SVD y del remuestreo FDR/SPR en tareas de horizonte largo.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se refieren a evaluaciones internas sobre tareas Docker, no a benchmarks académicos estándar.

| Evaluacion | v2 (hibrido) | v1 (campeon) | Notas |
|---|---|---|---|
| Conjunto Docker de 106 tareas | 89/106 (84,0%) | 87/106 (82,1%) | Comparacion directa |
| `blind_30` (held-out) | 30/30 (100,0%) | no disponible | Conjunto ciego |
| `val_high` + `val_off` | 80/80 (100,0%) | no disponible | Barrido dual |
| Modo `effort=off` | +12,5 pp vs v1 | referencia | Sin pensamiento extendido |
| Antipatrones de shell en `apex_12` | -40% vs v1 | referencia | Reduccion relativa |
| Fase A (v2 soup 10-25) | 53/64 | 51/64 | Timeouts 5 → 2 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en BF16 ocupa 54,41 MiB; el modelo base FP8 requiere aproximadamente 35 GB de pesos más overhead de KV cache.
- Entrenamiento realizado en una A100-SXM4 de 80 GB con vLLM colocalizado; el despliegue en inferencia requiere al menos una GPU de 80 GB para el base FP8 con contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, no cabe el base FP8 completo en una RTX 4090 de 24 GB, pero las variantes GGUF Q4_K_M y Q6_K de la familia pueden caber en 24-48 GB según contexto.
- En Apple Silicon, las variantes MLX `oQ4e-mtp` y `oQ4h-mtp` ocupan aproximadamente 32,8 GiB y requieren equipos con memoria unificada de 48 GB o superior.
- Opciones de despliegue: vLLM con `enable_lora` (multi-LoRA), llama.cpp con los GGUF publicados, MLX en Apple Silicon, TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este adaptador (v2 LoRA) | 35B MoE / 3,8B activos + LoRA 28,51M | 1M | Apache 2.0 | Agente de terminal por RL puro |
| v1 del mismo autor (`qwen4_hermes_tune-...-rl-lora`) | 35B MoE / 3,8B activos + LoRA | 1M | Apache 2.0 | Generacion previa, 87/106 en Docker |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B MoE / 3,8B activos | 1M | Apache 2.0 | Sin ajuste de agente |
| Variante fusionada v2 (`-merged`) | 35B MoE / 3,8B activos | 1M | Apache 2.0 | Pesos completos en FP8, 60,2 GB |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el adaptador fue diseñado, entrenado y evaluado de forma autónoma, sin demostraciones humanas de SFT ni jueces LLM externos; conviene evaluarlo en las tareas propias antes de usarlo en producción.
- Los benchmarks reportados son internos (tareas Docker del propio autor) y no comparables con evaluaciones académicas estándar.
- El adaptador está especializado en tareas de terminal y agente; su comportamiento fuera de ese dominio puede degradarse respecto al base.
- Riesgo de alucinación en comandos de shell y diagnósticos: aunque se reporta una reducción del 40% en antipatrones, persiste el riesgo de comandos destructivos en entornos reales, por lo que se recomienda sandboxing.
- El modo `effort=off` reduce la profundidad de razonamiento; no es adecuado para tareas de horizonte largo.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del base y no está documentado para el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 debe verificarse por separado (su licencia puede diferir).
- El souping SVD introduce una aproximación de rango 32 con retención de energía de 0,999979; aunque la pérdida es mínima, no es una fusión exacta de los pesos.
- El tamaño del repo (0,1 GB) y las 66 descargas indican un uso todavía muy limitado; no hay validación comunitaria independiente.

## Enlaces

- Adaptador LoRA v2: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Variante fusionada v2: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- GGUF de la familia: https://huggingface.co/rdsm/qwen4-35b-gguf-terminal-hermes
- MLX oQ4e-mtp: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4e-terminal-hermes
- MLX oQ4h-mtp: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4h-terminal-hermes
- v1 LoRA: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- v1 fusionado: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- v1 MLX: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper Terminal-RSI: arXiv:2610.22192
- Paper GSPO/GRPO: arXiv:2402.03300
- Paper adicional citado: arXiv:2503.14476
- Paper adicional citado: arXiv:2503.20783
- Paper adicional citado: arXiv:2507.18071
- Paper adicional citado: arXiv:2203.05482
