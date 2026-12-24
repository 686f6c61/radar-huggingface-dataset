# shibing624/SelfLoop-Qwen4-35B-A3B

## Resumen

SelfLoop-Qwen4-35B-A3B es un adaptador de recurrencia pura de 12,8M de parámetros (49 MiB, `lora_rank = 0`) desarrollado por shibing624 sobre el modelo base Qwen/Qwen4-35B-A3B, un MoE híbrido de 35B parámetros totales con combinación de GatedDeltaNet, QSA y 256 expertos. El adaptador congela al 100% los pesos del backbone y añade un módulo `FourStreamWorkspaceEntry` más `GroupedCrossPassMixer` que se inserta en las capas L12..27 con cuatro mezcladores de frontera QSA en L15, 19, 23 y 27.

El problema que resuelve es el de mejorar el razonamiento matemático de un modelo de razonamiento existente sin reentrenar el backbone, mediante un bucle recurrente de profundidad ajustable (T=1, T=3, T=5). Para ello aplica un post-entrenamiento de refuerzo denominado SelfLoop-RL, que combina Short-GRPO (GRPO con restricción de longitud) y DCSD (Depth-Cross Self-Distillation con KL forward acotada de T_teacher=5 a T_student=3, `distill_weight = 0.05`).

Es relevante ahora porque demuestra que se puede mejorar la precisión en matemáticas y reducir la longitud de las respuestas de razonamiento con un adaptador de apenas 12,8M de parámetros, manteniendo el backbone congelado, y porque publica receta, paper (arXiv:2612.28220) y código de evaluación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recurrencia pura sobre backbone MoE híbrido (GatedDeltaNet + QSA + 256 expertos); `FourStreamWorkspaceEntry` + `GroupedCrossPassMixer` |
| Parametros totales | 12.812.288 en el adaptador; backbone Qwen/Qwen4-35B-A3B de 35B (congelado) |
| Parametros activos | 12,8M en el adaptador; los parametros activos del backbone no estan disponibles en la informacion proporcionada |
| Longitud de contexto | 6144 tokens de `max_seq_len` en entrenamiento; contexto del backbone no disponible |
| Tipos de cuantizacion | No disponible (artefacto en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`ckpt_step_040.safetensors`, 51.253.688 bytes) + `ckpt_step_040.json` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B con todos los pesos del backbone congelados. Introduce un bloque de recurrencia en el rango de capas `core_start=12` a `core_end=28` (L12..27) con cuatro mezcladores QSA en las capas 15, 19, 23 y 27. La configuración del adaptador es `hc_count = 4`, `entry_rank = 128`, `mixer_rank = 128` y `lora_rank = 0`, repartida en 46 tensores y 12,8M de parámetros. Parte del checkpoint `sliderforthewin/Looped-Qwen4-35B-A3B` (`ckpt_best_alesha_v3.safetensors`).

El entrenamiento utiliza SelfLoop-RL: Short-GRPO (GRPO con restricciones de longitud) más DCSD (Depth-Cross Self-Distillation), que aplica una KL forward acotada del profesor de profundidad T=5 al estudiante de profundidad T=3 con `distill_weight = 0.05`. El dataset son 6.000 problemas matemáticos (4.200 de entrenamiento MATH + 1.800 de DAPO-Math-17k, sin solapamiento de prefijos con `eval_240`). Hiperparámetros: `target_think_tokens = 700`, `len_ramp_tokens = 2000`, `len_alpha = 0.35`, `len_beta = 0.35`, `adv_norm = std`, `lr = 2e-5` (`gate_lr_mult = 10.0`), `beta_kl = 0.005`, `max_new_tokens = 4096`, `max_seq_len = 6144`, 40 pasos con `batch = 24` rollouts por paso.

## Capacidades

