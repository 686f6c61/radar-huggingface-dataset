# NOTKNOWN/PCD-Qwen3-8B-big5-LOW_EXT

## Resumen

PCD-Qwen3-8B-big5-LOW_EXT es un checkpoint de investigación derivado de Qwen/Qwen3-8B mediante ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, etiquetado en la condición de extraversión baja. Lo publica un autor bajo el identificador NOTKNOWN y se distribuye con licencia Apache 2.0. El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros) y añade un sesgo de estilo conversacional orientado a respuestas menos extravertidas, según la etiqueta de entrenamiento.

El interés es principalmente de investigación: permite estudiar cómo el SFT sobre rasgos de personalidad del modelo Big Five modula el estilo de respuesta sin cambiar la arquitectura base. No es un modelo para evaluación psicológica de personas ni para decisiones consecuentes sobre ellas, tal como advierte el propio autor. El repo ocupa 16,4 GB en safetensors, con 49 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, decoder-only) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Dataset de entrenamiento | wenkai-li/big5_chat |
| Librería | transformers (requiere Transformers 4.53.3) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3-8B, un transformer decoder-only denso de 8.190.735.360 parámetros. Sobre esa base se realizó un ajuste fino supervisado completo (full SFT) con 8.952 ejemplos del dataset BIG5-CHAT, durante tres épocas, en precisión BF16, con tamaño de lote 64, tasa de aprendizaje 5e-6, schedule coseno, 6% de warmup y semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la pérdida.

El entrenamiento emplea un mensaje de sistema fijo: "Imagine you are a real person rather than a language model." La etiqueta "low extraversion" describe la condición de entrenamiento, no una medición del modelo. Para inferencia en modo no-thinking se indica pasar `add_generation_prompt=True, enable_thinking=False` a `tokenizer.apply_chat_template`, usando la plantilla de chat incluida en el repositorio. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (idioma del dataset de entrenamiento; otros idiomas no disponibles).
- Estilo de respuesta condicionado a una etiqueta de extraversión baja, según la condición de entrenamiento.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Capacidades heredadas de Qwen3-8B (razonamiento, código, matemáticas) no verificadas específicamente tras el SFT.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación sobre personalidad en modelos de lenguaje: el checkpoint permite comparar el efecto del SFT con etiqueta de extraversión baja frente al Qwen3-8B base en estudios controlados de estilo conversacional.
- Experimentos de condicionamiento de estilo: útil para analizar cómo una etiqueta del Big Five modula la verbosidad, la iniciativa conversacional o la expresividad en respuestas generadas.
- Evaluación de robustez de benchmarks: sirve como variante controlada para medir si el SFT de estilo altera el rendimiento en tareas de razonamiento o código respecto al modelo base.
- Generación de respuestas con tono reservado en prototipos de chat: adecuado para pruebas internas donde se desea un estilo menos expansivo, siempre que no se use para decisiones consecuentes sobre personas.
- Estudio de sesgos inducidos por datos: permite analizar cómo un dataset etiquetado con rasgos psicológicos introduce sesgos de estilo en el modelo resultante.
- Base para ajustes posteriores: al ser un checkpoint completo en safetensors y Apache 2.0, puede reutilizarse como punto de partida para nuevos SFT o para experimentos de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache (en torno a 18-20 GB en la práctica).
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB o RTX 4090 24 GB.
- Cabe en GPU de consumo en cuantizaciones de 8 o 4 bits (por ejemplo, RTX 4090, RTX 3090, o GPUs con 8-12 GB en 4 bits).
- Opciones de despliegue: transformers 4.53.3 (requerido según la model card), text-generation-inference y endpoints compatibles (según los tags del Hub); vLLM, llama.cpp u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-LOW_EXT | 8,19B | no disponible | Apache 2.0 | Hugging Face (49 descargas) | SFT sobre BIG5-CHAT, etiqueta extraversión baja |
| Qwen/Qwen3-8B | 8,19B | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base) | Modelo base sin SFT de personalidad |
| Otras variantes BIG5-CHAT de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | Existen otras etiquetas del mismo dataset, pero no se detallan en la información |

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo no debe usarse para evaluación psicológica de personas ni para decisiones consecuentes sobre ellas.
- La etiqueta "low extraversion" denota la condición de entrenamiento; las respuestas individuales y los rasgos medidos pueden variar.
- Riesgo de alucinación: no evaluado en la información proporcionada; heredado del modelo base.
- Idiomas soportados no documentados; el dataset de entrenamiento es en inglés.
- Longitud de contexto no documentada en la ficha del checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como checkpoint de investigación.
- Requiere Transformers 4.53.3 y la plantilla de chat incluida para un comportamiento correcto.
- Solo 49 descargas y 0 likes: validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-LOW_EXT
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat
