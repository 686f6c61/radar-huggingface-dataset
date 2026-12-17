# shibing624/SelfLoop-Qwen4-35B-A3B

## Resumen

SelfLoop-Qwen4-35B-A3B es un adaptador de recurrencia pura de 12,8 millones de parametros (49 MiB, `lora_rank = 0`) desarrollado por shibing624 para el modelo base Qwen/Qwen4-35B-A3B, un MoE hibrido de 35.000 millones de parametros con arquitectura GatedDeltaNet + QSA y 256 expertos. El adaptador congela al 100 % los pesos del backbone y anade un mecanismo de profundidad recurrente sobre las capas L12..27, con cuatro mezcladores de frontera QSA en las capas 15, 19, 23 y 27.

El modelo se post-entrena mediante SelfLoop-RL, una receta que combina Short-GRPO (GRPO con restricciones de longitud) y DCSD (Depth-Cross Self-Distillation con KL forward acotada, destilando de un profesor con profundidad T=5 a un estudiante con T=3, con `distill_weight = 0.05`), partiendo del checkpoint `sliderforthewin/Looped-Qwen4-35B-A3B` (`ckpt_best_alesha_v3.safetensors`). El objetivo es mejorar el razonamiento matematico con presupuestos de generacion acotados, reduciendo tokens de pensamiento y aumentando la tasa de finalizacion de las etiquetas think.

Es relevante porque demuestra que un adaptador de apenas 12,8 M de parametros puede mejorar de forma medible a un backbone MoE de 35B en tareas de razonamiento, con incrementos de hasta +2,08 pp en `eval_240` a T=5 y +8,33 pp en AIME@4096 a T=3, manteniendo respuestas mas cortas que la configuracion T=1. El entrenamiento se realizo sobre 6.000 problemas matematicos (4.200 de MATH train + 1.800 de DAPO-Math-17k) sin solapamiento de prefijos con el conjunto `eval_240`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recurrencia pura sobre backbone MoE hibrido (GatedDeltaNet + QSA + 256 expertos) |
| Parametros totales | 12.812.288 parametros entrenables en el adaptador (46 tensores); backbone de 35B congelado al 100 % |
| Parametros activos | No disponible para el adaptador; el backbone Qwen4-35B-A3B es MoE con 256 expertos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`ckpt_step_040.safetensors`, 51.253.688 bytes) |

## Arquitectura y entrenamiento

El adaptador introduce un mecanismo de profundidad recurrente sobre las capas L12..27 del backbone, con cuatro mezcladores de frontera QSA en las capas 15, 19, 23 y 27. Los modulos entrenables son `FourStreamWorkspaceEntry` y `GroupedCrossPassMixer`, configurados con `hc_count = 4`, `entry_rank = 128`, `mixer_rank = 128` y `lora_rank = 0`. El backbone Qwen/Qwen4-35B-A3B permanece completamente congelado, de modo que el adaptador solo anade 12,8 M de parametros sobre un modelo de 35B.

El post-entrenamiento usa SelfLoop-RL con Short-GRPO + DCSD durante 40 pasos, con `batch = 24` rollouts por paso. Los hiperparametros incluyen `target_think_tokens = 900`, `len_ramp_tokens = 3000`, `len_alpha = 0.20`, `len_beta = 0.25`, `adv_norm = std`, `lr = 1e-5` con `gate_lr_mult = 10.0`, `beta_kl = 0.001` y `max_new_tokens = 4096`. La destilacion cruzada de profundidad usa un profesor con T=5 y un estudiante con T=3, con `distill_weight = 0.05`. El dataset de entrenamiento son 6.000 problemas matematicos (4.200 de MATH train + 1.800 de DAPO-Math-17k).

## Capacidades

- Razonamiento matematico con profundidad recurrente configurable (T=1, T=3, T=5) sobre el backbone Qwen4-35B-A3B.
- Generacion de texto y razonamiento de multiples pasos con etiquetas think y presupuesto de tokens de pensamiento acotado (`target_think_tokens = 900`).
- Capacidad de ajustar la profundidad de computo en inferencia: mayor profundidad (T=5) mejora la precision global en `eval_240` (89,58 %), mientras que T=3 ofrece el mejor equilibrio en AIME@8192 (78,33 % con menos tokens).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del backbone Qwen4-35B-A3B).
- Soporte de agentes y multi-step reasoning: no disponible explicitamente; el modelo esta orientado a razonamiento matematico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento: si, mediante etiquetas think con tasa de finalizacion medida (88,3 %-90,0 % en `eval_240`).

## Casos de uso

- Evaluacion de razonamiento matematico con presupuesto acotado: el modelo permite comparar profundidades T=1, T=3 y T=5 sobre el mismo backbone congelado, util para estudiar el trade-off entre precision y tokens de pensamiento en conjuntos como GSM8K, MATH-500 y AIME24/25.
- Investigacion en adaptadores de recurrencia: sirve como referencia reproducible para experimentar con adaptadores de 12,8 M de parametros sobre backbones MoE de 35B sin reentrenar el modelo base.
- Destilacion cruzada de profundidad: el checkpoint entrenado con DCSD (profesor T=5 a estudiante T=3) puede usarse como punto de partida para estudiar tecnicas de self-distillation en modelos recurrentes.
- Generacion de soluciones matematicas en produccion con latencia controlada: a T=3 el modelo mantiene 78,33 % en AIME@8192 con 84,4 tokens menos que la version base, adecuado para pipelines donde el coste por token importa.
- Benchmarking de modelos de razonamiento: el adaptador permite aislar el efecto de la profundidad recurrente frente al backbone Qwen4-35B-A3B sin cambios en los pesos base.
- Fine-tuning posterior sobre dominios matematicos: al ser un adaptador pequeno y con licencia MIT, es viable reentrenarlo sobre datasets propios de matematicas o ciencias con los scripts de `selfloop-rl`.
- Despliegue en entornos con memoria limitada para el adaptador: los 49 MiB del checkpoint permiten almacenar y distribuir el adaptador por separado del backbone de 35B.

