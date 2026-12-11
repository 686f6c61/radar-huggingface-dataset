# richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking

## Resumen

El modelo `richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking` es un ajuste fino completo del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba, publicado por el usuario richmondsin. Se trata de un experimento de ablación centrado en GRPO (Group Relative Policy Optimization) con muestreo on-policy y un componente de "posterior", orientado a estudiar el efecto del aprendizaje por refuerzo sobre un modelo base ya entrenado con modo de razonamiento. El resultado es un modelo de 4.437.815.808 parámetros (aproximadamente 4,4 mil millones) que conserva la arquitectura y las capacidades del Qwen3-VL-4B-Thinking original.

El modelo se distribuye como un merge completo de un adaptador LoRA sobre el modelo base, no como un adaptador separado. El adaptador tenía rango 16, alpha 32 y 252 módulos LoRA, y se fusionó con la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2), calculada en fp32 y almacenada en bf16. El repositorio ocupa 8,9 GB y usa el formato safetensors con la librería transformers.

Su relevancia es fundamentalmente experimental: sirve para reproducir y comparar variantes de entrenamiento con RL sobre modelos multimodales pequeños con capacidad de razonamiento. No es un modelo de producción con documentación extensa ni benchmarks publicados; la model card es mínima y se limita a describir el proceso de merge. Las descargas (59) y los likes (2) indican una adopción muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje, con modo de razonamiento |
| Parametros totales | 4.437.815.808 (aproximadamente 4,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el modelo base admite cuantizaciones habituales, pero no se documentan aqui) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-VL-4B-Thinking: un transformer multimodal que procesa entradas de imagen y texto y genera texto, con un modo de razonamiento que emplea etiquetas think antes de la respuesta final. El modelo recibe imágenes y texto y produce texto (pipeline image-text-to-text). El ajuste publicado no modifica la arquitectura, sino los pesos mediante la fusión de un adaptador LoRA.

El entrenamiento documentado consiste en un adaptador LoRA (r 16, alpha 32, 252 módulos) fusionado en el modelo base con escala 2, calculado en fp32 y almacenado en bf16. El nombre del repositorio sugiere un entrenamiento con GRPO con muestreo on-policy y una variante de ablación denominada "posterior", pero la model card no detalla el dataset, el número de tokens, la composición de los datos ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste más allá del propio procedimiento de merge.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredado del modelo base Qwen3-VL-4B-Thinking.
- Comprensión de imágenes y respuesta en texto (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento multi-paso gracias al modo de razonamiento del modelo base.
- Capacidades multilingües heredadas del modelo base (no documentadas específicamente en esta ficha).
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir y comparar la variante GRPO on-policy con "posterior" frente al Qwen3-VL-4B-Thinking original, midiendo el efecto del ajuste en tareas de razonamiento visual.
- Evaluación de ablaciones: usar el modelo como punto de comparación en estudios sobre muestreo on-policy y estabilidad del entrenamiento con GRPO en modelos multimodales pequeños.
- Prototipado de asistentes visuales: al ser un modelo de 4,4 mil millones de parámetros, cabe en GPUs de consumo y permite experimentar con preguntas y respuestas sobre imágenes en entornos de desarrollo.
- Análisis de documentos con imágenes: extracción de información y razonamiento sobre capturas, diagramas o gráficos en flujos de trabajo internos, aprovechando el modo de razonamiento.
- Fine-tuning posterior: servir como punto de partida para nuevos adaptadores LoRA, dado que ya incorpora un merge documentado y reproducible.
- Docencia y demostraciones: mostrar el efecto del RL sobre un modelo multimodal con razonamiento en cursos o talleres, con un coste de hardware moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9 GB solo para pesos (4,4 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 12-16 GB según la longitud de contexto y el tamaño de las imágenes.
- Cuantización a 8 bits: aproximadamente 4,5-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de mayor throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con margen; RTX 4080 (16 GB) viable en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en bf16, y en tarjetas de 8-12 GB con cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en producción si la arquitectura Qwen3-VL está soportada por la versión correspondiente; llama.cpp y Ollama solo si existen conversiones GGUF, que no se documentan en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking | 4,4 mil millones | no disponible | imagen-texto | no disponible | Ajuste experimental con GRPO; sin benchmarks publicados |
| Qwen/Qwen3-VL-4B-Thinking | 4,4 mil millones (aprox.) | no disponible en esta ficha | imagen-texto | no disponible en esta ficha | Modelo base oficial; referencia directa de comparación |
| Qwen2.5-VL-3B-Instruct | 3 mil millones (aprox.) | no disponible en esta ficha | imagen-texto | no disponible en esta ficha | Alternativa multimodal de tamaño similar de la familia Qwen; sin modo thinking documentado aquí |

La comparación cuantitativa de rendimiento no está disponible porque el modelo ajustado no publica benchmarks.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones, por lo que se desconoce si el ajuste GRPO mejora o degrada las capacidades del modelo base.
- La model card es mínima: no documenta dataset de entrenamiento, hiperparámetros de GRPO, número de pasos ni criterios de selección de checkpoints.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, potencialmente alterado por el ajuste con RL sin evaluación publicada.
- Sesgos desconocidos: al no documentarse la composición de los datos de entrenamiento, no se pueden evaluar sesgos específicos.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3-VL-4B-Thinking antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base tras el ajuste.
- Longitud de contexto no documentada en esta ficha; debe consultarse la del modelo base.
- Adopción muy limitada (59 descargas, 2 likes): no hay evidencia comunitaria de estabilidad o calidad en producción.
- El modelo es un merge de LoRA, no un adaptador: no se puede deshacer el ajuste sin volver al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
