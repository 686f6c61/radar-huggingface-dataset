# open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls

## Resumen

`qwen3-vl-4B-instruct-int4-ov-dls` es un artefacto de inferencia en formato OpenVINO IR del modelo Qwen3-VL-4B-Instruct de Alibaba, cuantizado a INT4 y empaquetado por open-edge-platform (Intel) para su uso con OpenVINO GenAI y DLStreamer. Su proposito concreto es la descripcion de video en lenguaje natural en escenarios de ciudad inteligente: recibe un flujo de camara de trafico y un prompt textual, y genera subtitulos continuos sobre vehiculos, peatones y flujo circulatorio.

El artefacto se distribuye como ejemplo funcional (`-dls-sample`) con scripts de descarga, un video de prueba de 10 segundos y codigo de referencia en Python. No requiere exportacion ni cuantizacion local: los pesos ya estan en INT4 y en formato OpenVINO IR, lo que reduce la barrera de entrada para despliegues en hardware Intel (CPU, GPU y NPU).

Su relevancia radica en que demuestra un pipeline completo de vision-lenguaje de 4B de parametros ejecutandose en hardware de borde con cuantizacion INT4, un caso de uso practico para videovigilancia urbana, analisis de trafico y asistencia a operadores sobre camaras en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (Qwen3-VL-4B-Instruct) basado en transformer; arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 4B (segun nombre del modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos); variante INT4-GQ para NPU |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (artefacto pre-exportado); modelo base en PyTorch/Transformers |
| Motor de inferencia | OpenVINO GenAI (GPU, CPU, NPU); DLStreamer (GPU, CPU) |
| Tarea | Descripcion de video en texto libre a partir de prompt en lenguaje natural |
| Hardware validado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct de Alibaba, descrito en la model card como una arquitectura vision-first dedicada, ajustada especificamente para grounding visual denso, seguimiento de instrucciones y chat conversacional. El artefacto distribuido por open-edge-platform no reentrena el modelo: toma la build pre-cuantizada `OpenVINO/Qwen3-VL-4B-Instruct-int4-ov` (CPU/GPU) y `OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov` (optimizada para NPU), ambas exportadas a OpenVINO IR sin necesidad de exportacion local.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas internas como decodificacion especulativa o mecanismos de atencion concreta. La innovacion principal del artefacto es de despliegue: cuantizacion INT4 con compresion de pesos y soporte de aceleracion en CPU, GPU y NPU mediante OpenVINO, con una variante especifica (INT4-GQ) para NPU.

## Capacidades

- Generacion de texto descriptivo en ingles a partir de imagenes y video (pipeline `image-text-to-text`).
- Descripcion de video en tiempo real: procesa fotogramas con un `FRAME_STRIDE` configurable (15 en el ejemplo) y genera subtitulos periodicos.
- Comprension de escenas urbanas: vehiculos, peatones, flujo de trafico, pasos de cebra y actividad en intersecciones.
- Seguimiento de instrucciones en lenguaje natural mediante prompts libres (por ejemplo, "Describe the pedestrians, vehicles, and activity in this street scene.").
- Capacidad conversacional y de pregunta-respuesta visual sobre el contenido del video.
- Soporte de grounding visual denso segun la descripcion del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento matematico, generacion de codigo ni modo thinking en la informacion disponible.

## Casos de uso

