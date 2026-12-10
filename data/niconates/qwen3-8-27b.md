# niconates/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión de tipo denso (27 781 427 952 parámetros reales según los pesos en safetensors) publicado en el repositorio de Hugging Face `niconates/Qwen3.8-27B`. La model card lo presenta como parte de la familia Qwen3.8, construida sobre la base arquitectónica de Qwen3.5 y posicionada como la generación "más capaz" de la familia de modelos abiertos de Qwen hasta la fecha. El pipeline declarado es `image-text-to-text`, lo que lo convierte en un modelo nativo de visión-lenguaje capaz de procesar imágenes y vídeos además de texto.

El modelo emplea una arquitectura híbrida de atención: combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention (atención completa), organizadas en un patrón repetido de 16 bloques, con 64 capas en total, dimensión oculta de 5120 y una FFN de dimensión intermedia 17 408. Incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa nativa. El contexto nativo es de 262 144 tokens, extensible hasta 1 000 000.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 27B con capacidades de agente de largo horizonte, control flexible de razonamiento y comprensión de vídeo; por otro, conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que la model card incluye referencias a servicios y modelos (Qwen Cloud, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B, Opus4.6 Max) que no se pueden verificar de forma independiente desde los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet (atención lineal) + Gated Attention, 64 capas |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con codificador de visión. El layout oculto se organiza en 16 bloques repetidos, cada uno compuesto por tres sub-bloques de Gated DeltaNet seguidos de FFN y un sub-bloque de Gated Attention seguido de FFN, sumando 64 capas. La Gated DeltaNet utiliza 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention emplea 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La FFN tiene dimensión intermedia de 17 408, y el embedding de tokens y la salida LM son de 248 320 (con padding). El modelo incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que permite decodificación especulativa y mejora el throughput en inferencia.

El entrenamiento declarado abarca fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Sí menciona control flexible de razonamiento: el modo thinking está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento de mensajes históricos se conserva mediante `preserve_thinking`. Estas funciones se describen en la model card, pero no se aportan detalles sobre el proceso de alineación que las habilita.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable por petición, con profundidad de razonamiento ajustable mediante `reasoning_effort`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Codificación y tareas de terminal agéntico (la model card cita Terminal Bench 2.1 con el arnés Terminus).
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling: la model card menciona "official built-in tools" en la versión alojada y compatibilidad con harnesses populares.
- Capacidades multilingües: no se especifican idiomas en la información disponible.
- Retención de contexto de razonamiento entre turnos mediante `preserve_thinking`.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo está evaluado en Terminal Bench 2.1 con el arnés Terminus y declara soporte para harnesses de desarrollo populares, por lo que puede integrarse en pipelines que requieran ejecutar comandos, interpretar salidas y corregir errores de forma iterativa.
- Análisis de documentación técnica y diagramas STEM: al ser un modelo nativo de visión-lenguaje, puede procesar capturas de documentación, esquemas de arquitectura o diagramas de circuitos y responder preguntas sobre ellos sin necesidad de un pipeline OCR separado.
- Procesamiento de vídeos de larga duración: la model card declara comprensión de vídeos de hasta una hora, lo que permite resumir reuniones, extraer acciones de grabaciones o auditar material formativo con el contexto de 262 144 tokens.
- Agentes de investigación de largo horizonte: con planificación autónoma y manejo de retroalimentación del entorno, puede encadenar búsquedas, lectura de fuentes y síntesis en tareas de investigación multi-paso.
- Asistencia de programación en producción: el modelo puede integrarse en IDE o revisores de código mediante tool calling, con modo thinking desactivable para reducir latencia en autocompletado y activable para revisión profunda.
- Atención al cliente con contexto largo: la ventana de 262 144 tokens permite gestionar conversaciones multi-turno con historial extenso y adjuntos de imagen, manteniendo coherencia a lo largo de sesiones largas.
- Despliegue en infraestructura propia: la licencia Apache 2.0 y la compatibilidad con vLLM y SGLang permiten servir el modelo en clústeres propios sin restricciones de uso comercial derivadas de la licencia.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos, pero en la información proporcionada solo se ha conservado el encabezado y la primera fila (Agentic terminal coding, Terminal Bench 2.1 con Terminus), sin los valores numéricos. No se han podido extraer cifras verificables para el resto de benchmarks. Los modelos de comparación citados en la tabla son Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero no se dispone de sus resultados.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27 781 427 952 parámetros, en FP16 se requieren aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV. El tamaño del repositorio (55,6 GB) es coherente con pesos en precisión de 16 bits.
- En cuantización de 8 bits se estiman unos 28 GB de pesos; en 4 bits, unos 14 GB, aunque los tipos de cuantización concretos no están documentados en la información disponible.
- GPU recomendadas: para FP16 completo se necesita una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU menores con tensor parallelism. Para 8 bits, una RTX 4090 de 24 GB no es suficiente; se requiere al menos una GPU de 32-48 GB. Para 4 bits, una RTX 4090 de 24 GB podría alojar los pesos, con margen limitado para contexto largo.
- El contexto nativo de 262 144 tokens implica una caché KV considerable; con 4 cabezas KV de dimensión 256 en las capas de atención completa, el coste de caché es menor que en un transformer tradicional, pero sigue siendo relevante para contextos de cientos de miles de tokens.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card cita como comparables Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero no se dispone de sus especificaciones ni de sus resultados numéricos en la información proporcionada. Se indica "no disponible" en las celdas que no se pueden verificar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262 144 nativo, hasta 1 000 000 | Apache 2.0 | Hugging Face (repo `niconates/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio presenta cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en la misma marca temporal (2026-12-08T02:11:37Z). Esto es coherente con una publicación reciente, pero no permite validar la calidad ni la procedencia de los pesos.
- La model card incluye referencias a servicios externos (Qwen Cloud) y a modelos de comparación que no se pueden verificar desde los datos proporcionados; conviene tratar esas afirmaciones con cautela.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- No se documentan los datos de entrenamiento (número de tokens, composición, filtrado), lo que dificulta evaluar sesgos y riesgos de alucinación.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- El contexto extensible a 1 000 000 de tokens se anuncia para la versión alojada en Qwen Cloud; en despliegue local, la extensión efectiva del contexto depende de la implementación y de la memoria disponible.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar de forma independiente la procedencia de los pesos y el cumplimiento de las licencias de los componentes subyacentes.
- No se han publicado resultados de benchmarks verificables en la información disponible, por lo que no se pueden confirmar las afirmaciones de rendimiento de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/niconates/Qwen3.8-27B
- Qwen Cloud (servicio alojado mencionado en la model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
