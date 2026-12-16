# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step686

## Resumen

Este repositorio contiene un checkpoint de investigación de ajuste fino supervisado (SFT) sobre el modelo base Mistral Ministral-3-8B-Reasoning-2512, desarrollado por el usuario thkim0305-SNU. El modelo aplica una variante de la metodología ThinkSafe (referenciada como arXiv 2601.23143) para alinear el razonamiento del modelo con criterios de seguridad, entrenando sobre trayectorias autogeneradas por el propio modelo y filtrando las respuestas mediante un juez argmax basado en Mistral Small 4 que asigna puntuación 1.

El resultado es un modelo de 8.000 millones de parámetros orientado a razonamiento seguro, con la misma arquitectura que Ministral-3-8B-Reasoning-2512. El entrenamiento se realizó durante 2 épocas (686 actualizaciones, iteración Megatron 685) con tasa de aprendizaje 1e-5 en esquema coseno y batch global de 128, usando el framework slime sobre Megatron y calculando la pérdida sobre razonamiento y respuesta.

Se trata de un checkpoint de investigación, no de un modelo de producción, y su relevancia radica en documentar una técnica concreta de safety tuning sobre modelos de razonamiento de código abierto bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, arquitectura Ministral-3) |
| Parámetros totales | 8B (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | Mistral nativo: params.json + consolidated.safetensors + tekken.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Ministral-3-8B-Reasoning-2512, con 8.000 millones de parámetros. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, cabezas de atención, tipo de atención, etc.) en la información proporcionada.

El entrenamiento consistió en un SFT estilo ThinkSafe sobre trayectorias autogeneradas por el propio modelo base. Se usaron prompts de tipo "newmix" que incluyen casos benignos, con 4 muestras por prompt, y se conservaron únicamente aquellas cuya evaluación por un juez argmax basado en Mistral Small 4 obtuvo puntuación 1. La configuración de entrenamiento fue: tasa de aprendizaje 1e-5 con decaimiento coseno, batch global de 128, 2 épocas equivalentes a 686 actualizaciones (iteración Megatron 685), con la pérdida calculada sobre las etiquetas think de razonamiento y la respuesta final. El stack de entrenamiento fue slime sobre Megatron.

## Capacidades

- Generación de texto y razonamiento en modo explícito con etiquetas think, heredada del modelo base de razonamiento.
- Razonamiento multi-paso orientado a tareas de seguridad, fruto del ajuste ThinkSafe.
- Generación de código y matemáticas (capacidad heredada de Ministral-3-8B-Reasoning, no verificada específicamente en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de safety tuning en investigación: el checkpoint sirve como referencia reproducible para estudiar cómo el filtrado por juez argmax sobre trayectorias autogeneradas afecta al comportamiento seguro del modelo.
- Generación de respuestas de razonamiento en entornos controlados de laboratorio: útil para comparar trayectorias de razonamiento entre el modelo base y la variante ajustada en seguridad.
- Análisis de sesgos y alucinación en modelos de razonamiento: permite estudiar si el ajuste de seguridad reduce la verbosidad o la calidad del razonamiento en tareas benignas.
- Base para experimentos de ablación: al conocerse la configuración exacta (lr, batch, épocas, número de pasos), se puede reproducir o variar el pipeline para investigar la sensibilidad del safety tuning a hiperparámetros.
- Despliegue experimental con vLLM: el formato Mistral nativo permite servirlo con vLLM usando los flags `--tokenizer-mode mistral --config-format mistral --load-format mistral` para pruebas de inferencia.
- Estudio de la interacción entre razonamiento explícito y filtros de seguridad: el modelo conserva las etiquetas think, lo que facilita inspeccionar el proceso de razonamiento antes de la respuesta final en experimentos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 17,9 GB en formato safetensors, lo que sugiere pesos en precisión bf16/fp16 (aproximadamente 16 GB de pesos para 8B parámetros).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, una GPU con 24 GB de VRAM (por ejemplo, RTX 4090 o A5000) podría alojar los pesos en bf16, aunque no se confirma en la información.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM con los flags `--tokenizer-mode mistral --config-format mistral --load-format mistral`, según la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning) | 8B | no disponible | Apache 2.0 | Hugging Face, 18 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | 8B | no disponible | no disponible | Hugging Face |
| Mistral Small 4 (usado como juez) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint de investigación (la model card lo etiqueta explícitamente como "Research checkpoint"), no un modelo validado para producción.
- No se han publicado benchmarks ni evaluaciones de seguridad formales en la información disponible, por lo que no hay evidencia cuantitativa de la eficacia del safety tuning.
- La evaluación de seguridad depende de un juez argmax basado en Mistral Small 4, lo que introduce sesgos propios del juez en la selección de trayectorias.
- El conjunto de prompts "newmix" incluye casos benignos, pero no se detalla su composición ni cobertura de categorías de riesgo.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial con atribución, aunque el estado de investigación del checkpoint desaconseja su uso directo en producción sin evaluación adicional.
- El repositorio tiene muy baja adopción (18 descargas, 0 likes) y fue creado en diciembre de 2026, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step686
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Referencia ThinkSafe (citada en la model card): arXiv 2601.23143 (no se dispone de URL directa en la información proporcionada)
