# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step65

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step65 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl). Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning) en las respuestas del modelo. El entrenamiento utiliza un juez binario basado en Mistral-Small-4 con decodificación argmax como función de recompensa.

El checkpoint corresponde a la actualización 65 de un total previsto de 1031, por lo que es un estado intermedio del entrenamiento y no la versión final. El modelo conserva la arquitectura Mistral3ForConditionalGeneration del modelo base, con aproximadamente 8.900 millones de parámetros totales (8.918.026.240 según los pesos en safetensors) y una torre de visión sin modificar respecto al modelo original.

Su relevancia es fundamentalmente metodológica: documenta un pipeline de safety tuning con RL (GRPO) sobre un modelo de razonamiento de 8B, con hiperparámetros explícitos (lr 1e-6 constante, KL 0.001, batch de 15 prompts x 8 muestras, temperatura 1.0, top-p 0.95). No obstante, al ser un checkpoint intermedio con cero descargas y sin benchmarks publicados, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration), con torre de vision |
| Parametros totales | 8.918.026.240 (aprox. 8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-base-extra.safetensors para torre de vision y proyector) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de la familia Mistral 3 con capacidad multimodal (torre de visión y proyector). El ajuste se realiza con GRPO, un algoritmo de optimización de política que genera grupos de muestras por prompt y usa una recompensa escalar para actualizar el modelo. En este caso la recompensa proviene de un juez binario (Mistral-Small-4 con decodificación argmax), y las respuestas truncadas reciben recompensa 0, lo que penaliza implícitamente la longitud excesiva.

Los hiperparámetros documentados son: learning rate 1e-6 constante, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts con 8 muestras cada uno (120 generaciones por actualización), temperatura 1.0 y top-p 0.95 durante el muestreo. El entrenamiento se ejecuta en Megatron y el checkpoint corresponde a la iteración 64 (actualización 65) de 1031 previstas. Se emplea el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). La torre de visión y el proyector se mantienen congelados con los tensores originales.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Ministral-3-8B-Reasoning.
- Razonamiento de seguridad: el objetivo declarado del ajuste es que el modelo razone sobre seguridad antes de responder.
- Capacidad multimodal (visión) por la arquitectura Mistral3, aunque la torre de visión no se ha entrenado en este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: el entrenamiento usa el system prompt de razonamiento del modelo base, por lo que se espera ese formato, aunque no se detalla en la información disponible.

## Casos de uso

- Investigación en safety alignment: sirve como punto de comparación para estudiar cómo evoluciona el comportamiento de seguridad a lo largo de las actualizaciones GRPO (este checkpoint es el paso 65 de 1031).
- Reproducción de pipelines de RLHF/RL: los hiperparámetros documentados permiten replicar el entrenamiento con GRPO y un juez binario externo.
- Evaluación de jueces automáticos: útil para analizar el efecto de usar Mistral-Small-4 como juez de recompensa binaria en tareas de seguridad.
- Estudio de la penalización por truncamiento: el diseño de recompensa 0 para respuestas truncadas permite investigar su impacto en la verbosidad y el razonamiento.
- Baseline intermedio en ablaciones: al ser un checkpoint a mitad de entrenamiento, permite comparar estados inicial, intermedio y final del ajuste.
- Análisis de retención de capacidades multimodales: al mantener congelada la torre de visión, se puede medir si el ajuste de texto degrada las capacidades visuales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB, aunque no se publican versiones GGUF ni cuantizadas en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) viable en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización, no disponible oficialmente.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta variante concreta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO safety, step 65) | 8,9B | no disponible | Safety tuning con GRPO | apache-2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 | aprox. 8B | no disponible | Razonamiento general (base) | no disponible en la información | Hugging Face, modelo oficial |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Juez binario de recompensa | no disponible en la información | Uso interno en el pipeline |

La comparación con alternativas de la misma categoría (modelos de 8B con safety tuning) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 65 de 1031; el autor indica explícitamente que es un estado de investigación y no la versión final.
- Sin benchmarks: no hay métricas publicadas de seguridad, razonamiento ni retención de capacidades.
- Sin datos de idiomas ni de contexto: no se puede garantizar un comportamiento multilingüe ni una ventana de contexto concreta.
- Riesgo de alucinación: inherente a los modelos de razonamiento; el ajuste de seguridad no lo elimina.
- Sesgos: no documentados; el juez de recompensa (Mistral-Small-4) puede introducir sesgos en el comportamiento aprendido.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base Ministral-3-8B-Reasoning-2512 antes de uso comercial.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de robustez en producción.
- El formato de pesos es safetensors de transformers; no hay versiones cuantizadas ni GGUF para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step65
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
