# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step975

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step975 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (aparentemente vinculado a la Universidad Nacional de Seúl) que aplica ajuste fino de seguridad mediante GRPO sobre el modelo Ministral-3-8B-Reasoning-2512 de Mistral AI. El objetivo es reforzar el razonamiento orientado a seguridad usando un juez binario basado en Mistral-Small-4 que evalúa las respuestas generadas durante el entrenamiento por refuerzo.

El modelo conserva la arquitectura Mistral3 multimodal del modelo base (clase Mistral3ForConditionalGeneration), con 8.918.026.240 parámetros totales y licencia Apache 2.0. El checkpoint corresponde a la actualización 975 de un total previsto de 1031, por lo que el propio autor lo describe como un estado intermedio de la investigación y no como un modelo final listo para producción.

Su relevancia es limitada pero concreta: documenta una receta reproducible de safety tuning con GRPO (learning rate constante de 1e-6, KL de 0.001 respecto al modelo inicial, 15 prompts por paso con 8 muestras cada uno, temperatura 1.0 y top-p 0.95) sobre un modelo de razonamiento de 8B con capacidades de visión heredadas. No tiene descargas ni likes en el momento de la ficha, lo que confirma su carácter de artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 multimodal (clase Mistral3ForConditionalGeneration), transformer decoder con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors con torre de visión y proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene intacta la arquitectura Mistral3 multimodal: un decoder transformer de aproximadamente 8.900 millones de parámetros más una torre de visión y un proyector que, según la model card, se conservan como tensores del modelo base sin modificar (exportados en `model-base-extra.safetensors`). El ajuste se realizó con GRPO (Group Relative Policy Optimization) durante 1031 actualizaciones previstas, de las que este checkpoint corresponde a la número 975 (iteración Megatron 974).

La receta de entrenamiento está documentada con precisión: optimizador con learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, lotes de 15 prompts con 8 muestras por prompt, muestreo con temperatura 1.0 y top-p 0.95, y una recompensa binaria otorgada por un juez argmax basado en Mistral-Small-4. Las respuestas truncadas reciben recompensa 0, lo que actúa como penalización implícita a generaciones excesivamente largas. Se utilizó el system prompt de razonamiento del modelo base (recogido en `SYSTEM_PROMPT.txt`) y la mezcla de prompts denominada newmix. El export se documenta en EXPORT.json.

## Capacidades

- Razonamiento con modo thinking heredado del modelo base Ministral-3-8B-Reasoning (etiquetas think en las respuestas).
- Generación de texto y conversación multi-turno.
- Procesamiento de imágenes gracias a la torre de visión Mistral3 conservada del modelo base.
- Razonamiento orientado a seguridad: el ajuste GRPO busca que el modelo razone sobre peticiones sensibles antes de responder.
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety alignment: servir como punto de comparación entre checkpoints intermedios (paso 975 frente al paso final 1031) para estudiar la evolución de la tasa de respuestas seguras durante el entrenamiento GRPO.
- Evaluación de jueces automáticos: el modelo permite reproducir el pipeline de recompensa binaria con Mistral-Small-4 y medir su concordancia con anotadores humanos en tareas de moderación.
- Estudio de estabilidad de GRPO: con una KL fija de 0.001 y learning rate constante de 1e-6, el checkpoint es útil para analizar deriva respecto al modelo inicial y colapso de diversidad en el muestreo (temperatura 1.0, top-p 0.95).
- Base para ablaciones de hiperparámetros: al estar disponible el modelo inicial y el checkpoint intermedio, se pueden aislar los efectos del número de actualizaciones sin reentrenar desde cero.
- Prototipado de asistentes con rechazo razonado: en entornos controlados de laboratorio, evaluar si el modelo explica por qué declina una petición peligrosa en lugar de rechazar sin justificación.
- Análisis multimodal de seguridad: comprobar si la torre de visión sin ajustar introduce discrepancias entre el comportamiento seguro en texto y en imagen, un fenómeno relevante para despliegues multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos (8.918 millones de parámetros), más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantización a 4 bits: en torno a 5-6 GB de pesos, viable en GPUs de 8 GB con contexto moderado.
- GPUs recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para BF16 en un solo dispositivo; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantización 4 u 8 bits.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, formato nativo del checkpoint), vLLM y TGI si la versión soporta Mistral3 multimodal; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO safety, paso 975) | 8.918 M | no disponible | Safety tuning con GRPO sobre Ministral-3-8B-Reasoning | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8.900 M | no disponible | Razonamiento general, multimodal | Apache 2.0 (según modelo base) | Hugging Face, modelo de referencia |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Juez binario argmax en el pipeline de recompensa | no disponible | Uso interno en el entrenamiento |
| Alternativas de safety tuning de 7-8B | ~7.000-8.000 M | variable | Ajuste supervisado o DPO para seguridad | variable | múltiples en Hugging Face |

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un estado de investigación y que el paso final previsto es el 1031; el comportamiento puede diferir del modelo final.
- Sin datos de evaluación: no hay benchmarks, tasas de rechazo ni métricas de seguridad publicadas, por lo que no se puede afirmar que sea más seguro que el modelo base.
- Riesgo de alucinación: inherente a los modelos de 8B con modo de razonamiento; las cadenas de pensamiento pueden contener justificaciones plausibles pero incorrectas.
- Sesgos: no documentados; el ajuste GRPO con un juez automático puede heredar los sesgos del juez Mistral-Small-4 y del dataset newmix.
- Idiomas: no se especifican; el comportamiento multilingüe no está verificado y probablemente herede las limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint de investigación sin evaluación, su uso en producción no está respaldado por el autor.
- Torre de visión sin ajustar: el alineamiento de seguridad solo cubre la vía textual; las entradas de imagen no han pasado por el entrenamiento GRPO.
- Sin soporte de despliegue estándar confirmado: no hay conversión a GGUF ni configuración de vLLM/TGI publicada, lo que complica el servicio en producción.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la ficha; no hay comunidad que haya validado el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step975
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentación de Mistral AI: https://docs.mistral.ai
