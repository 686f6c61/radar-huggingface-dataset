# tencent/WeMM-Video-4B

## Resumen

WeMM-Video-4B es un modelo multimodal denso de 4B (5.611.749.896 parámetros reales según los pesos en safetensors) desarrollado por Tencent dentro de la familia WeMM-Video, orientada a la comprensión y el razonamiento conjunto de audio y vídeo. Acepta texto, imágenes, audio y vídeo como entrada y genera respuestas de texto en chino e inglés. Su propuesta diferencial es el procesamiento combinado de fotogramas de vídeo con la pista de audio original, lo que permite describir eventos, transcribir el habla y razonar sobre lo que se ve y se oye en una misma secuencia.

El modelo se apoya en codificadores de visión y de audio independientes que convierten los medios en tokens que el modelo de lenguaje procesa junto al texto; los fotogramas de vídeo llevan marcas de tiempo. La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente sometida a post-entrenamiento con multi-teacher OPD, MrDPO anti-repetición y aprendizaje por refuerzo especializado. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopción comercial.

Es relevante ahora porque cubre el hueco de modelos audiovisuales ligeros (4B) con variantes cuantizadas listas para producción (FP8, AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16) y soporte de despliegue en vLLM parcheado, además de un modo de razonamiento opcional activable mediante el parámetro `enable_thinking`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de visión y audio separados que alimentan tokens al modelo de lenguaje (familia qwen3_5, según tags) |
| Parámetros totales | 5.611.749.896 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servicio en vLLM usa `--max-model-len 8192`) |
| Tipos de cuantización | BF16, FP8 Block128, AWQ W4A16, GGUF Q4_K_M, NVFP4 W4A16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 10,45 GiB de pesos); variantes GGUF y cuantizadas publicadas por separado |

## Arquitectura y entrenamiento

WeMM-Video-4B emplea una arquitectura multimodal en la que codificadores de visión y de audio transforman los medios en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo incorporan marcas de tiempo, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El checkpoint es denso (no MoE) y se enmarca en la familia qwen3_5 según los tags del repositorio.

El preentrenamiento se realizó sobre aproximadamente 1,2 billones de tokens multimodales. El post-entrenamiento combinó tres fases: multi-teacher OPD, MrDPO anti-repetición (orientado a mitigar bucles y repeticiones en la generación) y aprendizaje por refuerzo especializado. El modelo admite dos modos de chat: modo instruct (por defecto) y modo razonamiento, seleccionable mediante `enable_thinking=True` en `processor.apply_chat_template`. No se detalla en la información disponible la composición exacta del dataset ni el número de tokens de cada fase de post-entrenamiento.

## Capacidades

- Comprensión audiovisual conjunta: describe eventos a partir de fotogramas y pista de audio original, y razona sobre lo que se ve y se oye.
- Transcripción de habla presente en el audio de un vídeo o en una grabación de audio independiente.
- Comprensión de vídeo sin audio (silent video) mediante procesamiento de fotogramas con muestreo configurable (`fps`, `min_frames`, `max_frames`, `total_pixels`).
- Comprensión de imágenes (image-text-to-text).
- Procesamiento de audio independiente (audio-text-to-text).
- Generación de texto y razonamiento matemático básico (el ejemplo de la model card resuelve un problema aritmético de horarios).
- Modo de razonamiento opcional (thinking mode) activable por parámetro, con etiquetas think.
- Bilingüe chino-inglés, tanto en entrada como en salida.
- No se menciona en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Indexación y búsqueda de archivos audiovisuales: el modelo puede generar descripciones y transcripciones de clips con audio para construir metadatos enriquecidos que alimenten un motor de búsqueda semántica sobre vídeo.
- Accesibilidad y subtitulado: transcripción del habla combinada con descripción de la escena visual permite generar subtítulos descriptivos para contenido en chino o inglés.
- Moderación de contenido en vídeo: análisis conjunto de lo que se ve y se oye para detectar contenido inapropiado en plataformas de vídeo, con respuestas en el idioma del operador.
- Análisis de reuniones y videoconferencias: el modelo puede procesar la grabación (fotogramas y audio) para resumir lo tratado y transcribir las intervenciones, gracias a su entrada de vídeo con audio.
- Asistencia en análisis de material de archivo o documental: descripción de escenas históricas o científicas (el ejemplo de la model card usa material del Apolo 11) y resumen del audio asociado.
- Despliegue en entornos con recursos limitados: las variantes GGUF Q4_K_M y AWQ W4A16 permiten ejecutar el modelo en GPUs de consumo o en servidores modestos para tareas de descripción y transcripción.
- Enriquecimiento de pipelines de datos multimodales: generación automática de pares vídeo-texto y audio-texto para entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos BF16: 10,45 GiB de archivos de pesos; el repositorio completo ocupa 11,2 GB. Se recomienda GPU con al menos 16 GB de VRAM para BF16, más memoria para entradas multimedia y caché de generación.
- Variante FP8 Block128: reduce el peso a aproximadamente la mitad respecto a BF16; requiere GPU con soporte FP8 (por ejemplo, H100 o GPUs Ada/Blackwell con FP8 nativo).
- Variante AWQ W4A16: cuantización de 4 bits con activaciones de 16 bits, orientada a GPUs de consumo como RTX 4090, RTX 4080 o RTX 3090.
- Variante GGUF Q4_K_M: apta para llama.cpp y Ollama; puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM o incluso en CPU, con mayor latencia.
- Variante NVFP4 W4A16: pensada para GPUs NVIDIA con soporte NVFP4 (arquitecturas Blackwell).
- Despliegue en producción: vLLM parcheado (versiones 0.18.0 y 0.31.0 según la guía de servicio) con `--trust-remote-code`, `--dtype bfloat16`, `--max-model-len 8192`, `--no-enable-prefix-caching` y `--mamba-ssm-cache-dtype float32`; también se documentan perfiles de dependencias e imágenes Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (multimodales audio-vídeo de ~4B) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de escenas visuales o transcripciones con audio degradado.
- El post-entrenamiento incluye MrDPO anti-repetición, lo que sugiere que las repeticiones en la generación fueron un problema identificado durante el desarrollo; conviene monitorizar este comportamiento en producción.
- El contexto máximo no se especifica en la información disponible; el ejemplo de servicio en vLLM limita `--max-model-len` a 8192, por lo que no debe asumirse una ventana mayor sin verificación.
- Requiere `trust_remote_code=True` y un parche de runtime específico de WeMM para vLLM, lo que añade complejidad de despliegue y dependencia de código personalizado.
- El muestreo de vídeo es configurable (`fps`, `min_frames`, `max_frames`, `total_pixels`); una configuración inadecuada puede degradar la comprensión temporal o aumentar el coste computacional.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los codificadores de visión y audio subyacentes, no detalladas en la información disponible.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines de automatización complejos.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-4B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Variante FP8 Block128: https://huggingface.co/tencent/WeMM-Video-4B-FP8
- Variante AWQ W4A16: https://huggingface.co/tencent/WeMM-Video-4B-AWQ
- Variante GGUF Q4_K_M: https://huggingface.co/tencent/WeMM-Video-4B-GGUF
- Variante NVFP4 W4A16: https://huggingface.co/tencent/WeMM-Video-4B-NVFP4
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
