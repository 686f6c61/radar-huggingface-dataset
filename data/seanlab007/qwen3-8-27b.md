# seanlab007/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión desarrollado dentro de la familia Qwen y publicado en el Hub bajo el identificador `seanlab007/Qwen3.8-27B`. Se presenta como la generación más capaz hasta la fecha de la serie Qwen de modelos abiertos, construida sobre la base arquitectónica de Qwen3.5, y se distribuye en un formato denso de 27B parámetros pensado para despliegues razonablemente compactos. El modelo es nativo de visión y lenguaje: procesa imágenes y vídeos, además de texto, y está orientado a tareas de programación, trabajo profesional, investigación y agentes de largo horizonte.

La relevancia inmediata del modelo está en su combinación de ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, con un diseño híbrido de atención que alterna capas de Gated DeltaNet (atención lineal) y Gated Attention, lo que reduce el coste de atención en secuencias largas frente a un transformer denso convencional. Incorpora además control flexible del modo de razonamiento (activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`), y predicción multi-token (MTP) entrenada con varios pasos.

El repositorio ocupa 55,6 GB y contiene pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed. La licencia declarada es Apache 2.0. El modelo se publica con fecha de creación del 29 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión: 16 bloques de 3 × (Gated DeltaNet → FFN) + 1 × (Gated Attention → FFN) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 nativos, extensible hasta 1.000.000 tokens |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Datos arquitectónicos adicionales: dimensión oculta de 5.120, 64 capas, embedding de tokens de 248.320 (con padding), dimensión intermedia del FFN de 17.408 y salida LM de 248.320 (con padding). Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK, con dimensión de cabeza de 128. Gated Attention usa 24 cabezas para Q y 4 para KV, con dimensión de cabeza de 256 y dimensión de Rotary Position Embedding de 64. El módulo MTP está entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido de atención en lugar de un transformer denso clásico. Cada uno de los 16 bloques internos repite el patrón de tres capas de Gated DeltaNet seguidas de una capa de Gated Attention, cada una de ellas acompañada de su red feed-forward. Las capas de Gated DeltaNet aportan atención lineal con estado recurrente, mientras que las capas de Gated Attention conservan atención cuadrática completa con solo 4 cabezas KV frente a 24 de consulta, lo que mantiene una caché KV reducida. Esta combinación es la que permite sostener la ventana de 262.144 tokens nativos y su extensión hasta 1.000.000 sin un crecimiento lineal prohibitivo en memoria de atención.

El entrenamiento se divide en preentrenamiento y postentrenamiento, según la model card. No se detalla el número de tokens, la composición del corpus ni si hubo RLHF o DPO, por lo que esos datos figuran como no disponibles. Sí se documenta que el modelo se entrena con varios pasos de predicción multi-token (MTP), técnica que permite decodificación especulativa interna y, por tanto, incrementar el throughput de generación. El componente de visión es un codificador de imágenes entrenado junto al modelo de lenguaje, y la card menciona explícitamente soporte nativo para imágenes y vídeos, incluidos diagramas técnicos, documentos y vídeos de hasta una hora de duración. También se describe un modo de razonamiento con etiquetas think, activado por defecto y configurable por petición.

## Capacidades

- Generación de texto y razonamiento en modo denso o con modo de razonamiento activado (etiquetas think), desactivable por petición y con profundidad ajustable mediante `reasoning_effort`.
- Retención de contexto de razonamiento de mensajes históricos mediante `preserve_thinking`.
- Programación y automatización de terminales: la card reporta resultados en Terminal Bench 2.1 (Terminus) de 73,0 puntos.
- Comprensión nativa de imágenes: diagramas de STEM, documentos escaneados y gráficos.
- Comprensión de vídeo, con soporte declarado para vídeos de hasta una hora.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo de largo horizonte.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la card.
- Capacidades multilingües: no disponibles en la información proporcionada (la card no lista idiomas).
- Integración con el servicio gestionado Qwen Cloud, que anunciará una versión alojada con contexto de 1M por defecto y herramientas integradas.
- Compatibilidad de despliegue con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agente de terminal y CLI automatizado: el modelo se emplea para resolver tareas de programación de extremo a extremo en un entorno de shell, interpretando errores y salida de comandos y reintentando; los 73,0 puntos en Terminal Bench 2.1 lo sitúan como una opción razonable para este tipo de flujos.
- Generación y refactorización de código en pipelines de CI/CD: el soporte declarado de harnesses y herramientas de desarrollo permite integrarlo como paso de revisión de código, con peticiones que desactivan el modo de razonamiento para reducir latencia en tareas mecánicas.
- Análisis de documentación técnica y diagramas: el codificador de visión permite extraer información de manuales, planos y diagramas de STEM, y responder preguntas sobre ellos en una misma conversación de larga duración.
- Investigación sobre corpus extensos: con 262.144 tokens nativos y extensión hasta 1.000.000, es adecuado para resumir y contrastar artículos, informes o expedientes completos sin trocear el contenido en fragmentos desconectados.
- Análisis de vídeo de larga duración: la card declara soporte para vídeos de hasta una hora, lo que permite generar actas, resúmenes con marcas temporales o extracción de eventos sobre grabaciones de reuniones o clases.
- Automatización de trabajo profesional con agentes multi-paso: la planificación autónoma y el manejo de retroalimentación del entorno facilitan cadenas de acciones con distintas herramientas, por ejemplo extracción de datos de un informe, cálculo y redacción de un borrador.
- Asistente conversacional de contexto largo: la ventana de contexto permite mantener sesiones multi-turno extensas sin perder el hilo, con opción de conservar el razonamiento previo mediante `preserve_thinking`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de rendimiento en texto, pero solo la primera fila está completa en la información disponible. Se muestra el resultado de Terminal Bench 2.1 (Terminus); el resto de filas y columnas no se han podido recuperar.

| Modelo | Terminal Bench 2.1 (Terminus) | Fuente |
|---|---|---|
| Qwen3.8-27B | 73,0 | model card del autor |
| Qwen3.6-27B | no disponible | model card del autor |
| Qwen3.7-Plus | no disponible | model card del autor |
| Muse Glimmer-30B | no disponible | model card del autor |
| Opus4.6 Max | no disponible | model card del autor |

No se han publicado en la información disponible resultados completos de MMLU, HumanEval, GSM8K ni del resto de benchmarks de la tabla. No se ofrecen números adicionales.

## Requisitos de hardware

- VRAM estimada en inferencia: en bf16/fp16, los 27,78B parámetros ocupan aproximadamente 55,6 GB de pesos, más la caché KV y el estado recurrente de las capas lineales; el repo ocupa exactamente 55,6 GB. En cuantizaciones de 8 bits se puede estimar en torno a 28-30 GB y en 4 bits en torno a 15-16 GB, siempre que existan pesos cuantizados publicados, cosa que no está documentada.
- GPU recomendadas: para bf16 sin cuantizar, configuraciones de clase H100 80 GB, A100 80 GB o H200; en cuantizado a 4 bits, una sola RTX 4090 24 GB puede resultar insuficiente para el contexto máximo declarado y solo viable con contextos reducidos.
- Consumo en GPU de consumo: el modelo cabe en GPU de consumo solo con cuantización de 4 bits y ventanas de contexto muy reducidas frente a los 262.144 tokens nativos. Para volumenes de produccíon no se recomienda una sola GPU de consumo.
- Opciones de despliegue admitidas: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se documenta soporte de llama.cpp ni Ollama, ni hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles. La predicción multi-token entrenada con varios pasos sugiere decodificación especulativa interna, pero no se publican cifras de tokens por segundo ni latencias.
- Consideración de contexto: cargo de memoria de atención muy dependiente de la ventana, dado el diseño híbrido con 4 cabezas KV en las capas de Gated Attention; la extensión a 1.000.000 tokens requiere estrategia adicional de gestión de contexto no detallada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27,78B densos | 262.144 nativos, hasta 1.000.000 | Terminal Bench 2.1: 73,0 | Apache 2.0 | Pesos abiertos en HF; API Qwen Cloud anunciada |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | Referenciado en la tabla de la card |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | Referenciado en la tabla de la card |
| Muse Glimmer-30B | no disponible | no disponible | no disponible | no disponible | Referenciado en la tabla de la card |
| Opus4.6 Max | no disponible | no disponible | no disponible | no disponible | Referenciado en la tabla de la card |

Los cuatro comparadores aparecen nombrados en la tabla de benchmarks del autor, pero la información disponible no incluye sus parámetros, contextos ni resultados individuales. No se pueden comparar con más detalle sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Como en cualquier modelo entrenado con datos de texto y visión a gran escala, son esperables sesgos socioculturales y de representación; la card no los detalla.
- Riesgo de alucinación: no se cuantifica. En tareas de código y agentes de terminal, errores de confianza en salida del entorno pueden propagarse, por lo que se recomienda validación externa de resultados.
- Idiomas soportados: no disponibles. La card no especifica la lista de idiomas, por lo que no puede garantizarse un comportamiento homogéneo en castellano ni en idiomas distintos del inglés.
- Contexto de razonamiento: el modo think está activado por defecto; consume tokens adicionales y aumenta la latencia si no se desactiva o no se ajusta `reasoning_effort`.
- Licencia Apache 2.0: permite uso comercial sin restricciones declaradas en la información disponible; no se mencionan cláusulas de uso aceptable adicionales. Sí conviene revisar las condiciones del servicio Qwen Cloud si se usa la variante alojada.
- Repositorio de terceros: el identificador `seanlab007/Qwen3.8-27B` parece una réplica publicada por un usuario y no el repositorio oficial de Qwen; no se registra actividad en el Hub (0 descargas, 0 likes). Se recomienda verificar el origen y la integridad de los pesos antes de producción.
- El contexto de 1.000.000 tokens se declara como extensible y no como nativo; su comportamiento efectivo depende de la implementación de despliegue (vLLM, SGLang, TokenSpeed) y no está cuantificado.
- La card indica que el servicio Qwen Cloud está «coming soon»; no hay disponible con la fecha de esta ficha una garantía de disponibilidad de ese servicio alojado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seanlab007/Qwen3.8-27B
- Resumen del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
- Papers, blogs y repositorios adicionales: no disponibles en la información proporcionada.