- Razonamiento matemático de varios pasos con modo de razonamiento (`thinking`) y profundidad de bucle configurable (T=1, T=3, T=5).
- Generación de texto y resolución de problemas de competición (MATH-500, AIME24/25, GSM8K).
- Ajuste de la longitud del razonamiento: los experimentos muestran respuestas más cortas a medida que aumenta la profundidad de bucle.
- Extracción/generación de respuestas verificables por `math_verify` (criterio de evaluación usado en los benchmarks).
- Razonamiento repetido en múltiples pasadas a través de las capas del backbone mediante el adaptador.
- Capacidades del backbone Qwen4-35B-A3B heredadas (tool calling, agentes, multilingüe, visión, etc.): no detalladas en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: usar T=3 o T=5 en `eval_240` con presupuesto de generación 4096 permite alcanzar 89,58% de precisión global en el conjunto de evaluación y 70,00% en AIME24/25 a T=3, frente al 61,67% del checkpoint base.
- Evaluación de razonamiento con control de coste: fijar T=1 para menor latencia o T=3/T=5 para mayor precisión sin tener que cambiar de modelo, gracias a que la profundidad es un hiperparámetro de inferencia.
- Investigación sobre recurrencia y profundidad adaptativa: el adaptador permite estudiar el efecto de T=1, T=3 y T=5 sobre la precisión y la longitud de las respuestas con el resto de pesos congelados.
- Generación de respuestas cortas y verificables: la receta Short-GRPO reduce la longitud media de las respuestas (`1090,3` tokens a T=5 frente a `1137,6` a T=1) manteniendo la precisión, útil en escenarios con presupuesto estricto de tokens.
- Destilación cruzada de profundidad en producción: reutilizar la receta DCSD (profesor T=5 → estudiante T=3) para trasladar el rendimiento de mayor profundidad a inferencia más barata.
- Reproducción experimental: ejecutar `scripts/eval_qwen4_loop.py` sobre `data/eval_240.jsonl` y comparar los brazos `t3:3:0.0` y `t5:5:0.0` para validar la mejora en un entorno propio.
- Integración en pipelines de post-entrenamiento de modelos MoE: el adaptador de 12,8M y licencia MIT permite añadirlo sobre un backbone Qwen4 sin tocar sus pesos.

## Benchmarks y rendimiento

Con decodificación greedy (`temperature = 0.0`, `math_verify`) y `eval_240` (80 GSM8K + 100 MATH-500 + 60 AIME24/25, `max_new_tokens = 4096`):

| Modelo | Profundidad | Precision global | Tokens medios totales | Tokens de razonamiento medios | Tasa de cierre think | GSM8K | MATH-500 | AIME24/25 |
|---|---|---|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B (`alesha_v3`) | T=1 | 88,33% | 1151,3 | 840,4 | 88,8% | 97,50% | 98,00% | 60,00% |
| Looped-Qwen4-35B-A3B (`alesha_v3`) | T=3 | 88,33% | 1103,4 | 791,6 | 89,6% | 97,50% | 97,00% | 61,67% |
| Looped-Qwen4-35B-A3B (`alesha_v3`) | T=5 | 87,50% | 1094,0 | 788,4 | 89,2% | 97,50% | 96,00% | 60,00% |
| SelfLoop-Qwen4-35B-A3B (`s040`) | T=1 | 89,17% | 1137,6 | 821,6 | 90,0% | 98,75% | 96,00% | 65,00% |
| SelfLoop-Qwen4-35B-A3B (`s040`) | T=3 | 89,17% | 1096,9 | 793,1 | 88,3% | 95,00% | 96,00% | 70,00% |
| SelfLoop-Qwen4-35B-A3B (`s040`) | T=5 | 89,58% | 1090,3 | 788,8 | 88,8% | 97,50% | 96,00% | 68,33% |

Con el conjunto AIME24/25 completo (`n = 60`, `max_new_tokens = 8192`):

| Modelo | T=1 | T=3 | T=5 |
|---|---|---|---|
| Looped-Qwen4-35B-A3B (`alesha_v3`) | 76,67% @ 4245,7 (75,0%) | 78,33% @ 4153,7 (71,7%) | 71,67% @ 4156,3 (71,7%) |
| SelfLoop-Qwen4-35B-A3B (`s040`) | 76,67% @ 4245,7 (75,0%) | 78,33% @ 4069,3 (76,7%) | 70,00% @ 4220,4 (70,0%) |

