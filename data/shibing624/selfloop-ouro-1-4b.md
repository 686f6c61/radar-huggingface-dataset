# shibing624/SelfLoop-Ouro-1.4B

## Resumen

SelfLoop-Ouro-1.4B es un modelo de razonamiento de tipo "looped language model" desarrollado por shibing624, obtenido mediante post-entrenamiento con SelfLoop-RL sobre el modelo base ByteDance/Ouro-1.4B-Thinking. Con 1.434.652.673 parámetros, emplea una arquitectura de profundidad recurrente (recurrent-depth) con 24 capas y `total_ut_steps = 4`, es decir, el modelo reutiliza sus capas en un bucle de 4 pasos de recurrencia latente para razonar.

La innovación principal es el algoritmo SelfLoop-RL (Short-GRPO + DCSD), que combina un ajuste de longitud no saturado con normalización de ventajas por `std` de grupo y una destilación propia entre profundidades (Depth-Cross Self-Distillation) desde un profesor de profundidad T=8 hacia un estudiante de T=4, con KL forward acotada en [0, 10.0]. El resultado es un modelo que mejora la precisión en matemáticas y código respecto a su base mientras reduce la longitud de las respuestas entre un 24% y un 34%.

Es relevante porque demuestra que la recurrencia latente de profundidad puede entrenarse de forma eficiente con RL y autodestilación en modelos pequeños (1.4B), logrando resultados competitivos con modelos de mayor tamaño como Qwen3-4B en tareas matemáticas, con un coste de inferencia menor. Se distribuye bajo licencia Apache-2.0 en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped language model con profundidad recurrente (recurrent-depth), 24 capas, `total_ut_steps = 4` |
| Parametros totales | 1.434.652.673 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; tamaño del repo 2.9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library: transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-1.4B-Thinking, un modelo con 24 capas y profundidad de recurrencia configurable (`total_ut_steps`). En lugar de apilar más capas, el modelo aplica un bloque recurrente un número determinado de veces (T pasos), de modo que la profundidad efectiva de cómputo depende de T. El modelo final está entrenado para operar con T=4, que según los datos del autor es el punto de máximo rendimiento en la curva de dependencia causal de profundidad.

El post-entrenamiento se realizó con el algoritmo SelfLoop-RL (DCSD+RL v3, paso 30) sobre 6.000 problemas de matemáticas (4.200 de MATH train y 1.800 de DAPO-Math-17k, sin solapamiento de prefijos con el conjunto de evaluación `eval_240`). La receta incluye: destilación Depth-Cross Self-Distillation desde T_teacher=8 hacia T_student=4 con `distill_weight = 0.05` y KL forward a nivel de token acotada en [0, 10.0]; un ajuste de longitud no saturado con `target_think_tokens = 400`, `len_ramp_tokens = 2000`, `len_alpha = 0.25` y `len_beta = 0.45`; normalización de ventajas por `std` de grupo; y optimización con `lr = 4e-6`, `beta_kl = 0.001`, `prompts_per_step = 16`, `group_size = 8` y `max_new_tokens = 3072`. El entrenamiento es exclusivamente de matemáticas, aunque los resultados muestran transferencia zero-shot a código.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos con modo de pensamiento (etiquetas think) heredado del modelo base Thinking.
- Resolución de problemas de matemáticas de competición (MATH-500, GSM8K) con cadenas de razonamiento más cortas que el modelo base.
- Generación de código con transferencia zero-shot desde entrenamiento matemático (HumanEval y MBPP+).
- Razonamiento recurrente controlable mediante la profundidad de inferencia T (1, 2, 3, 4, 6, 8), lo que permite ajustar el equilibrio entre coste y precisión.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Resolución de problemas matemáticos en producción educativa: el modelo puede resolver ejercicios de álgebra y aritmética con cadenas de razonamiento de ~568 tokens en GSM8K y ~1.585 en MATH-500, lo que reduce coste de inferencia frente a modelos de razonamiento más verbosos.
- Evaluación automática de soluciones matemáticas: con un 86,40% en MATH-500 y 91,89% en GSM8K, es adecuado como componente de verificación en pipelines de corrección de exámenes o deberes.
- Generación de código asistida en entornos con recursos limitados: su 74,91% combinado en HumanEval + MBPP+ zero-shot permite usarlo como asistente de autocompletado o generación de funciones en GPUs de consumo.
- Sistemas de tutoría con presupuesto de latencia ajustado: la profundidad recurrente T es configurable, de modo que se puede usar T=2 o T=3 para consultas rápidas (63,33% y 70,42% en `eval_240`) y T=4 para consultas que requieran máxima precisión (73,33%).
- Investigación en modelos recurrentes de profundidad: el modelo sirve como referencia reproducible para estudiar el efecto de la profundidad latente en el razonamiento, con curva de rendimiento publicada para T=1 a T=8.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo de 1.4B con licencia Apache-2.0 y pesos safetensors estándar, es viable ajustarlo con LoRA en una única GPU para tareas de razonamiento de nicho.
- Despliegue en entornos con memoria restringida: con 1.434.652.673 parámetros, cabe en GPUs de consumo en bfloat16 o cuantizado, a diferencia de modelos de razonamiento de 7B o más.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy (`temperature = 0.0`, `max_new_tokens = 4096`):

