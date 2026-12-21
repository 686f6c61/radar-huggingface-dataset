# open-edge-platform/qwen3.5-2B-int4-ov-dls

## Resumen

Qwen3.5-2B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Qwen3.5-2B de Alibaba, empaquetada por open-edge-platform (Intel) como Intermediate Representation (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El modelo combina comprension visual y generacion de texto para describir contenido de video en lenguaje natural a partir de un prompt, orientado a analitica de video en el borde (edge) para escenarios de ciudad inteligente.

Con 2.000 millones de parametros en precision INT4 (aproximadamente 1,99 GB de pesos), el modelo esta disenado para ejecutarse en CPU y GPU Intel mediante OpenVINO GenAI y DLStreamer, sin necesidad de exportacion ni cuantizacion local. Su proposito principal es la descripcion continua de escenas de trafico urbano: vehiculos, peatones y flujo de trafico a partir de flujos de camaras, con superposicion de subtitulos sobre los fotogramas.

Es relevante ahora porque permite desplegar un VLM compacto en hardware de borde sin GPU dedicada de gran formato, integrandose en pipelines de videovigilancia y analitica en tiempo real con licencia MIT. La distribucion esta limitada a ingles y no soporta NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3.5-2B; no se detalla la arquitectura interna |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); IR de OpenVINO |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer y detokenizer de OpenVINO |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Qwen3.5-2B de Alibaba, un modelo vision-lenguaje que procesa imagenes o fotogramas de video junto con un prompt en lenguaje natural y genera texto descriptivo. La distribucion de open-edge-platform no modifica la arquitectura del modelo base: toma la version pre-cuantizada `OpenVINO/Qwen3.5-2B-int4-ov` y la empaqueta como IR de OpenVINO con pesos comprimidos a INT4 mediante NNCF (Neural Network Compression Framework).

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El pipeline de inferencia se ejecuta con OpenVINO GenAI (`VLMPipeline`) y con el elemento `gvagenai` de Intel DLStreamer, procesando fotogramas muestreados con un `FRAME_STRIDE` configurable (15 en el ejemplo) y generando descripciones periodicas con `max_new_tokens` de 40 en la configuracion de ejemplo.

## Capacidades

- Descripcion de video en lenguaje natural a partir de un prompt (image-text-to-text, video-description).
- Comprension visual de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en intersecciones.
- Generacion de texto libre en ingles.
- Procesamiento de fotogramas de video mediante muestreo con stride configurable.
- Integracion con OpenVINO GenAI y con Intel DLStreamer para pipelines de analitica de video.
- Ejecucion en CPU y GPU Intel (NPU no soportado).
- Capacidad de superposicion de subtitulos sobre fotogramas en el ejemplo de referencia.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio, matematicas o razonamiento multi-paso.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera descripciones continuas de vehiculos, peatones y flujo, adecuado por su tamano compacto (2B en INT4) para ejecucion en hardware de borde.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en escenas de calle para priorizar la revision por operadores, aprovechando la generacion de texto libre a partir de prompts.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra mediante descripciones periodicas con `FRAME_STRIDE`.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre flujos de camara en directo, usando el pipeline `VLMPipeline` de OpenVINO GenAI.
- Pipelines de analitica en el borde con DLStreamer: integracion del elemento `gvagenai` en cadenas de procesamiento de video existentes en Intel, sin GPU dedicada de gran formato.
- Prototipado de aplicaciones VLM en CPU/GPU Intel: el IR INT4 se descarga y ejecuta directamente sin exportacion ni cuantizacion local, util para pruebas de concepto en entornos con recursos limitados.
- Generacion de subtitulos descriptivos sobre video: el ejemplo de referencia superpone el texto generado en una banda superior del fotograma, aplicable a documentacion visual o monitoreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos INT4 ocupan aproximadamente 1,99 GB; el consumo total depende del runtime y de los fotogramas procesados.
- Dispositivos soportados: CPU y GPU Intel exclusivamente; NPU no soportado.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el ejemplo usa `DEVICE = "GPU"` con `CACHE_DIR` para cache de compilacion.
- Cabe en hardware de borde Intel y en CPU, al estar disenado para ejecucion sin GPU dedicada de gran formato.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer (elemento `gvagenai`), Python 3.11+ y FFmpeg para transcodificacion del video de ejemplo.
- Latencia y throughput: no disponibles; el ejemplo genera descripciones cada 15 fotogramas con `max_new_tokens = 40`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen3.5-2B (Alibaba) y de la version pre-cuantizada `OpenVINO/Qwen3.5-2B-int4-ov`; no se han encontrado en la informacion disponible alternativas comparables con datos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B INT4 (OpenVINO) | 2B | no disponible | MIT | Hugging Face (open-edge-platform) |
| Qwen3.5-2B (base) | 2B | no disponible | no disponible | Hugging Face (Qwen) |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | no disponible | no disponible | Hugging Face (OpenVINO) |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- NPU no soportado: la ejecucion queda restringida a CPU y GPU Intel.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso fuera de tareas de descripcion visual.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las descripciones de escenas deben validarse en contextos criticos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto no disponible; el ejemplo limita la generacion a 40 tokens nuevos, lo que sugiere descripciones cortas.
- Dependencia de versiones: si el tokenizer incluido es mas nuevo que el runtime de OpenVINO activo, el script reconvierte tokenizer y detokenizer; sin este paso, `gvagenai` falla al cargar el tokenizer.
- La validacion previa se realizo con el stack de desarrollo RC1; pueden existir diferencias con versiones estables.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, cuya licencia no se detalla en la informacion disponible.
- Repositorio con 52 descargas y 0 likes: ecosistema muy reducido, con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-2B-int4-ov-dls
- Repositorio de ejemplo: https://huggingface.co/open-edge-platform/qwen3.5-2B-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version pre-cuantizada: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
