# open-edge-platform/qwen3.5-4B-int4-ov-dls

## Resumen

Qwen3.5-4B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje Qwen3.5-4B de Alibaba, publicada por open-edge-platform (Intel) en formato OpenVINO IR con pesos comprimidos a INT4 mediante NNCF. El modelo resuelve tareas de comprension multimodal imagen-texto y, en este empaquetado concreto, se orienta a la descripcion en lenguaje natural de flujo de video procedente de camaras de trafico en entornos de ciudad inteligente.

El repositorio incluye un caso de uso completo con muestras para OpenVINO GenAI y para Intel DLStreamer, que procesan el mismo video de una rotonda urbana y superponen leyendas generadas por el modelo sobre los fotogramas. El modelo base declara capacidades de OCR de alta precision, grounding espacial y comprension de escenas, con un tamano de 4B parametros que lo situa en el rango de despliegue en el borde (edge) sobre CPU y GPU Intel.

Su relevancia actual radica en que elimina el paso de exportacion y cuantizacion local: el artefacto se descarga (3,33 GB en INT4) y se ejecuta directamente con OpenVINO GenAI o DLStreamer, lo que facilita prototipos de analitica de video en infraestructura de borde sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal (detalles de arquitectura interna no disponibles) |
| Parametros totales | 4B (segun denominacion del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF), unica precision soportada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (directorio `qwen3_5_4b_int4_ov/`), con tokenizer y detokenizer de OpenVINO |
| Framework de inferencia | OpenVINO GenAI; tambien DLStreamer (elemento `gvagenai`) |
| Hardware soportado | CPU y GPU; NPU no soportada |
| Tamano del artefacto | 3,33 GB (INT4 IR) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, tratamiento de las entradas visuales) ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que Qwen3.5-4B es un modelo vision-lenguaje de Alibaba y que este repositorio distribuye una conversion a OpenVINO IR con pesos cuantizados a INT4 mediante NNCF (Neural Network Compression Framework).

La innovacion tecnica destacable de este empaquetado es de despliegue, no de entrenamiento: el modelo se ofrece ya exportado y cuantizado, listo para cargarse con `openvino_genai.VLMPipeline` o con el elemento `gvagenai` de DLStreamer. El script de descarga `export_and_quantize.sh` recupera el IR y, si el tokenizer incluido es mas nuevo que el runtime de OpenVINO activo, reconvierte `openvino_tokenizer` y `openvino_detokenizer` con el paquete OpenVINO Tokenizers para evitar el fallo de carga del tokenizer en `gvagenai`; los ficheros originales se conservan en `qwen3_5_4b_int4_ov/original_tokenizer/`.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes y fotogramas de video (image-text-to-text).
- Descripcion continua de escenas de video mediante prompt en lenguaje natural: vehiculos, peatones y flujo de trafico.
- OCR de alta precision y comprension de escenas, segun declara el autor para el modelo base.
- Grounding espacial (localizacion de objetos en la imagen), segun declara el autor.
- Respuesta a preguntas visuales (visual question answering) sobre fotogramas o feeds de camara.
- Procesamiento por lotes de fotogramas con muestreo (el ejemplo usa `FRAME_STRIDE = 15`) para generar leyendas periodicas.
- Salida en texto libre en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de una camara de trafico y genera descripciones en lenguaje natural de vehiculos, peatones y actividad en la calle, integrandose en un pipeline de video con DLStreamer y el elemento `gvagenai`.
- Triaje y monitorizacion de incidentes: al describir automaticamente escenas anormales en calles e intersecciones, permite filtrar eventos para revision humana sin revisar el video completo.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra a partir de leyendas periodicas sobre el stream.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, con el operador formulando el prompt en lenguaje natural.
- Prototipado en el borde: despliegue en CPU o GPU Intel sin pasos de exportacion ni cuantizacion local, util para validar casos de uso de analitica de video antes de escalar.
- Anotacion automatica de video: generacion de leyendas superpuestas sobre los fotogramas (el ejemplo dibuja un banner de texto con OpenCV) para revision posterior o para alimentar indices de busqueda de video.
- Extraccion de texto en escenas urbanas: lectura de matriculas, senales o rotulos mediante las capacidades de OCR declaradas para el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto INT4 ocupa 3,33 GB en disco; la memoria de inferencia debe acomodar esos pesos mas las activaciones y el estado del pipeline VLM (no se publica cifra exacta de VRAM).
- Dispositivos soportados: CPU y GPU; la NPU no esta soportada.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo usa `DEVICE = "GPU"` con `CACHE_DIR` para cachear la compilacion del modelo.
- Ejecucion en CPU: soportada cambiando `DEVICE` a `"CPU"` en el ejemplo de OpenVINO GenAI.
- Despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo limita la generacion a `max_new_tokens = 40` y procesa un fotograma cada 15 (`FRAME_STRIDE = 15`) sobre un clip de 10 segundos.
- Requisitos de entorno: Python 3.11+, FFmpeg para transcodificar el video de muestra y las dependencias de OpenVINO GenAI o DLStreamer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B INT4 (OpenVINO, este repo) | 4B | no disponible | OpenVINO IR INT4 | MIT | Pre-cuantizado, CPU/GPU, orientado a video de ciudad inteligente |
| Qwen3.5-4B (base, Alibaba) | 4B | no disponible | PyTorch/Transformers | no disponible en la informacion | Requiere exportacion y cuantizacion propias |
| OpenVINO/Qwen3.5-4B-int4-ov | 4B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Mismo artefacto INT4 sin las muestras de DLStreamer |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo declara `language: en`; no hay soporte multilingue documentado.
- Contexto no documentado: se desconoce la ventana de contexto maxima, lo que impide planificar conversaciones largas o prompts extensos con garantias.
- Unica precision disponible: solo INT4; no se ofrecen variantes FP16 o INT8 para comparar calidad frente a velocidad.
- NPU no soportada: en hardware Intel con NPU hay que usar CPU o GPU.
- Dependencia de version del tokenizer: si el tokenizer incluido es mas nuevo que el runtime de OpenVINO, `gvagenai` falla al cargarlo; hay que reconvertirlo con OpenVINO Tokenizers.
- Riesgo de alucinacion: como todo modelo generativo de descripcion visual, puede inventar objetos o actividades no presentes en el fotograma; en vigilancia y triaje de incidentes conviene validacion humana.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Validacion con stack RC1: el autor indica que la validacion previa se hizo con un stack de desarrollo RC1, por lo que la reproducibilidad con versiones estables no esta garantizada.
- Repositorio con pocas descargas (52) y sin likes: ecosistema de uso muy reducido, con soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-4B-int4-ov-dls
- Repositorio de muestra: https://huggingface.co/open-edge-platform/qwen3.5-4B-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build INT4 OpenVINO de referencia: https://huggingface.co/OpenVINO/Qwen3.5-4B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
