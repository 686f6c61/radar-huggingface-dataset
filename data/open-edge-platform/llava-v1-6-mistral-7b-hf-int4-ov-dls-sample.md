# open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls-sample

## Resumen

LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) es una exportación cuantizada a INT4 del modelo vision-language `llava-hf/llava-v1.6-mistral-7b-hf` (familia LLaVA-NeXT sobre Mistral-7B), publicada por `open-edge-platform` (Intel) para su ejecución con OpenVINO GenAI y DLStreamer. El repositorio no contiene un IR listo para usar, sino el material de muestra (scripts de exportación y cuantización, código Python y un vídeo de prueba) que permite reproducir localmente el pipeline de compresión de pesos INT4 mediante Optimum Intel y NNCF.

El caso de uso principal es la descripción en lenguaje natural de vídeo de vigilancia urbana ("smart city"): a partir de un flujo de cámara de tráfico y un prompt en inglés, el modelo genera subtítulos continuos sobre vehículos, peatones y flujo de tráfico. Está pensado para despliegue en el borde (edge) sobre CPU y GPU de Intel, no sobre NPU, y se integra con el plugin `gvagenai` de DLStreamer para superponer las descripciones sobre los fotogramas.

Su relevancia radica en mostrar un flujo completo y reproducible de cuantización INT4 de un VLM de 7B para inferencia en hardware de borde con OpenVINO, con licencia MIT y soporte únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (LLaVA-NeXT sobre Mistral-7B); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | No disponible (modelo base Mistral-7B; el peso original descargado ocupa aproximadamente 15,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (compresión de pesos con NNCF vía Optimum Intel) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (exportado localmente desde PyTorch/Transformers); el repositorio contiene scripts, no el IR |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU; NPU no soportado |
| Tarea | Image-text-to-text, descripción de vídeo |
| Librería | `openvino` |

## Arquitectura y entrenamiento

El modelo subyacente es `llava-hf/llava-v1.6-mistral-7b-hf`, un VLM de la familia LLaVA-NeXT construido sobre el backbone de lenguaje Mistral-7B. La información proporcionada no detalla la arquitectura del proyector visual, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card lo describe como un "open benchmark standard multimodal model (LLaVA-NeXT) based on Mistral-7B, offering strong zero-shot reasoning".

La innovación técnica relevante de esta publicación no está en el entrenamiento, sino en el pipeline de despliegue: el script `export_and_quantize.sh` descarga los pesos originales (aproximadamente 15,1 GB), los exporta a OpenVINO Intermediate Representation y aplica compresión de pesos INT4 con Optimum Intel y NNCF. El resultado es un directorio `llava_v1_6_mistral_7b_hf_int4_ov/` listo para OpenVINO GenAI y DLStreamer. El export local se probó (smoke test) en CPU y GPU con OpenVINO y OpenVINO GenAI 2026.5.0 y un plugin DLStreamer que reportaba 2026.2.0.

## Capacidades

- Descripción en lenguaje natural de contenido de vídeo e imagen a partir de un prompt de texto (image-text-to-text).
- Generación de subtítulos continuos sobre flujos de vídeo, con superposición visual mediante DLStreamer.
- Razonamiento zero-shot multimodal según la model card.
- Respuesta a preguntas visuales en lenguaje natural sobre fotogramas de cámara (visual question answering conversacional).
- Procesamiento de vídeo por muestreo de fotogramas (el ejemplo usa `FRAME_STRIDE = 15`).
- Soporte exclusivo de inglés.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Vigilancia urbana inteligente: el modelo recibe fotogramas de cámaras de tráfico y un prompt como "Describe the pedestrians, vehicles, and activity in this street scene" y genera descripciones continuas de vehículos, peatones y flujo de tráfico, integrándose en DLStreamer para superponer los subtítulos sobre el vídeo.
- Triaje y monitorización de incidentes: descripción automática de escenas anómalas en la vía pública para priorizar la revisión por parte de operadores humanos.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra a partir de flujos de cámara.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre cámaras en directo, con el modelo como capa de descripción en lenguaje natural.
- Despliegue en el borde con hardware Intel: al estar exportado a OpenVINO IR INT4, puede ejecutarse en CPU y GPU de Intel sin GPU dedicada de gran VRAM, lo que facilita instalaciones en campo.
- Prototipado de pipelines de vídeo con GStreamer: el sample de DLStreamer (`gvagenai`) permite insertar el VLM en un grafo de GStreamer existente para enriquecer flujos de vídeo con metadatos textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware soportado: CPU y GPU; NPU no soportado.
- VRAM estimada: no disponible de forma explícita; el modelo se distribuye en INT4 y el peso original descargado ocupa aproximadamente 15,1 GB, por lo que la huella en INT4 es sustancialmente menor, pero no se proporciona una cifra concreta.
- GPU recomendadas: no se especifican modelos concretos; el sample usa `DEVICE = "GPU"` con caché (`CACHE_DIR = "vlm_cache"`) y permite cambiar a `"CPU"`.
- Cabe en GPU consumer: no disponible (no se indica).
- Opciones de despliegue: OpenVINO GenAI (sample Python incluido) y DLStreamer con el plugin `gvagenai` sobre GStreamer.
- Software requerido: Python 3.11+, FFmpeg, Git y Git LFS; paquetes `optimum-intel[openvino,nncf]`, `openvino-genai`, `openvino-tokenizers`, `opencv-python`; OpenVINO y OpenVINO GenAI 2026.5.0 probados; DLStreamer con plugin reportado 2026.2.0 (paquete instalado 2026.3.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) | No disponible (base Mistral-7B) | No disponible | OpenVINO IR INT4 / OpenVINO GenAI | MIT | Exportación de borde para CPU/GPU Intel, solo inglés |
| `llava-hf/llava-v1.6-mistral-7b-hf` | Base Mistral-7B | No disponible | PyTorch / Transformers | No disponible en la información | Modelo original del que se exporta |
| Otras variantes LLaVA-NeXT | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene código de muestra, no un modelo IR listo para usar: es necesario ejecutar `export_and_quantize.sh`, que descarga aproximadamente 15,1 GB de pesos originales y requiere espacio en disco y memoria adicionales; el proceso puede tardar bastante.
- Soporte exclusivo de inglés; no se documentan otros idiomas.
- NPU no soportado; solo CPU y GPU.
- La cuantización INT4 puede degradar la calidad de las descripciones frente al modelo original en precisión completa; no se aportan métricas de esa degradación.
- Riesgo de alucinación inherente a los VLM al describir escenas ambiguas o con poca visibilidad; no se documentan evaluaciones de fiabilidad.
- Posibles sesgos del modelo base LLaVA/Mistral-7B no documentados en la información disponible.
- La compatibilidad con DLStreamer 2026.3.0 no está establecida: el paquete instalado reportaba 2026.3.0 pero el plugin reportaba 2026.2.0.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y la licencia.
- El entorno virtual debe poder acceder a los bindings de GStreamer y `gstgva` instalados con DLStreamer.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls-sample
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- FFmpeg: https://ffmpeg.org/
