# raymerjacque/Electra-Atom-GGUF

## Resumen

Electra-Atom es un modelo de lenguaje de 270 millones de parámetros desarrollado por MakuluLinux (publicado bajo el usuario `raymerjacque` en Hugging Face), derivado por fine-tuning de `google/functiongemma-270m-it`. Su objetivo es actuar como asistente local de sistema operativo, centrado en la ejecución de comandos de shell en Linux, llamadas a herramientas en varios pasos y delegación de consultas a búsqueda web, sobre equipos antiguos sin GPU.

El modelo se distribuye únicamente en formato GGUF cuantizado a Q8_0 (278,1 MiB), pensado para ejecutarse en CPU en menos de 500 MB de RAM a entre 35 y 100+ tokens por segundo, según afirma el autor. Está integrado en el proyecto AI-OS / Rift Desktop de MakuluLinux (build 1.0.0.324) para funciones de Voice OS, incluyendo herramientas de voz y enrutamiento a un gateway de visión.

Su relevancia ahora es acotada pero concreta: cubre el nicho de asistentes de agente ultra-ligeros para hardware heredado y CPU-only, donde modelos de varios miles de millones de parámetros no caben en memoria. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, no declara datos de benchmark ni de idiomas soportados, y la información pública disponible sobre entrenamiento es mínima.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: FunctionGemma 270M; familia Gemma 3 según etiquetas de la model card) |
| Parametros totales | 268.098.176 (~270M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 4096` (4096 tokens) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (términos de la licencia Gemma) |
| Formato de pesos | GGUF (`Electra-Atom-Q8_0.gguf`, 278,1 MiB) |

## Arquitectura y entrenamiento

El autor indica que Electra-Atom es un fine-tuning de `google/functiongemma-270m-it`, un modelo de 270M de parámetros orientado a llamadas a funciones. Las etiquetas del repositorio sugieren que la base pertenece a la familia Gemma 3, pero no se detalla la arquitectura interna (número de capas, dimensión de atención, cabezas, vocabulario) ni si emplea alguna innovación como atención lineal o decodificación especulativa.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se emplearon técnicas de RLHF o DPO. La model card únicamente describe el comportamiento objetivo tras el ajuste: ejecución de comandos de shell (`run_command`), lectura y escritura de archivos (`read_file`, `write_file`), listado de directorios (`list_directory`), bucles de recuperación de errores cuando el código de salida (`Exit`) no es 0, enrutamiento de consultas a `web_search(query)`, uso de herramientas de Voice OS con respuesta de voz mediante `say` y delegación de imágenes a `analyze_image` (AI-OS Vision Gateway). La afirmación de "anti-bleed" (no mezclar herramientas de voz con otras) y de "cero falsos positivos" en tareas locales proviene del autor y no está respaldada por métricas publicadas.

## Capacidades

- Generación de texto conversacional en inglés (según los ejemplos y la model card, redactada en inglés; no se declaran idiomas soportados).
- Llamada a herramientas y funciones (tool calling / function calling) con herramientas específicas: `run_command`, `read_file`, `write_file`, `list_directory`, `web_search`, `analyze_image` y `say`.
- Ejecución de comandos de shell en Linux, tanto de un solo paso como en cadenas de varios pasos.
- Recuperación ante errores: bucles de corrección cuando un comando devuelve un código de salida distinto de cero (`Exit != 0`).
- Enrutamiento de consultas fácticas o en vivo a `web_search(query)` para compensar el conocimiento limitado del modelo de 270M.
- Integración con Voice OS de AI-OS (Rift Desktop): respuestas habladas mediante la herramienta `say`.
- Delegación de peticiones de imagen o captura de pantalla a `analyze_image` (VISIÓN gestionada externamente; el modelo en sí no procesa imágenes).
- Ejecución en CPU y hardware heredado con bajo consumo de memoria.

## Casos de uso

- Asistente de terminal en equipos antiguos: el modelo traduce peticiones en lenguaje natural a comandos de shell (`ls`, lectura de archivos, escritura) y puede encadenar varios comandos, por lo que resulta adecuado para máquinas sin GPU donde no es viable un modelo de varios miles de millones de parámetros.
- Automatización de tareas locales de administración: listar directorios, leer configuraciones y escribir archivos mediante `list_directory`, `read_file` y `write_file` desde una interfaz de voz o chat en un escritorio Linux ligero.
- Asistente de voz en AI-OS / Rift Desktop: con las herramientas de Voice OS y la herramienta `say`, el modelo puede responder en voz alta a peticiones locales y mantener el flujo de conversación en un entorno de escritorio.
- Enrutamiento de preguntas a búsqueda web: para consultas sobre hechos recientes o conocimiento fuera de su ventana, el modelo delega en `web_search(query)` en lugar de intentar responder, reduciendo alucinaciones en ese tipo de preguntas (según el diseño declarado por el autor).
- Agente de recuperación de errores en scripts: ante un comando que devuelve `Exit != 0`, el modelo puede reintentar con una variante del comando, útil en asistentes de depuración de shell de bajo coste.
- Delegación multimodal en escritorio ligero: cuando el usuario pide analizar una captura de pantalla o una imagen, el modelo enruta la petición a `analyze_image` y consume el resultado textual del gateway de visión, sin necesidad de cargar un modelo multimodal en el equipo local.
- Prototipado de agentes de bajo coste: por su tamaño (270M) y su formato GGUF Q8_0, sirve para validar pipelines de tool calling en CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluación de tool calling; las únicas cifras de rendimiento son las afirmadas por el autor: 35–100+ tokens por segundo en CPU y menos de 500 MB de RAM.

## Requisitos de hardware

- VRAM: el modelo está diseñado para ejecutarse en CPU; el archivo GGUF Q8_0 ocupa 278,1 MiB, por lo que la memoria necesaria es de aproximadamente 500 MB o menos en RAM del sistema, según el autor.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU-only y hardware heredado.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre si se ejecuta con backend CUDA/Metal/ROCm de llama.cpp, aunque el diseño apunta a CPU.
- Opciones de despliegue: `llama-server` con `--jinja` y contexto de 4096 (`llama-server -m Electra-Atom-Q8_0.gguf --jinja -c 4096`), o cualquier runtime compatible con GGUF (llama.cpp, Ollama). No se mencionan vLLM ni TGI.
- Latencia y throughput: 35–100+ tokens por segundo en CPU según el autor; no se aportan mediciones detalladas por hardware ni latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electra-Atom (este) | 268M | No disponible (ejemplo con 4096) | Asistente Linux, tool calling, Voice OS | Gemma | GGUF Q8_0 en Hugging Face |
| google/functiongemma-270m-it (modelo base) | 270M | No disponible | Llamadas a funciones | Gemma | Pesos originales en Hugging Face |
| Gemma 3 pequeños (p. ej. 1B) | ~1B | No disponible en esta ficha | Texto general y multimodal en algunas variantes | Gemma | Pesos en Hugging Face y cuantizaciones GGUF de terceros |

La comparación con alternativas de la misma categoría (asistentes de tool calling por debajo de 1B) no está respaldada por datos de benchmark públicos en la información disponible; las diferencias se limitan a tamaño, formato y especialización declarada.

## Limitaciones y advertencias

- Tamaño muy reducido: con 270M de parámetros, el conocimiento del mundo es limitado y el razonamiento complejo es débil; el propio autor lo mitiga enrutando consultas fácticas a `web_search`.
- Riesgo de alucinación en preguntas fuera de su dominio o cuando el enrutamiento a búsqueda web falla.
- Idiomas soportados no declarados; la model card está en inglés y los ejemplos son en inglés, por lo que el rendimiento en castellano no está garantizado ni documentado.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen condiciones de uso aceptable y obligaciones de atribución; conviene revisarlas antes de uso en producción.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación ni informes independientes de calidad.
- Afirmaciones del autor sin verificación externa: "cero falsos positivos" en tareas locales, "anti-bleed" y 35–100+ tok/s en CPU no están respaldados por benchmarks publicados.
- Dependencia de herramientas externas: las capacidades de voz (`say`) y visión (`analyze_image`) requieren el gateway y el entorno de AI-OS; el modelo por sí solo no procesa audio ni imágenes.
- Uso de comandos de shell: al poder ejecutar `run_command`, debe aislarse en un entorno controlado (contenedor, usuario sin privilegios, sandbox) para evitar efectos no deseados en el sistema.
- No se documenta el contexto máximo real del modelo base; el ejemplo usa `-c 4096`, pero no se garantiza que el modelo haya sido entrenado para esa longitud.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/raymerjacque/Electra-Atom-GGUF
- Modelo base: `google/functiongemma-270m-it` (https://huggingface.co/google/functiongemma-270m-it)
- Proyecto MakuluLinux: https://www.makululinux.com
- Licencia Gemma: https://ai.google.dev/gemma/terms
