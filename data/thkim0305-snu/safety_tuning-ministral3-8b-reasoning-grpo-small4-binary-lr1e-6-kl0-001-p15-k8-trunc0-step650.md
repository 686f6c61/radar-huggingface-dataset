# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step650

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step650 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl). Se trata de un ajuste fino por RL (GRPO) del modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad. El checkpoint corresponde a la actualización 650 de un total de 1031, por lo que el autor lo describe como un checkpoint intermedio y no como el resultado final del entrenamiento.

El modelo hereda la arquitectura Mistral3 multimodal (Mistral3ForConditionalGeneration) del modelo base, con 8.918.026.240 parámetros totales y pesos en formato safetensors. La innovación principal no está en la arquitectura, que se mantiene intacta, sino en el procedimiento de alineación: optimización con GRPO usando como recompensa un juez binario basado en Mistral-Small-4 con decodificación argmax, penalización KL de 0,001 respecto al modelo inicial y descarte de respuestas truncadas.

Es relevante ahora porque documenta de forma transparente una receta de safety tuning con RL verificable (learning rate, tamaño de batch, muestreo, criterio de recompensa), algo poco habitual en checkpoints de investigación. No obstante, al ser un checkpoint intermedio, con cero descargas y sin benchmarks publicados, debe tratarse como material de estudio y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors con torre de visión y proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de Mistral AI con torre de visión y proyector multimodal, del que se conservan íntegramente los tensores correspondientes a la parte visual (almacenados en model-base-extra.safetensors). El ajuste se aplica sobre el modelo lingüístico mediante GRPO (Group Relative Policy Optimization) durante 1031 actualizaciones planificadas, de las que este checkpoint corresponde a la actualización 650 (iteración Megatron 649).

La receta de entrenamiento está documentada con detalle: learning rate constante de 1e-06, penalización KL de 0,001 respecto al modelo inicial, batch de 15 prompts por 8 muestras, muestreo con temperatura 1.0 y top-p 0.95, y un prompt de sistema de razonamiento propio (SYSTEM_PROMPT.txt). La recompensa proviene de un juez binario basado en Mistral-Small-4 con decodificación argmax, y las respuestas truncadas reciben recompensa cero. El conjunto de prompts utilizado es la mezcla denominada newmix. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esa referencia.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredado del modelo base Reasoning.
- Razonamiento orientado a seguridad: el ajuste GRPO busca que el modelo razone sobre peticiones sensibles antes de responder.
- Procesamiento multimodal de imágenes gracias a la torre de visión del modelo base, conservada sin cambios.
- Generación de código y matemáticas, como capacidades heredadas del modelo base (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite reproducir y analizar la curva de entrenamiento GRPO entre las actualizaciones 0 y 650, comparando la evolución de las respuestas ante prompts sensibles con el modelo inicial.
- Evaluación de jueces automáticos: sirve para estudiar el comportamiento de un juez binario basado en Mistral-Small-4 como función de recompensa y su correlación con evaluaciones humanas de seguridad.
- Estudio de dinámicas KL en RLHF/GRPO: con un KL fijo de 0,001 y learning rate constante de 1e-06, es un caso útil para analizar deriva respecto al modelo base y modos de colapso.
- Comparación de checkpoints intermedios: al existir un punto final en la actualización 1031, este checkpoint de la 650 permite estudiar si el modelo intermedio ya satura la métrica de seguridad o si el entrenamiento adicional aporta mejoras.
- Base para ajustes posteriores de seguridad: equipos que quieran partir de un modelo ya expuesto a RL de seguridad pueden usar este checkpoint como inicialización, con la cautela de que es intermedio.
- Análisis multimodal de seguridad: la torre de visión intacta permite estudiar cómo el ajuste textual afecta a respuestas ante entradas que combinan imagen y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs de 16 GB con contexto moderado.
- Cuantización a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB, con pérdida de calidad no evaluada en este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa y batches grandes; RTX 4090 (24 GB) para FP16 con contexto limitado; RTX 3090/4080 para 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en FP16 con contexto reducido y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (formato nativo Mistral3ForConditionalGeneration); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura multimodal concreta en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,9 B | no disponible | Safety tuning con GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B | no disponible | Razonamiento general, modelo base | apache-2.0 (según este repo) | Hugging Face, modelo oficial |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Juez binario de recompensa | no disponible | no disponible |

La comparación con alternativas de safety tuning de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 650 de 1031; el autor indica explícitamente que el resultado final es el paso 1031, por lo que este modelo no representa el estado convergido del entrenamiento.
- Sin benchmarks ni evaluaciones publicadas: no hay datos que permitan cuantificar la mejora real en seguridad ni el posible deterioro en capacidades generales.
- Riesgo de sobreajuste al juez: la recompensa depende de un único juez binario (Mistral-Small-4, argmax), lo que puede producir reward hacking y respuestas que satisfacen al juez sin ser genuinamente más seguras.
- Riesgo de alucinación: no evaluado en este checkpoint; se hereda el comportamiento del modelo base.
- Idiomas y contexto: no documentados en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, no se recomienda su despliegue en producción sin auditoría propia.
- Cero descargas y cero likes: no existe validación comunitaria de su funcionamiento.
- El ajuste afecta solo a la parte lingüística; el comportamiento multimodal ante entradas sensibles no ha sido evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step650
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Repositorio Megatron-LM (framework de entrenamiento citado): https://github.com/NVIDIA/Megatron-LM
