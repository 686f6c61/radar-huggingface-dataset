# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step968

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step968 es un checkpoint de ajuste fino supervisado (SFT) del modelo mistralai/Ministral-3-8B-Reasoning-2512, desarrollado por el usuario thkim0305-SNU. Se trata de un checkpoint de investigación orientado a alinear el razonamiento del modelo base con criterios de seguridad, entrenado sobre un conjunto de datos de seguridad y razonamiento ("newmix") con trayectorias generadas por un modelo maestro Mistral-Small-4.

El modelo conserva la arquitectura multimodal Mistral3 (clase Mistral3ForConditionalGeneration) del base, con 8.918.026.240 parámetros totales y pesos en formato safetensors. El ajuste se realizó durante 2 épocas (968 actualizaciones, equivalente a la iteración 967 de Megatron) con una tasa de aprendizaje de 1e-5 y una longitud máxima de secuencia de 16.000 tokens, usando el framework slime sobre Megatron y el system prompt de "thinking" propio de la model card del base.

Es relevante ahora porque documenta un intento reproducible de "safety tuning" sobre un modelo de razonamiento de 8B con licencia Apache 2.0, un área donde escasean los checkpoints abiertos con detalle de entrenamiento. No obstante, el autor lo etiqueta explícitamente como checkpoint de investigación, con cero descargas y sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.000 tokens (longitud máxima de secuencia usada en el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (consolidated.safetensors para servicio nativo Mistral; model-base-extra.safetensors para torre de visión y proyector) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (revisión f92c85ca), un transformer multimodal Mistral3 que combina un decodificador de lenguaje con una torre de visión y un proyector. En este checkpoint, la torre de visión y el proyector se mantienen como tensores sin cambios respecto al base (fichero model-base-extra.safetensors), de modo que el ajuste afecta únicamente al componente de lenguaje. El entrenamiento se realizó con el framework slime sobre Megatron, en 2 épocas y 968 actualizaciones (iteración 967 de Megatron), con tasa de aprendizaje 1e-5 y secuencia máxima de 16.000 tokens.

Los datos de entrenamiento son un conjunto "newmix" de seguridad y razonamiento con trayectorias de un profesor Mistral-Small-4, y se empleó el system prompt de "thinking" de la model card del base (SYSTEM_PROMPT.txt). No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. El checkpoint se exporta en formato Hugging Face transformers y se evaluó sirviéndolo en formato nativo Mistral (consolidated.safetensors convertido desde esta exportación).

## Capacidades

- Generación de texto y razonamiento: hereda el modo de razonamiento del base Ministral-3-8B-Reasoning, con soporte de etiquetas think para cadenas de pensamiento.
- Capacidades multimodales: conserva la torre de visión y el proyector del base, por lo que mantiene entrada de imágenes (no reentrenada en este checkpoint).
- Ajuste orientado a seguridad: el SFT busca reducir respuestas inseguras y alinear el razonamiento con criterios de seguridad.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada; probablemente heredado del base, pero no verificado.
- Soporte de agentes y razonamiento multi-paso: no documentado en este checkpoint.
- Capacidades multilingües: no disponibles (los idiomas no se declaran en la model card).
- Capacidad especial: modo de razonamiento con system prompt de "thinking" del base.

## Casos de uso

- Investigación en safety tuning: usar el checkpoint como referencia reproducible para estudiar cómo el SFT con trayectorias de un profesor afecta al comportamiento de seguridad de un modelo de razonamiento de 8B.
- Evaluación de alineación: comparar respuestas del base frente a este checkpoint en conjuntos de prompts sensibles para medir cambios en tasas de rechazo y utilidad.
- Destilación de razonamiento: analizar la influencia de las trayectorias del profesor Mistral-Small-4 en la calidad de las cadenas de pensamiento generadas.
- Experimentos académicos de SFT: servir como punto de partida para ablaciones sobre tasa de aprendizaje, épocas o mezcla de datos en un entorno Megatron/slime.
- Estudio de retención multimodal: verificar si el ajuste solo del componente de lenguaje degrada o preserva las capacidades de visión heredadas del base.
- Reproducibilidad de pipelines: validar flujos de exportación de Megatron a safetensors y conversión a formato nativo Mistral (consolidated.safetensors).
- No recomendado para producción: al ser un checkpoint de investigación sin evaluación publicada, no debería desplegarse en entornos reales sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos (8,9B parámetros), más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización: no se documentan versiones GGUF/AWQ/GPTQ; en FP8 o cuantización de 8 bits podría caber en GPUs de 16-24 GB, pero requeriría conversión propia.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) viable en BF16 para una sola petición.
- ¿Cabe en consumer GPU? Sí en RTX 4090/3090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB solo con cuantización.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration), vLLM/TGI si se soporta la arquitectura Mistral3, y servicio nativo Mistral con consolidated.safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT (este) | 8,9B | 16.000 (entrenamiento) | Apache 2.0 | Checkpoint de investigación, sin benchmarks |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8,9B | no disponible en esta ficha | Apache 2.0 | Modelo base con razonamiento y visión |
| Mistral-Small-4 (profesor) | no disponible | no disponible | no disponible | Usado para generar trayectorias de entrenamiento |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta como tal; no hay evaluación publicada ni garantías de calidad.
- Riesgo de alucinación: inherente a los modelos de razonamiento; no se ha medido en este checkpoint.
- Sesgos: no documentados; el ajuste de seguridad puede introducir sobre-rechazo o sesgos en temas sensibles.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Contexto: la ventana usada en entrenamiento es de 16.000 tokens; no se confirma la longitud máxima efectiva del base.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar del base conviene revisar los términos del modelo original.
- Multimodalidad: la torre de visión no se reentrenó; su comportamiento tras el SFT no está validado.
- Producción: no apto para despliegue sin evaluación de seguridad y calidad propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step968
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Framework slime: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
