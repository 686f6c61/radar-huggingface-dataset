# OrilinZ/Linden-4B

## Resumen

Linden-4B es un checkpoint intermedio de un modelo multimodal de 4.547 millones de parámetros publicado por OrilinZ (Hypervolve) el 8 de diciembre de 2026 como parte de una búsqueda autónoma denominada M-RSI (Machine Recursive Self-Improvement). El modelo está orientado a la extracción de características y a la toma de decisiones: responde varias preguntas sobre un mismo texto o imagen en una única pasada de inferencia, eligiendo entre opciones, asignando valoraciones y devolviendo cajas delimitadoras (bounding boxes).

Linden-4B se obtuvo fusionando tres ramas entrenadas con pesos del 45 %, 30 % y 25 %, aplicando destilación visual desde SingVL y calibrando las probabilidades de elección con una temperatura de 0,758247 ajustada sobre 2.404 elecciones de entrenamiento. En el leaderboard Decision Index 0.4.1 (31 de diciembre de 2026) obtiene 56,27 en la puntuación completa de texto y 68,87 en la completa de visión.

El interés actual del modelo radica en su enfoque: no es un generador de texto generalista, sino un cabezal de decisión multimodal (clasificación entre opciones, rating y localización visual) diseñado para tareas de grounding y selección con contexto de hasta 64K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone compartido de decisión y grounding (detalles de capas no disponibles) |
| Parámetros totales | 4.547.291.949 |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 64K tokens (según la ejecución Public del Decision Index) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Librería | transformers (custom_code) |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

Linden-4B se describe como un checkpoint calibrado ("Antigravity") producido por el sistema autónomo M-RSI Research Loop, que seleccionó checkpoints padre, ajustó el equilibrio entre datos de texto y visuales y probó estrategias de entrenamiento y fusión. La arquitectura combina tres ramas entrenadas fusionadas con pesos del 45 %, 30 % y 25 %; el entrenamiento empleó componentes Valen, SingVL y Piccolo, LoRA de rango 64 y destilación visual desde SingVL. Las cabezas de decisión y grounding comparten backbone.

Para la calibración se ajustó una temperatura de 0,758247 sobre 2.404 elecciones de entrenamiento, integrada en la capa de decisión final; el motor de inferencia opera a temperatura 1,0. El motor permite responder múltiples preguntas sobre el mismo texto o imagen en un único forward pass. El entrenamiento se guió con resultados de desarrollo sobre 70.173 peticiones de texto y 6.103 peticiones de visión del Decision Index; los autores verificaron cinco ficheros de receta de entrenamiento y calibración contra el conjunto Public completo y no encontraron coincidencias exactas (el alcance de la comprobación no cubre pretraining de los donantes, paráfrasis ni imágenes recodificadas).

## Capacidades

- Selección entre opciones: elige la respuesta correcta entre alternativas en una única pasada.
- Asignación de valoraciones (ratings) sobre textos o imágenes.
- Localización visual: devuelve bounding boxes.
- Multipregunta en una sola pasada: responde varias preguntas sobre el mismo texto o imagen.
- Procesamiento multimodal (texto e imagen) con grounding.
- Toma de decisiones (decision-making) como tarea principal, más que generación libre de texto.
- Soporte de contexto de 64K tokens en la ejecución Public del Decision Index.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Selección automática de respuestas en sistemas de preguntas cerradas: dada una pregunta y un conjunto de opciones sobre un documento, el modelo elige la opción en un solo forward pass, lo que reduce la latencia frente a pipelines de generación libre.
- Valoración de contenido (rating) sobre textos e imágenes: útil en moderación o control de calidad donde se requiere una puntuación numérica por elemento.
- Grounding visual y anotación de cajas delimitadoras: localización de objetos o regiones de interés en imágenes para pipelines de etiquetado semi-automático.
- Revisión de documentos con varias consultas simultáneas: con contexto de 64K tokens, se pueden plantear múltiples preguntas sobre el mismo texto en una sola pasada, adecuado para extracción estructurada de campos.
- Control y decisión en entornos interactivos: el tag "decision-making" y los ejemplos de la familia apuntan a elegir acciones (atacar, esquivar, recuperar) en duelos o escenarios simulados.
- Triaje multimodal en producción: combinar una pregunta de texto y una imagen (p. ej. clasificación y localización de un defecto) en una única llamada al modelo.
- Búsqueda y evaluación de checkpoints: como checkpoint típico de un bucle M-RSI, sirve de referencia para experimentar con recetas de fusión de ramas y calibración de temperaturas.

