# tencent/WeMM-Video-2B

## Resumen

WeMM-Video-2B es el checkpoint denso de 2B parámetros de la familia WeMM-Video, desarrollada por Tencent. Se trata de un modelo multimodal bilingüe chino-inglés orientado a la comprensión y el razonamiento conjunto de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas en texto. Resuelve el problema de unificar el entendimiento audiovisual (transcripción de voz, descripción de eventos en pantalla y razonamiento sobre lo que se ve y se oye) en un único modelo de tamaño contenido.

El modelo emplea una arquitectura en la que codificadores de visión y audio independientes convierten los medios en tokens que el modelo de lenguaje procesa junto al texto; los fotogramas de vídeo llevan marcas de tiempo. La familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y se postentrenó con técnicas de multi-teacher OPD, MrDPO anti-repetición y aprendizaje por refuerzo especializado.

Su relevancia actual radica en que ofrece capacidades audiovisuales con licencia Apache 2.0 y un tamaño que lo hace desplegable en hardware modesto, con variantes cuantizadas oficiales (FP8, AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16) y soporte de vLLM mediante un parche de runtime específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de visión y audio separados que alimentan tokens al modelo de lenguaje (base qwen3_5) |
| Parametros totales | 3.283.624.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16 (original), FP8 Block128, AWQ W4A16, GGUF Q4_K_M, NVFP4 W4A16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes GGUF y cuantizadas |

## Arquitectura y entrenamiento

WeMM-Video-2B es un modelo denso de 3.283 millones de parámetros construido sobre una base `qwen3_5` (según los tags del repositorio). La arquitectura combina codificadores de visión y audio independientes que transforman los medios de entrada en tokens; estos tokens se procesan junto al texto dentro del modelo de lenguaje. Los fotogramas de vídeo incorporan marcas de tiempo, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El procesamiento de vídeo admite control explícito de FPS, número mínimo y máximo de fotogramas y píxeles totales.

El preentrenamiento se realizó sobre aproximadamente 1,2 billones de tokens multimodales. El postentrenamiento incluyó multi-teacher OPD (destilación desde múltiples profesores), MrDPO anti-repetición (para mitigar bucles degenerados) y aprendizaje por refuerzo con especialistas. El modelo expone dos modos de chat: instructivo por defecto (respuesta directa) y modo razonamiento (`thinking`), seleccionable mediante el parámetro `enable_thinking` en la plantilla de chat.

## Capacidades

- Comprensión audiovisual conjunta: describe eventos en pantalla y resume o transcribe el audio original del vídeo.
- Transcripción de voz (speech) en inglés y chino.
- Descripción y razonamiento sobre imágenes estáticas.
- Procesamiento de vídeo silencioso, audio independiente y texto puro.
- Razonamiento aritmético y de sentido común sobre texto (el ejemplo de la model card resuelve un cálculo de horarios).
- Modo de razonamiento explícito (`enable_thinking=True`) además del modo instructivo directo.
- Respuestas en chino o inglés.
- Entrada multimodal con marcas de tiempo en los fotogramas de vídeo.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes multi-paso en la información disponible.

## Casos de uso

- Moderación y análisis de contenido audiovisual: el modelo puede procesar fotogramas con marcas de tiempo junto a la pista de audio para detectar y describir eventos concretos en un clip, adecuado por su capacidad de combinar lo visto y lo oído.
- Generación de subtítulos y transcripciones: transcribe la voz de una grabación y la alinea con la descripción visual, útil para accesibilidad y para indexar archivos de vídeo.
- Indexación y búsqueda semántica de archivos multimedia: al generar descripciones textuales de vídeo y audio, permite construir metadatos buscables sobre grandes videotecas.
- Asistencia en reuniones y actas: con capacidad de razonamiento sobre texto y audio, puede resumir el contenido hablado de una grabación y responder preguntas sobre ella.
- Análisis de vídeo de vigilancia o monitorización: descripción automática de escenas y eventos a partir de fotogramas, con control de FPS y número de frames para ajustar coste y latencia.
- Descripción de imágenes para usuarios con discapacidad visual: el modelo acepta imágenes sueltas y genera descripciones en inglés o chino.
- Enseñanza de idiomas y análisis de material audiovisual: combina transcripción de habla con descripción de escena para generar material didáctico bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso de los archivos BF16: 6,12 GiB (repositorio de 6,6 GB), por lo que la inferencia en BF16 requiere al menos ~7 GB solo para pesos, más memoria para entradas multimedia y caché de generación.
- La variante GGUF Q4_K_M reduce sustancialmente el requisito de VRAM y permite despliegue en GPUs de consumo, aunque no se especifican cifras exactas en la información disponible.
- Variantes cuantizadas oficiales: FP8 Block128, AWQ W4A16 y NVFP4 W4A16, orientadas a reducir memoria y acelerar inferencia en GPUs compatibles.
- Despliegue con vLLM: requiere un parche de runtime específico de WeMM (patched vLLM 0.18.0 para el comando de ejemplo; también se cubre patched vLLM 0.31.0 para BF16).
- Despliegue con Transformers: `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`, `dtype=torch.bfloat16` y `device_map="auto"`.
- Opciones de despliegue documentadas: Transformers y vLLM. No se documentan Ollama, llama.cpp ni TGI en la información disponible, aunque la existencia de GGUF sugiere compatibilidad con runtimes basados en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Video-2B | 3.283.624.264 | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas, incluido el castellano.
- Riesgo de repetición degenerada en generación: el postentrenamiento incluye MrDPO anti-repetición, lo que indica que el problema se ha abordado pero no necesariamente eliminado.
- Riesgo de alucinación inherente a los modelos de lenguaje y a la descripción de contenido audiovisual; las descripciones de escenas y transcripciones deben validarse en producción.
- El despliegue con vLLM requiere un parche de runtime específico, lo que añade complejidad operativa y dependencia de versiones concretas (0.18.0 o 0.31.0).
- Requiere `trust_remote_code=True` para cargar el modelo y el procesador, lo que implica ejecutar código del repositorio.
- El contexto máximo no está documentado en la información disponible; el ejemplo de servicio limita a 8192 tokens, por lo que no debe asumirse una ventana mayor.
- No se documenta soporte de tool calling ni de flujos de agentes, lo que limita su uso en pipelines que dependan de function calling.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los términos de los codificadores y de la base subyacente antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-2B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Variante FP8 Block128: https://huggingface.co/tencent/WeMM-Video-2B-FP8
- Variante AWQ W4A16: https://huggingface.co/tencent/WeMM-Video-2B-AWQ
- Variante GGUF Q4_K_M: https://huggingface.co/tencent/WeMM-Video-2B-GGUF
- Variante NVFP4 W4A16: https://huggingface.co/tencent/WeMM-Video-2B-NVFP4
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
