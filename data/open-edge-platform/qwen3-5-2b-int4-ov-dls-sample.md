# open-edge-platform/qwen3.5-2B-int4-ov-dls-sample

## Resumen

Qwen3.5-2B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje Qwen3.5-2B de Alibaba, publicada por open-edge-platform (Intel) en formato OpenVINO Intermediate Representation (IR) con pesos comprimidos a INT4 mediante NNCF. El modelo resuelve el problema de desplegar un VLM compacto en hardware de borde (edge) para analitica de video: dada una secuencia de video y un prompt en lenguaje natural, genera descripciones textuales del contenido (vehiculos, peatones, flujo de trafico).

La relevancia actual radica en que permite ejecutar inferencia multimodal de 2B parametros en CPU y GPU sin pasos de exportacion ni cuantizacion local, integrándose directamente con OpenVINO GenAI e Intel DLStreamer. El caso de uso principal es la descripcion de video en ciudades inteligentes (smart city), con aplicaciones en vigilancia urbana, triaje de incidentes y asistencia a operadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3.5-2B; detalles internos de la arquitectura no disponibles |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (weight-compressed, NNCF) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4) |

## Arquitectura y entrenamiento

El modelo es una adaptacion pre-cuantizada del Qwen3.5-2B de Alibaba, un vision-language model de 2B parametros orientado a comprension visual y generacion de texto. La distribucion de open-edge-platform no reentrena el modelo: toma el build `OpenVINO/Qwen3.5-2B-int4-ov` (ya cuantizado por NNCF a INT4) y lo empaqueta junto con scripts de descarga y ejemplos de inferencia para OpenVINO GenAI y DLStreamer.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable es el pipeline de cuantizacion INT4 con NNCF que reduce el peso del IR a 1.99 GB, permitiendo descarga y ejecucion directa sin exportacion local. El sample usa un `FRAME_STRIDE` de 15 para muestrear fotogramas del video y generar leyendas periodicas con `max_new_tokens = 40`.

## Capacidades

- Generacion de texto descriptivo a partir de imagen o video (image-text-to-text, video-description).
- Comprension visual de escenas urbanas: vehiculos, peatones, flujo de trafico, intersecciones.
- Respuesta a prompts en lenguaje natural sobre el contenido visual (visual question answering).
- Procesamiento de video con muestreo de fotogramas y generacion continua de captions.
- Inferencia en CPU y GPU mediante OpenVINO GenAI; NPU no soportado.
- Integracion con Intel DLStreamer para pipelines de analitica de video.
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Vigilancia urbana en tiempo real: el modelo procesa el stream de una camara de trafico y genera descripciones continuas de vehiculos, peatones y actividad, superponiendo la leyenda sobre el video mediante OpenCV.
- Triaje de incidentes: al analizar fotogramas de una interseccion, el modelo puede describir escenas anormales (aglomeraciones, vehiculos detenidos) para que un operador priorice la revision.
- Analisis de trafico multimodal: registro textual de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes agregados.
- Asistencia a operadores: preguntas en lenguaje natural sobre un feed en directo ("que hay en el carril derecho") aprovechando la ventana de contexto del VLM (longitud no disponible).
- Pipelines de analitica con DLStreamer: integracion del elemento `gvagenai` en cadenas GStreamer para generar captions sobre video sin escribir codigo de inferencia propio.
- Despliegue en hardware de borde: ejecucion en CPU o GPU de equipos compactos gracias a la cuantizacion INT4 (IR de 1.99 GB), sin necesidad de GPU de datacenter.
- Prototipado rapido de aplicaciones VLM: el sample `openvino_sample.py` sirve como base para validar prompts y configuracion de generacion antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el IR INT4 ocupa 1.99 GB; la memoria adicional para el runtime de OpenVINO y buffers de video depende del dispositivo y no esta cuantificada en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; el sample usa `DEVICE = "GPU"` por defecto y permite `DEVICE = "CPU"`.
- Cabe en GPU consumer: si, al tratarse de un modelo de 2B en INT4 (1.99 GB de pesos), es compatible con GPUs consumer con suficiente memoria; no se detallan modelos concretos.
- NPU: no soportado (explicitamente indicado en la model card).
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`), Intel DLStreamer (elemento `gvagenai`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El sample configura `max_new_tokens = 40` y `FRAME_STRIDE = 15`, pero no se reportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B INT4 (OpenVINO, este) | 2B | no disponible | MIT | OpenVINO IR INT4 | Pre-cuantizado, CPU/GPU, sin NPU |
| Qwen3.5-2B (base, Alibaba) | 2B | no disponible | no disponible en la informacion | PyTorch/Transformers | Modelo original sin cuantizar |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | no disponible | no disponible en la informacion | OpenVINO IR INT4 | Build INT4 de referencia usado como fuente |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles (`language: en`); no hay soporte multilingue documentado.
- NPU no soportado: solo CPU y GPU.
- La cuantizacion INT4 puede degradar la calidad de las descripciones frente al modelo en precision completa; no se reportan metricas de degradacion.
- Riesgo de alucinacion en descripciones de escenas visuales: el modelo genera texto libre que puede inventar detalles no presentes en el fotograma.
- El sample depende de una version concreta de OpenVINO (validado con RC1); si el tokenizer incluido es mas nuevo que el runtime activo, el elemento `gvagenai` falla al cargarlo y hay que reconvertir el tokenizer.
- Requiere Python 3.11+ y FFmpeg para transcodificar el video de ejemplo.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-2B-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Build INT4 de referencia: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
