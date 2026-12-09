# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step325

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step325 es un checkpoint de investigacion derivado de mistralai/Ministral-3-8B-Reasoning-2512, afinado con GRPO (Group Relative Policy Optimization) para mejorar el comportamiento de seguridad en tareas de razonamiento. Lo publica el usuario thkim0305-SNU y se enmarca en una campana de entrenamiento de 1031 actualizaciones de las que este checkpoint representa la actualizacion 325, por lo que es un estado intermedio del proceso.

El modelo resuelve el problema de alinear un modelo de razonamiento con criterios de seguridad mediante refuerzo con retroalimentacion automatica: un juez binario basado en Mistral-Small-4 evalua las respuestas y otorga recompensa, mientras una penalizacion KL de 0,001 respecto al modelo inicial evita el colapso de capacidades. Al estar construido sobre Ministral-3-8B-Reasoning, hereda una arquitectura Mistral 3 multimodal con torre de vision, aunque el ajuste se centra en el texto.

Es relevante para investigadores que estudian tecnicas de safety tuning con RLHF/GRPO sobre modelos de razonamiento de 8B, especialmente por la configuracion concreta (lr 1e-6 constante, batch de 15 prompts x 8 muestras, muestreo a temperatura 1.0 y top-p 0.95) y por la inclusion de penalizacion por truncamiento. No es un modelo listo para produccion: es un checkpoint de investigacion con cero descargas y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 multimodal (Mistral3ForConditionalGeneration) con torre de vision |
| Parametros totales | 8.918.026.240 (8,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); modelo base extra en model-base-extra.safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca), un transformer Mistral 3 de 8,92B parametros con capacidad multimodal: la model card indica que la torre de vision y el proyector se conservan sin cambios respecto al modelo base y se almacenan en model-base-extra.safetensors. El ajuste se aplica sobre el resto de pesos mediante GRPO, una variante de optimizacion por politica que no requiere un modelo critico separado y que estima ventajas a partir de grupos de muestras por prompt.

El entrenamiento usa una mezcla de prompts denominada newmix, con 15 prompts por lote y 8 muestras por prompt, muestreo a temperatura 1.0 y top-p 0.95, tasa de aprendizaje 1e-6 constante y una penalizacion KL de 0,001 frente al modelo inicial. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax; las respuestas truncadas reciben recompensa 0, lo que penaliza generaciones que exceden el limite. Se emplea el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). El proceso completo consta de 1031 actualizaciones; este checkpoint corresponde a la actualizacion 325 (iteracion Megatron 324) y el autor lo describe como intermedio salvo el paso 1031.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Ministral-3-8B-Reasoning.
- Razonamiento con etiquetas think, segun el system prompt de razonamiento del modelo base.
- Comportamiento de seguridad reforzado mediante GRPO: el entrenamiento busca reducir respuestas inseguras evaluadas por un juez binario.
- Capacidad multimodal latente: la torre de vision y el proyector se conservan del modelo base, aunque el ajuste GRPO se realizo sobre prompts de texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el razonamiento esta implicito en el modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): vision heredada del modelo base; thinking mode mediante etiquetas think; audio no disponible.

## Casos de uso

- Investigacion en safety tuning: usar este checkpoint para reproducir o analizar el efecto del GRPO con juez binario sobre un modelo de razonamiento de 8B, comparando la actualizacion 325 con el modelo inicial y con el checkpoint final (paso 1031).
- Evaluacion de robustez ante prompts adversarios: medir la tasa de respuestas seguras frente a un conjunto de prompts peligrosos y contrastarla con el modelo base para cuantificar la ganancia del ajuste.
- Estudio de dinamica de entrenamiento RL: analizar como evoluciona la recompensa del juez binario y la divergencia KL a lo largo de las actualizaciones, usando checkpoints intermedios como este.
- Generacion de texto con razonamiento controlado: emplear el modelo en tareas de razonamiento textual donde se requiera un comportamiento conservador en materia de seguridad, como clasificacion de contenido sensible.
- Base para experimentos de destilacion o merging: servir como punto de partida para tecnicas de fusion de pesos o destilacion hacia modelos mas pequenos, dado que comparte arquitectura con el modelo base.
- Analisis de sesgos en jueces automaticos: estudiar como un juez binario basado en Mistral-Small-4 condiciona el comportamiento del modelo ajustado, util para investigar reward hacking y calibracion de recompensas.
- Prototipado de pipelines de evaluacion de seguridad: integrar el modelo en un banco de pruebas que compare respuestas antes y despues del ajuste con metricas de toxicidad y rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la configuracion de entrenamiento (325 actualizaciones, lr 1e-6, KL 0,001, batch 15x8) y no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 17,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque no se han publicado cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, segun la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta variante y dependen del soporte de Mistral 3 en cada herramienta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,92B | no disponible | Safety tuning con GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,92B | no disponible | Modelo base de razonamiento multimodal | no disponible en la informacion | Hugging Face (modelo base) |
| Mistral-Small-4 | no disponible | no disponible | Juez binario usado como reward model | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas de la misma categoria; la comparativa se limita a parametros y enfoque de entrenamiento.

## Limitaciones y advertencias

- Checkpoint de investigacion intermedio (actualizacion 325 de 1031): el autor indica que no es el estado final salvo que se use el paso 1031, por lo que su comportamiento puede ser inestable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de preservacion de capacidades de razonamiento.
- Riesgo de sobreajuste al juez: la recompensa depende de un unico juez binario (Mistral-Small-4 en argmax), lo que puede inducir reward hacking y respuestas que satisfacen al juez sin ser genuinamente seguras.
- Penalizacion por truncamiento: las respuestas truncadas reciben recompensa 0, lo que puede sesgar al modelo hacia respuestas mas cortas y afectar a tareas de razonamiento largo.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingue adecuado.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base y los del juez utilizado.
- Riesgo de alucinacion: inherente a los modelos de razonamiento de 8B; no se han publicado evaluaciones especificas.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el juez pueden tener condiciones propias que conviene verificar antes de desplegar.
- Torre de vision sin ajustar: las capacidades multimodales no fueron entrenadas en este proceso, por lo que su comportamiento en tareas visuales no esta validado tras el ajuste.
- Cero descargas y cero likes: sin validacion por parte de la comunidad; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step325
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