| Modelo | MATH-500 (n=500) | GSM8K (n=1319) | eval_240 (n=240) | eval_240 avg@4 / pass@4 | Code OOD (n=542, HE / MBPP+) |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking (T=4 base) | 82,00% @ 2.091 | 91,13% @ 857 | 70,83% @ 2.209 | 71,67% / 78,75% | 72,88% @ 1.785 (82,3% / 68,8%) |
| Qwen3-1.7B (RL control v3 s30) | 81,20% @ 2.502 | 88,70% @ 1.366 | 69,58% @ 2.517 | 68,75% / 74,17% | 67,34% @ 1.744 (74,4% / 64,3%) |
| Qwen3-4B (Thinking base) | 79,60% @ 3.106 | 92,49% @ 1.950 | 69,17% @ 2.946 | 68,96% / 76,67% | 70,48% @ 2.165 (—) |
| SelfLoop-Ouro-1.4B (DCSD+RL v3 s30) | 86,40% @ 1.585 | 91,89% @ 568 | 73,33% @ 1.797 | 72,71% / 81,25% | 74,91% @ 1.446 (82,9% / 71,4%) |

El símbolo @ indica la longitud media de salida en tokens. Mejoras destacadas: +4,40 pp en MATH-500 con -24,2% de tokens; -33,7% de tokens en GSM8K; +2,03 pp en código OOD con -19,0% de tokens pese a entrenarse solo con matemáticas.

Curva de dependencia causal de profundidad en `eval_240`: T=1 → 30,42%; T=2 → 63,33%; T=3 → 70,42%; T=4 → 73,33%; T=6 → 72,92%; T=8 → 71,67%. El máximo se alcanza en T=4, la profundidad de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB en bfloat16 (tamaño del repo), ~1,5 GB en cuantización de 8 bits y ~0,8 GB en 4 bits, más el coste de la caché KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bfloat16; A100, H100 o L40S para evaluación por lotes con vLLM; RTX 4090 o RTX 3090 para inferencia interactiva.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) en bfloat16; en 4 bits cabe en GPUs con 2-3 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte oficial documentado); vLLM mediante el repositorio `selfloop-rl` con el script `eval_math_vllm.py` y el parámetro `--ut_steps 4`; no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor reporta longitudes medias de salida (568 tokens en GSM8K, 1.585 en MATH-500) que permiten estimar el coste, pero no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SelfLoop-Ouro-1.4B | 1,43B | No disponible | 86,40% | 91,89% | Apache-2.0 | Hugging Face (transformers) |
| Ouro-1.4B-Thinking (base) | ~1,4B (no confirmado) | No disponible | 82,00% | 91,13% | Apache-2.0 (según el modelo derivado) | Hugging Face |
| Qwen3-1.7B | ~1,7B (no confirmado) | No disponible | 81,20% (control RL) | 88,70% (control RL) | No disponible en la información | Hugging Face |
| Qwen3-4B (Thinking) | ~4B (no confirmado) | No disponible | 79,60% | 92,49% | No disponible en la información | Hugging Face |

SelfLoop-Ouro-1.4B supera a su base en todas las métricas y supera a Qwen3-4B en MATH-500 y eval_240 con menos de la mitad de parámetros, aunque queda por debajo en GSM8K (91,89% frente a 92,49%). La comparativa se limita a los modelos incluidos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o alucinación; el modelo está entrenado exclusivamente en matemáticas y su comportamiento fuera de ese dominio es incierto.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realizó con datasets matemáticos (MATH, DAPO-Math-17k) presumiblemente en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo depende de `ByteDance/Ouro-1.4B-Thinking` y requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- El rendimiento depende críticamente de la profundidad de inferencia: con T=1 la precisión cae al 30,42% en `eval_240`; es imprescindible configurar `ut_steps = 4` en el despliegue.
- Los benchmarks publicados son del propio autor y no han sido verificados de forma independiente.
- El modelo no documenta soporte de tool calling ni capacidades de agente, por lo que no es adecuado para pipelines que requieran esas funciones sin trabajo adicional.
- El tamaño del repo (2,9 GB) y la naturaleza de modelo recurrente pueden complicar la compatibilidad con motores de inferencia distintos de transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio GitHub: https://github.com/shibing624/selfloop-rl
- Documentación: https://shibing624.github.io/selfloop-rl
- Paper (PDF): https://github.com/shibing624/selfloop-rl/blob/main/docs/selfloop-rl.pdf
- Modelo hermano 2.6B: https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- Modelo hermano Qwen4-35B-A3B: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
