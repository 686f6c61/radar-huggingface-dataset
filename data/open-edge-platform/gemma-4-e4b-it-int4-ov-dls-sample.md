# open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample

## Resumen

Gemma-4-E4B-it INT4 (OpenVINO) es una distribución optimizada del modelo vision-language Gemma-4-E4B-it de Google, publicada por el equipo open-edge-platform de Intel. Se distribuye como representación intermedia (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF, lo que permite ejecutarlo directamente con OpenVINO GenAI sin pasos adicionales de exportación o cuantización local. El modelo base es un VLM de la familia Gemma 4 en su variante "edge" de mayor tamaño, orientado a estaciones de trabajo en el borde.

El caso de uso principal que documenta el autor es la descripción de vídeo en lenguaje natural para escenarios de ciudad inteligente: dada una secuencia de vídeo de una cámara de tráfico y un prompt en lenguaje natural, el modelo genera subtítulos continuos describiendo vehículos, peatones y flujo de tráfico. Se ofrecen dos muestras de referencia, una con OpenVINO GenAI y otra con Intel DLStreamer, que procesan el mismo vídeo de prueba y superponen los subtítulos sobre los fotogramas.

La relevancia de esta ficha radica en que empaqueta un VLM multimodal en un formato listo para inferencia en CPU y GPU (sin soporte de NPU) con un peso de descarga de 6,09 GB, lo que facilita su despliegue en entornos de borde para analítica de vídeo sin depender de frameworks de exportación adicionales. La licencia es MIT, lo que simplifica su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos mediante NNCF) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer y detokenizer OpenVINO |
| Modelo base | google/gemma-4-E4B-it |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tamano de la IR INT4 | 6,09 GB |
| Tarea | image-text-to-text (descripción de vídeo) |
| Libreria | openvino |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Gemma-4-E4B-it (número de capas, dimensión de atención, mecanismo de atención, composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO). Lo que sí se documenta es la cadena de procesado: el modelo original en PyTorch (Transformers) se convierte a OpenVINO IR y se comprime a INT4 con NNCF, generando una representación lista para OpenVINO GenAI. El pipeline es multimodal de tipo image-text-to-text, con soporte para entrada de vídeo procesada como secuencia de fotogramas (la muestra usa un `FRAME_STRIDE` de 15).

La innovación técnica destacable de esta distribución es el empaquetado: la IR INT4 se descarga y ejecuta directamente sin exportación ni cuantización local, y el script de descarga re-convierte el tokenizer y detokenizer OpenVINO si la versión incluida es más nueva que el runtime activo (sin este paso, el elemento `gvagenai` falla al cargar el tokenizer). Los ficheros originales del tokenizer se conservan en `original_tokenizer/`.

## Capacidades

- Generación de descripciones en lenguaje natural de contenido de vídeo a partir de un prompt de texto.
- Comprensión visual de escenas urbanas: vehículos, peatones, flujo de tráfico, cruces e intersecciones.
- Respuesta a preguntas visuales conversacionales sobre fotogramas o secuencias de vídeo.
- Descripción de eventos anómalos en escenas de calle (triaje de incidentes).
- Procesamiento multimodal image-text-to-text con múltiples fotogramas como entrada.
- Soporte de prompts en lenguaje natural para dirigir la descripción (por ejemplo, "Describe the pedestrians, vehicles, and activity in this street scene.").
- Integración con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para pipelines de vídeo.
- Idiomas: únicamente inglés según la model card.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y genera subtítulos en tiempo real describiendo vehículos, peatones e intersecciones, adecuado por su naturaleza VLM y su despliegue en CPU/GPU de borde.
- Triaje y monitorización de incidentes: detección y descripción automática de eventos anómalos en escenas de calle, integrable en pipelines de DLStreamer que ya procesan el flujo de vídeo.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, generando texto estructurado a partir de vídeo.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, con el operador formulando preguntas en lenguaje natural.
- Procesamiento de vídeo en el borde: al ejecutarse con OpenVINO en CPU o GPU y pesar 6,09 GB en INT4, encaja en estaciones de trabajo locales sin necesidad de GPUs de centro de datos.
- Prototipado de pipelines de visión-lenguaje: las muestras de OpenVINO GenAI y DLStreamer sirven como plantilla para integrar un VLM en aplicaciones de vídeo existentes con superposición de subtítulos sobre los fotogramas.
- Enriquecimiento de metadatos de vídeo: generación de descripciones textuales de clips de 10 segundos (como el vídeo de prueba incluido) para indexación o búsqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la IR INT4 ocupa 6,09 GB en disco; la memoria de inferencia dependerá del runtime y del tamaño de lote, pero no se especifica en la información disponible.
- Hardware soportado: CPU y GPU exclusivamente; NPU no está soportado.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la muestra por defecto usa `DEVICE = "GPU"` con caché en `vlm_cache`.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`).
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el vídeo de muestra, y el runtime OpenVINO correspondiente (la validación previa usó el stack de desarrollo RC1).
- Latencia y throughput: no disponibles. La muestra limita la generación a `max_new_tokens = 40` y procesa un fotograma cada 15 (`FRAME_STRIDE = 15`), pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it INT4 (OpenVINO) | no disponible | no disponible | MIT | OpenVINO IR INT4 | VLM para descripción de vídeo en CPU/GPU |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | PyTorch (Transformers) | Modelo base original de Google |
| OpenVINO/gemma-4-E4B-it-int4-ov | no disponible | no disponible | no disponible | OpenVINO IR INT4 | IR INT4 de referencia del que deriva esta distribución |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparación se limita a formato, licencia y origen.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- Hardware: NPU no soportado; solo CPU y GPU.
- Tokenizer: si el tokenizer incluido es más nuevo que el runtime OpenVINO activo, es necesario re-convertirlo o el elemento `gvagenai` falla al cargar.
- Validación: la versión previa se validó con el stack de desarrollo RC1, lo que implica que la estabilidad en versiones estables del runtime no está confirmada en la información disponible.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al ser un VLM de descripción libre, existe riesgo de generar descripciones inexactas de la escena.
- Uso comercial: la licencia MIT del empaquetado es permisiva, pero debe verificarse la licencia del modelo base Gemma-4-E4B-it de Google, que no se detalla en la información disponible.
- Descargas: solo 44 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- Tamaño del repo: 0.0 GB reportado por Hugging Face, mientras que la IR descargada es de 6,09 GB; conviene verificar el contenido real del repositorio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- IR INT4 de referencia: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Ficheros del repositorio citados en la model card: `export_and_quantize.sh`, `openvino_sample.py`, `README.md`, `DEVICE_SUPPORT_MATRIX.md`
