# vogel61/DeepSeek-V4.1-Flash-1214-oQ4e-mtp

## Resumen

DeepSeek-V4.1-Flash-1214 es una revisión del modelo multimodal DeepSeek-V4.1-Flash publicada por DeepSeek-AI, distribuida en el Hub por el usuario vogel61 como una cuantización oQ4e con soporte de multi-token prediction (mtp). El modelo acepta texto e imagen como entrada (pipeline image-text-to-text) y está orientado a tareas de razonamiento, código y uso agéntico con herramientas, con una ventana de contexto de 1M de tokens según la model card.

La ficha del repositorio declara 129.060.546.354 parámetros totales en los metadatos del Hub y un tamaño de repositorio de 432 GB, coherente con pesos en safetensors de precisión reducida. La model card destaca mejoras sustanciales frente a DeepSeek-V4.1-Flash-1017 en benchmarks de agentes de código y tareas de horizonte largo (Terminal-Bench, SWE-sweep, OSWorld), atribuidas en parte al uso de llamadas paralelas a herramientas que reducen el número de rondas y el tiempo de finalización de tareas.

Es relevante ahora porque combina contexto de 1M tokens, modo de razonamiento con esfuerzo numérico configurable, soporte de imágenes intercaladas y licencia MIT, lo que facilita su evaluación y despliegue en pipelines propios. No obstante, al tratarse de una cuantización de terceros con 0 descargas y 0 likes, conviene verificar la fidelidad de los pesos frente al modelo original antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura en el Hub: deepseek_v41) |
| Parametros totales | 129.060.546.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | oQ4e (según el nombre del repositorio); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la etiqueta del Hub indica `deepseek_v41` y el pipeline es `image-text-to-text`, lo que confirma que es un modelo multimodal de entrada de texto e imagen, pero no se especifica si emplea transformer denso, mezcla de expertos (MoE) u otra variante híbrida. El sufijo `mtp` del nombre del repositorio sugiere soporte de multi-token prediction, aunque la model card no lo describe explícitamente.

