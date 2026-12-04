# tencent/WeMM-Video-2B-FP8

## Resumen

WeMM-Video-2B-FP8 es la variante cuantizada en FP8 del modelo multimodal WeMM-Video-2B, desarrollado por Tencent. Se trata de un modelo bilingue chino-ingles disenado para la comprension y el razonamiento conjunto de audio y video: acepta texto, imagenes, audio y video, y genera respuestas de texto. Resuelve el problema de tener que combinar por separado un modelo de vision, otro de audio y otro de lenguaje, integrando codificadores de vision y audio que proyectan sus representaciones como tokens dentro de un unico modelo de lenguaje.

La relevancia de esta variante concreta reside en su eficiencia: los pesos ocupan 4,84 GiB gracias a la cuantizacion E4M3FN FP8 en bloques de 128x128, lo que permite desplegarlo en una sola GPU de gama profesional (la model card cita validacion en una NVIDIA L20) manteniendo las capacidades del modelo original. El modelo completo cuenta con 3.283.624.264 parametros segun los safetensors publicados y fue preentrenado con aproximadamente 1,2 billones de tokens multimodales.

La licencia Apache 2.0 y el soporte nativo en Transformers y vLLM (con un parche especifico) lo hacen apto para uso comercial e investigacion aplicada en escenarios de analisis de video con banda sonora, transcripcion y razonamiento audiovisual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de vision y audio independientes que alimentan tokens al modelo de lenguaje (tag `qwen3_5`) |
| Parametros totales | 3.283.624.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio vLLM indicada; no se especifica el maximo arquitectonico |
| Tipos de cuantizacion | FP8 E4M3FN en bloques 128x128 con escalado dinamico de activaciones por token en grupos de 128; codificadores y tensores protegidos en precision original |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante cuantizada FP8 Block128) |

## Arquitectura y entrenamiento

WeMM-Video sigue una arquitectura multimodal clasica de tres componentes: un codificador de vision y un codificador de audio que transforman los medios en tokens, y un modelo de lenguaje que los procesa junto al texto. Los fotogramas de video llevan marcas de tiempo, lo que permite razonar sobre la secuencia temporal de los eventos. El modelo base pertenece a la familia de arquitecturas etiquetada como `qwen3_5` en el Hub, con codigo personalizado (`trust_remote_code`).

El entrenamiento consta de un preentrenamiento con aproximadamente 1,2 billones de tokens multimodales, seguido de un post-entrenamiento con varias tecnicas: OPD multi-profesor (destilacion desde multiples modelos docentes), MrDPO anti-repeticion (una variante de DPO orientada a reducir repeticiones en las respuestas) y aprendizaje por refuerzo con especialistas. En la version FP8, solo se cuantizan los pesos lineales seleccionados del modelo de lenguaje; los codificadores de medios y los tensores protegidos conservan su precision original, lo que preserva la calidad de la representacion audiovisual.

## Capacidades

- Comprension audiovisual conjunta: combina fotogramas de video con la banda sonora original para describir eventos y razonar sobre lo que se ve y se oye.
- Transcripcion de voz: transcribe el habla contenida en el audio o en la pista sonora de un video.
- Entrada de video silencioso, audio independiente, imagenes y texto.
- Generacion de respuestas en chino e ingles.
- Modo de razonamiento configurable mediante `enable_thinking` en la plantilla de chat.
- Procesamiento de multiples elementos multimedia por prompt (la receta de vLLM limita por defecto a 4 imagenes, 2 videos y 2 audios).
- Integracion con tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de reuniones y videoconferencias: el modelo puede recibir el video con su pista de audio, transcribir las intervenciones y responder preguntas sobre lo discutido, combinando la informacion visual (quien habla, que se muestra en pantalla) con la sonora.
- Moderacion de contenido audiovisual: al procesar video y audio de forma conjunta, permite detectar y describir situaciones que solo son evidentes al cruzar ambas modalidades, con contexto de hasta 8192 tokens en el servidor vLLM.
- Accesibilidad: generacion de descripciones de videos para personas con discapacidad auditiva o visual, ya que el modelo describe eventos y transcribe el habla en una sola pasada.
- Indexacion y busqueda semantica de archivos multimedia: extraccion de descripciones textuales de clips de video y audio que luego se indexan en un motor de busqueda; el bajo consumo de VRAM de la version FP8 facilita el procesamiento por lotes en una sola GPU.
- Analisis de contenido en redes sociales y medios: resumen automatico de clips cortos en chino o ingles, con marcas de tiempo de los fotogramas para localizar momentos concretos.
- Asistencia en investigacion audiovisual: anotacion semiautomatica de corpus de video con preguntas guiadas sobre lo que ocurre en pantalla y en la banda sonora.
- Prototipado rapido en entornos con recursos limitados: gracias a sus 4,84 GiB de pesos, cabe en GPUs profesionales de una sola unidad (validado en NVIDIA L20) y permite iterar sobre pipelines multimodales sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 4,84 GiB; con activaciones, cache KV y procesamiento de medios, se recomienda un minimo de 16-24 GB de VRAM para inferencia comoda. Cifra exacta de pico: no disponible.
- GPU recomendadas: NVIDIA L20 (validada oficialmente con Transformers 5.2.0 y PyTorch 2.10.0+cu129); para vLLM se requiere una GPU con soporte FP8 (familia Ada Lovelace o Hopper en adelante).
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la informacion disponible; el requisito de soporte FP8 para vLLM limita las opciones a modelos recientes.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; vLLM 0.18.0 con el parche de runtime de WeMM; se ofrecen perfiles de dependencias e imagenes Docker en la guia de serving del repositorio. Soporte de llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponibles. La receta de vLLM usa `--max-model-len 8192`, `--no-enable-prefix-caching` y cache de estado Mamba en float32; el procesamiento de video se limita por defecto a 2 fps, entre 4 y 16 fotogramas y 262144 pixeles totales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, la familia WeMM-Video incluye el modelo base sin cuantizar (tencent/WeMM-Video-2B), del que esta variante FP8 es una version comprimida con las mismas capacidades y menor huella de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente con datos en chino e ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; las descripciones de audio o video pueden contener detalles no presentes en el material original, por lo que conviene verificar en produccion.
- Limitaciones de contexto: la configuracion de servicio indicada limita la ventana a 8192 tokens; videos largos requeriran muestreo de fotogramas (la receta por defecto usa entre 4 y 16 fotogramas a 2 fps).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar ese codigo antes de desplegarlo.
- Dependencia de un parche de vLLM: el despliegue en produccion con vLLM exige la version 0.18.0 parcheada y una GPU con soporte FP8; versiones distintas pueden no funcionar.
- La cuantizacion FP8 puede introducir pequenas degradaciones de calidad frente al modelo base en tareas de precision; no se han publicado metricas que cuantifiquen esa diferencia.
- El modelo solo genera texto; no produce audio ni video.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-2B-FP8
- Modelo base: https://huggingface.co/tencent/WeMM-Video-2B
- Coleccion WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guia de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalacion del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