Datos clave publicados por el autor: a T=5 mejora la precisión global del 87,50% al 89,58% (+2,08 pp) y AIME@4096 a T=3 pasa del 61,67% al 70,00% (+8,33 pp). A 8192, T=3 mantiene el pico del 78,33% con 84,4 tokens menos (4069,3 frente a 4153,7) y una tasa de cierre think 5,0 pp superior (76,7% frente a 71,7%).

## Requisitos de hardware

- El adaptador ocupa 50 MB (12,8M parámetros), pero la inferencia requiere cargar el backbone completo Qwen/Qwen4-35B-A3B de 35B parámetros; no disponible la VRAM exacta según cuantización.
- El README muestra una configuración multi-GPU de 8 GPUs (`--gpus 0,1,2,3,4,5,6,7 --gpus_per_replica 1`), lo que indica despliegue por réplica de una GPU por instancia.
- GPUs recomendadas concretas (A100, H100, RTX 4090, etc.): no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no disponible; no hay datos de cuantización publicados.
- Opciones de despliegue: el código de referencia es el repositorio `shibing624/selfloop-rl` (equipo de evaluación `scripts/eval_qwen4_loop.py`); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles; solo se publican cifras de longitud media de tokens (1070-1150 tokens totales a `max_new_tokens = 4096`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (`eval_240`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfLoop-Qwen4-35B-A3B (`s040`) | 12,8M adaptador + Qwen4-35B-A3B congelado | 6144 (`max_seq_len`) | 89,58% global (T=5); 78,33% AIME@8192 (T=3) | MIT | Hugging Face |
| Looped-Qwen4-35B-A3B (`alesha_v3`) | Adaptador de recurrencia sobre el mismo backbone | no disponible | 88,33% global; 78,33% AIME@8192 (T=3) | MIT | Hugging Face |
| SelfLoop-Ouro-1.4B | Modelo de 1,4B de la familia SelfLoop | no disponible | no disponible | no disponible | Hugging Face |
| SelfLoop-Ouro-2.6B | Modelo de 2,6B de la familia SelfLoop | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar el checkpoint del adaptador (`ckpt_step_040.safetensors`) junto con Qwen/Qwen4-35B-A3B; no funciona por sí solo.
- El adaptador está entrenado solo con datos matemáticos (6.000 problemas: MATH y DAPO-Math-17k); el rendimiento en dominios no matemáticos no se ha evaluado en la información disponible.
- Riesgo de alucinación inherente a los modelos MoE de razonamiento: no se publican evaluaciones de fidelidad ni de tasa de alucinación.
- La tasa de cierre de etiquetas think es del 88-90%, lo que implica que entre el 10% y el 12% de las generaciones no cierran la etiqueta dentro del presupuesto de 4096 tokens.
- Idiomas soportados: no disponibles; los benchmarks publicados son solo en inglés y en matemáticas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT, permisiva para uso comercial, pero está sujeta a las condiciones de la licencia del modelo base Qwen4-35B-A3B y de la atribución de `jasontitus/loopedqwen-next` y `sliderforthewin/Looped-Qwen4-35B-A3B`.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta; se trata de un artefacto reciente (creado el 17 de diciembre de 2026) sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
- Paper arXiv: https://arxiv.org/abs/2612.28220
- Paper en Hugging Face: https://huggingface.co/papers/2612.28220
- GitHub: https://github.com/shibing624/selfloop-rl
- Documentación: https://shibing624.github.io/selfloop-rl
- Paper en PDF: https://github.com/shibing624/selfloop-rl/blob/main/docs/selfloop-rl.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio de atribución: https://github.com/jasontitus/loopedqwen-next
- Familia SelfLoop Ouro 1.4B: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Familia SelfLoop Ouro 2.6B: https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
