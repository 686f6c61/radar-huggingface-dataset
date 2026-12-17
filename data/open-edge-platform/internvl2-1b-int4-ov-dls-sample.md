# open-edge-platform/internvl2-1B-int4-ov-dls-sample

## Resumen

InternVL2-1B INT4 (OpenVINO) es una conversión cuantizada a INT4 del modelo vision-language InternVL2-1B de OpenGVLab, empaquetada como representación intermedia de OpenVINO (IR) por open-edge-platform (Intel) para ejecución en dispositivos de borde mediante OpenVINO GenAI. El modelo resuelve el problema de describir contenido visual —imágenes o fotogramas de vídeo— en lenguaje natural a partir de un prompt textual, con un enfoque específico en descripción de vídeo para ciudades inteligentes y análisis de tráfico.

Su relevancia actual radica en que comprime los pesos del modelo a INT4 mediante NNCF, lo que reduce la huella en disco a aproximadamente 761 MB y permite inferencia flexible en CPU o GPU sin pasos adicionales de exportación ni cuantización local. Está pensado para integrarse en pipelines de borde como Intel DLStreamer, donde el modelo procesa flujos de vídeo de cámaras de tráfico y genera subtítulos continuos superpuestos sobre los fotogramas.

La arquitectura subyacente es la de InternVL2-1B, un transformer vision-language de aproximadamente 1.000 millones de parámetros, con soporte únicamente en inglés y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (InternVL2-1B, base de OpenGVLab) |
| Parámetros totales | ~1B (modelo base InternVL2-1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (compresión de pesos con NNCF) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4, ~761 MB) |

## Arquitectura y entrenamiento

El modelo es una conversión del InternVL2-1B de OpenGVLab, un modelo vision-language de tipo transformer que combina un codificador visual con un modelo de lenguaje para tareas de comprensión imagen-texto. La versión distribuida aquí no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha es la cuantización: los pesos se comprimen a INT4 mediante NNCF (Neural Network Compression Framework) y se distribuyen como OpenVINO IR, lo que permite ejecutar el modelo directamente con OpenVINO GenAI sin exportación ni cuantización adicional. El modelo está optimizado para CPU y GPU; la NPU no está soportada.

## Capacidades

- Descripción de contenido visual en lenguaje natural a partir de un prompt textual (pipeline image-text-to-text).
- Descripción de vídeo: procesa fotogramas de un flujo de vídeo y genera subtítulos continuos sobre la escena.
- Comprensión de escenas urbanas: vehículos, peatones, flujo de tráfico y actividad en intersecciones.
- Respuesta a preguntas visuales en formato conversacional sobre la escena (visual question answering).
- Generación de texto libre en inglés como respuesta a la consulta del usuario.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Vigilancia de ciudades inteligentes: el modelo procesa flujos de cámaras de tráfico y genera descripciones en lenguaje natural de vehículos, peatones y circulación, integrándose en pipelines de Intel DLStreamer para superponer subtítulos sobre los fotogramas.
- Triaje y monitorización de incidentes: ante escenas anómalas en la vía pública, el modelo puede describir automáticamente lo observado para facilitar la detección y clasificación de eventos.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra a partir de vídeo de vigilancia.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre cámaras en directo, permitiendo a un operador consultar en lenguaje natural qué ocurre en una escena.
- Despliegue en dispositivos de borde: gracias a su huella INT4 de ~761 MB, puede ejecutarse en CPU o GPU de equipos de borde sin GPU de datacenter, lo que facilita instalaciones en campo.
- Prototipado de pipelines VLM con OpenVINO GenAI: el repositorio incluye un script de descarga y un ejemplo de inferencia sobre un vídeo de prueba, útil para validar integraciones antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo INT4 ocupa ~761 MB en disco, por lo que la huella en memoria es reducida y apta para dispositivos de borde.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta GPU y CPU mediante OpenVINO GenAI.
- Cabe en GPU de consumo: sí, por su tamaño INT4 de ~761 MB es viable en GPU de consumo, aunque no se detallan modelos concretos.
- NPU: no soportada explícitamente.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline) e Intel DLStreamer; el ejemplo usa OpenCV para leer y escribir vídeo.
- Latencia y throughput: no disponibles. El ejemplo de inferencia configura `max_new_tokens = 40` y procesa fotogramas con un `FRAME_STRIDE = 15`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InternVL2-1B INT4 (OpenVINO) | ~1B | no disponible | MIT | OpenVINO IR INT4 | Optimizado para borde, CPU/GPU, inglés |
| InternVL2-1B (OpenGVLab) | ~1B | no disponible | MIT | PyTorch/Transformers | Modelo base sin cuantizar |
| OpenVINO/InternVL2-1B-int4-ov | ~1B | no disponible | MIT | OpenVINO IR INT4 | Build INT4 de referencia usado por esta ficha |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos propios de sus datos de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo vision-language, puede producir descripciones plausibles pero incorrectas de la escena; conviene validar en aplicaciones críticas.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías.
- Caveats de producción: la NPU no está soportada; el modelo está pensado para descripción de vídeo en borde y no se documentan capacidades de tool calling ni agentes; la cuantización INT4 puede degradar la precisión respecto al modelo base en tareas exigentes.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/internvl2-1B-int4-ov-dls-sample
- Modelo base InternVL2-1B: https://huggingface.co/OpenGVLab/InternVL2-1B
- Build INT4 de referencia: https://huggingface.co/OpenVINO/InternVL2-1B-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