## Benchmarks y rendimiento

Resultados en `eval_240` (80 GSM8K + 100 MATH-500 + 60 AIME24/25, `max_new_tokens = 4096`, greedy `temperature = 0.0`, `math_verify`):

| Modelo | Depth | Overall Acc | Avg Total Tokens | Avg Think Tokens | Tasa de cierre think | GSM8K | MATH-500 | AIME24/25 |
|---|---|---|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B (alesha_v3) | T=1 | 88,33 % | 1151,3 | 840,4 | 88,8 % | 97,50 % | 98,00 % | 60,00 % |
| Looped-Qwen4-35B-A3B (alesha_v3) | T=3 | 88,33 % | 1103,4 | 791,6 | 89,6 % | 97,50 % | 97,00 % | 61,67 % |
| Looped-Qwen4-35B-A3B (alesha_v3) | T=5 | 87,50 % | 1094,0 | 788,4 | 89,2 % | 97,50 % | 96,00 % | 60,00 % |
| SelfLoop-Qwen4-35B-A3B (s040) | T=1 | 89,17 % | 1137,6 | 821,6 | 90,0 % | 98,75 % | 96,00 % | 65,00 % |
| SelfLoop-Qwen4-35B-A3B (s040) | T=3 | 89,17 % | 1096,9 | 793,1 | 88,3 % | 95,00 % | 96,00 % | 70,00 % |
| SelfLoop-Qwen4-35B-A3B (s040) | T=5 | 89,58 % | 1090,3 | 788,8 | 88,8 % | 97,50 % | 96,00 % | 68,33 % |

Resultados en AIME24/25 completo (`n = 60`, `max_new_tokens = 8192`):

| Modelo | T=1 (Acc @ Tok, End%) | T=3 (Acc @ Tok, End%) | T=5 (Acc @ Tok, End%) |
|---|---|---|---|
| Looped-Qwen4-35B-A3B (alesha_v3) | 76,67 % @ 4245,7 (75,0 %) | 78,33 % @ 4153,7 (71,7 %) | 71,67 % @ 4156,3 (71,7 %) |
| SelfLoop-Qwen4-35B-A3B (s040) | 76,67 % @ 4245,7 (75,0 %) | 78,33 % @ 4069,3 (76,7 %) | 70,00 % @ 4220,4 (70,0 %) |

Conclusiones clave del autor: con presupuesto de 4096 tokens, s040 supera a alesha_v3 en todas las profundidades (T=5: 89,58 % frente a 87,50 %, +2,08 pp; AIME@4096 a T=3: 70,00 % frente a 61,67 %, +8,33 pp) generando respuestas mas cortas que T=1. Con presupuesto de 8192 tokens, s040 a T=3 conserva el pico de 78,33 % en AIME con 84,4 tokens menos y +5,0 pp de tasa de cierre de etiquetas think.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 49 MiB, pero requiere cargar el backbone Qwen/Qwen4-35B-A3B de 35B parametros, cuyo requisito de VRAM depende de la cuantizacion y no se detalla.
- GPU recomendadas: no disponible. El script de evaluacion del autor usa `--gpus 0,1,2,3,4,5,6,7 --gpus_per_replica 1`, lo que indica despliegue en 8 GPU con una GPU por replica.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el flujo oficial usa `selfloop-rl` (`pip install -e ".[qwen4]"`) con `scripts/eval_qwen4_loop.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Se reportan tokens medios generados (1090,3 a T=5 en `eval_240`; 4069,3 a T=3 en AIME@8192), no latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en eval_240 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfLoop-Qwen4-35B-A3B (s040) | 12,8 M adaptador sobre 35B congelado | No disponible | 89,58 % (T=5) | MIT | Hugging Face |
| Looped-Qwen4-35B-A3B (alesha_v3) | Adaptador sobre 35B congelado (tamano no disponible) | No disponible | 88,33 % (T=1/T=3) | MIT (segun atribucion) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE (256 expertos) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reporta evaluacion especifica; el modelo esta orientado a matematicas y su evaluacion se limita a GSM8K, MATH-500 y AIME24/25 con `math_verify`.
- Limitaciones de contexto: la longitud de contexto no se especifica; los resultados se obtuvieron con `max_new_tokens = 4096` y `8192`.
- Limitaciones de idioma: no se declaran idiomas soportados.
- Restricciones de licencia: MIT, permisiva para uso comercial, con atribucion a `jasontitus/loopedqwen-next` y `sliderforthewin/Looped-Qwen4-35B-A3B` (Copyright (c) 2026 Jason Titus, MIT).
- Caveat para produccion: el adaptador requiere cargar el backbone Qwen/Qwen4-35B-A3B; el repo del adaptador pesa 0,1 GB, pero la inferencia depende del backbone completo. El entrenamiento se limita a 40 pasos sobre 6.000 problemas matematicos, por lo que la generalizacion fuera de matematicas no esta evaluada.
- El checkpoint publicado corresponde al paso 40 (`ckpt_step_040.safetensors`); no se reportan resultados de pasos posteriores ni de otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
- Repositorio GitHub (codigo y scripts de entrenamiento): https://github.com/shibing624/selfloop-rl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de partida: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio base de arquitectura: https://github.com/jasontitus/loopedqwen-next
- Familia de modelos: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B y https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- README en chino: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B/blob/main/README_zh.md
