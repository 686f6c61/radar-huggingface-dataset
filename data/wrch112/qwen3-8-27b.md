# wrch112/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el usuario wrch112 en Hugging Face y presentado como la generación más reciente de la familia Qwen de modelos abiertos. Se trata de un modelo denso de 27.781.427.952 parámetros (27,78 B) construido sobre la base arquitectónica de Qwen3.5, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Su pipeline declarado es image-text-to-text, por lo que combina generación de texto con comprensión nativa de imágenes y vídeos.

El modelo apunta a cargas de trabajo de codificación, trabajo profesional, investigación y tareas agénticas de largo alcance, con controles explícitos del modo de razonamiento: las etiquetas think están activadas por defecto, pueden desactivarse por petición y la profundidad de razonamiento se ajusta mediante el parámetro `reasoning_effort`. Su relevancia práctica reside en ofrecer esas capacidades en un tamaño suficientemente compacto para despliegue propio en GPUs de gama alta de consumo o estaciones de trabajo, bajo licencia Apache 2.0 sin restricciones de uso comercial.

La ficha se redacta a partir de la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican expresamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con capas Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en safetensors) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub está vacío; la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |
| Dimensiones ocultas | 5.120 |
| Número de capas | 64 |
| Disposición de capas | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Embeddings / salida LM | 248.320 (con padding) |
| Cabeza Gated DeltaNet | 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128 |
| Cabeza Gated Attention | 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64 |
| Dimensión intermedia FFN | 17.408 |
| MTP (Multi-Token Prediction) | Entrenado con múltiples pasos |
| Tamaño del repositorio | 55,6 GB |
| Librería | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con una disposición híbrida de 64 capas: por cada bloque de 4 capas, 3 utilizan Gated DeltaNet (una variante de atención lineal recurrente) y 1 utiliza Gated Attention clásica con RoPE. Los vectores de clave y valor de la Gated Attention se comparten entre 24 cabezas de consulta y 4 de clave-valor (GQA 6:1), con dimensión de cabeza de 256. Las Gated DeltaNet emplean 48 cabezas lineales para V y 16 para QK con dimensión de cabeza 128. La red feed-forward tiene 17.408 dimensiones intermedias, y el modelo incluye un módulo MTP (Multi-Token Prediction) entrenado con varios pasos, que habilita decodificación especulativa.