- Videovigilancia de ciudad inteligente: el modelo recibe el flujo de una camara de trafico y genera descripciones continuas de vehiculos, peatones y actividad, integrandose en un pipeline DLStreamer que superpone los subtitulos sobre los fotogramas.
- Triaje y monitorizacion de incidentes: ante escenas anormales en la calle, el modelo produce una descripcion textual automatica que puede alimentar alertas o revision humana, reduciendo el tiempo de identificacion de eventos.
- Analisis de trafico multimodal: registro en lenguaje natural de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes operativos y auditoria de movilidad.
- Asistencia a operadores: pregunta-respuesta visual conversacional sobre camaras en directo, permitiendo a un operador consultar que ocurre en una escena sin revisar manualmente el video.
- Despliegue en hardware de borde: al estar cuantizado a INT4 y exportado a OpenVINO IR, permite ejecutar un VLM de 4B en CPU, GPU o NPU Intel sin GPU de datacenter, adecuado para equipos en campo.
- Prototipado rapido de pipelines VLM: el repositorio incluye scripts de descarga, video de prueba y codigo Python de referencia (`openvino_sample.py`), lo que facilita validar el caso de uso antes de integrarlo en produccion.
- Clasificacion y etiquetado de video archivado: generacion de descripciones textuales para indexar grabaciones de trafico y hacerlas buscables por contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 4B en INT4, el peso de los pesos comprimidos es del orden de 2-3 GB, aunque la informacion proporcionada no confirma cifras exactas.
- Hardware soportado: OpenVINO GenAI en GPU, CPU y NPU; DLStreamer en GPU y CPU (sin soporte NPU en DLStreamer).
- Variante NPU: requiere el artefacto `OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov` y seleccionar `DEVICE = "NPU"` en `openvino_sample.py`.
- Nota de compatibilidad NPU: el artefacto NPU paso un smoke test separado con DLStreamer y OpenVINO 2026.4.1, pero no con la imagen oficial DLStreamer 2026.2.0.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), DLStreamer, con soporte de cache (`CACHE_DIR`) en GPU.
- Requisitos de entorno: Python 3.11+, FFmpeg para transcodificar el video de muestra, y las guias de instalacion de OpenVINO GenAI y DLStreamer Ubuntu.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-vl-4B-instruct-int4-ov-dls | 4B | No disponible | MIT | Hugging Face (open-edge-platform) | Artefacto OpenVINO IR INT4 para CPU/GPU/NPU, orientado a descripcion de video |
| Qwen3-VL-4B-Instruct | 4B | No disponible | No disponible en la informacion | Hugging Face (Qwen) | Modelo base en PyTorch/Transformers del que deriva este artefacto |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-ov | 4B | No disponible | No disponible en la informacion | Hugging Face (OpenVINO) | Build INT4 pre-cuantizada para CPU/GPU usada como origen |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov | 4B | No disponible | No disponible en la informacion | Hugging Face (OpenVINO) | Build INT4-GQ optimizada para NPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el artefacto declara soporte unicamente de ingles (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-VL-4B-Instruct, no detalladas en la informacion disponible.
- Riesgo de alucinacion: como todo VLM generativo, puede describir objetos o eventos inexistentes en la escena; en vigilancia conviene validar las descripciones con revision humana o con detectores clasicos.
- Ambito restringido: el artefacto esta orientado y validado para descripcion de video de ciudad inteligente; su rendimiento fuera de ese dominio no esta documentado.
- Dependencia de hardware Intel: el formato OpenVINO IR limita su ejecucion a runtime OpenVINO; no es directamente cargable en vLLM, llama.cpp u Ollama.
- Compatibilidad NPU incompleta: el artefacto NPU no paso con la imagen oficial DLStreamer 2026.2.0, solo con un smoke test con OpenVINO 2026.4.1.
- Stack de validacion: la validacion previa uso una pila de desarrollo RC1; pueden existir diferencias con versiones estables.
- Repositorio de ejemplo: el tamano del repo es 0.0 GB, lo que indica que los pesos se descargan mediante script y no estan incluidos en el repositorio.
- Sin benchmarks publicados: no hay metricas de calidad ni de latencia en la informacion disponible para evaluar el impacto de la cuantizacion INT4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls
- Repositorio de ejemplo: https://huggingface.co/open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Build INT4 CPU/GPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-ov
- Build INT4-GQ para NPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- FFmpeg: https://ffmpeg.org/
