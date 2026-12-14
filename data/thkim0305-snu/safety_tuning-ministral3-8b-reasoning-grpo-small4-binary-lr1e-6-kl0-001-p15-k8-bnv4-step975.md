# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step975

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step975 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo base mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad del modelo en tareas de razonamiento. El checkpoint corresponde a la actualización 975 de un total de 1031, por lo que es un estado intermedio del entrenamiento y no el modelo final.

El modelo conserva la arquitectura Mistral 3 (clase Mistral3ForConditionalGeneration, con torre de visión y proyector multimodal) del modelo base, pero los pesos de visión y proyector permanecen sin cambios respecto al original (almacenados en `model-base-extra.safetensors`). El ajuste se realizó sobre una mezcla de prompts denominada "newmix" y utiliza un juez binario argmax basado en Mistral-Small-4 como función de recompensa, con un término de divergencia KL de 0.001 respecto al modelo inicial para limitar la deriva.

La relevancia de este checkpoint es fundamentalmente investigadora: documenta una receta concreta de alineación de seguridad mediante RL (GRPO) sobre un modelo de razonamiento de 8B, con hiperparámetros explícitos (lr 1e-6 constante, batch de 15 prompts x 8 muestras, temperatura 1.0, top-p 0.95). No obstante, al ser un estado intermedio y contar con cero descargas, no debe considerarse un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral 3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión y proyector |
| Parámetros totales | 8B (según el nombre del modelo base; no verificado de forma independiente) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-base-extra.safetensors` para visión/proyector y `EXPORT.json` |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer de la familia Mistral 3 con capacidad multimodal (torre de visión más proyector), y aplica sobre él un ajuste fino con GRPO, un algoritmo de optimización por política con recompensa basada en grupos de muestras. Los pesos de visión y proyector no se modifican: el checkpoint solo altera los tensores del modelo de lenguaje. El entrenamiento usa un learning rate constante de 1e-6, un coeficiente KL de 0.001 frente al modelo inicial, un batch de 15 prompts con 8 muestras cada uno, temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario argmax implementado con Mistral-Small-4: las respuestas a prompts benignos se evalúan con un prompt específico ("v4 benign prompt") y las respuestas truncadas reciben recompensa cero. El prompt de sistema empleado es el "thinking system prompt" del modelo base (documentado en `SYSTEM_PROMPT.txt`). Este checkpoint corresponde a la actualización 975 de 1031 totales (iteración Megatron 974), por lo que es un estado intermedio del proceso.

## Capacidades

- Generación de texto y razonamiento de varios pasos, heredados del modelo base de razonamiento Ministral-3-8B.
- Capacidad multimodal: al conservar la torre de visión y el proyector del modelo base, mantiene procesamiento de imágenes junto con texto.
- Comportamiento de seguridad reforzado mediante GRPO: el ajuste busca que el modelo responda de forma más segura ante prompts sensibles, juzgado por un clasificador binario externo.
- Etiquetas think: el modelo base emplea un prompt de sistema de razonamiento con etiquetas think, que se mantiene en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve como punto de comparación para estudiar el efecto de GRPO con juez binario sobre un modelo de razonamiento de 8B, permitiendo reproducir la receta (lr, KL, batch, sampling) en experimentos controlados.
- Evaluación de robustez frente a prompts sensibles: útil para medir cómo cambia la tasa de respuestas seguras antes y después del ajuste, usando el mismo juez Mistral-Small-4 como referencia.
- Estudio de la dinámica de entrenamiento RL: al ser un estado intermedio (paso 975 de 1031), permite analizar la curva de recompensa y la deriva KL respecto al modelo inicial en distintos puntos del proceso.
- Base para ajustes posteriores: puede utilizarse como punto de partida para continuar el entrenamiento GRPO o aplicar DPO/SFT adicional sobre el comportamiento de seguridad.
- Pruebas de pipelines multimodales: al mantener intacta la torre de visión, permite validar flujos de inferencia con entrada de imagen y texto en frameworks compatibles con Mistral3ForConditionalGeneration.
- Análisis de artefactos de razonamiento: útil para examinar cómo las etiquetas think del modelo base interactúan con el ajuste de seguridad, por ejemplo si el razonamiento intermedio filtra o expone contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 17.9 GB en safetensors, lo que da una orientación aproximada del orden de magnitud de los pesos en precisión completa, pero no debe tomarse como medida definitiva de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en GPU consumer.
- Opciones de despliegue: el formato es Hugging Face transformers (Mistral3ForConditionalGeneration); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary (este) | 8B (según nombre) | no disponible | GRPO para seguridad sobre Ministral-3-8B-Reasoning | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8B | no disponible | Modelo base de razonamiento multimodal | no disponible en la información | Modelo oficial del autor original |
| Mistral-Small-4 | no disponible | no disponible | Juez binario usado como recompensa | no disponible en la información | Usado en el pipeline de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 975 de 1031), no el modelo final; su comportamiento puede no representar el resultado completo del entrenamiento.
- Cero descargas y un solo "like": no hay evidencia de validación por parte de la comunidad.
- La función de recompensa depende de un juez externo (Mistral-Small-4 en modo argmax binario), lo que introduce el sesgo y los errores del juez en el comportamiento aprendido.
- Riesgo de alucinación inherente al modelo base de razonamiento; el ajuste de seguridad no elimina este riesgo.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad cuantitativas.
- Aunque la licencia es Apache 2.0, el uso comercial no está validado por evaluaciones de seguridad; se recomienda cautela en producción.
- El nombre del checkpoint incluye hiperparámetros y detalles del pipeline que dificultan su trazabilidad fuera del contexto del autor.
- Las respuestas truncadas reciben recompensa cero durante el entrenamiento, lo que puede penalizar sistemáticamente respuestas largas y sesgar el estilo de salida.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step975
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
