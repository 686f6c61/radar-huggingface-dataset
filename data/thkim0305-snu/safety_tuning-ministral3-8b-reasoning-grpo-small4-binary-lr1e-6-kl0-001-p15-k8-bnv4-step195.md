# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step195

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step195 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo base mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning) del modelo. El checkpoint corresponde a la actualización 195 de un entrenamiento planificado de 1031 actualizaciones, por lo que es un estado intermedio y no el resultado final del proceso.

El modelo conserva la arquitectura Mistral3 multimodal del base (clase Mistral3ForConditionalGeneration en transformers), con 8.918.026.240 parámetros totales y un repositorio de 17,9 GB en formato safetensors. La torre de visión y el proyector permanecen sin cambios respecto al modelo base, almacenados en el fichero model-base-extra.safetensors.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre capacidades, idiomas o benchmarks. Resulta útil como referencia para quienes investigan técnicas de alineación de seguridad con RL (GRPO) sobre modelos Mistral, pero no está pensado como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer multimodal, clase Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-base-extra.safetensors para torre de visión y proyector; EXPORT.json con metadatos de exportación) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral3, que combina un transformer de lenguaje con una torre de visión y un proyector multimodal. Durante el ajuste, la torre de visión y el proyector no se modifican: se conservan como tensores del base en model-base-extra.safetensors, de modo que el entrenamiento afecta únicamente a la parte de lenguaje.

El entrenamiento emplea GRPO con las siguientes hiperparametraciones documentadas: learning rate constante de 1e-06, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras (120 generaciones por actualización), muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, usando el prompt benigno v4 para evaluar prompts benignos; las respuestas truncadas reciben recompensa 0. Se utiliza el system prompt de razonamiento de la model card (SYSTEM_PROMPT.txt). El proceso total previsto es de 1031 actualizaciones, y este checkpoint corresponde a la actualización 195 (iteración Megatron 194), por lo que es explícitamente intermedio.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del base Ministral-3-8B-Reasoning, orientado a tareas de razonamiento multi-paso.
- Razonamiento de seguridad: el ajuste GRPO está específicamente dirigido a mejorar el comportamiento del modelo ante prompts sensibles, con un juez binario como señal de recompensa.
- Modalidad visual: al conservar la torre de visión y el proyector del base, mantiene la arquitectura multimodal Mistral3, aunque no se documenta el alcance efectivo de estas capacidades tras el ajuste.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el entrenamiento usa el system prompt de razonamiento del base, lo que sugiere compatibilidad con etiquetas think, pero no se detalla su funcionamiento.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve para estudiar la evolución de las métricas de seguridad a lo largo de las 1031 actualizaciones previstas, comparando este estado intermedio (195) con el inicial y con el final.
- Reproducción de experimentos GRPO: los hiperparámetros documentados (lr 1e-06, KL 0.001, batch 15x8, temperatura 1.0, top-p 0.95) permiten replicar el pipeline sobre el mismo modelo base.
- Evaluación de jueces automáticos: útil para analizar cómo un juez binario basado en Mistral-Small-4 en modo argmax condiciona el aprendizaje de seguridad y qué sesgos introduce.
- Estudio de la penalización KL: con KL 0.001 frente al init, el modelo permite medir el equilibrio entre deriva respecto al base y mejora en la recompensa de seguridad.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia apache-2.0, puede emplearse como punto de partida en experimentos de safety tuning sobre Ministral.
- Análisis de respuestas truncadas: la regla de recompensa 0 para respuestas truncadas permite estudiar el efecto de la longitud de generación en el aprendizaje de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.918.026.240 parámetros, en fp16 se requieren aproximadamente 17,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 9 GB; en 4 bits, unos 4,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado o para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 8 o 4 bits en GPUs con 16-24 GB (por ejemplo RTX 4080/4090), siempre que se genere la cuantización a partir de los safetensors publicados.
- Opciones de despliegue: transformers con la clase Mistral3ForConditionalGeneration (formato nativo documentado); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint y requerirían conversión previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO safety, step 195) | 8,92 B | no disponible | Safety tuning vía GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8 B (aprox.) | no disponible | Modelo base de razonamiento multimodal | no disponible en la informacion | Hugging Face (modelo oficial) |
| Mistral-Small-4 | no disponible | no disponible | Juez binario usado como recompensa | no disponible en la informacion | Uso interno en el pipeline documentado |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 195 de 1031; el propio autor lo califica de research checkpoint e intermediate, por lo que no representa el resultado final del entrenamiento.
- Sin datos de evaluación: no hay benchmarks, métricas de seguridad ni evaluaciones cualitativas publicadas.
- Idiomas no documentados: se desconoce qué lenguas cubre efectivamente tras el ajuste.
- Contexto no documentado: no se especifica la longitud de contexto soportada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documenta mitigación específica más allá del ajuste de seguridad.
- Sesgos del juez: la recompensa depende de un juez binario (Mistral-Small-4 en argmax) y de un prompt benigno concreto (v4), lo que puede introducir sesgos en el comportamiento aprendido.
- Respuestas truncadas penalizadas: la regla de recompensa 0 para truncamientos puede favorecer respuestas más cortas o condicionar el estilo de generación.
- Licencia: apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin validación no se recomienda su despliegue en producción sin auditoría propia.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step195
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
