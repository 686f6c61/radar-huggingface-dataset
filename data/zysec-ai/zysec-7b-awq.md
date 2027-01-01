# ZySec-AI/ZySec-7B-AWQ

## Resumen

ZySec-7B-AWQ es una compilación cuantizada en 4 bits con AWQ (Activation-aware Weight Quantization) del modelo SecurityLLM (ZySec-7B), desarrollado por ZySec AI, una empresa de IA y seguridad con sede en Abu Dabi (Emiratos Árabes Unidos). El modelo deriva de la familia Mistral, según los tags de la ficha de Hugging Face, y está orientado a tareas de generación de texto conversacional en el ámbito de la seguridad.

La motivación de esta variante AWQ es reducir el consumo de memoria para poder desplegar el modelo en hardware propio, tal como indica la model card. El repositorio ocupa 8,3 GB y los pesos están en formato safetensors, con soporte declarado para transformers, text-generation-inference y endpoints compatibles.

La ficha no proporciona detalles sobre composición del dataset de entrenamiento, número de tokens, idiomas soportados ni resultados de benchmarks, por lo que buena parte de las especificaciones se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, según tags) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit AWQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La ficha identifica el modelo como una build AWQ de 4 bits de SecurityLLM (ZySec-7B), con tags que apuntan a la arquitectura Mistral y a la tarea de generación de texto conversacional. Al tratarse de una cuantización post-entrenamiento, la arquitectura subyacente corresponde al modelo original SecurityLLM, cuyos detalles completos remite el autor a su propia página en Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas como RLHF, DPO o instrucción supervisada, ni sobre innovaciones técnicas específicas de esta variante más allá de la propia cuantización AWQ. Tampoco se documenta el proceso de calibración utilizado para generar los pesos AWQ.

## Capacidades

- Generación de texto conversacional en el dominio de seguridad, según la model card.
- Orientado a preguntas y respuestas multi-turno (tag "conversational").
- Compatible con transformers y text-generation-inference.
- Compatible con endpoints compatibles con la API de Hugging Face.
- Soporte de tool calling o function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistencia en consultas de seguridad: el modelo puede responder preguntas técnicas sobre conceptos, procedimientos y buenas prácticas de ciberseguridad, aprovechando su entrenamiento específico en el dominio.
- Análisis de informes y alertas: puede utilizarse para resumir o interpretar documentos de seguridad y generar explicaciones en lenguaje natural sobre hallazgos.
- Despliegue en infraestructura propia con recursos limitados: la versión AWQ reduce el consumo de memoria respecto al modelo original, lo que facilita ejecutarlo en servidores con GPUs de gama media.
- Integración en pipelines de text-generation-inference: el repositorio declara compatibilidad con TGI y endpoints compatibles, lo que permite montar un servicio de inferencia HTTP estándar.
- Chatbots internos de soporte a equipos de seguridad: conversaciones multi-turno para consultar procedimientos o aclarar dudas operativas dentro de una organización.
- Prototipado de asistentes conversacionales especializados: base para experimentar con fine-tuning adicional o para integrar en aplicaciones de chat con licencia permisiva Apache 2.0.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir el impacto de AWQ 4 bits frente al modelo original en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 8,3 GB y los pesos están en 4 bits AWQ, por lo que el modelo debería caber en GPUs con 8-12 GB de VRAM, aunque no se confirma en la ficha.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPUs de consumo: no confirmada; por el tamaño del repositorio y la cuantización 4 bits, es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 7B orientado a seguridad, conviene validar respuestas técnicas antes de usarlas en producción.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificación con atribución y conservación de avisos.
- La cuantización AWQ de 4 bits puede degradar ligeramente la calidad frente al modelo original; no hay métricas publicadas para cuantificar esa pérdida.
- El número de descargas (24) y de likes (1) es muy bajo, lo que sugiere poca validación por parte de la comunidad.
- El recuento de parámetros no está verificado por Hugging Face; no debe inferirse tamaño de pesos ni requisitos de VRAM a partir del mismo.
- La model card es muy breve y remite a la página del modelo original para detalles, lo que limita la evaluación autónoma de esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZySec-AI/ZySec-7B-AWQ
- Modelo original SecurityLLM (ZySec-7B): https://huggingface.co/ZySec-AI/SecurityLLM
- Sitio web de ZySec AI: https://www.zysec.ai