Tampoco se publican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card sí menciona tres elementos técnicos destacables: un formato de prompt propio con implementación de referencia en Python (`encoding.py`) y una librería en Rust con bindings de Python (`deepseek-recipe`) para codificar peticiones y parsear salidas; un modo de razonamiento con esfuerzo numérico configurable; y el uso de llamadas paralelas a herramientas para reducir rondas de interacción. La cita asociada al modelo lleva el título "Pushing the Limits of KV Cache Compression", lo que apunta a compresión de caché KV como línea de trabajo del equipo, si bien no se aportan detalles técnicos al respecto.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y texto.
- Modo de razonamiento (thinking mode) con esfuerzo numérico configurable, según la documentación de codificación de prompts.
- Soporte de tool calling y function calling, incluyendo llamadas paralelas a herramientas.
- Capacidades agénticas y de razonamiento multi-paso, evaluadas en benchmarks de agentes de código y de interacción con sistemas operativos.
- Manejo de conversaciones multi-turno con mensajes de sistema intercalados en mitad de la conversación.
- Contenido de imagen intercalado en la conversación.
- Ventana de contexto de 1M tokens y generación con `max_tokens` recomendado de al menos 256K.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo está evaluado con el harness de Claude Code en Terminal-Bench y SWE-sweep, de modo que puede integrarse en flujos que editan repositorios y ejecutan comandos, aprovechando las llamadas paralelas a herramientas para reducir el tiempo total de tarea.
- Automatización de tareas de escritorio y navegador: los resultados en OSWorld V2.1 (83,3 en el subconjunto offline) indican que el modelo puede operar interfaces gráficas y flujos de sistema operativo dentro de un agente con control de herramientas.
- Asistencia a la investigación matemática: la evaluación en THU-ResearchMath (65,7) sugiere utilidad en problemas de nivel de investigación, por ejemplo para generar y revisar borradores de demostraciones con verificación humana posterior.
- Análisis de documentos largos con imágenes: con 1M de tokens de contexto y entrada de imagen intercalada, puede procesar informes extensos, manuales técnicos o expedientes con figuras y tablas en una sola pasada.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales largos y mensajes de sistema intercalados, útil en conversaciones con cambios de política a mitad de sesión.
- Pipelines de revisión de código en CI/CD: el soporte de tool calling y la salida estructurada mediante `deepseek-recipe` permiten parsear respuestas y ejecutar acciones sobre el repositorio de forma programática.
- Generación de código con razonamiento explícito: el modo de razonamiento con esfuerzo configurable permite ajustar el coste computacional por petición según la dificultad de la tarea.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación con el harness de Claude Code para los benchmarks de agentes de código):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3* | 74,9* | 80,0 | 79,6 | 75,5* | 87,2* |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Notas de la model card: los valores con asterisco en OSWorld V2.1 corresponden al subconjunto offline oficial (82 tareas sin acceso a internet); el resto se cita de los informes oficiales de cada modelo. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel de investigación. No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de conocimiento general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 129.060.546.354 parámetros y pesos en una cuantización de 4 bits (oQ4e), el peso en memoria sería del orden de 65-75 GB, más la caché KV; no obstante, el tamaño del repositorio (432 GB) indica que los ficheros almacenados no están únicamente en 4 bits, por lo que la cifra debe verificarse en el repositorio antes de planificar el despliegue.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de parámetros, un despliegue completo requeriría múltiples aceleradores de gama alta (por ejemplo, nodos con varias A100/H100 de 80 GB), pero esto es una estimación y no un dato publicado.
- GPU de consumo: no se confirma que quepa en GPUs de consumo (RTX 4090 u otras) en esta cuantización; no hay datos de despliegue en una sola GPU de consumo.
- Opciones de despliegue: la model card remite a la carpeta `inference` del repositorio para conversión de pesos e inferencia local, y a `deepseek-recipe` para la codificación de prompts. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona mejoras en la frontera de Pareto rendimiento-tiempo de reloj en DeepSWE v1.1 y Terminal-Bench 4.1 gracias a las llamadas paralelas a herramientas, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 4.1 | SWE-sweep | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 | 129.060.546.354 (total) | 1M tokens | 61,1 | 13,1 | MIT | Hub (cuantización de terceros) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39,2 | 4,9 | no disponible | Hub (deepseek-ai) |
| Minimax M4 | no disponible | no disponible | 56,6 | 3,9 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | 2,9 | no disponible | no disponible |
| GPT 6.2 Sol | no disponible | no disponible | 61,5 | 11,6 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 66,4 | 10,1 | propietaria | API |

La comparativa se limita a los datos de benchmarks publicados en la model card; no se dispone de parámetros, contexto ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: la model card no aporta tasas de alucinación; en tareas matemáticas y de investigación conviene validación humana, dado que el modelo queda por detrás de los modelos propietarios de referencia en THU-ResearchMath.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencia MIT: permite uso comercial, pero el repositorio es una cuantización de terceros (usuario vogel61) con 0 descargas y 0 likes; no hay verificación independiente de la fidelidad de los pesos respecto al modelo original de DeepSeek-AI.
- El tamaño del repositorio (432 GB) es muy superior al que correspondería a una cuantización de 4 bits de 129.000 millones de parámetros, lo que sugiere que puede contener múltiples ficheros o precisiones; conviene revisar el contenido antes de descargarlo.
- La model card indica que la implementación de `encoding` es la autoritativa frente a la plantilla Jinja de chat, por lo que el uso de la plantilla de referencia puede producir discrepancias en el formato de prompt.
- Los benchmarks de agentes se han evaluado con el harness de Claude Code, por lo que los resultados pueden no transferirse a otros harness o configuraciones.
- No se detallan requisitos de hardware ni guías de despliegue en servidores de inferencia estándar, lo que incrementa el coste de puesta en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vogel61/DeepSeek-V4.1-Flash-1214-oQ4e-mtp
- Modelo base citado (DeepSeek-V4.1-Flash): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Versión anterior citada (DeepSeek-V4.1-Flash-1017): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organización DeepSeek-AI en Hugging Face: https://huggingface.co/deepseek-ai
- Página principal de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Librería deepseek-recipe: https://github.com/deepseek-ai/deepseek-recipe
- Perfil de Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Contacto: service@deepseek.com