## Benchmarks y rendimiento

Resultados publicados en el Decision Index 0.4.1 (31 de diciembre de 2026):

| Panel | Full | Public | Componentes privados |
|---|---:|---:|---|
| Texto | 56,27 | 70,07 | Same Skills 60,02 · New Domains 39,30 |
| Visión | 68,87 | 76,60 | Privado 61,14 |

Notas: "Text Full" combina Same Skills (60 %) y New Domains (40 %) ecualizados. "Vision Full" pondera por igual Public y Private. La ejecución original v0.3 Public obtuvo 70,07 en texto y 76,54 en visión, completando las 140.178 peticiones de texto y 12.210 de visión.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 9,1 GB en safetensors, lo que implica que los pesos en fp16/bf16 ocupan aproximadamente ese orden de magnitud.
- VRAM estimada: no disponible de forma oficial; un modelo de ~4,5B parámetros en bf16 requiere del orden de 9-10 GB solo para pesos, más overhead de activaciones y contexto de hasta 64K tokens, que puede elevar sustancialmente el consumo.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs de 24 GB o superiores (p. ej. RTX 4090, A100, H100) son candidatas razonables, pero no hay datos oficiales.
- Cabe en consumer GPU: probable en GPUs de 24 GB en bf16 sin cuantizar; con cuantización a 8 bits o 4 bits podría caber en GPUs de 16 GB o menos, aunque no se publican cuantizaciones.
- Opciones de despliegue: transformers (librería declarada) con custom_code; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (decisión multimodal con grounding y contexto de 64K). La model card menciona Samara-4B como modelo de la misma familia, pero no se ofrecen datos comparativos de parámetros, contexto ni licencia.

| Modelo | Parámetros | Contexto | Decision Index (Texto / Visión) | Licencia |
|---|---|---|---|---|
| Linden-4B | 4,55B | 64K | 56,27 / 68,87 (Full) | No disponible |
| Samara-4B (familia) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones asociadas.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe; la model card está en inglés.
- Modelo especializado en decisión y grounding, no en generación libre de texto: puede no comportarse como un LLM generalista.
- Riesgo de alucinación en las opciones elegidas y en las valoraciones; el modelo está calibrado con una temperatura fija (0,758247) y el motor opera a 1,0, por lo que desviarse de esa configuración puede alterar la calibración.
- La verificación de solapamiento con el conjunto Public solo cubre coincidencias exactas en cinco ficheros de receta; quedan fuera pretraining de donantes, paráfrasis e imágenes recodificadas.
- Es un checkpoint intermedio de una búsqueda autónoma (M-RSI), no necesariamente una versión final optimizada.
- Requiere código personalizado (custom_code) en transformers, lo que puede complicar el despliegue en infraestructuras estándar.
- El contexto de 64K aumenta el consumo de memoria y la latencia; conviene validar el rendimiento real antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/OrilinZ/Linden-4B
- Hypervolve: https://hypervolve.ai/
- Blog técnico M-RSI: https://hypervolve.ai/research/m-rsi
- Trayectoria de investigación Samara-4B: https://hypervolve.ai/research/m-rsi#samara
- Playground interactivo: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Entrada en el leaderboard Decision Index: https://multimodalart-jev-decision-index.static.hf.space/index.html?model=linden-4b
- Resultados de texto (v03.json): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/v03.json
- Resultados de visión (vision.json): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/vision.json
- PR de la ejecución v0.3 Public: https://github.com/apolinario/decision-index/pull/615
- Replay de la búsqueda M-RSI: https://hypervolve.ai/publication/downstream-evolve/decision-model/release-replay.html?v=autoplay-2&legend=compact
