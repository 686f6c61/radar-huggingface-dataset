# roskosmos19/Orca-4B-Thinking

## Resumen

Orca-4B-Thinking es un modelo de lenguaje de 4.022 millones de parámetros (4,0B, de los cuales 3,6B no pertenecen a los embeddings) publicado por el usuario roskosmos19 en Hugging Face. Se presenta como una variante especializada en razonamiento de tipo chain-of-thought al estilo DeepSeek-R1, construida sobre Qwen3-4B-Thinking-2507 de Alibaba. La arquitectura es un transformer causal con 36 capas y atención GQA (32 cabezas de query, 8 de key/value), con una ventana de contexto nativa de 262.144 tokens.

El punto crítico de esta ficha es la corrección publicada por el propio autor el 23 de noviembre de 2026: los pesos del repositorio son byte a byte idénticos a los de Qwen/Qwen3-4B-Thinking-2507 (verificado por SHA-256 de los ficheros safetensors). Solo se han modificado la configuración, la plantilla de chat y la documentación. Por tanto, las afirmaciones de la model card sobre fine-tuning con OpenThoughts-114k y Mixture-of-Thoughts, y sobre mejoras en AIME, GPQA, LiveCodeBench o MATH, no corresponden a unos pesos distintos de los del modelo original.

En la práctica, Orca-4B-Thinking debe evaluarse como un empaquetado de configuración y plantilla de chat para Qwen3-4B-Thinking-2507 en modo thinking-only, no como un modelo entrenado de forma independiente. Su relevancia es limitada: sirve como ejemplo de cómo la documentación de un modelo puede desalinearse de sus artefactos reales, y como recordatorio de que la verificación de hashes es una práctica necesaria antes de adoptar cualquier fine-tune publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 query heads, 8 KV heads), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas en el repo) |
| Idiomas soportados | Ingles, aleman, espanol, frances, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-4B-Thinking-2507: un transformer causal decoder-only de 36 capas con atención por grupos de consultas (GQA) de 32 cabezas de query y 8 de key/value, y una ventana de contexto nativa de 262.144 tokens. El modelo opera en modo thinking-only: la plantilla de chat inyecta automáticamente el bloque de razonamiento mediante etiquetas think, y la respuesta final se emite tras el cierre del bloque.

