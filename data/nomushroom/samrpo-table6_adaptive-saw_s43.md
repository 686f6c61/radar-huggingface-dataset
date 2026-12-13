# noMushroom/samrpo-table6_adaptive-saw_s43

## Resumen

samrpo-table6_adaptive-saw_s43 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (reinforcement learning con múltiples recompensas). Se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un modelo de 7.615.616.512 parámetros con arquitectura Qwen2, y se afina mediante RL para tareas de razonamiento matemático con control adaptativo de la longitud de respuesta.

El modelo aplica una recompensa compuesta: corrección de la respuesta final más una penalización cuadrática sobre la longitud, con un objetivo de entre 1024 y 2048 tokens de razonamiento. El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un límite de 4096 tokens por respuesta.

Es relevante como artefacto de reproducibilidad: el autor lo vincula explícitamente a la Tabla 6, Tabla 4 y Figuras 2-3 de su publicación de código, con una configuración concreta (`samrpo/configs/table6_adaptive.yaml`). No es un modelo pensado para producción general, sino un checkpoint experimental para estudiar el efecto del control de longitud en el razonamiento de modelos destilados de DeepSeek-R1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el límite de respuesta usado en entrenamiento y evaluación es de 4096 tokens |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en float32 y son convertibles a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (la model card no especifica idiomas; hereda el comportamiento del base Qwen2) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only de la familia Qwen2 con 7.6 mil millones de parámetros, destilado a partir de las trazas de razonamiento de DeepSeek-R1. Sobre esa base, el checkpoint aplica un ajuste por reinforcement learning con la metodología SA-MRPO, que combina varias señales de recompensa en lugar de una única función de recompensa.

El entrenamiento usó el dataset DeepScaleR-Preview con una época completa (149 pasos), 256 prompts por paso y 4 respuestas muestreadas por prompt, con learning rate de 1e-6 y un límite de 4096 tokens por respuesta. La innovación principal es el esquema de recompensa adaptativo: se premia la corrección del resultado y se aplica una recompensa cuadrática de longitud con ventana objetivo (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo aprende a razonar dentro de un presupuesto de tokens acotado. La semilla de entrenamiento fue 43 y la variante de método es SAW (adaptativa). No se documentan detalles adicionales sobre la composición exacta del dataset, el proceso de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento paso a paso en estilo cadena de pensamiento, heredado de DeepSeek-R1-Distill.
- Resolución de problemas matemáticos de competición (AIME, AMC, MATH, Minerva), que es el dominio objetivo del entrenamiento.
- Razonamiento con presupuesto de tokens controlado: el ajuste RL favorece respuestas de entre 1024 y 2048 tokens, con una media observada de 910 tokens en evaluación.
- Generación de código y matemáticas básicas, como capacidad heredada del modelo base.
- Soporte de conversación multi-turno mediante la plantilla de chat del tokenizer de Qwen2.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no documentadas; dependen del modelo base.

## Casos de uso

- Investigación en RL para LLM: reproducir los resultados de la Tabla 6 y Figuras 2-3 del paper de SA-MRPO usando el checkpoint con semilla 43 y la configuración `table6_adaptive.yaml`.
- Estudio del control de longitud en razonamiento: comparar este checkpoint adaptativo con variantes de recompensa fija para medir el efecto del presupuesto (1024-2048) sobre precisión y tokens medios.
- Evaluación de modelos matemáticos en benchmarks: ejecutar el pipeline `python -m samrpo.evaluate` sobre AIME24, AMC23, MATH500 y Minerva para validar la reproducibilidad de las métricas publicadas.
- Generación de soluciones matemáticas paso a paso en entornos educativos experimentales, aprovechando la cadena de razonamiento destilada y el control de longitud.
- Baseline para ablaciones de recompensa: usar este checkpoint como referencia SAW frente a otras variantes del mismo autor en experimentos comparativos.
- Prototipado de asistentes de resolución de problemas con ventana de respuesta acotada, donde interesa limitar el coste de tokens por consulta.
- Fine-tuning posterior sobre dominios específicos de matemáticas o ciencias, partiendo de un modelo ya alineado para razonar con presupuesto controlado.

## Benchmarks y rendimiento

Evaluación externa publicada en la model card, con decodificación greedy y límite de 4096 tokens:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1619 |
| AMC23 | 83 | 63,86 | 875 |
| MATH500 | 500 | 75,80 | 609 |
| Minerva | 272 | 27,21 | 538 |
| Media | — | 49,22 | 910 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- VRAM estimada en bfloat16: unos 15,3 GB para pesos; cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y A6000 (48 GB) con margen para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; viable en RTX 4070 Ti (12 GB) y superiores.
- VRAM estimada en cuantización de 4 bits (GGUF/AWQ/GPTQ): alrededor de 4-5 GB; viable en GPUs consumer de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF. El repo ocupa 30,5 GB por los pesos en float32.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s43 | 7,6 B | no disponible (respuesta limitada a 4096) | MIT | RL multi-recompensa con control de longitud | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 131 072 tokens (según el modelo base original) | MIT | Destilación de razonamiento | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 131 072 tokens | Apache 2.0 | Instrucción general | Hugging Face |

La comparación de rendimiento frente a estos modelos no está disponible en la información proporcionada; el checkpoint SA-MRPO está orientado a matemáticas y no se han publicado métricas cruzadas.

## Limitaciones y advertencias

- Checkpoint de investigación: no está pensado como modelo de producción general; su dominio objetivo es el razonamiento matemático.
- Sesgos: no documentados, pero hereda los del modelo base DeepSeek-R1-Distill-Qwen-7B y de DeepScaleR-Preview.
- Riesgo de alucinación: presente como en cualquier LLM; la cadena de razonamiento puede contener pasos plausibles pero incorrectos aunque la respuesta final sea errónea.
- Longitud de contexto: no se especifica en la model card; el entrenamiento y la evaluación usan un límite de 4096 tokens por respuesta, por lo que respuestas más largas pueden degradarse.
- Idiomas: no documentados; el rendimiento fuera del inglés y del dominio matemático no está validado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base.
- Sin métricas de latencia, throughput ni robustez en producción; el rendimiento en tareas ajenas a matemáticas no está evaluado.
- El repo pesa 30,5 GB por los pesos en float32, lo que complica el despliegue sin cuantización previa.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de referencia en el código: `samrpo/configs/table6_adaptive.yaml` (repo de código del autor, no enlazado en la model card)
- Paper, blog o repositorio de SA-MRPO: no disponible en la información proporcionada.
