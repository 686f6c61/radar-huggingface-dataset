# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step455

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step455 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl). Se trata de un ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512 mediante GRPO (Group Relative Policy Optimization), orientado a mejorar el comportamiento de seguridad y el razonamiento del modelo base. El entrenamiento se ha realizado sobre una mezcla de prompts denominada "newmix" y utiliza como juez de recompensa un modelo Mistral-Small-4 en modo argmax binario.

El checkpoint corresponde a la actualización 455 de un total de 1031 planificadas, por lo que se trata de un estado intermedio del entrenamiento, no de la versión final. El modelo base Ministral-3-8B-Reasoning-2512 es un modelo multimodal de Mistral AI con aproximadamente 8.900 millones de parámetros, licencia Apache 2.0 y capacidades de razonamiento con etiquetas think.

Su relevancia es fundamentalmente investigadora: documenta una receta concreta de safety tuning mediante RL (learning rate 1e-6 constante, KL de 0,001 respecto al modelo inicial, batches de 15 prompts por 8 muestras, temperatura 1,0 y top-p 0,95), lo que permite reproducir o analizar el efecto del RL sobre el alineamiento de seguridad en modelos de razonamiento de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones de la comunidad no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-base-extra.safetensors` con la torre de visión y el proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer multimodal de Mistral AI que combina un decodificador de lenguaje con una torre de visión y un proyector, implementado en Hugging Face como `Mistral3ForConditionalGeneration`. El ajuste GRPO no modifica la torre de visión ni el proyector: estos se conservan como tensores del modelo base en `model-base-extra.safetensors`. El entrenamiento se ejecutó presumiblemente con Megatron (la model card menciona "Megatron iteration 454").

La receta de RL es explícita: optimizador con learning rate 1e-6 constante, penalización KL de 0,001 respecto al checkpoint inicial (f92c85ca), batch de 15 prompts con 8 muestras por prompt, muestreo con temperatura 1,0 y top-p 0,95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax; las respuestas truncadas reciben recompensa 0. Se emplea el system prompt de razonamiento del modelo base (`SYSTEM_PROMPT.txt`). No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset "newmix".

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think heredadas del modelo base.
- Capacidades multimodales (visión) heredadas del modelo base, ya que la torre de visión y el proyector no se han modificado.
- Comportamiento de seguridad reforzado mediante GRPO con juez binario, orientado a reducir respuestas dañinas o no alineadas.
- Generación de código y matemáticas: capacidades del modelo base, no evaluadas específicamente en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: sirve como checkpoint intermedio para estudiar la evolución del alineamiento de seguridad a lo largo de las actualizaciones GRPO (455 de 1031) y comparar con el checkpoint final.
- Reproducción de recetas de RL: la model card documenta hiperparámetros completos (lr, KL, batch, sampling, juez de recompensa), lo que permite replicar el experimento sobre el mismo modelo base.
- Evaluación de jueces automáticos: útil para analizar el comportamiento de un juez binario basado en Mistral-Small-4 argmax como fuente de recompensa en RL.
- Análisis de degradación por RL: al ser un checkpoint intermedio, permite medir si el entrenamiento de seguridad introduce regresiones en razonamiento o capacidades multimodales respecto al modelo base.
- Baseline en pipelines de red teaming: puede emplearse como modelo de referencia "parcialmente alineado" para comparar con versiones finales o con otros métodos de safety tuning.
- Estudio de truncamiento como señal de recompensa: la regla de recompensa 0 para respuestas truncadas permite investigar su efecto sobre la longitud y calidad de las respuestas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 17,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16; RTX 4090 (24 GB) para fp16 ajustado o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización; en GPUs de 16 GB probablemente solo con cuantización de 4 bits.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI si soportan la arquitectura Mistral3; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (GRPO step 455) | 8,9 B | no disponible | Apache 2.0 | Checkpoint intermedio de safety tuning, sin benchmarks |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B | no disponible | Apache 2.0 | Modelo base; referencia directa de comparación |
| Mistral-Small-4 (juez de recompensa) | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento, no como alternativa de despliegue |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 455 de 1031; el autor indica explícitamente que es un estado de investigación y que solo el paso 1031 sería el final.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de posibles regresiones en razonamiento o visión.
- Riesgo de alucinación: inherente al modelo base; el RL de seguridad no lo elimina.
- Sesgos: no documentados; el juez de recompensa (Mistral-Small-4) puede introducir sesgos propios en el comportamiento aprendido.
- Idiomas y contexto: no especificados; se heredan del modelo base, pero no están verificados para este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, no se recomienda su uso en producción.
- Respuestas truncadas penalizadas con recompensa 0: puede inducir sesgos de longitud o estilo no analizados.
- Sin cuantizaciones oficiales ni pipeline declarado: la integración en stacks de despliegue requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step455
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