Según la corrección del autor, no ha habido entrenamiento adicional sobre los pesos publicados. La model card original menciona fine-tuning con open-thoughts/OpenThoughts-114k (114.000 trazas de razonamiento) y open-r1/Mixture-of-Thoughts (350.000 trazas verificadas multidominio), ambas destiladas de DeepSeek-R1, pero el propio autor aclara que esos datos no están implementados en los pesos del repositorio. No se dispone de información sobre la composición del dataset de preentrenamiento ni sobre las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking-only, con cadenas de pensamiento largas y estructura de auto-verificación heredadas del modelo base.
- Razonamiento matemático y científico, incluyendo problemas de competición (la model card cita AIME, GPQA y MATH, aunque los resultados corresponden al modelo base).
- Generación y razonamiento sobre código (la model card cita LiveCodeBench como referencia del modelo base).
- Capacidades multilingües declaradas en inglés, alemán, español, francés y chino.
- Soporte de tool calling y function calling heredado de Qwen3-4B-Thinking-2507 (la model card menciona "Tool-Use" entre las capacidades mejoradas, sin detalles de implementación).
- Manejo de contextos muy largos (hasta 262.144 tokens), adecuado para trazas de razonamiento extensas o documentos largos.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso con trazas largas y auto-corrección, útil en herramientas educativas o de verificación de cálculos, aprovechando el modo thinking y el contexto de 262K tokens para problemas con muchos pasos intermedios.
- Generación de código con explicación: integrado en asistentes de programación que necesitan justificar decisiones de diseño, el modelo produce una traza de razonamiento antes del parche final, lo que facilita la revisión humana en pipelines de CI/CD.
- Análisis de documentos largos: con 262.144 tokens de contexto puede procesar informes, expedientes o bases de código extensas en una sola pasada, resumiendo y razonando sobre el contenido completo sin troceado.
- Atención al cliente técnica: conversaciones multi-turno donde el modelo razona sobre el historial completo y las políticas del producto antes de responder, reduciendo respuestas impulsivas en consultas complejas.
- Investigación y prototipado de técnicas de razonamiento: al ser un empaquetado de configuración sobre Qwen3-4B-Thinking-2507, sirve para experimentar con plantillas de chat, parsers de razonamiento y despliegue en vLLM/SGLang sin modificar los pesos.
- Evaluación de modelos en entornos con recursos limitados: con 4B parámetros y licencia Apache 2.0, puede desplegarse en una sola GPU para pruebas de razonamiento a escala moderada, aunque conviene usar directamente el modelo base para resultados reproducibles.
- Generación de trazas de razonamiento para destilación: útil para producir datos de chain-of-thought en varios idiomas (en, de, es, fr, zh) que alimenten el entrenamiento de modelos más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible. El autor indica explícitamente que no ejecutó mediciones y que, al ser los pesos idénticos a Qwen/Qwen3-4B-Thinking-2507, aplican las puntuaciones oficiales de ese modelo. Esas puntuaciones no se incluyen en la información proporcionada, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de KV cache; con contexto completo de 262K tokens el consumo de KV cache crece de forma significativa y requiere GPUs de 40-80 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB para pesos; en 4 bits, alrededor de 2,5-3 GB, aunque estas cuantizaciones no se distribuyen en el repositorio y habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo completo; RTX 4090 (24 GB) para contexto moderado en BF16 o contexto largo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con contexto recortado; en GPUs de 12-16 GB solo con cuantización y ventanas de contexto reducidas.
- Opciones de despliegue: vLLM (`--enable-reasoning --reasoning-parser deepseek_r1`), SGLang (`--reasoning-parser`), transformers con `AutoModelForCausalLM`. La model card no documenta llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Las trazas de razonamiento largas incrementan notablemente los tokens generados por consulta, lo que reduce el throughput efectivo por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Orca-4B-Thinking | 4,0B | 262.144 | Apache 2.0 | Pesos idénticos a Qwen3-4B-Thinking-2507; solo cambia configuración y plantilla |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B | 262.144 | Apache 2.0 | Modelo base original; referencia para benchmarks y despliegue en producción |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (según versión) | MIT/Apache 2.0 (según distribución) | Alternativa más pequeña destilada de R1; menor capacidad de razonamiento |
| DeepSeek-R1-Distill-Llama-8B | 8,0B | 32.768 (según versión) | Licencia Llama | Mayor tamaño y coste; razonamiento destilado de R1 |

La comparación relevante es directa: para cualquier uso en producción, Qwen3-4B-Thinking-2507 ofrece los mismos pesos con documentación oficial y mantenimiento por parte del equipo Qwen. Los destilados de DeepSeek-R1 son alternativas si se busca una familia distinta o menor tamaño, a costa de contexto más corto y, en el caso de Llama, licencia más restrictiva.

## Limitaciones y advertencias

- Los pesos son byte a byte idénticos a Qwen3-4B-Thinking-2507; no existe entrenamiento adicional. Cualquier afirmación de mejora en benchmarks en la model card no está respaldada por los artefactos publicados.
- La model card contiene documentación contradictoria: describe fine-tuning con dos datasets que el propio autor reconoce no implementados en los pesos. No debe citarse como evidencia de entrenamiento.
- Riesgo de alucinación inherente a los modelos de razonamiento: las trazas largas pueden contener pasos plausibles pero incorrectos, y el modelo puede presentar con confianza conclusiones erróneas.
- Modo thinking-only: no admite respuestas directas sin bloque de razonamiento, lo que incrementa latencia y coste por consulta y complica su uso en aplicaciones de baja latencia.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada; al heredar los pesos de Qwen3, arrastra los sesgos del modelo base, no auditados aquí.
- Idiomas: aunque se declaran cinco idiomas, no hay evaluación publicada de calidad por idioma; el rendimiento en español, francés, alemán y chino puede ser inferior al del inglés.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una redistribución de pesos de Qwen conviene verificar las condiciones del modelo base y mantener la atribución.
- El repositorio tiene un volumen muy bajo de uso (61 descargas, 1 like) y no cuenta con mantenimiento comunitario; no es una dependencia recomendable para producción.
- El contexto de 262.144 tokens exige hardware de gama alta y aumenta el coste de KV cache; en GPUs de consumo hay que recortar la ventana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roskosmos19/Orca-4B-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Licencia del repositorio: https://huggingface.co/roskosmos19/Orca-4B-Thinking/blob/main/LICENSE
