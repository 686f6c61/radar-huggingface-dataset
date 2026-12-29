# talion45/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal de tipo denso con codificador de visión, publicado en el repositorio de Hugging Face `talion45/Qwen3.8-27B` bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia abierta Qwen3 y está construido sobre la base arquitectónica de Qwen3.5, con mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo alcance. El repositorio contiene pesos y ficheros de configuración en formato Transformers, compatibles con Transformers, vLLM, SGLang y TokenSpeed.

El modelo es un modelo visión-lenguaje nativo: entiende imágenes y vídeos además de texto, con soporte de control flexible del modo de razonamiento (etiquetas think activadas por defecto, desactivables por petición, con parámetros `reasoning_effort` y `preserve_thinking`). Su longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000. Con 27,8 mil millones de parámetros en pesos completos según los metadatos del Hub y un tamaño de repositorio de 55,6 GB, es relevante ahora porque ofrece capacidades de agente y visión en un tamaño "compacto" y desplegable en infraestructura propia, sin depender de una API gestionada.

El identificador del repositorio y la model card mencionan una arquitectura híbrida con Gated DeltaNet (atención lineal) intercalada con atención con compuertas, lo que reduce el coste de contexto largo respecto a un transformer de atención completa convencional. No hay información pública sobre descargas ni valoraciones en el Hub en la fecha de creación del repositorio (29 de diciembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido Gated DeltaNet (atención lineal) y Gated Attention, en layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 27,8 mil millones (27.781.427.952 según metadatos del Hub); la model card indica 27B |
| Parámetros activos | No aplica: modelo denso |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantización | No disponible (la model card no detalla cuantizaciones; los pesos del repo están en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje causal con codificador de visión. El tronco del modelo de lenguaje tiene dimensión oculta de 5120, 64 capas, embedding de tokens de 248.320 (con padding) y una FFN de dimensión intermedia 17.408. El layout es híbrido: 16 bloques compuestos por tres subcapas de Gated DeltaNet con FFN y una subcapa de Gated Attention con FFN. La Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La salida LM tiene 248.320 dimensiones con padding.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, y se entrenó con predicción multi-token (MTP) en varios pasos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El control del razonamiento es explícito: el modo think está activado por defecto, se puede desactivar por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento de mensajes históricos se conserva mediante `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con control flexible del modo de razonamiento (activado, desactivado y con profundidad ajustable).
- Programación, incluida la resolución de tareas de terminal en modo agéntico (la model card cita Terminal Bench 2.1 con el arnés Terminus).
- Comprensión de imágenes y vídeos de forma nativa: diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Ejecución de agentes: planificación autónoma y gestión de retroalimentación del entorno para completar tareas de extremo a extremo.
- Integración con arneses y herramientas de desarrollo populares, y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no detallado en la información proporcionada (la model card menciona «official built-in tools» solo para la versión alojada en Qwen Cloud).

## Casos de uso

- Automatización de agentes sobre terminal: el modelo es adecuado para tareas de programación agéntica con ferminal y feedback del entorno, porque la model card lo evalúa específicamente en Terminal Bench 2.1 (Terminus) y destaca la gestión de retroalimentación del entorno.
- Análisis de documentación técnica y diagramas: DAMOS por hecho que acepte imágenes; la model card enumera diagramas STEM y documentos como entradas nativas, lo que permite extraer información de informes escaneados sin pipeline OCR separado.
- Resumen y pregunta-respuesta sobre vídeos largos: el modelo admite vídeos de hasta una hora según la model card, lo que lo hace útil para revisión de grabaciones de reuniones o monitorización de materiales audiovisuales.
- Asistencia a la investigación con contexto largo: la ventana nativa de 262.144 tokens y la extensión a 1.000.000 permiten cargar repositorios, artículos o expedientes completos en una sola conversación.
- Copiloto de desarrollo en IDE o CI: los pesos son compatibles con vLLM, SGLang y TokenSpeed, y el modelo declara soporte de arneses de desarrollo populares, lo que facilita su integración en pipelines de código.
- Despliegue on-premise con control de datos: al publicarse bajo Apache 2.0 con pesos safetensors, el modelo se puede servir en infraestructura propia sin depender de una API gestionada, lo que encaja en entornos con requisitos de confidencialidad.
- Razonamiento configurable para tareas sensibles a la latencia: el parámetro `reasoning_effort` permite reducir la profundidad del razonamiento en consultas simples y aumentarla en problemas complejos, sin cambiar de modelo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, y al menos una fila visible: «Agentic terminal coding / Terminal Bench 2.1 (Terminus)». Sin embargo, los valores numéricos de esa fila no aparecen en el HTML proporcionado (el contenido se corta en el atributo de estilo de la primera celda de datos). No se deben inventar valores. El resto de categorías y filas de benchmark tampoco están disponibles en el texto extraído.

Por tanto, y con la información disponible, no se pueden publicar resultados numéricos de benchmarks. Los únicos datos de evaluación verificables son la existencia de la comparativa y la categoría de la primera fila citada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos (27.781.427.952 parámetros × 2 bytes), más overhead de activaciones y KV cache; por tanto, no cabe en GPUs de 24 GB ni 48 GB en precisión completa.
- En cuantización de 8 bits: en torno a 28 GB de pesos, más overhead; candidatas razonables son una A100 80GB, H100 80GB o una configuración multi-GPU.
- En cuantización de 4 bits: en torno a 14 GB de pesos, más overhead; cabría en una RTX 4090 (24 GB) o similar, aunque la model card no confirma formatos GGUF ni cuantizaciones publicadas.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16; para contextos cercanos a 262.144 tokens, el KV cache añade memoria adicional significativa.
- Cabe en GPU de consumo en cuantizaciones bajas (4 bits), no verificado en la información proporcionada.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card compara Qwen3.8-27B con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero solo se dispone de datos de arquitectura y licencia para el modelo objeto de la ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativo, hasta 1.000.000 | Datos numéricos no disponibles en la extracción | Apache 2.0 | Pesos en Hugging Face; API gestionada «próximamente» en Qwen Cloud |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni datos de alineación; no hay información sobre composición del entrenamiento, número de tokens ni uso de RLHF/DPO.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como modelo generativo, requiere validación en tareas críticas.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Los benchmarks publicados en la model card están incompletos en la información extraída; no se deben citar cifras no verificadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos completos del repositorio antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de creación; no hay evidencia pública de uso en producción.
- No se ofrecen cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la información proporcionada; el despliegue en GPUs de consumo requiere cuantizar a posteriori.
- La versión alojada en Qwen Cloud promete 1M de contexto por defecto y herramientas integradas, distintas de las capacidades del repositorio abierto; no se deben confundir.
- El contexto extensible a 1.000.000 tokens no se ha verificado en la información proporcionada; requiere configuración adicional y más memoria.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/talion45/Qwen3.8-27B
- Qwen Cloud (servicio gestionado citado en la model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
