# open-edge-platform/internvl2-2B-int4-ov-dls-sample

## Resumen

InternVL2-2B INT4 (OpenVINO) es una distribución pre-cuantizada del modelo visión-lenguaje InternVL2-2B de OpenGVLab, empaquetada por open-edge-platform (Intel) como Intermediate Representation de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El objetivo es ejecutar un VLM capable de describir escenas visuales en hardware de borde (CPU y GPU Intel) sin necesidad de exportar ni cuantizar localmente, reduciendo el peso del modelo a aproximadamente 1,44 GB.

El caso de uso principal que documenta la model card es la descripción automática de vídeo en entornos de ciudad inteligente: a partir de un flujo de cámara de tráfico y un prompt en lenguaje natural, el modelo genera subtítulos continuos sobre vehículos, peatones y flujo circulatorio. Se integra con OpenVINO GenAI y con Intel DLStreamer para superponer las descripciones sobre los fotogramas.

Es relevante porque demuestra un pipeline completo de VLM en el borde con cuantización INT4 lista para producción, orientado a vigilancia urbana, triaje de incidentes y asistencia a operadores, con licencia MIT y soporte únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (InternVL2-2B, transformer multimodal) |
| Parámetros totales | 2B (modelo base InternVL2-2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (compresión de pesos con NNCF) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4, weight-compressed) |
| Framework de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tamaño del artefacto | 1,44 GB (IR INT4) |

## Arquitectura y entrenamiento

El modelo subyacente es InternVL2-2B de OpenGVLab, un vision-language model de tipo transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. La distribución de open-edge-platform no reentrena el modelo: parte del build pre-cuantizado `OpenVINO/InternVL2-2B-int4-ov`, en el que los pesos se han comprimido a INT4 con NNCF (Neural Network Compression Framework) y se han convertido a Intermediate Representation de OpenVINO.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta distribución es la cuantización INT4 lista para usar con OpenVINO GenAI, que elimina los pasos de exportación y cuantización local y permite desplegar el VLM directamente en CPU o GPU Intel con un consumo de memoria reducido.

## Capacidades

- Generación de descripciones en texto libre de contenido visual (imagen y vídeo) a partir de un prompt en lenguaje natural.
- Procesamiento de fotogramas de vídeo: el sample oficial extrae frames con `FRAME_STRIDE` configurable y genera descripciones periódicas.
- Respuesta a preguntas visuales (visual question answering) sobre escenas de cámara en directo.
- Descripción de escenas urbanas: vehículos, peatones, flujo de tráfico y actividad en intersecciones.
- Integración con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para pipelines de vídeo.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, modo thinking, audio ni visión de vídeo nativa más allá del procesamiento por fotogramas.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y un prompt como "Describe the pedestrians, vehicles, and activity in this street scene" y genera subtítulos continuos superpuestos sobre el vídeo, adecuado para monitorización urbana en tiempo real en hardware de borde.
- Triaje de incidentes: ante escenas anómalas en la vía pública, el modelo produce una descripción textual que permite clasificar y priorizar el evento sin intervención humana inicial.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra mediante descripciones periódicas de los fotogramas.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, con el operador formulando prompts en lenguaje natural.
- Pipelines de vídeo con DLStreamer: integración del VLM en cadenas de procesamiento de vídeo de Intel para añadir capas de descripción semántica sobre detección y seguimiento.
- Despliegue en dispositivos de borde sin GPU dedicada: al soportar CPU con cuantización INT4 y un artefacto de 1,44 GB, es viable en equipos industriales o pasarelas de borde con memoria limitada.
- Prototipado de aplicaciones VLM: el sample incluido (`openvino_sample.py`) sirve como base para construir demos de image-text-to-text con OpenVINO GenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto INT4 ocupa 1,44 GB, por lo que la inferencia requiere del orden de 2 GB de memoria, aunque no se especifica una cifra oficial.
- Hardware soportado: CPU y GPU Intel; NPU no está soportado.
- GPU recomendadas: no se indican modelos concretos; el sample usa `DEVICE = "GPU"` por defecto y permite cambiar a `"CPU"`.
- Cabe en hardware de consumo: sí, por el tamaño del artefacto INT4, aunque la información no detalla GPUs concretas compatibles.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer, y el script `export_and_quantize.sh` para descargar el IR y el vídeo de prueba.
- Latencia y throughput: no disponibles; el sample usa `max_new_tokens = 40` y un `FRAME_STRIDE` de 15 fotogramas, pero no se publican métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-2B INT4 (OpenVINO) | 2B | No disponible | INT4 (NNCF) | MIT | Hugging Face (open-edge-platform) |
| InternVL2-2B (OpenGVLab) | 2B | No disponible | PyTorch (fp16/bf16) | MIT | Hugging Face (OpenGVLab) |
| OpenVINO/InternVL2-2B-int4-ov | 2B | No disponible | INT4 | MIT | Hugging Face (OpenVINO) |

La diferencia principal entre esta distribución y el modelo base de OpenGVLab es el formato: OpenVINO IR INT4 listo para inferencia en CPU/GPU Intel, frente a pesos PyTorch que requieren exportación y cuantización. Respecto al build `OpenVINO/InternVL2-2B-int4-ov`, esta versión añade el sample de DLStreamer, el vídeo de prueba y los scripts de descarga para el caso de uso de ciudad inteligente.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- NPU no está soportado: solo CPU y GPU.
- La cuantización INT4 puede degradar la calidad de las descripciones frente al modelo en precisión completa; no se publican métricas comparativas.
- Riesgo de alucinación inherente a los VLM: las descripciones de escenas pueden incluir objetos o actividades no presentes.
- El procesamiento de vídeo se realiza por fotogramas muestreados (`FRAME_STRIDE`), no como vídeo nativo, por lo que puede perder eventos entre fotogramas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base InternVL2-2B de OpenGVLab.
- La validación se realizó con un stack RC1 de desarrollo; la información advierte de que puede requerir drivers y dependencias específicas.
- No se documentan límites de longitud de contexto ni de resolución de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/internvl2-2B-int4-ov-dls-sample
- Modelo base InternVL2-2B: https://huggingface.co/OpenGVLab/InternVL2-2B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/InternVL2-2B-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
