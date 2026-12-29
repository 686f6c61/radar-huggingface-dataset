# unsloth/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de la serie Qwen4, desarrollado por Qwen y distribuido en cuantizaciones GGUF por Unsloth. Emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y capas MoE, con 35.000 millones de parámetros totales y 3.000 millones activos, más 20.000 millones en embeddings de n-gramas (Engram) y 2.000 millones en MTP. Su ventana de contexto nativa alcanza los 1.000.000 de tokens gracias a una huella de caché drásticamente reducida.

El repositorio `unsloth/Qwen4-35B-A3B-GGUF` ofrece cuantizaciones dinámicas v3.5 optimizadas para inferencia local, con soporte de decodificación especulativa mediante MTP y offload del Engram a SSD para reducir el consumo de RAM/VRAM. Con casi 49 millones de descargas y más de 5.100 likes en el Hub, es una de las opciones más populares para desplegar un modelo de 35B con razonamiento largo, capacidades agénticas y visión en hardware de consumo.

La relevancia actual reside en que combina un contexto de un millón de tokens, eficiencia de tokens mejorada y capacidades multimodales bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones y su integración en flujos de trabajo agénticos de largo recorrido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention con capas MoE |
| Parametros totales | 35B (más 20B de n-gram embedding Engram y 2B de MTP); 56.376.690.560 parámetros según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | GGUF dinámico v3.5 de Unsloth (incluye cuantizaciones de 3 bits y superiores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1.474,3 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo sigue un diseño causal con encoder de visión y una disposición de 40 capas organizadas como 10 bloques de `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es de 2048, con embedding de tokens de 248.320 (padded) y un embedding de n-gramas (Engram) de 10.000.000 bigramas/trigramas en la capa 2. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de dimensión 64 y una estructura de indexador MQA con 4 cabezas de consulta. Incluye además un módulo MTP opcional para decodificación especulativa.

El modelo pasa por pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni el uso de RLHF o DPO. Las innovaciones destacadas son la combinación de atención lineal y dispersa para reducir la huella de caché en secuencias largas, los embeddings de n-gramas (Engram) que mejoran la calidad sin coste adicional de cómputo o memoria, y el soporte de MTP para acelerar la inferencia.

## Capacidades

- Generación de texto y razonamiento de largo recorrido con ventana de un millón de tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, encoder de visión).
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por nivel de esfuerzo.
- Programación para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de juegos).
- Modelo conversacional.
- Decodificación especulativa mediante MTP integrado.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.000.000 de tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncamiento.
- Análisis de repositorios completos y generación de código: con ventana de un millón de tokens puede cargar varios ficheros y ofrecer modificaciones coherentes en tareas de refactorización.
- Asistente de desarrollo frontend y creativo: el encoder de visión y el entrenamiento para entregables visuales permiten iterar sobre interfaces y activos desde capturas o bocetos.
- Agentes autónomos de largo horizonte: el soporte de razonamiento multi-paso y MTP favorece tareas encadenadas con menos rondas.
- Despliegue local en estación de trabajo: gracias a cuantizaciones GGUF dinámicas, el modelo puede ejecutarse en RTX 5090 a más de 400 tok/s (según Unsloth) o en 18 GB de RAM con cuantización de 3 bits y offload del Engram a SSD.
- Procesamiento de documentos extensos y multimedia: la combinación de visión y contexto largo permite resumir contratos, informes o manuales con figuras en una sola pasada.
- Integración en pipelines de evaluación o generación de datos: la licencia Apache 2.0 y los formatos GGUF facilitan el uso en herramientas como llama.cpp, Ollama o vLLM.

## Benchmarks y rendimiento

La model card no incluye cifras numéricas de benchmarks en el texto disponible (solo imágenes de comparativa de Unsloth Dynamic v3.5, no cuantificadas aquí). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas; depende de la cuantización elegida dentro del repo GGUF (1.474,3 GB en total para todas las variantes).
- GPU recomendadas: no disponibles como lista oficial; la model card cita una RTX 5090 con Unsloth Desktop para alcanzar más de 400 tok/s.
- Cabe en GPU de consumo: sí, según Unsloth, incluso con cuantización de 3 bits en 18 GB de RAM mediante offload del Engram a SSD.
- Opciones de despliegue: llama.cpp/GGUF, Unsloth Desktop, Ollama y vLLM (compatibilidad GGUF según el repositorio; otras opciones no confirmadas).
- Latencia y throughput estimados: más de 400 tok/s en RTX 5090 según Unsloth Desktop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Multimodal, híbrido atención lineal-dispersa, Engram, MTP |
| Qwen4-Max | No disponible | No disponible | No disponible | Flagship de la serie Qwen4, enfocado a aplicaciones agénticas de largo horizonte |
| Alternativas de 35B MoE | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificables en la información proporcionada |

Otros modelos comparables no están disponibles en la información de la búsqueda.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información proporcionada.
- Riesgo de alucinación: inherente a modelos generativos; no se aportan tasas.
- Idiomas soportados: la lista no está disponible en los metadatos del Hub.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia.
- El tamaño completo del repo GGUF (1.474,3 GB) implica un almacenamiento abundante para descargar todas las cuantizaciones.
- No hay cifras verificables de benchmarks en la model card; cualquier afirmación de rendimiento debe validarse en el propio entorno.
- El offload del Engram a SSD y el uso de MTP pueden requerir configuración adicional en el runtime.

## Enlaces

- [Repositorio en Hugging Face (unsloth/Qwen4-35B-A3B-GGUF)](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo base (Qwen/Qwen4-35B-A3B)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Guía para ejecutar Qwen4-35B-A3B](https://unsloth.ai/docs/models/qwen4)
- [Documentación de Unsloth Dynamic GGUF](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs)
- [Blog de Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Repositorio GitHub de Unsloth](https://github.com/unslothai/unsloth)
- [Sitio web de Unsloth](https://www.unsloth.ai/)
- [Documentación de Unsloth Desktop](https://unsloth.ai/docs/desktop)
- [Guía de MTP y decodificación especulativa](https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding)
- [Guía del Engram](https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram)
