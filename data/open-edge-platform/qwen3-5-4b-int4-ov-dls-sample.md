# open-edge-platform/qwen3.5-4B-int4-ov-dls-sample

## Resumen

Repositorio de ejemplo publicado por open-edge-platform (Intel) que empaqueta Qwen3.5-4B, el modelo de lenguaje y visión de Alibaba, en formato OpenVINO IR cuantizado a INT4 mediante NNCF. El objetivo no es distribuir un modelo nuevo, sino ofrecer un caso de uso reproducible de descripción de vídeo en lenguaje natural orientado a ciudades inteligentes, con dos implementaciones de referencia: una con OpenVINO GenAI y otra con Intel DLStreamer.

El modelo base es un VLM multimodal de 4.000 millones de parámetros que combina comprensión de imagen y texto, con capacidades destacadas de OCR, grounding espacial y entendimiento de escenas. La versión INT4 pesa 3,33 GB y se ejecuta en CPU y GPU (NPU no soportada), lo que permite desplegarlo en hardware de borde sin pasos adicionales de exportación ni cuantización local.

Su relevancia actual radica en que demuestra un pipeline completo de vídeo-a-texto en tiempo real sobre hardware Intel, con ejemplos de vigilancia urbana, triaje de incidentes y análisis de tráfico, y con scripts listos para ejecutar (`export_and_quantize.sh`, `openvino_sample.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 4B (según nombre del modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos con NNCF) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), tokenizer y detokenizer en formato OpenVINO; tamaño del artefacto 3,33 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Qwen3.5-4B ni los datos de entrenamiento, el número de tokens, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. La información disponible se limita a describirlo como un modelo de visión y lenguaje de última generación de Alibaba, con capacidades de OCR, grounding espacial y comprensión de escenas.

La innovación técnica del artefacto publicado es el pipeline de despliegue: pesos comprimidos a INT4 con NNCF y empaquetados como OpenVINO IR, de modo que OpenVINO GenAI y DLStreamer pueden cargarlos directamente sin exportación ni cuantización adicional. El script de descarga también reconvierte `openvino_tokenizer` y `openvino_detokenizer` si la versión del tokenizer es más reciente que el runtime activo, evitando un fallo del elemento `gvagenai` al cargar el tokenizer. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de descripciones en texto libre de contenido de vídeo a partir de un prompt en lenguaje natural.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- OCR de alta precisión según la model card.
- Grounding espacial y comprensión de escenas.
- Descripción de vehículos, peatones y flujo de tráfico en secuencias de vídeo.
- Procesamiento por muestreo de fotogramas (el ejemplo usa `FRAME_STRIDE = 15`) con generación periódica de descripciones.
- Integración con Intel DLStreamer mediante el elemento `gvagenai`.
- Soporte exclusivo de inglés.
- No se documentan tool calling, function calling, modo agente ni modo de razonamiento extendido.

## Casos de uso

- Vigilancia urbana en tiempo real: el modelo recibe fotogramas de cámaras de tráfico y genera subtítulos continuos sobre vehículos, peatones y flujo circulatorio, con superposición visual sobre el vídeo de salida.
- Triaje de incidentes: descripción automática de eventos anómalos en la vía pública para priorizar la revisión humana, aprovechando la generación de texto libre ante prompts naturales.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra a partir de clips de vídeo.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre cámaras en directo, con prompts en inglés.
- Procesamiento en el borde: despliegue en CPU o GPU Intel sin NPU, con un artefacto INT4 de 3,33 GB que cabe en equipos de borde.
- Integración en pipelines de vídeo con DLStreamer: uso del elemento `gvagenai` para añadir descripción en lenguaje natural a flujos GStreamer existentes.
- Prototipado de aplicaciones de ciudad inteligente: los scripts incluidos (`openvino_sample.py`, `export_and_quantize.sh`) permiten validar el pipeline completo con un vídeo de prueba de 10 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto INT4 ocupa 3,33 GB en disco; la memoria en ejecución no se detalla, aunque debería ser del orden de varios GB adicionales para el runtime y el búfer de vídeo.
- Dispositivos soportados: CPU y GPU. NPU no está soportada.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo usa `DEVICE = "GPU"` con caché en `vlm_cache`.
- GPU de consumo: no se indica compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (`gvagenai`).
- Requisitos de software: Python 3.11+, FFmpeg y el stack OpenVINO GenAI (la validación previa usó el stack de desarrollo RC1).
- Latencia y throughput: no disponibles. El ejemplo limita la generación a `max_new_tokens = 40` y muestrea un fotograma cada 15 (`FRAME_STRIDE = 15`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B INT4 (OpenVINO, este repo) | 4B | No disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| Qwen3.5-4B (base, Alibaba) | 4B | No disponible | PyTorch/Transformers | No disponible en la información | Hugging Face (Qwen) |
| OpenVINO/Qwen3.5-4B-int4-ov | 4B | No disponible | OpenVINO IR INT4 | No disponible en la información | Hugging Face (OpenVINO) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cuantización INT4 puede degradar la precisión respecto al modelo base en tareas de OCR o grounding fino; no se publican métricas que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos de visión y lenguaje: las descripciones de escenas pueden incluir objetos o acciones no presentes.
- No compatible con NPU; solo CPU y GPU.
- La licencia MIT del repositorio no aclara explícitamente las condiciones de uso comercial del modelo base Qwen3.5-4B, que deben verificarse por separado.
- El repositorio es un ejemplo de despliegue con 63 descargas y 0 likes; el tamaño del repo aparece como 0,0 GB porque los pesos se descargan mediante script.
- La validación se realizó con un stack RC1 de desarrollo, por lo que pueden aparecer incompatibilidades con versiones posteriores de OpenVINO.
- Si el tokenizer incluido es más reciente que el runtime, el elemento `gvagenai` falla al cargarlo salvo que se reconvierta, como hace el script de descarga.
- No se documentan longitudes de contexto, latencias ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-4B-int4-ov-dls-sample
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-4B-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
