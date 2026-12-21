# open-edge-platform/internvl2-1B-int4-ov-dls

## Resumen

InternVL2-1B INT4 (OpenVINO) es una distribucion optimizada para inferencia en el borde del modelo vision-lenguaje InternVL2-1B de OpenGVLab, publicada por open-edge-platform (Intel). El modelo original combina un codificador visual con un modelo de lenguaje de 1.000 millones de parametros para responder en lenguaje natural sobre imagenes y fotogramas de video. Esta version se distribuye como representacion intermedia (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF, lo que reduce la huella en disco a 761 MB y permite ejecutarlo sin pasos adicionales de exportacion o cuantizacion.

El caso de uso principal es la descripcion automatica de escenas de video en entornos de ciudad inteligente: dado un flujo de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos sobre vehiculos, peatones y flujo circulatorio. Se integra con OpenVINO GenAI y con Intel DLStreamer, y esta pensado para despliegues en CPU o GPU de borde (no soporta NPU). Su relevancia actual radica en que demuestra que un VLM de 1B puede ejecutarse en hardware modesto con un footprint inferior a 1 GB, habilitando analitica de video multimodal en tiempo real sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (InternVL2): codificador visual + LLM; no disponible el detalle de capas |
| Parametros totales | 1B (modelo base InternVL2-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); precisiones soportadas: INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4) |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Huella en disco | 761 MB |
| Tarea | image-text-to-text (descripcion de video/imagen) |

## Arquitectura y entrenamiento

El modelo base es InternVL2-1B de OpenGVLab, un vision-language model que empareja un codificador visual con un modelo de lenguaje de 1.000 millones de parametros para tareas de comprension imagen-texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta distribucion es la optimizacion para el borde: los pesos se comprimen a INT4 mediante NNCF (Neural Network Compression Framework) y se exportan a OpenVINO IR, de modo que el modelo se descarga y ejecuta directamente con OpenVINO GenAI sin exportacion ni cuantizacion local. El sample incluido procesa un video de 10 segundos con un `FRAME_STRIDE` de 15, generando descripciones periodicas con un maximo de 40 tokens nuevos por inferencia y superponiendo un banner de texto sobre los fotogramas.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes y fotogramas de video (image-text-to-text).
- Descripcion libre de escenas mediante prompt en lenguaje natural.
- Comprension de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en intersecciones.
- Procesamiento de video mediante muestreo de fotogramas (frame stride configurable).
- Ejecucion en CPU y GPU con OpenVINO GenAI; integracion con DLStreamer para pipelines de video.
- Soporte de prompt en ingles unicamente.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de una camara de trafico y genera subtitulos continuos sobre vehiculos y peatones, adecuado por su footprint de 761 MB y su ejecucion en CPU/GPU de borde.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en la calle para priorizar la revision humana, aprovechando la generacion de texto libre con prompts especificos.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra mediante inferencias periodicas sobre el video.
- Asistencia a operadores: respuesta a preguntas visuales sobre flujos de camara en directo, integrada en herramientas de operacion.
- Pipelines de video con DLStreamer: insercion del VLM como etapa de descripcion dentro de cadenas de procesamiento de video ya existentes en Intel DLStreamer.
- Prototipado de analitica multimodal en el borde: validacion rapida de casos de uso vision-lenguaje en hardware modesto sin pasos de cuantizacion, gracias a la IR INT4 precomputada.
- Anotacion automatica de metraje urbano: generacion de captions para archivos de video de 10 segundos o similares con el sample incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo pesa 761 MB en INT4; la memoria en ejecucion sera algo superior por el codificador visual y los buffers de inferencia, pero no se proporciona una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de GPU y CPU, con el sample configurado por defecto en GPU (`DEVICE = "GPU"`).
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1B en INT4 con menos de 1 GB de pesos, es apto para GPUs de consumo, aunque no se detallan modelos validados.
- NPU: no soportado.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer; el sample usa OpenCV para lectura/escritura de video y FFmpeg para transcodificar.
- Latencia y throughput: no disponibles. El sample limita la generacion a 40 tokens nuevos por inferencia y procesa un fotograma cada 15 (`FRAME_STRIDE = 15`).
- Requisitos de entorno: Python 3.11+, FFmpeg, drivers de dispositivo y dependencias de Python; validado con el stack de desarrollo RC1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-1B INT4 (OpenVINO) | 1B | No disponible | MIT | OpenVINO IR INT4 | Hugging Face (open-edge-platform) |
| InternVL2-1B (OpenGVLab) | 1B | No disponible | No disponible en la informacion | PyTorch/Transformers | Hugging Face (OpenGVLab) |
| OpenVINO/InternVL2-1B-int4-ov | 1B | No disponible | No disponible en la informacion | OpenVINO IR INT4 | Hugging Face (OpenVINO) |

La diferencia principal frente al modelo base es la cuantizacion INT4 y el formato OpenVINO IR listo para inferencia en el borde; frente a la build de OpenVINO, esta distribucion anade el sample de DLStreamer y el flujo de descarga para ciudad inteligente. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No soporta NPU; el despliegue queda restringido a CPU y GPU.
- La cuantizacion INT4 puede degradar la calidad de las descripciones frente al modelo en precision completa; no se publican metricas de esa perdida.
- Riesgo de alucinacion en descripciones de escenas: el modelo genera texto libre y puede describir objetos o actividades no presentes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base InternVL2-1B de OpenGVLab.
- La informacion sobre contexto, datos de entrenamiento y benchmarks no esta disponible; cualquier evaluacion en produccion requerira validacion propia.
- El sample esta validado con un stack de desarrollo RC1, lo que implica posible inestabilidad de dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/internvl2-1B-int4-ov-dls
- Repositorio de sample: https://huggingface.co/open-edge-platform/internvl2-1B-int4-ov-dls-sample
- Modelo base InternVL2-1B: https://huggingface.co/OpenGVLab/InternVL2-1B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/InternVL2-1B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
