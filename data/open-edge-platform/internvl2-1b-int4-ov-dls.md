# open-edge-platform/internvl2-1B-int4-ov-dls

## Resumen

InternVL2-1B INT4 (OpenVINO) es una distribucion optimizada para inferencia en el edge del modelo vision-lenguaje InternVL2-1B, desarrollado originalmente por OpenGVLab. Esta variante, publicada por open-edge-platform (Intel), empaqueta los pesos en formato OpenVINO Intermediate Representation (IR) con cuantizacion INT4 mediante NNCF, lo que reduce el peso del modelo a 761 MB y permite ejecutarlo directamente con OpenVINO GenAI sin pasos adicionales de exportacion o cuantizacion local.

El modelo resuelve el problema de desplegar un VLM capaz de describir video en tiempo real sobre hardware modesto (CPU o GPU integrada), orientado a casos de smart city como vigilancia de trafico, triaje de incidentes o asistencia a operadores. La relevancia actual radica en su huella ultracompacta y su integracion con Intel DLStreamer, lo que lo hace adecuado para pipelines de video en el borde sin depender de GPUs de datacenter.

Se trata de una variante de inferencia, no de un modelo nuevo: la arquitectura y los datos de entrenamiento son los del InternVL2-1B original de OpenGVLab, mientras que el trabajo de open-edge-platform se centra en la conversion a OpenVINO, la cuantizacion INT4 y la validacion con muestras de video de trafico urbano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL2-1B (transformer multimodal, no disponible el detalle interno en la informacion proporcionada) |
| Parametros totales | 1B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF), distribucion en OpenVINO IR |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), no se distribuyen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 0.0 GB (los pesos se descargan desde OpenVINO/InternVL2-1B-int4-ov, 761 MB) |
| Dispositivos soportados | CPU y GPU; NPU no soportado |
| Motor de inferencia | OpenVINO GenAI, Intel DLStreamer |
| Tarea | image-text-to-text, descripcion de video |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base. Se sabe que InternVL2-1B es un modelo vision-lenguaje de OpenGVLab que combina un codificador de vision con un modelo de lenguaje, y que esta distribucion concreta es una conversion a OpenVINO IR con pesos comprimidos a INT4 mediante NNCF. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante es el propio pipeline de despliegue: pesos INT4 listos para OpenVINO GenAI, integracion con DLStreamer para procesamiento de video y un footprint de 761 MB que permite ejecucion en CPU o GPU de borde. El sample incluido procesa un video de trafico urbano con un stride de frames configurable (15 por defecto) y genera subtitulos superpuestos sobre el video.

## Capacidades

- Descripcion en lenguaje natural de contenido de video e imagen a partir de un prompt de texto libre.
- Respuesta a preguntas visuales (visual question answering) sobre frames de camaras en directo.
- Generacion de subtitulos continuos sobre streams de video (captioning por frame con stride configurable).
- Deteccion descriptiva de vehiculos, peatones y flujo de trafico en escenas urbanas.
- Soporte de prompts en ingles (unico idioma declarado).
- Integracion con OpenVINO GenAI y DLStreamer para pipelines de video.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking, audio ni matematicas avanzadas.

## Casos de uso

- Vigilancia de smart city: el modelo procesa frames de camaras de trafico y genera descripciones en lenguaje natural de intersecciones y rotondas, adecuado por su bajo footprint y ejecucion en CPU/GPU de borde.
- Triaje de incidentes: ante escenas anormales en la via, el modelo produce descripciones textuales que pueden registrarse o enviarse a un operador, gracias a su capacidad de captioning continuo sobre video.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra mediante prompts especificos sobre frames muestreados.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, usando el pipeline OpenVINO GenAI con imagenes como entrada.
- Procesamiento de video en el borde sin GPU de datacenter: el modelo corre en CPU o GPU integrada con 761 MB de pesos INT4, lo que permite desplegarlo en equipos de campo.
- Pipelines de analitica de video con DLStreamer: integracion del VLM en cadenas de GStreamer/DLStreamer para enriquecer metadatos de video con descripciones textuales.
- Prototipado rapido de aplicaciones VLM: al distribuirse como IR pre-cuantizado, permite validar casos de uso de vision-lenguaje sin pasos de exportacion ni cuantizacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pesos INT4 de 761 MB; el consumo total de memoria depende del runtime y del tamano de frame, no disponible en la informacion proporcionada.
- Dispositivos soportados: CPU y GPU. NPU no soportado.
- GPU recomendadas: no se especifican modelos concretos; el sample usa DEVICE="GPU" con OpenVINO, lo que abarca GPUs integradas Intel y GPUs discretas compatibles con OpenVINO.
- Cabe en GPU de consumo: si, por el footprint de 761 MB, aunque no se detallan modelos validados.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), Intel DLStreamer, con soporte de cache de modelo (CACHE_DIR) en GPU.
- Latencia y throughput: no disponibles. El sample usa max_new_tokens=40 y un stride de 15 frames, lo que sugiere inferencia por frame muestreado, pero no se publican cifras.
- Requisitos de software: Python 3.11+ y FFmpeg para transcodificar el video de muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-1B INT4 (OpenVINO) | 1B | no disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| InternVL2-1B (OpenGVLab) | 1B | no disponible | PyTorch/safetensors | no disponible en la informacion | Hugging Face (OpenGVLab) |
| OpenVINO/InternVL2-1B-int4-ov | 1B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Hugging Face (OpenVINO) |

No se dispone en la informacion proporcionada de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- No soporta NPU; unicamente CPU y GPU.
- El modelo base es de 1B parametros, por lo que su capacidad de razonamiento y descripcion detallada es limitada en comparacion con VLMs de mayor tamano.
- Riesgo de alucinacion en descripciones de escenas: al generar texto libre sobre frames, puede describir elementos no presentes, especialmente con cuantizacion INT4.
- La cuantizacion INT4 puede degradar la calidad de las descripciones frente a los pesos originales en precision completa; no se publican metricas de esa degradacion.
- No se documentan en la informacion disponible sesgos conocidos, restricciones de contexto ni caveats de produccion adicionales.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base InternVL2-1B de OpenGVLab antes de un despliegue en produccion.
- El repositorio tiene 0.0 GB; los pesos reales se obtienen descargando OpenVINO/InternVL2-1B-int4-ov mediante el script incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/internvl2-1B-int4-ov-dls
- Modelo base InternVL2-1B: https://huggingface.co/OpenGVLab/InternVL2-1B
- Build INT4 OpenVINO de referencia: https://huggingface.co/OpenVINO/InternVL2-1B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
