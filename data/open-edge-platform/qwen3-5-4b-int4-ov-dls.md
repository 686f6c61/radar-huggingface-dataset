# open-edge-platform/qwen3.5-4B-int4-ov-dls

## Resumen

Qwen3.5-4B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje Qwen3.5-4B de Alibaba, publicada por open-edge-platform (Intel) en formato OpenVINO Intermediate Representation con pesos comprimidos en INT4 mediante NNCF. El modelo original es un transformer multimodal de 4B parametros orientado a comprension de imagen y video, con capacidades destacadas de OCR, grounding espacial y entendimiento de escena. Esta variante concreta esta empaquetada para ejecutarse directamente con OpenVINO GenAI y el framework DLStreamer de Intel, sin pasos adicionales de exportacion ni cuantizacion local.

El caso de uso que motiva esta publicacion es la descripcion de video en lenguaje natural para entornos de ciudad inteligente: dada una secuencia de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. El repositorio incluye scripts de descarga, un ejemplo completo con OpenVINO GenAI y un ejemplo con DLStreamer que superponen las leyendas generadas sobre los fotogramas del video.

La relevancia actual radica en que permite desplegar un VLM de 4B en hardware Intel de gama consumer (CPU o GPU integrada) con un peso de tan solo 3,33 GB, lo que habilita analitica de video multimodal en el borde sin depender de GPUs dedicadas. La licencia MIT y el soporte nativo en OpenVINO GenAI facilitan su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-cuantizado INT4); tamano del artefacto 3,33 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de Alibaba que combina un codificador visual con un decodificador de lenguaje, disenado para tareas de comprension de imagen y video. La model card destaca capacidades de OCR de alta precision, grounding espacial y entendimiento de escena. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion no reside en la arquitectura del modelo, sino en el pipeline de despliegue: los pesos se comprimen a INT4 mediante NNCF y se exportan a OpenVINO IR, de modo que el artefacto final (3,33 GB) se carga directamente con OpenVINO GenAI. El repositorio incluye un script (`export_and_quantize.sh`) que descarga el IR pre-cuantizado y un video de prueba, y que re-convierte el tokenizer si la version incluida es mas reciente que el runtime activo de OpenVINO, evitando asi un fallo conocido del elemento `gvagenai` al cargar el tokenizer. El modelo solo soporta CPU y GPU; la NPU no esta soportada.

## Capacidades

- Generacion de descripciones en lenguaje natural de contenido de imagen y video.
- OCR de alta precision y grounding espacial (localizacion de objetos y texto en la escena).
- Comprension de escena urbana: vehiculos, peatones, flujo de trafico, intersecciones.
- Respuesta a prompts libres en lenguaje natural sobre fotogramas de video.
- Procesamiento de video mediante muestreo de fotogramas (el ejemplo usa un `FRAME_STRIDE` de 15).
- Integracion con OpenVINO GenAI (`VLMPipeline`) y con DLStreamer para pipelines de video en tiempo real.
- Soporte de generacion con limites configurables (`max_new_tokens`, en el ejemplo 40).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera descripciones continuas de la actividad en la via, aprovechando su comprension de escena urbana y su capacidad de OCR para leer matriculas o senalizacion.
- Triaje y monitorizacion de incidentes: ante una secuencia de video, el modelo describe eventos anomalos en la calle (por ejemplo, aglomeraciones o vehiculos detenidos), lo que permite a los operadores priorizar la revision manual.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, con las leyendas superpuestas sobre el video para revision posterior.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, usando prompts en lenguaje natural para consultar detalles concretos de la escena.
- Analitica de video en el borde: al pesar 3,33 GB en INT4 y ejecutarse en CPU o GPU integrada via OpenVINO, el modelo puede desplegarse en equipos sin GPU dedicada, reduciendo costes de infraestructura.
- Pipelines de video con DLStreamer: integracion del elemento `gvagenai` en cadenas de procesamiento GStreamer para anadir subtitulos generados por IA a streams de video en produccion.
- Procesamiento por lotes de grabaciones: descripcion automatica de clips de 10 segundos (como el video de ejemplo) para generar metadatos textuales indexables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto INT4 ocupa 3,33 GB en disco; la VRAM necesaria para inferencia no se especifica en la informacion disponible, aunque por el tamano del modelo es previsible que quepa en GPUs consumer con 6-8 GB o mas.
- Hardware soportado: CPU y GPU exclusivamente; la NPU no esta soportada.
- GPU recomendadas: no se detallan modelos concretos; el ejemplo usa `DEVICE = "GPU"` con OpenVINO, lo que abarca GPUs integradas Intel y GPUs discretas compatibles con OpenVINO.
- Cabe en GPU consumer: si, por el tamano del artefacto (3,33 GB en INT4), aunque no se confirma el modelo concreto.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), DLStreamer (elemento `gvagenai`), con soporte de cache en disco (`CACHE_DIR`).
- Latencia y throughput: no disponibles. El ejemplo genera como maximo 40 tokens nuevos por fotograma y procesa un fotograma de cada 15 (`FRAME_STRIDE = 15`), pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B INT4 (OpenVINO) | 4B | no disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| Qwen3.5-4B (original) | 4B | no disponible | PyTorch/Transformers | no disponible en la informacion | Hugging Face (Qwen) |
| OpenVINO/Qwen3.5-4B-int4-ov | 4B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Hugging Face (OpenVINO) |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de rendimiento ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se soporta la NPU como dispositivo de inferencia; solo CPU y GPU.
- El ejemplo de DLStreamer puede fallar al cargar el tokenizer si la version incluida es mas reciente que el runtime de OpenVINO activo, por lo que es necesario re-convertirlo con el script proporcionado.
- La validacion previa se realizo con el stack de desarrollo RC1, no con una version estable; conviene verificar la matriz de soporte de dispositivos antes de desplegar.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las descripciones generadas pueden incluir objetos o eventos no presentes en la escena, algo critico en vigilancia.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B de Alibaba, no detalladas en la informacion proporcionada.
- El modelo esta pensado para descripcion de escenas urbanas; su rendimiento en otros dominios visuales no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-4B-int4-ov-dls
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-4B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
