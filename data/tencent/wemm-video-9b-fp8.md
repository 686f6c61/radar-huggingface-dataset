# tencent/WeMM-Video-9B-FP8

## Resumen
WeMM-Video-9B-FP8 es la variante cuantizada en FP8 del modelo multimodal WeMM-Video-9B, desarrollado por Tencent (equipo WeChat Vision) para la comprensión y el razonamiento conjuntos de audio y vídeo. Acepta texto, imágenes, audio y vídeo (incluido vídeo con su pista de sonido original) y genera respuestas en chino o inglés. El repositorio contiene únicamente los pesos en precisión FP8, pensados para servir el modelo con vLLM parcheado sobre GPUs con soporte de FP8.

La arquitectura se apoya en un modelo de lenguaje de la familia Qwen (etiqueta `qwen3_5` en el Hub) al que se añaden codificadores de visión y de audio que convierten los medios en tokens procesados junto al texto. Los fotogramas de vídeo llevan marcas temporales, lo que permite razonar sobre la secuencia audiovisual. El modelo base se preentrenó con aproximadamente 1,2 billones de tokens multimodales y se postentrenó con técnicas de destilación multi-profesor (OPD), DPO anti-repetición (MrDPO) y aprendizaje por refuerzo especializado.

La relevancia de esta ficha radica en que la variante FP8 reduce el peso de los ficheros a unos 13,10 GiB, lo que permite desplegar un modelo audiovisual de casi 10.500 millones de parámetros en una sola GPU profesional moderna. Está publicada bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye con un manifiesto de cuantización que documenta el alcance exacto de la compresión.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificadores de visión y audio + modelo de lenguaje (etiqueta `qwen3_5`) |
| Parametros totales | 10.488.603.384 (10,49 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 8192` |
| Tipos de cuantizacion | FP8 E4M3FN en bloques 128 × 128 con escalado dinámico de activaciones por token en grupos de 128; codificadores de medios y tensores protegidos en precisión original |
| Idiomas soportados | inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13,10 GiB de ficheros de pesos; repositorio de 14,1 GB) |

## Arquitectura y entrenamiento
WeMM-Video combina dos torres de codificación, una de visión y otra de audio, que transforman los medios en tokens que el modelo de lenguaje procesa junto al texto. Los fotogramas de vídeo incorporan marcas temporales, lo que permite al modelo alinear lo que se ve con lo que se oye en la banda sonora. La familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y después se sometió a un postentrenamiento con destilación multi-profesor (OPD), DPO anti-repetición (MrDPO) y aprendizaje por refuerzo con especialistas, orientado a mejorar el razonamiento audiovisual y a reducir la repetición en las respuestas.

Esta variante FP8 cuantiza únicamente determinados pesos lineales del modelo de lenguaje con el formato E4M3FN en bloques de 128 × 128 y escalado dinámico de activaciones por token en grupos de 128. Los codificadores de medios y los tensores protegidos del modelo de lenguaje conservan su precisión original, de modo que la pérdida de calidad se concentra en las capas menos sensibles. El checkpoint se validó con Transformers 5.2.0 y PyTorch 2.10.0+cu129 sobre una única NVIDIA L20, cubriendo generación con texto, imagen, audio, fotogramas de vídeo y vídeo con banda sonora. El modelo expone un modo de pensamiento controlable mediante el parámetro `enable_thinking` del procesador.

## Capacidades
- Comprensión audiovisual conjunta: describir eventos combinando lo que se ve en el vídeo y lo que se escucha en su banda sonora.
- Transcripción de voz presente en el audio o en la pista de sonido de un vídeo.
- Razonamiento sobre lo visto y lo oído, con respuestas en inglés o chino.
- Entrada de vídeo silencioso, audio independiente, imágenes y texto.
- Procesamiento de fotogramas de vídeo con marcas temporales para razonamiento temporal.
- Modo de pensamiento (thinking) activable o desactivable mediante `enable_thinking`.
- Generación de texto a partir de cualquiera de las modalidades de entrada.
- Servicio mediante API compatible con vLLM, con soporte de contenido multimedia en línea en la petición.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Moderación y análisis de vídeo con audio: el modelo puede revisar clips y describir tanto el contenido visual como el habla, lo que resulta útil para clasificar o etiquetar grandes volúmenes de vídeo de plataformas.
- Generación de subtítulos y transcripciones: al aceptar vídeo con banda sonora (`video_audio`), permite transcribir el habla y alinearla con lo que ocurre en pantalla, apto para accesibilidad y archivo.
- Búsqueda semántica sobre archivos audiovisuales: las descripciones y transcripciones generadas pueden indexarse para recuperación posterior, aprovechando que el modelo entiende tanto imagen como sonido.
- Asistencia en accesibilidad: descripción de escenas y sonidos para personas con discapacidad visual o auditiva, combinando la descripción visual con la transcripción del audio.
- Análisis de reuniones y clases grabadas: procesar el vídeo de una sesión para extraer un resumen de lo expuesto y de lo mostrado en pantalla, con respuestas en inglés o chino.
- Enriquecimiento de catálogos multimedia: generar metadatos descriptivos de clips, imágenes y audios para bibliotecas de contenido, con despliegue en una sola GPU gracias al formato FP8.
- Asistentes conversacionales con entrada multimedia: integración en un servicio vLLM que reciba imágenes, audio o vídeo del usuario y devuelva respuestas textuales, con el modo de pensamiento activable según la tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos FP8 ocupan 13,10 GiB; con overhead de activaciones, caché KV y codificadores de medios en su precisión original, se recomienda al menos 24 GB de VRAM y, para contextos largos o varios medios por petición, 40-48 GB.
- GPU recomendadas: NVIDIA L20 (validada por el autor), A100, H100 y GPUs con soporte de FP8 (familia Ada/Hopper en adelante). El ejemplo de servicio de vLLM está pensado para una GPU con soporte de FP8.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo RTX 4090) para contextos moderados; en 16 GB no es viable con los pesos FP8 más overhead.
- Opciones de despliegue: Transformers 5.2.0 con PyTorch 2.10.0+cu129 (carga directa con `AutoModelForImageTextToText` y `trust_remote_code=True`); vLLM 0.18.0 parcheado con el runtime de WeMM; se documentan perfiles de dependencias e imágenes Docker en la guía de servicio. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada. El ejemplo de servicio de vLLM limita el vídeo a 2 fps, entre 4 y 16 fotogramas y 262.144 píxeles totales, y permite hasta 4 imágenes, 2 vídeos y 2 audios por prompt.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-9B-FP8 | 10,49 mil millones | no disponible (ejemplo a 8192) | texto, imagen, audio, vídeo con audio | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| WeMM-Video-9B (base) | 10,49 mil millones | no disponible | texto, imagen, audio, vídeo con audio | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias
- Idiomas: solo inglés y chino; no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede describir eventos o transcribir audio de forma incorrecta, especialmente con audio ruidoso o vídeo de baja calidad.
- La cuantización FP8 puede introducir una pérdida de precisión respecto al modelo base en tareas sensibles; el autor no publica una comparación de calidad entre ambas variantes.
- Longitud de contexto: no se documenta en la model card; el ejemplo de servicio fija 8192 tokens, por lo que vídeos largos requieren muestreo de fotogramas.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del autor y revisar su procedencia.
- El servicio con vLLM exige una versión parcheada (0.18.0) y desactivar la caché de prefijos; no es un despliegue estándar sin ajustes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias del runtime parcheado y de los codificadores de medios.
- Sesgos conocidos: no se documentan en la información proporcionada; cabe esperar sesgos derivados de los datos de preentrenamiento web.
- El repositorio tiene un número reducido de descargas y likes, por lo que la validación comunitaria es todavía escasa.

## Enlaces
- Hugging Face: https://huggingface.co/tencent/WeMM-Video-9B-FP8
- Modelo base: https://huggingface.co/tencent/WeMM-Video-9B
- Colección WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