El espaciado del vocabulario es de 248.320 tokens con padding, tanto en la entrada como en la salida LM. La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO, datos que quedan como no disponibles. Sí se documented explícitamente el control flexible de razonamiento: modo think activado por defecto, desactivable por petición, ajustable en profundidad con `reasoning_effort` y persistencia del contexto de razonamiento histórico mediante `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento con modo think configurable (activado por defecto, desactivable por petición) y profundidad ajustable con `reasoning_effort`.
- Comprensión nativa de imágenes y vídeos (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración según la model card.
- Codificación y ejecución agéntica de tareas largas, con planificación autónoma y manejo de realimentación del entorno.
- Soporte para flujos multi-paso y tareas agénticas de largo alcance.
- Compatibilidad con harnesses y herramientas de desarrollo populares, así como con vLLM, SGLang, TokenSpeed y Hugging Face Transformers.
- Retención opcional del razonamiento histórico entre mensajes mediante `preserve_thinking`.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistente de codificación agéntica en terminal: el modelo puede ejecutar tareas multi-paso con realimentación del entorno (benchmark declarado: Terminal Bench 2.1) e integrarse en flujos como vLLM o SGLang.
- Atención al cliente técnica de varios turnos: la ventana de 262.144 tokens (extensible a 1M) permite mantener contextos muy extensos de historial y documentación sin truncar.
- Análisis de documentación técnica y diagramas: al ser un modelo vision-language nativo, puede leer capturas de arquitectura, esquemas STEM y documentos escaneados para responder preguntas o generar resúmenes.
- Análisis de vídeo de larga duración: la model card declara soporte de vídeos de hasta una hora, útil para transcripción razonada, extracción de eventos o control de calidad en contenidos audiovisuales.
- Investigación asistida: para tareas de lectura de artículos, búsqueda y síntesis de fuentes, con razonamiento profundo configurable por petición (`reasoning_effort`).
- Despliegue de razonamiento con presupuesto controlado: la posibilidad de desactivar el modo think o de limitar su profundidad permite usar el modelo en entornos con latencia o coste restringidos (por ejemplo, clasificación, resumen o atención en tiempo real).
- Automatización profesional en pipelines internos: licencia Apache 2.0 sin restricción comercial y formatos estándar de Transformers permiten integrarlo en herramientas propias y CI/CD.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa que en el material disponible aparece truncada tras el encabezado de la categoría "Coding" (fila "Agentic terminal coding — Terminal Bench 2.1 (Terminus)") sin las cifras asociadas. No se han podido extraer valores numéricos de los benchmarks. Los modelos de comparación citados en la tabla son Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM orientativa para inferencia (estimación a partir de 27,78 B parámetros; no confirmada en la model card): ~56 GB en BF16/FP16; ~28 GB en cuantización de 8 bits; ~14-16 GB en cuantización de 4 bits.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un modelo de ~28 B en FP16 requiere aceleradores de 80 GB (A100, H100) o repartido entre varias GPU.
- GPU de consumo: es plausible ejecutarlo en una RTX 4090 (24 GB) con cuantización de 4-8 bits, aunque la model card no publica requisitos oficiales.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. La model card no menciona explícitamente llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El MTP (Multi-Token Prediction) entrenado con múltiples pasos puede habilitar decodificación especulativa, pero no se publican cifras de aceleración.
- Nota: el repositorio ocupa 55,6 GB, lo que coincide con pesos en BF16 (2 bytes × ~27,8 B ≈ 55,6 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Visión | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B | 27,78 B denso | 262.144 nativo, hasta 1M | Apache 2.0 | Sí (image-text-to-text) | Hugging Face (este repo) | Denso híbrido Gated DeltaNet + Gated Attention, MTP |
| Qwen3.6-27B | No disponible en la información | No disponible | No disponible | No disponible | No disponible | Citado como referencia en la tabla de benchmarks del autor |
| Qwen3.7-Plus | No disponible en la información | No disponible | No disponible | No disponible | Citado como referencia en la tabla de benchmarks | Referencia de la familia Qwen |
| Muse Glimmer-30B | ~30 B (según nombre) | No disponible | No disponible | No disponible | No disponible | Citado como referencia en la tabla de benchmarks |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | Servicio propietario | Citado como referencia en la tabla de benchmarks |

Los resultados de benchmarks de esta comparativa no están disponibles en el material proporcionado, por lo que no es posible ordenar los modelos por rendimiento.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-26: conviene verificar su procedencia y la integridad de los pesos antes de usarlo en producción, dado que el autor del repo (wrch112) no corresponde a una cuenta oficial de Qwen.
- La model card no enumera idiomas soportados; no se puede garantizar el rendimiento multilingüe sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje: no hay datos publicados de tasas de error en la información disponible.
- La ventana de contexto de 1.000.000 tokens es una extensión sobre los 262.144 nativos; la calidad en contextos muy largos no está documentada.
- La tabla de benchmarks aparece truncada en la model card; las afirmaciones de mejora en coding, trabajo profesional y tareas agénticas no están respaldadas por cifras verificables en el material disponible.
- La model card menciona un servicio gestionado "Qwen Cloud" con contexto de 1M por defecto y herramientas integradas; el texto lo describe como "coming soon" y debe tratarse como característica no confirmada.
- Licencia Apache 2.0: permite uso comercial sin atribución obligatoria en la inferencia, aunque se recomienda revisar los términos completos.
- No se publican requisitos de hardware oficiales ni métricas de latencia/throughput, por lo que el dimensionamiento debe validarse en cada entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrch112/Qwen3.8-27B
- Qwen Cloud (servicio citado en la model card, no verificado): https://www.qwencloud.com
- Qwen3.8-27B Overview en Qwen Cloud (citado en la model card): https://www.qwencloud.com/models/qwen3.8-27b
