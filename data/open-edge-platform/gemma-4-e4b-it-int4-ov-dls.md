# open-edge-platform/gemma-4-e4b-it-int4-ov-dls

## Resumen

Gemma-4-E4B-it INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje gemma-4-E4B-it de Google, empaquetada por open-edge-platform (Intel) como representacion intermedia (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El objetivo es ejecutar inferencia multimodal directamente sobre CPU y GPU Intel sin pasos adicionales de exportacion ni cuantizacion local. El modelo base es la variante "edge" de la familia Gemma 4, orientada a estaciones de trabajo de borde con razonamiento visual ampliado.

El caso de uso principal documentado es la descripcion en lenguaje natural de video de camaras de trafico en entornos de ciudad inteligente: dado un flujo de video y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. Se integra con OpenVINO GenAI y con Intel DLStreamer, permitiendo superponer las descripciones sobre los fotogramas procesados.

La relevancia actual radica en la disponibilidad de un VLM de Google en formato listo para produccion sobre hardware Intel de borde, con licencia MIT para el empaquetado y soporte de inferencia en CPU y GPU (NPU no soportado). El repositorio tiene un tamano declarado de 0.0 GB y 44 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (Gemma 4 edge); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); precision unica soportada |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (empaquetado); licencia del modelo base no especificada en la informacion disponible |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer y detokenizer OpenVINO; tamano del IR 6.09 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base gemma-4-E4B-it (numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia de fusion vision-lenguaje). Se sabe que es un modelo vision-lenguaje de Google de la familia Gemma 4, en su variante "edge" con contexto multimodal ampliado y razonamiento visual profundo, disenada para estaciones de trabajo de borde. El pipeline declarado es image-text-to-text y la tarea documentada es la descripcion libre de video mediante prompt en lenguaje natural.

El proceso de empaquetado si esta documentado: los pesos se comprimen a INT4 con NNCF y se distribuyen como IR de OpenVINO, de modo que el usuario descarga y ejecuta directamente con OpenVINO GenAI sin exportar ni cuantizar localmente. El script de descarga re-convierte el tokenizer y detokenizer OpenVINO si la version incluida es mas reciente que el runtime activo, ya que de lo contrario el elemento gvagenai de DLStreamer falla al cargar el tokenizer; los ficheros originales se conservan en original_tokenizer/. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes y fotogramas de video (image-text-to-text).
- Descripcion de video en lenguaje natural: vehiculos, peatones, flujo de trafico y actividad en escenas urbanas.
- Razonamiento visual multimodal segun la descripcion del modelo base (razonamiento visual profundo para trabajo de borde).
- Procesamiento de video por muestreo de fotogramas (el ejemplo usa FRAME_STRIDE = 15) con generacion periodica de subtitulos.
- Integracion con OpenVINO GenAI (VLMPipeline) y con Intel DLStreamer para pipelines de video.
- Soporte de prompt en lenguaje natural libre para consultas visuales.
- Capacidades de tool calling, function calling, agentes multi-paso, audio y modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo language de la model card.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera descripciones en tiempo real de intersecciones y rotondas, adecuado por su formato INT4 que permite ejecucion en CPU/GPU Intel sin GPU dedicada de datacenter.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en escena callejera, integrable en pipelines DLStreamer que ya procesan el flujo de video y superponen los subtitulos.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra mediante generacion periodica de texto sobre el video.
- Asistencia a operadores: pregunta-respuesta visual conversacional sobre feeds de camara en directo, usando el prompt en lenguaje natural para consultar el estado de la escena.
- Procesamiento de video en el borde: despliegue en estaciones de trabajo de borde con OpenVINO GenAI, sin necesidad de exportar ni cuantizar el modelo, reduciendo el tiempo de puesta en marcha.
- Anotacion y enriquecimiento de archivos de video: generacion de subtitulos descriptivos superpuestos sobre fotogramas para revision posterior o auditoria.
- Prototipado de pipelines VLM: el ejemplo incluido (openvino_sample.py) sirve como base para integrar el modelo en aplicaciones OpenCV propias con seleccion de dispositivo GPU o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware soportado: CPU y GPU unicamente; NPU no soportado.
- VRAM estimada: no disponible de forma explicita; el IR INT4 ocupa 6.09 GB en disco, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y cache.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo usa DEVICE = "GPU" con CACHE_DIR para cache de compilacion.
- Ejecucion en GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline) e Intel DLStreamer (elemento gvagenai).
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de ejemplo y el stack de runtime OpenVINO (la validacion previa uso el stack de desarrollo RC1).
- Latencia y throughput: no disponibles; el ejemplo limita la generacion a max_new_tokens = 40 por fotograma procesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it INT4 (OpenVINO, este) | no disponible | no disponible | OpenVINO IR INT4 | MIT (empaquetado) | Optimizado para CPU/GPU Intel, caso de uso DLStreamer |
| OpenVINO/gemma-4-E4B-it-int4-ov | no disponible | no disponible | OpenVINO IR INT4 | no disponible | Build INT4 upstream del mismo modelo base, sin empaquetado de caso de uso |
| google/gemma-4-E4B-it | no disponible | no disponible | PyTorch/Transformers | no disponible | Modelo base original de Google |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta declarado unicamente para ingles; el rendimiento en castellano no esta garantizado.
- Hardware: no hay soporte para NPU; solo CPU y GPU.
- Precision unica: solo se distribuye INT4, sin alternativas en FP16 o INT8 en este repositorio, lo que limita el ajuste de calidad frente a velocidad.
- Tokenizer: si la version incluida es mas reciente que el runtime OpenVINO activo, es necesario re-convertir el tokenizer o el elemento gvagenai falla al cargar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como VLM generativo, puede producir descripciones inexactas de la escena.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia: el empaquetado es MIT, pero la licencia del modelo base gemma-4-E4B-it no se especifica en la informacion disponible; conviene verificar las condiciones de uso comercial del modelo original de Google antes de produccion.
- Madurez: validado con el stack RC1 de OpenVINO; el repositorio registra 44 descargas y 0 likes, lo que sugiere adopcion temprana.
- Contexto y limites de tokens: no disponibles, por lo que no puede planificarse el procesamiento de secuencias largas de video sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e4b-it-int4-ov-dls
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build INT4 OpenVINO upstream: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Ficheros del repositorio citados en la model card: export_and_quantize.sh, openvino_sample.py, README.md, DEVICE_SUPPORT_MATRIX.md, LICENSE
