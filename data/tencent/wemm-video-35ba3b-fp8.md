# tencent/WeMM-Video-35BA3B-FP8

## Resumen

WeMM-Video-35B-A3B es una familia de modelos multimodales bilingüe chino-inglés desarrollada por Tencent, orientada a la comprensión y el razonamiento conjunto de audio y vídeo. El modelo acepta texto, imágenes, audio y vídeo como entradas, y genera respuestas en texto. Esta ficha concreta corresponde a la variante cuantizada en FP8 (bloques de 128×128) del checkpoint base WeMM-Video-35B-A3B, publicada en Hugging Face bajo licencia Apache 2.0.

La arquitectura es un transformer de tipo Mixture-of-Experts (MoE) con 36.177.564.536 parámetros totales (aproximadamente 35B), de los que solo una fracción se activa por token (A3B sugiere ~3B activos). Combina codificadores de visión y audio independientes que convierten los medios en tokens, los cuales se procesan junto al texto por el modelo de lenguaje. Los fotogramas de vídeo incorporan marcas temporales, lo que permite alinear lo visto y lo oído en el tiempo.

Es relevante ahora porque cubre una modalidad poco frecuente en modelos abiertos: comprensión audiovisual conjunta (no solo vídeo silencioso), con transcripción de habla, descripción de eventos y razonamiento sobre lo percibido. La variante FP8 reduce el peso en disco a unos 36,09 GiB y facilita el despliegue en GPUs con soporte FP8, manteniendo la precisión de los codificadores de medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificadores de visión y audio separados |
| Parametros totales | 36.177.564.536 (~35B) |
| Parametros activos | ~3B (denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN en bloques 128×128 con escalado dinámico de activaciones por token (grupos de 128); codificadores de medios y tensores protegidos en precisión original |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36,09 GiB de ficheros de pesos) |

## Arquitectura y entrenamiento

El modelo sigue un diseño multimodal en el que codificadores de visión y audio transforman los medios de entrada en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo llevan marcas temporales, lo que permite razonar sobre la secuencia audiovisual de forma alineada en el tiempo. La variante FP8 cuantiza selectivamente los pesos lineales del modelo de lenguaje (incluidos los expertos enrutados) a E4M3FN en bloques de 128×128, con escalado dinámico de activaciones por token en grupos de 128; los codificadores de medios y ciertos tensores protegidos conservan su precisión original.

Según la model card, la familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y después se sometió a un post-entrenamiento con multi-teacher OPD, MrDPO (anti-repetición) y aprendizaje por refuerzo especializado. La model card no detalla la composición exacta del dataset ni la proporción de cada modalidad. El checkpoint FP8 pasó validación de carga completa y generación en una NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129, cubriendo texto, imagen, audio, fotogramas de vídeo y vídeo con banda sonora.

## Capacidades

- Comprensión audiovisual conjunta: combina fotogramas de vídeo con la banda sonora original para describir eventos, transcribir habla y razonar sobre lo visto y lo oído.
- Vídeo silencioso: procesa secuencias de fotogramas con marcas temporales sin necesidad de audio.
- Audio independiente: acepta audio suelto (por ejemplo, para transcripción o análisis de habla).
- Imagen: descripción y comprensión de imágenes estáticas.
- Texto: generación y razonamiento puramente textuales.
- Bilingüe chino-inglés: respuestas en cualquiera de los dos idiomas.
- Modo de pensamiento opcional: el procesador admite el parámetro `enable_thinking` para activar o desactivar el razonamiento extendido (etiquetas think).
- Salida multimodal a texto: el modelo genera respuestas en texto, no genera medios.
- Compatibilidad con tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Transcripción y análisis de reuniones en vídeo: el modelo puede recibir el vídeo con su pista de audio y generar una transcripción del habla junto con un resumen de lo que ocurre visualmente, gracias a la combinación de codificador de audio y marcas temporales en los fotogramas.
- Moderación de contenido audiovisual: analizar clips con sonido para detectar lenguaje inapropiado en el habla y contenido visual relevante en una sola pasada, aprovechando la comprensión conjunta de ambas modalidades.
- Accesibilidad: generar descripciones de vídeos con audio para personas con discapacidad auditiva o visual, combinando la descripción de escenas y la transcripción de diálogos.
- Indexación y búsqueda semántica de archivos multimedia: extraer descripciones textuales de vídeos, audios e imágenes para alimentar un motor de búsqueda o un sistema RAG, con respuestas en chino o inglés según el catálogo.
- Análisis de clases o webinars grabados: procesar la grabación completa (voz del ponente y diapositivas visibles) para producir apuntes estructurados o preguntas de evaluación.
- Asistencia en investigación de campo: describir y anotar grabaciones de audio y vídeo en inglés o chino, por ejemplo entrevistas o material etnográfico, con razonamiento sobre lo observado y escuchado.
- Atención al cliente con vídeo: gestionar consultas en las que el usuario adjunta un clip mostrando un problema (por ejemplo, un defecto de producto) y explicando el problema por voz, para clasificar y responder la incidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un MoE de ~35B en FP8, los pesos ocupan aproximadamente 36 GiB; se necesita una GPU con al menos 40-48 GB de VRAM para cargar el checkpoint completo en FP8, más memoria adicional para caché KV y procesamiento de medios.
- GPU recomendadas: NVIDIA L20 (validada por el autor), GPUs con soporte FP8 como H100, H200, L40S o A100 (con matices de soporte FP8 según generación). El autor indica explícitamente "una GPU con soporte FP8".
- ¿Cabe en consumer GPU? No de forma completa en GPUs de 24 GB (RTX 4090); requeriría cuantizaciones adicionales no publicadas en esta ficha.
- Opciones de despliegue: vLLM 0.18.0 con el parche de runtime de WeMM (recomendado por el autor), y Transformers 5.2.0 con PyTorch 2.10.0+cu129 mediante `AutoModelForImageTextToText` y `trust_remote_code=True`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-35B-A3B (FP8) | ~35B totales, ~3B activos (MoE) | no disponible | Texto, imagen, audio, vídeo (con y sin sonido) | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos directamente comparables; por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede describir eventos o transcribir habla de forma incorrecta, especialmente con audio de baja calidad o vídeos largos; no se han publicado tasas de error.
- Longitud de contexto: no documentada en la información disponible, lo que dificulta planificar el procesamiento de vídeos largos.
- Requisitos de infraestructura: el despliegue en vLLM exige una versión parcheada específica (0.18.0) y una GPU con soporte FP8; la carga en Transformers requiere `trust_remote_code=True` y ajustes manuales de `modules_to_not_convert`, lo que añade complejidad operativa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de los codificadores de medios incluidos, así como las dependencias del runtime parcheado.
- Cuantización FP8: aunque los codificadores de medios conservan su precisión, la cuantización del modelo de lenguaje puede introducir degradaciones menores frente al checkpoint bf16 original; no se han publicado métricas comparativas.
- Datos de entrenamiento: la composición del dataset de 1,2 billones de tokens no está detallada, por lo que no se puede evaluar el sesgo de dominio ni la cobertura lingüística más allá de en/zh.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-35BA3B-FP8
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
