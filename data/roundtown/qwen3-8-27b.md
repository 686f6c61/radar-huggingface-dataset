# Roundtown/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por Roundtown en Hugging Face bajo licencia Apache 2.0. Se presenta como la generación más reciente de la familia Qwen y, según la model card, se construye sobre la base arquitectónica de Qwen3.5 para ofrecer mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Con 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) y un tamaño de repositorio de 55,6 GB, es un modelo denso orientado a despliegue en infraestructura propia.

El modelo combina una arquitectura híbrida de atención lineal y atención con compuertas (Gated DeltaNet y Gated Attention) con un codificador de visión nativo, lo que le permite procesar imágenes y vídeos además de texto. Su contexto nativo es de 262.144 tokens, extensible hasta 1.000.000 de tokens, y dispone de control flexible del modo de razonamiento, con etiquetas think activadas por defecto y ajustables mediante parámetros como `reasoning_effort` y `preserve_thinking`. La relevancia actual radica en que ofrece capacidades de razonamiento y agentes en un tamaño manejable para despliegue local, aunque la ficha se basa únicamente en la información disponible en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador de visión; híbrido Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de visión integrado. La disposición de capas indicada en la model card es de 64 capas organizadas como 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La Gated DeltaNet emplea 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza de 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimensión de cabeza de 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 5120, la dimensión intermedia de la FFN es 17.408 y el embedding de tokens y la salida LM tienen 248.320 entradas (con padding). Incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica de decodificación especulativa que puede mejorar el rendimiento de generación.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Las innovaciones destacadas son el control flexible del razonamiento (modo think activado por defecto, desactivable por petición, con profundidad ajustable mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`) y la comprensión nativa de imagen y vídeo, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.

## Capacidades

- Generación de texto y razonamiento con modo think configurable por petición.
- Programación y tareas de codificación agéntica, incluyendo terminal coding.
- Comprensión de imagen y vídeo de forma nativa (image-text-to-text), con soporte para diagramas STEM, documentos y vídeos de larga duración.
- Planificación autónoma y ejecución de tareas agénticas de múltiples pasos con manejo de retroalimentación del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card, aunque se menciona compatibilidad con herramientas integradas en la versión alojada.
- Contexto largo de hasta 262.144 tokens nativos, extensible a 1.000.000.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, manteniendo el hilo de la conversación y el historial de razonamiento con `preserve_thinking`.
- Generación de código en producción: su enfoque en programación y terminal coding lo hace adecuado para integrarse en pipelines de CI/CD y asistentes de desarrollo que ejecutan comandos y corrigen errores de forma autónoma.
- Agentes autónomos de larga duración: la planificación autónoma y el manejo de retroalimentación del entorno permiten encadenar tareas de múltiples pasos, como investigación web, edición de ficheros y verificación de resultados.
- Análisis de documentos e imágenes técnicas: el codificador de visión nativo permite extraer información de diagramas STEM, documentos escaneados y capturas de pantalla dentro de un flujo de trabajo textual.
- Procesamiento de vídeo de larga duración: con soporte para vídeos de hasta una hora, puede resumir, etiquetar o responder preguntas sobre contenido audiovisual en tareas de investigación o moderación.
- Investigación asistida: el modelo está orientado a trabajo profesional e investigación, por lo que puede emplearse para síntesis de literatura, extracción de datos de figuras y generación de informes técnicos.
- Despliegue local con privacidad: al ser un modelo denso de 27,8B con licencia Apache 2.0, puede ejecutarse en infraestructura propia para casos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero el contenido extraído está truncado y solo muestra la categoría "Coding" y la fila "Agentic terminal coding — Terminal Bench 2.1 (Terminus)" sin valores numéricos legibles. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no confirmada, un modelo denso de 27,8B en FP16 requeriría del orden de 55-56 GB de VRAM solo para pesos, y en cuantizaciones de 8 bits o 4 bits aproximadamente 28 GB o 14-16 GB respectivamente; estos cálculos son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, además de endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona como comparables a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero no se dispone de sus especificaciones completas ni de los valores de benchmark en la información extraída.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27,8B (denso) | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Hugging Face (Roundtown/Qwen3.8-27B) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como en cualquier modelo generativo, debe validarse la salida en producción.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens y la extensión a 1.000.000 requiere configuración adicional; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos completos del repositorio y de los componentes asociados.
- Caveats para producción: el repositorio tiene solo 10 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es muy limitada; la model card menciona una versión alojada en Qwen Cloud con 1M de contexto y herramientas integradas que está "coming soon", lo que sugiere que algunas capacidades pueden diferir entre la versión local y la gestionada.
- El contenido de la tabla de benchmarks está truncado en la información disponible, por lo que no se pueden verificar los resultados numéricos.

## Enlaces

- Hugging Face: https://huggingface.co/Roundtown/Qwen3.8-27B
- Qwen Cloud (servicio alojado): https://www.qwencloud.com
- Qwen3.8-27B Overview (Qwen Cloud): https://www.qwencloud.com/models/qwen3.8-27b
