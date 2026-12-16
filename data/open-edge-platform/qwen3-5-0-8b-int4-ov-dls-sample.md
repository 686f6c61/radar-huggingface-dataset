# open-edge-platform/qwen3.5-0.8B-int4-ov-dls-sample

## Resumen

Qwen3.5-0.8B INT4 (OpenVINO) es un paquete de inferencia listo para usar que empaqueta el modelo vision-lenguaje Qwen3.5-0.8B de Alibaba en formato OpenVINO Intermediate Representation (IR) con pesos comprimidos a INT4 mediante NNCF. Lo publica open-edge-platform (Intel) como muestra reproducible para descripción de vídeo en entornos de ciudad inteligente, con ejemplos tanto para OpenVINO GenAI como para Intel DLStreamer.

El modelo resuelve un caso concreto: generar descripciones en lenguaje natural de flujos de vídeo procedentes de cámaras de tráfico urbanas, a partir de un prompt libre. Con 0,8 mil millones de parámetros y un peso de descarga de 878 MB en INT4, está pensado para arranques en frío rápidos y dispositivos edge de baja potencia, lo que lo hace relevante para despliegues de videovigilancia y análisis de tráfico donde no hay GPU de datacenter disponible.

La ficha describe un artefacto de despliegue (no un entrenamiento nuevo): el modelo base es Qwen3.5-0.8B, la cuantización es INT4, el motor de inferencia es OpenVINO GenAI y el soporte de hardware se limita a CPU y GPU (NPU no soportada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 0,8B (según nombre del modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos con NNCF) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4, comprimido con NNCF) |
| Modelo base | Qwen/Qwen3.5-0.8B (Alibaba) |
| Framework origen | PyTorch (Transformers) |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportada) |
| Pipeline | image-text-to-text |
| Tamano del repo | 0,0 GB (el IR se descarga vía script, 878 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B de Alibaba, un modelo vision-lenguaje de 0,8B parámetros. Esta publicación no aporta detalles sobre la arquitectura interna (número de capas, tipo de atención, mecanismo de fusión multimodal) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se documenta si el modelo base emplea técnicas como decodificación especulativa o atención lineal.

La contribución técnica de este artefacto es la conversión a OpenVINO IR con cuantización INT4 de pesos mediante NNCF, que permite descargar y ejecutar el modelo directamente con OpenVINO GenAI sin pasos adicionales de exportación ni cuantización local. El paquete incluye un script (`export_and_quantize.sh`) que descarga el IR (`OpenVINO/Qwen3.5-0.8B-int4-ov`, 878 MB) y un vídeo de prueba de 10 segundos. Si el tokenizer incluido es más reciente que el runtime de OpenVINO activo, el script reconvierte `openvino_tokenizer` y `openvino_detokenizer`; sin ese paso, el elemento `gvagenai` falla al cargar el tokenizer.

## Capacidades

- Descripción de vídeo en texto libre a partir de un prompt en lenguaje natural.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Generación de subtítulos continuos sobre flujos de vídeo, con superposición de texto sobre los fotogramas (banner de caption).
- Descripción de vehículos, peatones y flujo de tráfico en escenas urbanas.
- Procesamiento de vídeo por muestreo de fotogramas (`FRAME_STRIDE` configurable, 15 por defecto en el ejemplo).
- Generación de texto con límite de tokens configurable (`max_new_tokens`, 40 en el ejemplo).
- Soporte multilingüe: solo inglés (`en`).
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.

## Casos de uso

- Videovigilancia de ciudad inteligente: el modelo procesa fotogramas de cámaras de tráfico y genera descripciones continuas de vehículos, peatones y flujo circulatorio, con un footprint inferior a 1 GB que permite desplegarlo en nodos edge junto a la cámara.
- Triaje y monitorización de incidentes: al describir automáticamente escenas anómalas en la vía pública, permite priorizar alertas para operadores sin revisión manual de cada fotograma.
- Análisis de tráfico multimodal: registro en lenguaje natural de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, útil para informes operativos.
- Asistencia al operador: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, con prompts libres sobre la escena.
- Integración en pipelines de vídeo con DLStreamer: el elemento `gvagenai` permite insertar el modelo en una pipeline GStreamer/DLStreamer existente y superponer captions sobre el vídeo de salida.
- Prototipado en dispositivos de baja potencia: arranque en frío rápido y ejecución en CPU o GPU de borde hacen viable la validación de casos de uso de visión-lenguaje antes de escalar a modelos mayores.
- Generación de metadatos para archivado de vídeo: descripciones textuales indexables de clips de vigilancia para búsqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el IR INT4 ocupa 878 MB en disco, por lo que la huella en memoria es inferior a 1 GB según la model card ("sub-1GB footprint").
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de GPU y CPU, con NPU no soportada. El ejemplo usa `DEVICE = "GPU"` con `CACHE_DIR = "vlm_cache"`.
- GPU de consumo: al tratarse de un modelo de 0,8B en INT4, cabe en GPU de consumo, aunque la información no enumera modelos concretos.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card destaca "fast cold-starts" sin cifras.
- Requisitos de entorno: Python 3.11+, FFmpeg, drivers de dispositivo y dependencias Python de OpenVINO GenAI / DLStreamer; validación previa con stack RC1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B INT4 (OpenVINO) | 0,8B | no disponible | MIT | OpenVINO IR INT4 | Foco edge, CPU/GPU, inglés |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | PyTorch/Transformers | Modelo original de Alibaba |
| OpenVINO/Qwen3.5-0.8B-int4-ov | 0,8B | no disponible | no disponible | OpenVINO IR INT4 | Mismo IR que descarga este paquete |
| Alternativas de 0,8B VLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- NPU no soportada: el despliegue se restringe a CPU y GPU.
- Riesgo de alucinación: no se documenta evaluación de fidelidad de las descripciones; en videovigilancia conviene validar las captions antes de usarlas para decisiones operativas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; el ejemplo limita la generación a 40 tokens nuevos, lo que sugiere descripciones cortas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3.5-0.8B, no documentada aquí.
- Caveat de tokenizer: si el tokenizer incluido es más reciente que el runtime de OpenVINO activo, `gvagenai` falla al cargarlo; hay que reconvertir `openvino_tokenizer` y `openvino_detokenizer` con el script incluido.
- Validación previa con stack RC1: el entorno de referencia no es una versión estable final.
- El paquete es una muestra de despliegue (vídeo de prueba de 10 segundos, prompt de ejemplo); no incluye evaluación de calidad ni métricas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-0.8B-int4-ov-dls-sample
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- IR INT4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-0.8B-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
