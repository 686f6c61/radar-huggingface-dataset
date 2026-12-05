# wenzhouwu/YoungAi-DeepSeek-V4.1-Flash

## Resumen

YoungAi-DeepSeek-V4.1-Flash es una cuantización del modelo DeepSeek-V4.1-Flash publicada por el usuario wenzhouwu como parte del proyecto YoungAi, un asistente personal de IA que se ejecuta íntegramente en local. El modelo original de DeepSeek ocupa unos 510 GB; esta versión lo reduce a 113,6 GB mediante cuantización vectorial, lo que permite ejecutarlo en una única DGX Spark de 128 GB con una ventana de contexto de 1 millón de tokens. El repositorio de Hugging Face contiene pesos en formato GGUF y está pensado para el runtime propio del proyecto, escrito en C99 con kernels CUDA y Metal.

El modelo base es un transformer de tipo mixture-of-experts (MoE) orientado a generación de texto, razonamiento y uso de herramientas, con soporte de inglés y chino. La ficha del repositorio declara 485.283.840 parámetros en los safetensors, un dato que no concuerda con el tamaño del repositorio (115,4 GB) ni con la descripción del modelo original (510 GB), por lo que debe interpretarse con cautela: probablemente refleje solo una parte de los tensores o una capa concreta.

La relevancia actual del proyecto es doble: por un lado, demuestra que un MoE de gran escala puede comprimirse hasta caber en hardware de escritorio con 128 GB de memoria unificada; por otro, integra el modelo en un asistente con herramientas reales (memoria, ficheros, web, Office, vídeo, notificaciones push) que se ejecutan en sandbox sobre la propia máquina. La licencia es MIT tanto para el modelo como para el software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, según tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 485.283.840 según safetensors (dato no coherente con el tamaño del repo; ver limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M), según la model card |
| Tipos de cuantizacion | Cuantización vectorial (vector quantization) en formato GGUF; niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 115,4 GB); safetensors referenciados en metadatos |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |
| Runtime | YoungAi ds4-train (C99 + CUDA / Metal), sin dependencias de terceros |
| Plataformas | linux-aarch64 (DGX Spark), darwin-arm64 (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash es, según los tags del repositorio, un transformer con arquitectura mixture-of-experts. La model card no detalla el número de capas, la dimensión oculta, el número de expertos ni el número de tokens de entrenamiento, por lo que esos datos no están disponibles. Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La contribución técnica de esta publicación es la compresión: el autor reduce el modelo original de 510 GB a 113,6 GB mediante cuantización vectorial, manteniendo el contexto de 1M tokens y permitiendo la inferencia en una sola DGX Spark de 128 GB. El runtime YoungAi está escrito en C99 con kernels CUDA (y Metal en Apple Silicon), se compila con un único Makefile y no enlaza bibliotecas de terceros. El proyecto incluye además un reconocedor de voz propio (moonshine-tiny-zh, 27M parámetros) ejecutado con kernels C + GPU, sin Python ni ONNX, que en la Spark transcribe una locución de 3,4 segundos en 51 ms.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Uso de herramientas (tool calling) mediante un conjunto fijo de funciones expuestas al modelo: memoria (`remember`, `forget`), ficheros (`read_file`, `list_dir`, `search_files`, `write_file`, `edit_file`), ejecución de programas (`run`) y búsqueda web (`web_search`, `visit_page`).
- Razonamiento agéntico de varios pasos: la model card documenta una ejecución real de 16 minutos, 12 rondas y 43 llamadas a herramientas para una sola petición.
- Generación de documentos Office: Markdown a docx, pdf y pptx, y JSON a xlsx con fórmulas calculadas, implementado internamente sin necesidad de Office.
- Generación de vídeo: el modelo escribe una animación HTML y el codificador H.264/AAC propio del proyecto la convierte en mp4, opcionalmente con narración.
- Geolocalización y búsqueda de lugares cercanos (AMap con clave; búsqueda web acotada a la calle sin clave).
- Tareas programadas con seguimiento autónomo (`task_check_in`, `task_done`, `notify`) y notificaciones Web Push al móvil.
- Interacción con el dispositivo del usuario: compartir, copiar, navegar, llamar, abrir URL y apps (Douyin, WeChat, DingTalk, Alipay, Meituan, Ele.me), leer portapapeles y seleccionar ficheros.
- Sistema de habilidades (Agent Skills): una carpeta con `SKILL.md` enseña al modelo a realizar un tipo de tarea, sin scripts.
- Entrada de voz en chino mediante reconocedor local (moonshine-tiny-zh), con audio que no sale de la máquina.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Asistente personal local con memoria persistente: el modelo guarda en texto plano bajo `~/.ds4/assistant/memory/` los datos que el usuario le indica (por ejemplo, su ciudad de residencia) y los recupera en conversaciones posteriores, de modo que los planes de viaje parten de esa información sin enviar nada a la nube.
- Automatización de tareas de oficina: a partir de una tabla CSV, el modelo lee los datos, genera un xlsx con fórmulas calculadas mediante `write_xlsx` y devuelve un fichero que se puede abrir en el móvil; es adecuado porque la generación de Office está implementada internamente y no depende de suites externas.
- Investigación web con informe: ante una petición como "investiga X y redáctalo para un colega", el modelo encadena `web_search` y `visit_page`, lee las fuentes y produce un docx listo para compartir; el contexto de 1M tokens permite mantener varias fuentes abiertas simultáneamente.
- Conversión y manipulación de documentos adjuntos: convierte un Word en PDF dentro del sandbox usando `run` con soffice o pandoc, con la restricción de que el sandbox no tiene red y solo escribe en el workspace, lo que limita el impacto de errores.
- Creación de vídeo corto con narración: el modelo escribe una animación HTML y `make_video` la renderiza y codifica fotograma a fotograma en un mp4 reproducible en cualquier móvil; útil para piezas promocionales de 30 segundos sin herramientas de edición.
- Vigilancia de precios con notificación: el modelo crea una tarea con `task_check_in`, decide por sí mismo cuándo volver a consultar y envía una notificación push cuando se cumple la condición, sin intervención del usuario.
- Asistente de voz en movilidad: con la entrada "mantener para hablar", el usuario dicta una petición (por ejemplo, buscar dónde comer cerca), el modelo localiza, busca lugares y devuelve botones de navegación o de apertura en apps de reparto; la latencia de transcripción en DGX Spark es de 51 ms para 3,4 segundos de audio.
- Despliegue en Apple Silicon para desarrollo y pruebas: el paquete `darwin-arm64` permite ejecutar el mismo asistente en un Mac con memoria unificada, usando kernels Metal, lo que facilita iterar sobre habilidades y prompts antes de desplegar en la Spark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas operativas del asistente: una tarea de búsqueda web completada en 16 minutos con 12 rondas y 43 llamadas a herramientas, y una latencia de transcripción de voz de 51 ms para 3,4 segundos de audio en DGX Spark. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada: 113,6 GB de pesos en formato GGUF, más overhead de contexto; el modelo está diseñado para caber en 128 GB de memoria unificada (DGX Spark).
- GPU recomendadas: NVIDIA DGX Spark (128 GB, linux-aarch64) es el objetivo principal; Apple Silicon con memoria unificada suficiente para 113,6 GB (darwin-arm64) es la plataforma secundaria.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas con menos de 128 GB de memoria; no se documenta una variante de cuantización más agresiva que reduzca el requisito.
- Opciones de despliegue: el runtime propio YoungAi (`ds4-train`, compilado con Makefile, C99 + CUDA/Metal). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la métrica de transcripción de voz citada (51 ms por 3,4 s de audio). El ejemplo de la model card sugiere que una tarea agéntica compleja puede tardar minutos (16 minutos en el caso documentado).
- Almacenamiento: el repositorio ocupa 115,4 GB; se necesita espacio adicional para el workspace, la memoria del asistente y los modelos auxiliares (por ejemplo, moonshine-tiny-zh, 108 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YoungAi-DeepSeek-V4.1-Flash (esta ficha) | 485.283.840 según safetensors (no coherente); base de 510 GB comprimida a 113,6 GB | 1M tokens | MIT | Hugging Face, GGUF, runtime propio | Cuantización vectorial para DGX Spark y Apple Silicon |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | no disponible en la información | 1M tokens (heredado) | no disponible en la información | Repositorio del autor original | Pesos originales de 510 GB; requiere hardware de mayor capacidad |
| moonshine-tiny-zh | 27M | no disponible | no disponible en la información | Hugging Face | Reconocedor de voz auxiliar del proyecto, no comparable en tarea |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base o alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Incoherencia en los metadatos: la cifra de 485.283.840 parámetros de los safetensors no concuerda con un repositorio de 115,4 GB ni con la descripción del modelo base (510 GB); conviene verificar los pesos antes de usarlos en producción.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- El reconocedor de voz integrado es solo para chino y de la gama más pequeña: el artículo citado reporta una tasa de error de caracteres del 29–36 % en conjuntos de prueba difíciles (grabaciones colaborativas, muchos acentos).
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta evaluaciones de fiabilidad factual.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash puede tener condiciones propias que no se detallan en esta ficha; conviene revisar la licencia del modelo original.
- El despliegue está atado al runtime YoungAi: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El sandbox de ejecución (`run`) no tiene red y solo escribe en el workspace, pero permite ejecutar comandos del sistema; requiere revisión de seguridad antes de exponerlo a usuarios no confiables.
- Existe un "modo peligro" con seis herramientas `phone_*` para teléfono en la nube; la model card remite a un descargo de responsabilidad al final, no incluido en la información disponible.
- La cuantización vectorial puede degradar la calidad respecto al modelo original; no se publican evaluaciones comparativas de calidad.
- El contexto de 1M tokens implica un consumo de memoria elevado; el requisito de 128 GB deja poco margen para otras cargas en la misma máquina.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/YoungAi-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio GitHub: https://github.com/fodelf/YoungAi
- Release v0.3.0-rc: https://github.com/fodelf/YoungAi/releases/tag/v0.3.0-rc
- Sitio web y guía de usuario: https://fodelf.github.io/YoungAi/
- Notas técnicas: https://github.com/fodelf/YoungAi/blob/restructure/docs/TECHNICAL.md
- README en chino: https://github.com/fodelf/YoungAi/blob/restructure/README.zh-CN.md
- Reconocedor de voz: https://huggingface.co/moonshine-ai/moonshine-tiny-zh
