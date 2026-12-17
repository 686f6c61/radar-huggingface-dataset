# sliderforthewin/Looped-Qwen4-35B-A3B

## Resumen

Looped-Qwen4-35B-A3B (v2.2) es un adaptador de recurrencia pura entre pasadas ("pure between-pass recurrence bridge") desarrollado por el usuario sliderforthewin sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de Qwen. No se trata de un modelo completo, sino de un adaptador de 24,4 MB (12,8 M de parámetros, con lora_rank = 0) que introduce un bucle recurrente sobre las capas L12 a L27 del modelo base, más cuatro mezcladores de frontera QSA en las capas L15, L19, L23 y L27. Los pesos del modelo base permanecen 100 % congelados y la salida en T=1 es bit a bit idéntica al modelo original.

El adaptador resuelve un problema concreto: permitir que el modelo base reutilice cómputo entre pasadas (recurrent depth) para reducir tokens de razonamiento en tareas estructuradas sin degradar la precisión. La evaluación controlada de 4.305 rollouts muestra que en T=3 el adaptador reduce un 48,9 % de media los tokens de pensamiento en planificación agéntica y un 45,8 % en reparación de código, con precisión estadísticamente equivalente al stock en modo xhigh. Es relevante ahora porque demuestra que es posible mejorar la eficiencia de inferencia de un MoE grande mediante adaptadores mínimos sin reentrenar el modelo base, y porque incluye plugins para vLLM (Hopper) y mlx-serve (Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recurrencia entre pasadas (looped-transformer / recurrent-depth) sobre Qwen4-35B-A3B (MoE); mezcladores QSA en L15, L19, L23 y L27 |
| Parametros totales | 12,8 M en el adaptador; el modelo base Qwen4-35B-A3B no se detalla en la informacion disponible |
| Parametros activos | No disponible (el modelo base es MoE, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa un presupuesto de 28.672 tokens de think mas 4.096 de reserva dentro de 32.768 |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base tiene variante FP8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador implementa una recurrencia pura entre pasadas sobre las capas L12 a L27 del transformer MoE Qwen4-35B-A3B, con cuatro mezcladores de frontera QSA situados en L15, L19, L23 y L27. La innovación clave es que la recurrencia se aplica sin LoRA (lora_rank = 0, coda_lora_rank = 0, anchor_dropout = 0) y con todos los pesos del modelo base congelados, de modo que en T=1 la salida es bit a bit idéntica al stock. El adaptador pesa 24,4 MB y contiene 12,8 M de parámetros; el máximo valor absoluto de tanh(g_state) es del 24,69 %, con una mejora de -5,49 % en NLL sobre el conjunto de validación.

El entrenamiento de la versión v2.2 se realizó sobre matemáticas de competición verificadas en modo xhigh y trazas de Codeforces anteriores a 2024, durante 180 pasos con ponderación focal d=1. No se menciona RLHF ni DPO. La evaluación controlada comprende cinco brazos y ocho suites para un total de 4.305 rollouts, con replicación multi-semilla (avg@3) y un presupuesto forzado de 28.672 tokens de pensamiento más 4.096 de reserva para la respuesta dentro de 32.768. El autor indica que el adaptador permite comprimir los tokens de pensamiento de forma dependiente de la tarea: reducciones de aproximadamente el 46 % al 49 % en planificación estructurada y reparación de código, y prácticamente nulas en matemáticas abiertas y programación de competición.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, con la recurrencia activada en T=2 o T=3.
- Compresión de tokens de pensamiento en tareas estructuradas: reducción del 48,9 % de media y 58,0 % de mediana en Agentic State Planner, y del 45,8 % de media en HumanEvalFix.
- Soporte de tool calling / function calling heredado del modelo base; en bfcl_tool_calling obtiene 93,33 % con T=3.
- Planificación agéntica multi-paso: 97,50 % en Agentic State Planner con T=3 (98,75 % con T=3+CD).
- Reparación de código: 98,78 % en HumanEvalFix con T=3.
- Razonamiento matemático de competición: 91,11 % en AIME 2024 y 93,33 % en AIME 2025 con T=3.
- Programación competitiva: 66,67 % en LiveCodeBench v6 con T=3 (avg@3).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento con presupuesto de tokens configurable (hasta 28.672 tokens de think en la evaluación).
- Compatibilidad con Apple Silicon mediante mlx-serve y con vLLM mediante plugin para Hopper.

## Casos de uso

- Planificación agéntica y flujos de estado: ejecutar el adaptador en T=3 para tareas de planificación multi-paso con herramientas, donde reduce los tokens de pensamiento un 48,9 % de media (de 2.704 a 1.381) manteniendo el 97,50 % de precisión; adecuado en entornos con caché KV limitada.
- Reparación automática de bugs en pipelines de CI: usar T=3 en HumanEvalFix para reducir un 45,8 % los tokens de pensamiento (de 549 a 298) con un 98,78 % de precisión, lo que acelera la generación de parches en integración continua.
- Asistentes de código en Mac con Apple Silicon: desplegar con mlx-serve y el pack loader del repositorio jasontitus/loopedqwen-next; el adaptador de 24,4 MB se carga sobre el modelo base y la reducción de KV cache (46 %-49 %) alivia la memoria unificada.
- Servidores de inferencia en GPU Hopper: integrar el plugin de vLLM del repositorio jasontitus/loopedqwen para servir el modelo con recurrencia T=3 en cargas de trabajo de agentes y tool calling.
- Evaluación de investigación sobre recurrent depth: reproducir los 4.305 rollouts del scorecard con los JSONL incluidos en eval_v22 para estudiar el efecto de la recurrencia entre pasadas en modelos MoE.
- Clasificación y enrutamiento de llamadas a herramientas: aprovechar el 93,33 % en bfcl_tool_calling con T=3 para decidir qué función invocar en un sistema de agentes, con menos tokens de pensamiento que el stock (33/19 frente a 37/16).
- Razonamiento matemático de competición: usar T=1 (stock) para AIME y LiveCodeBench, donde el adaptador no aporta ahorro medio y es aproximadamente 1,8 veces más lento en tiempo de reloj.

## Benchmarks y rendimiento

Resultados de la evaluación controlada de 5 brazos × 8 suites (4.305 rollouts), con presupuesto forzado de 28.672 tokens de pensamiento y avg@3 donde se indica. Se muestra la precisión con presupuesto (y sin forzar entre paréntesis):

| Benchmark (rollouts) | stock_t1 (xhigh) | stock_low_t1 | v2.2 T=2 | v2.2 T=3 | v2.2 T=3+CD |
|---|---|---|---|---|---|
| bfcl_tool_calling (120) | 92,50 % (92,50 %) | 93,33 % (93,33 %) | 90,00 % (90,00 %) | 93,33 % (93,33 %) | 90,83 % (90,83 %) |
| agentic_state_planner (80) | 97,50 % (96,25 %) | 91,25 % (91,25 %) | 96,25 % (96,25 %) | 97,50 % (97,50 %) | 98,75 % (98,75 %) |
| humanevalfix_think (164) | 98,17 % (98,17 %) | 98,78 % (98,78 %) | 99,39 % (99,39 %) | 98,78 % (98,78 %) | 98,78 % (98,78 %) |
| livecodebench_v6 (60×3=180) | 65,00 % (57,78 %) | 57,78 % (52,78 %) | 56,67 % (53,33 %) | 66,67 % (61,11 %) | 63,33 % (58,89 %) |
| lcb_dsv41_all33 (33) | 36,36 % (36,36 %) | 39,39 % (30,30 %) | 42,42 % (30,30 %) | 42,42 % (39,39 %) | 39,39 % (33,33 %) |
| aime_2024 (30×3=90) | 93,33 % (85,56 %) | 93,33 % (86,67 %) | 93,33 % (90,00 %) | 91,11 % (87,78 %) | 92,22 % (87,78 %) |
| aime_2025 (30×3=90) | 95,56 % (92,22 %) | 86,67 % (82,22 %) | 93,33 % (90,00 %) | 93,33 % (85,5... | no disponible |

Tokens de pensamiento (media / mediana) en T=3 frente a stock_t1:

| Benchmark | T=3 think tokens | stock_t1 think tokens | Variacion |
|---|---|---|---|
| bfcl_tool_calling | 33 / 19 | 37 / 16 | -10,6 % |
| agentic_state_planner | 1.381 / 778 | 2.704 / 1.853 | -48,9 % / -58,0 % (p=0,0011) |
| humanevalfix_think | 298 / 154 | 549 / 171 | -45,8 % (p=0,00018) |
| livecodebench_v6 | 10.747 / 3.738 | 10.711 / 4.915 | +0,3 % / -24,0 % mediana |
| lcb_dsv41_all33 | 18.033 / 28.694 | 18.396 / 28.694 | -2,0 % |
| aime_2024 | 6.893 / 2.502 | 6.698 / 2.196 | no disponible |

Resumen estadístico del autor: frente a stock_t1 (xhigh), la precisión global está empatada estadísticamente (82,57 % frente a 81,98 %, +0,59 pp, W/L = +31/-28, p=0,795). Frente a stock_low_t1 hay una mejora significativa de +2,75 pp (p=0,0088) y frente a T=2 de +55/-34 (p=0,0334), con +10,00 pp en LiveCodeBench v6 (p=0,0154).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 24,4 MB y el repo 0,5 GB; el modelo base Qwen4-35B-A3B requiere la memoria correspondiente a un MoE de ese tamaño, no detallada en la información proporcionada.
- GPU recomendadas: Hopper (H100) para el plugin de vLLM; Apple Silicon para mlx-serve.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (plugin Hopper en jasontitus/loopedqwen), mlx-serve (pack loader en jasontitus/loopedqwen-next), Apple Silicon.
- Latencia y throughput: en tareas estructuradas el adaptador es aproximadamente un 9 % más rápido en tiempo de reloj y usa un 46 %-49 % menos de KV cache; en matemáticas abiertas y programación de competición es aproximadamente 1,8 veces más lento en tiempo de reloj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B v2.2 (T=3) | 12,8 M adaptador sobre Qwen4-35B-A3B | Presupuesto de 32.768 en evaluacion | 82,57 % macro (5 brazos, 8 suites) | MIT | Hugging Face, GitHub |
| Qwen4-35B-A3B stock (xhigh, T=1) | Base MoE | No disponible | 81,98 % macro | No disponible | Hugging Face |
| Qwen4-35B-A3B stock (low, T=1) | Base MoE | No disponible | 79,82 % macro | No disponible | Hugging Face |
| Looped-Qwen4-35B-A3B v2.2 (T=2) | 12,8 M adaptador | Presupuesto de 32.768 | 81,03 % macro | MIT | Hugging Face, GitHub |

## Limitaciones y advertencias

- El adaptador no eleva el techo de precisión general de Qwen4 en modo xhigh: la diferencia de +0,59 pp no es estadísticamente significativa (p=0,795).
- En matemáticas abiertas y programación de competición el ahorro medio de tokens es prácticamente nulo y el tiempo de reloj es aproximadamente 1,8 veces mayor; el autor recomienda T=1 (stock) para esos casos.
- El salto inicial de +18,3 pp en LiveCodeBench-60 de la versión v1.0 se atribuye a varianza de una sola muestra y truncamiento por tope no forzado, no a una mejora real.
- Riesgo de alucinación: no se han publicado datos específicos sobre sesgos o alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- La licencia MIT cubre el adaptador; el modelo base Qwen4-35B-A3B tiene su propia licencia, no detallada en la información proporcionada.
- El adaptador depende del modelo base y de sus variantes FP8; la salida en T=1 es idéntica al stock, por lo que cualquier mejora requiere T≥2.
- No se especifican requisitos de VRAM ni compatibilidad con GPU de consumo, lo que limita la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Blog de análisis controlado: https://blog.tiltastech.com/projects/looped-qwen4-controlled-reanalysis/
- GitHub (plugin vLLM Hopper y trainer): https://github.com/jasontitus/loopedqwen
- GitHub (pack loader mlx-serve): https://github.com/jasontitus/loopedqwen-next
- Scorecard: https://github.com/jasontitus/loopedqwen/blob/main/docs/SCORECARD_QWEN4_35B.md
- Auditoría de la comunidad: https://github.com/bojieli/looped-qwen-controlled
- Discusión en Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/discussions/8
- Issue del repositorio: https://github.com/jasontitus/loopedqwen/issues/7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
