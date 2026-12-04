# tencent/WeMM-Video-2B-AWQ

## Resumen

WeMM-Video-2B-AWQ es la variante cuantizada en AWQ W4A16 del modelo WeMM-Video-2B, desarrollado por Tencent. Se trata de un modelo multimodal bilingue chino-ingles disenado para la comprension y el razonamiento conjuntos de audio y video. Acepta texto, imagenes, audio y video como entradas, y genera respuestas en texto, lo que lo situa en la categoria de modelos video-text-to-text con capacidad de procesar la banda sonora original del video junto con los fotogramas.

El modelo emplea una arquitectura que combina codificadores de vision y audio independientes que convierten los medios en tokens, los cuales son procesados por el modelo de lenguaje junto con el texto. Los fotogramas de video llevan marcas de tiempo. La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente ajustada mediante multi-teacher OPD, MrDPO anti-repeticion y aprendizaje por refuerzo especializado.

Esta version cuantizada reduce el peso de los ficheros a 4,86 GiB mediante cuantizacion INT4 AWQ con grupo de 128 en las capas feed-forward del modelo de lenguaje, manteniendo las activaciones y los pesos de atencion en BF16. El modelo cuenta con 3.283.624.264 parametros totales y un repositorio de 5,2 GB. Su relevancia actual radica en que permite desplegar un modelo audiovisual multimodal en hardware mas modesto, manteniendo la capacidad de razonamiento sobre video con sonido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de vision y audio independientes alimentando a un modelo de lenguaje (familia qwen3_5) |
| Parametros totales | 3.283.624.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (INT4 grupo 128 en feed-forward del modelo de lenguaje; activaciones y atencion en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

WeMM-Video-2B-AWQ es un modelo multimodal que integra codificadores de vision y audio separados, cuyas salidas se transforman en tokens que el modelo de lenguaje procesa junto con los tokens de texto. Los fotogramas de video incorporan marcas de tiempo, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El modelo base pertenece a la familia qwen3_5 segun los tags del repositorio.

El entrenamiento consta de un preentrenamiento con aproximadamente 1,2 billones de tokens multimodales, seguido de un post-entrenamiento que incluye multi-teacher OPD (on-policy distillation), MrDPO anti-repeticion y aprendizaje por refuerzo especializado. La version AWQ cuantiza unicamente los pesos feed-forward del modelo de lenguaje a INT4 con grupo de 128 en formato compressed-tensors, mientras que las activaciones y los pesos de atencion permanecen en BF16. El cargador descomprime los tensores a BF16 en memoria, por lo que es necesario presupuestar memoria para los pesos descomprimidos.

## Capacidades

- Comprension conjunta de audio y video: combina fotogramas con la banda sonora original para describir eventos, transcribir habla y razonar sobre lo que se ve y se oye.
- Procesamiento de video silencioso, audio independiente, imagenes y texto como entradas individuales.
- Generacion de respuestas en chino e ingles.
- Razonamiento multimodal de varios pasos sobre contenido audiovisual.
- Modo de pensamiento configurable mediante el parametro `enable_thinking` en la plantilla de chat.
- Extraccion de caracteristicas (feature-extraction) segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion y analisis de reuniones: el modelo puede procesar el audio de una reunion y generar transcripciones junto con resumenes de los temas tratados, aprovechando su capacidad de combinar audio y texto en una sola pasada.
- Moderacion de contenido audiovisual: analizar videos con sonido para detectar discursos o escenas inapropiadas, ya que el modelo razona de forma conjunta sobre lo que se ve y lo que se escucha.
- Accesibilidad para personas con discapacidad auditiva: generar descripciones textuales de videos que incluyan tanto la accion visual como el contenido sonoro relevante.
- Indexacion y busqueda semantica de archivos multimedia: extraer descripciones y transcripciones de videos para construir indices de busqueda, gracias a su capacidad de procesar video con banda sonora.
- Analisis de contenido deportivo o de vigilancia: describir eventos en secuencias de video con marcas de tiempo, identificando acciones y sonidos relevantes en cada momento.
- Generacion de subtitulos enriquecidos: producir subtitulos que no solo transcriban el habla sino que describan sonidos no verbales y eventos visuales, en ingles o chino.
- Asistencia en analisis de imagenes medicas o tecnicas: procesar imagenes individuales y generar descripciones o respuestas en texto sobre su contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros de pesos ocupan 4,86 GiB en INT4, pero el cargador de Transformers descomprime a BF16 en memoria, por lo que se debe presupuestar memoria para los pesos descomprimidos (del orden de 6-7 GB solo para pesos, mas overhead de activaciones y KV cache).
- GPU recomendadas: NVIDIA L20 validada por el autor para carga completa y generacion con Transformers 5.2.0 y PyTorch 2.10.0+cu129. Una RTX 4090 (24 GB) deberia ser suficiente para inferencia en BF16 tras la descompresion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y GPUs con 16 GB o mas, aunque no se confirma explicitamente en la informacion disponible.
- Opciones de despliegue: vLLM 0.18.0 parcheado con la configuracion compressed-tensors del checkpoint; Transformers con `compressed-tensors==0.13.0`; el autor proporciona guia de serving con perfiles de dependencias e imagenes Docker.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| WeMM-Video-2B-AWQ | 3,28 B | no disponible | texto, imagen, audio, video | apache-2.0 | AWQ W4A16 |
| WeMM-Video-2B | 3,28 B | no disponible | texto, imagen, audio, video | apache-2.0 | BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; cabe esperar sesgos derivados de los datos de preentrenamiento multimodales.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el post-entrenamiento incluye MrDPO anti-repeticion, pero no se documentan tasas de alucinacion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino como idiomas soportados; no se especifica la longitud de contexto.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con las condiciones habituales de atribucion.
- Caveat para produccion: el cargador de Transformers descomprime los pesos a BF16 en memoria, por lo que el ahorro de VRAM respecto al modelo base es menor de lo que sugiere el tamano de los ficheros cuantizados; es necesario presupuestar memoria para los pesos descomprimidos.
- Requiere `compressed-tensors==0.13.0` y, para serving con vLLM, un parche especifico sobre vLLM 0.18.0; no funciona con versiones sin parchear.
- El codigo de carga requiere `trust_remote_code=True`.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-2B-AWQ
- Modelo base: https://huggingface.co/tencent/WeMM-Video-2B
- Coleccion Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Hugging Face Paper: https://huggingface.co/papers/2611.26409
- GitHub: https://github.com/Tencent/WeMM-Video
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Guia de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalacion del parche: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
