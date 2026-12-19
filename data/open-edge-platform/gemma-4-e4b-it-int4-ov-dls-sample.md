# open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample

## Resumen

`open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample` es un paquete de ejemplo publicado por Intel (organización open-edge-platform) que distribuye el modelo de visión-lenguaje Gemma-4-E4B-it de Google en formato OpenVINO IR cuantizado a INT4, junto con scripts y un vídeo de muestra para demostrar la descripción automática de vídeo en entornos de ciudad inteligente. El modelo base es un VLM de la familia Gemma 4 en su variante "edge" E4B, orientado a estaciones de trabajo de borde con razonamiento visual y contexto multimodal ampliado.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta reproducible de despliegue: pesos comprimidos con NNCF, inferencia mediante OpenVINO GenAI y una integración con Intel DLStreamer para superponer subtítulos generados sobre flujos de vídeo. El caso de uso canónico es el análisis de cámaras de tráfico urbano con prompts en lenguaje natural.

El repositorio está etiquetado únicamente en inglés, con licencia MIT, y soporta CPU y GPU (no NPU). El tamaño del repositorio figura como 0.0 GB, aunque el script de descarga indica que el IR INT4 ocupa 6,09 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | no disponible (la nomenclatura E4B sugiere variante edge de 4B, sin confirmar en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos con NNCF) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (representación intermedia de OpenVINO), tokenizador OpenVINO |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Gemma-4-E4B-it: no se especifica si emplea atención lineal, decodificación especulativa, mezcla de expertos ni el número de tokens de entrenamiento. Lo que sí se documenta es el pipeline de despliegue: el modelo original en PyTorch (Transformers) se convierte a OpenVINO IR y se cuantiza a INT4 mediante NNCF (Neural Network Compression Framework), de modo que los pesos llegan precomprimidos y listos para OpenVINO GenAI sin exportación ni cuantización local adicional.

El componente diferencial de este repositorio es la integración con DLStreamer: el elemento `gvagenai` permite ejecutar el VLM sobre flujos de vídeo y superponer las descripciones generadas sobre los fotogramas. El script de descarga también re-convierte el tokenizador (`openvino_tokenizer` y `openvino_detokenizer`) si la versión incluida es más reciente que el runtime activo, evitando un fallo de carga del tokenizador en `gvagenai`.

## Capacidades

- Comprensión de imagen y vídeo con generación de texto libre (pipeline `image-text-to-text`).
- Descripción continua de escenas de vídeo: vehículos, peatones y flujo de tráfico.
- Respuesta a prompts en lenguaje natural sobre el contenido visual (preguntas visuales abiertas).
- Razonamiento visual multimodal, según la model card del modelo base.
- Procesamiento de vídeo por muestreo de fotogramas (el ejemplo usa un `FRAME_STRIDE` de 15).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según el campo `language`.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de una cámara de tráfico y un prompt como "Describe the pedestrians, vehicles, and activity in this street scene" para generar subtítulos continuos sobre la escena, integrándose en el flujo de vídeo mediante DLStreamer.
- Triaje de incidentes: descripción automática de escenas anómalas en la vía pública para priorizar la revisión humana, aprovechando la generación de texto libre sobre el fotograma.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra a partir de las descripciones generadas.
- Asistencia a operadores: preguntas y respuestas conversacionales sobre cámaras en directo, con el operador formulando consultas en lenguaje natural.
- Despliegue en borde sin GPU de datacenter: al ejecutarse en CPU o GPU con OpenVINO, es adecuado para estaciones de trabajo y equipos compactos en campo.
- Prototipado rápido de pipelines VLM: el repositorio incluye script de descarga, vídeo de prueba de 10 segundos y ejemplo en Python (`openvino_sample.py`), lo que permite validar la inferencia sin preparar datos propios.
- Integración en pipelines de vídeo existentes: el elemento `gvagenai` de DLStreamer permite insertar el VLM en grafos de procesamiento de vídeo ya desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el IR INT4 descargado ocupa 6,09 GB, por lo que se necesita al menos esa cantidad de memoria disponible en el dispositivo de inferencia, más el overhead del runtime y de los fotogramas procesados.
- Dispositivos soportados: CPU y GPU. NPU no está soportado, según la model card.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo usa `DEVICE = "GPU"` con caché en disco (`CACHE_DIR = "vlm_cache"`).
- Cabe en GPU de consumo: no disponible (no se indica un modelo de referencia).
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo limita la generación a `max_new_tokens = 40` y procesa un fotograma cada 15.
- Requisitos de entorno: Python 3.11+ y FFmpeg para transcodificar el vídeo de muestra.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada. La comparación se limita a lo documentado:

| Modelo | Formato | Cuantización | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it INT4 (OpenVINO) | OpenVINO IR | INT4 (NNCF) | MIT | en | Paquete de ejemplo con DLStreamer; CPU/GPU |
| `OpenVINO/gemma-4-E4B-it-int4-ov` | OpenVINO IR | INT4 | no disponible | no disponible | Mismo IR base, sin los scripts de ejemplo |
| `google/gemma-4-E4B-it` | PyTorch (Transformers) | no cuantizado | no disponible | no disponible | Modelo base original de Google |

## Limitaciones y advertencias

- El modelo está etiquetado solo en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No hay benchmarks publicados en la información disponible, por lo que el rendimiento real en tareas de descripción de vídeo no está cuantificado.
- La cuantización INT4 puede degradar la precisión respecto al modelo base en tareas de razonamiento visual fino.
- No se soporta NPU; el despliegue queda restringido a CPU y GPU.
- El ejemplo de DLStreamer puede fallar al cargar el tokenizador si la versión incluida es más reciente que el runtime de OpenVINO; el script de descarga re-convierte el tokenizador para evitarlo.
- La validación se realizó con un stack de desarrollo RC1, según la model card, lo que implica que el entorno puede requerir ajustes.
- Riesgo de alucinación en descripciones de escenas: al generar texto libre sobre fotogramas muestreados, puede inventar detalles no presentes en la imagen.
- La licencia MIT del repositorio cubre el paquete de ejemplo; no se detallan en la información proporcionada las condiciones de uso del modelo base de Google.
- El tamaño del repositorio figura como 0.0 GB, pero el IR descargado ocupa 6,09 GB: hay que prever el espacio en disco antes de ejecutar el script.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- IR INT4 de OpenVINO: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
