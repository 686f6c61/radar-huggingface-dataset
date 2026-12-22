# yemsrach3723/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal denso con codificador de visión, publicado en el repositorio de Hugging Face `yemsrach3723/Qwen3.8-27B` bajo licencia Apache 2.0. Según su model card, se presenta como la generación más capaz de la familia de modelos abiertos Qwen hasta la fecha, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte.

El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención con compuerta (Gated Attention) en un total de 64 capas, con 27 781 427 952 parámetros según los metadatos del Hub y una dimensión oculta de 5120. Su contexto nativo es de 262 144 tokens, extensible hasta 1 000 000, e incluye predicción multi-token (MTP) entrenada con múltiples pasos.

Su relevancia radica en que ofrece capacidades de visión-lenguaje nativas (imágenes y vídeos de hasta una hora), control flexible del modo de razonamiento mediante etiquetas think y parámetros como `reasoning_effort` y `preserve_thinking`, y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. El repositorio ocupa 55,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Token embedding | 248 320 (con padding) |
| Salida LM | 248 320 (con padding) |
| Gated DeltaNet: cabezas de atencion lineal | 48 para V y 16 para QK |
| Gated DeltaNet: dimension de cabeza | 128 |
| Gated Attention: cabezas | 24 para Q y 4 para KV |
| Gated Attention: dimension de cabeza | 256 |
| Dimension de RoPE | 64 |
| FFN: dimension intermedia | 17 408 |
| MTP (Multi-Token Prediction) | Entrenado con multiples pasos |
| Etapa de entrenamiento | Pre-entrenamiento y post-entrenamiento |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala bloques de Gated DeltaNet (atención lineal) con bloques de Gated Attention (atención con compuerta) en un patrón de 16 repeticiones de tres bloques DeltaNet seguidos de uno de atención. La Gated DeltaNet utiliza 48 cabezas para V y 16 para QK con dimensión de cabeza 128, mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. La red feed-forward tiene una dimensión intermedia de 17 408. Esta combinación de atención lineal y atención completa es coherente con el objetivo de sostener contextos muy largos (262 144 tokens nativos, hasta 1 000 000) con un coste de atención reducido.

Incluye un codificador de visión para entrada image-text-to-text y predicción multi-token (MTP) entrenada con múltiples pasos, lo que habilita decodificación especulativa o aceleración de inferencia. El modelo ha pasado por pre-entrenamiento y post-entrenamiento, e incorpora control flexible del razonamiento: el modo de pensamiento está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento de mensajes históricos se conserva mediante `preserve_thinking`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think activadas por defecto, desactivables por petición).
- Ajuste de profundidad de razonamiento mediante `reasoning_effort` y retención del razonamiento histórico con `preserve_thinking`.
- Programación y tareas de codificación agéntica, incluyendo terminal coding (benchmark Terminal Bench 2.1 Terminus citado en la model card).
- Comprensión nativa de imágenes y vídeos, desde diagramas STEM y documentos hasta vídeos de hasta una hora.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares para integración en stacks existentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no se detalla explícitamente en la model card, aunque se mencionan herramientas integradas en la versión alojada de Qwen Cloud.

## Casos de uso

- Programación agéntica en terminal: el modelo puede operar en entornos de línea de comandos resolviendo tareas de codificación de múltiples pasos, respaldado por su evaluación en Terminal Bench 2.1 (Terminus) y su capacidad de planificación autónoma con retroalimentación del entorno.
- Asistentes de desarrollo integrados en IDE y CI/CD: su compatibilidad con harnesses y herramientas de desarrollo y con servidores de inferencia como vLLM o SGLang permite desplegarlo como backend de autocompletado, revisión de código y generación de parches.
- Análisis de documentos técnicos y diagramas STEM: el codificador de visión nativo permite extraer información de figuras, gráficos y documentos escaneados sin pipelines OCR externos.
- Procesamiento de vídeo de larga duración: con soporte para vídeos de hasta una hora y contexto de 262 144 tokens, es adecuado para resumen, búsqueda de eventos y pregunta-respuesta sobre grabaciones extensas.
- Investigación y trabajo profesional con contexto largo: la ventana extensible hasta 1 000 000 tokens facilita el análisis de corpus extensos, informes y bases de conocimiento sin fragmentación agresiva.
- Agentes autónomos de largo horizonte: el control de `reasoning_effort` y `preserve_thinking` permite equilibrar coste y profundidad de razonamiento en flujos multi-paso con memoria de razonamiento entre turnos.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, facturas, productos) gracias a su pipeline image-text-to-text y su contexto amplio.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías como Coding. Sin embargo, en la información proporcionada solo aparece completa la fila de "Agentic terminal coding — Terminal Bench 2.1 (Terminus)", y los valores numéricos de esa fila están truncados en el extracto disponible. Por tanto, no es posible reproducir cifras fiables.

No se han publicado resultados de benchmarks completos y legibles en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del repositorio (55,6 GB en safetensors, presumiblemente en precisión de 16 bits), la inferencia en BF16 requeriría del orden de 55-60 GB de VRAM, más memoria para la caché KV.
- GPU recomendadas: no especificadas en la model card. Por tamaño, encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU requeriría cuantización.
- Cabe en consumer GPU: no disponible; con cuantización a 4 bits podría aproximarse a 14-16 GB, pero no hay datos oficiales de cuantizaciones soportadas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card compara Qwen3.8-27B con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. Los datos disponibles de esa comparativa están incompletos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262 144 nativos, hasta 1 000 000 | Apache 2.0 | Pesos en Hugging Face (repo `yemsrach3723/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | ~30B (según nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para establecer una comparativa técnica detallada con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como en todo modelo generativo, conviene validar salidas en producción.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 262 144 tokens y la extensión a 1 000 000 se menciona como capacidad, pero no se detallan métodos ni degradación asociada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales en la model card.
- El repositorio pertenece al usuario `yemsrach3723`, no a una organización oficial de Qwen, y no registra descargas ni likes; conviene verificar la procedencia y la integridad de los pesos antes de usarlo en producción.
- La model card menciona un servicio alojado en Qwen Cloud "coming soon" con contexto de 1M por defecto y herramientas integradas; esa versión no está disponible todavía.
- El tamaño del repositorio (55,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yemsrach3723/Qwen3.8-27B
- Qwen Cloud (servicio alojado mencionado): https://www.qwencloud.com
- Qwen3.8-27B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
