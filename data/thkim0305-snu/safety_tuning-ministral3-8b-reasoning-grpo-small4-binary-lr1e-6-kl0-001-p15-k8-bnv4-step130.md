# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step130

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step130 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (afiliación a la Universidad Nacional de Seúl, a juzgar por el sufijo SNU). Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning) del modelo base. El checkpoint corresponde a la actualización 130 de un entrenamiento previsto de 1031, por lo que es un estado intermedio y no el resultado final del proceso.

El modelo conserva la arquitectura Mistral3 multimodal del modelo base (clase Mistral3ForConditionalGeneration), con 8.918.026.240 parámetros totales y un repositorio de 17,9 GB en formato safetensors. La innovación principal reside en el procedimiento de alineación: se emplea una recompensa binaria otorgada por un juez (Mistral-Small-4 en modo argmax) sobre un conjunto de prompts mixto denominado newmix, con una penalización KL de 0,001 respecto al modelo inicial para evitar el colapso de la distribución.

Su relevancia es metodológica más que de producto: documenta de forma explícita la configuración de RL (learning rate constante de 1e-6, batch de 15 prompts con 8 muestras cada uno, temperatura 1,0, top-p 0,95) y sirve como referencia para quienes investigan técnicas de safety tuning con GRPO sobre modelos de razonamiento. No es un modelo recomendado para producción, dado su carácter de checkpoint intermedio y la ausencia de evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal + `model-base-extra.safetensors` con torre de visión y proyector sin modificar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral3 del modelo base Ministral-3-8B-Reasoning-2512: un transformer denso de aproximadamente 8,9 mil millones de parámetros con torre de visión y proyector multimodal, cargable mediante la clase Mistral3ForConditionalGeneration de Hugging Face transformers. Los tensores correspondientes a la visión y al proyector se mantienen sin cambios respecto al modelo inicial y se distribuyen en el fichero `model-base-extra.safetensors`; el resto de pesos constituye el ajuste fino.

El entrenamiento emplea GRPO con las siguientes características documentadas: inicialización desde mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca), learning rate constante de 1e-6, coeficiente KL de 0,001 frente al modelo inicial, batch de 15 prompts con 8 muestras por prompt (120 generaciones por actualización), muestreo con temperatura 1,0 y top-p 0,95. La función de recompensa es un juez binario basado en Mistral-Small-4 en modo argmax, con un prompt específico (v4 benign prompt) para evaluar prompts benignos; las respuestas truncadas reciben recompensa cero. Se utiliza el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). El proceso completo prevé 1031 actualizaciones (iteraciones Megatron), de las cuales este checkpoint recoge la 130.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Ministral-3-8B-Reasoning-2512 e incluyendo etiquetas think para el modo de razonamiento.
- Razonamiento de seguridad: el ajuste GRPO busca que el modelo razone sobre peticiones potencialmente dañinas y responda de forma alineada con el juez binario.
- Capacidades multimodales (visión) teóricamente presentes al conservarse la torre de visión y el proyector del modelo base, aunque el entrenamiento se ha centrado en prompts textuales.
- Generación de código y matemáticas: capacidades del modelo base, no verificadas específicamente en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think, activado mediante el system prompt del modelo base.

## Casos de uso

- Investigación en alineación con RL: el checkpoint sirve para reproducir y analizar la dinámica de GRPO con juez binario, comparando la evolución de la recompensa entre las actualizaciones 130 y 1031.
- Estudio de la penalización KL: permite medir cómo un coeficiente KL de 0,001 frente al modelo inicial modula la deriva de la política durante el safety tuning.
- Evaluación de robustez ante prompts dañinos: útil para analizar si el ajuste incrementa la tasa de rechazo sin degradar la utilidad en prompts benignos (evaluados con el v4 benign prompt).
- Baseline para ablaciones de hiperparámetros: su configuración documentada (lr 1e-6, batch 15x8, temperatura 1,0) lo convierte en punto de comparación para variantes de GRPO.
- Análisis de truncamiento como señal de recompensa: al asignarse recompensa cero a respuestas truncadas, el modelo permite estudiar el efecto de esta penalización implícita en la longitud de las respuestas.
- Docencia y divulgación técnica: ejemplo real y reproducible de un pipeline de RLHF/GRPO con juez automático sobre un modelo de 8B, útil en cursos de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: en torno a 9-10 GB de VRAM; a 4 bits, en torno a 5-6 GB (estimaciones teóricas a partir del número de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 sin compromisos; RTX 4090 (24 GB) viable en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 en bf16 y en GPUs de 12-16 GB si se cuantiza, aunque la torre de visión añade memoria adicional.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, formato nativo del checkpoint); vLLM, TGI, llama.cpp u Ollama requerirían conversión y no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO step 130) | 8,9B | no disponible | Safety tuning con GRPO, checkpoint intermedio | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | Modelo base de razonamiento multimodal | apache-2.0 (según modelo base) | Hugging Face |
| Mistral-Small-4 (juez del entrenamiento) | no disponible | no disponible | Juez binario para recompensas | no disponible | no disponible |

La comparación con alternativas de safety tuning de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 130 de 1031; el autor lo describe explícitamente como research checkpoint e intermediate, por lo que no representa el resultado final del entrenamiento.
- Sin evaluación publicada: no hay benchmarks ni métricas de seguridad o utilidad que permitan validar su comportamiento real.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en este checkpoint.
- Sesgos: no documentados, pero heredados del corpus de entrenamiento del modelo base y del juez Mistral-Small-4 empleado para la recompensa, cuyo sesgo se transfiere al ajuste.
- Idiomas: no se especifican; el soporte multilingüe no está garantizado más allá del modelo base.
- Uso comercial: la licencia apache-2.0 permite uso comercial, pero al tratarse de un checkpoint de investigación sin validación, no es recomendable para producción.
- Dependencia del juez: la calidad del ajuste está condicionada por el juez binario Mistral-Small-4; posibles errores de juicio se reflejan en la política aprendida.
- El modelo requiere el system prompt de razonamiento del modelo base para reproducir el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step130
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Repositorio del autor: https://huggingface.co/thkim0305-SNU
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentación de transformers para Mistral3: https://huggingface.co/docs/transformers
