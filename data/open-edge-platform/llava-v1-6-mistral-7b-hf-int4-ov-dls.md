# open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls

## Resumen

`llava-v1.6-mistral-7b-hf-int4-ov-dls` es un paquete de ejemplo publicado por open-edge-platform (Intel) que demuestra cómo exportar y cuantizar el modelo vision-language LLaVA-v1.6-Mistral-7B a OpenVINO Intermediate Representation con compresión de pesos INT4, y cómo ejecutarlo para descripción de vídeo en escenarios de ciudad inteligente. No es un modelo nuevo: es un caso de uso reproducible sobre `llava-hf/llava-v1.6-mistral-7b-hf`, que combina un codificador visual con el modelo de lenguaje Mistral-7B.

El problema que aborda es el despliegue eficiente de un VLM de 7.000 millones de parámetros en hardware Intel (CPU y GPU) mediante OpenVINO GenAI y DLStreamer, con el objetivo de generar subtítulos continuos en lenguaje natural sobre flujos de vídeo de cámaras de tráfico: vehículos, peatones y flujo circulatorio. El repositorio contiene scripts de exportación, cuantización y muestras de inferencia, no los pesos ya convertidos.

Es relevante ahora porque muestra una ruta concreta de despliegue edge para modelos multimodales con cuantización INT4 y soporte de GStreamer, algo útil para pipelines de videovigilancia y análisis urbano en producción. La licencia es MIT y el idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (LLaVA-NeXT sobre Mistral-7B; codificador visual + LLM) |
| Parametros totales | 7B (modelo base Mistral-7B; total exacto del VLM no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF vía Optimum Intel) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (exportado localmente desde safetensors/PyTorch); el repo contiene scripts, no pesos |

## Arquitectura y entrenamiento

El modelo subyacente es LLaVA-v1.6-Mistral-7B (LLaVA-NeXT), un VLM que empareja un codificador visual con Mistral-7B como decodificador de lenguaje. El repositorio no entrena un modelo nuevo: exporta los pesos originales de PyTorch/Transformers a OpenVINO IR y aplica compresión de pesos INT4 mediante Optimum Intel y NNCF. La inferencia se realiza con OpenVINO GenAI, y existe una segunda muestra integrada en Intel DLStreamer vía el elemento GStreamer `gvagenai`.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de este paquete es el flujo de cuantización INT4 para VLM y la integración con GStreamer/DLStreamer para procesar vídeo con superposición de subtítulos generados sobre los fotogramas.

## Capacidades

- Generación de texto libre a partir de imágenes y vídeo (image-text-to-text).
- Descripción de escenas de vídeo en lenguaje natural: vehículos, peatones, flujo de tráfico.
- Razonamiento zero-shot multimodal (según la model card del modelo base).
- Procesamiento de flujos de vídeo con muestreo de fotogramas (el ejemplo usa `FRAME_STRIDE = 15`).
- Integración con OpenVINO GenAI y con DLStreamer mediante el plugin `gvagenai`.
- Ejecución en CPU y GPU Intel; NPU no soportada.
- Soporte de prompt en lenguaje natural para consultas visuales.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y genera subtítulos continuos sobre vehículos, peatones y flujo circulatorio, aprovechando la cuantización INT4 para ejecutar en GPU o CPU Intel sin aceleradores dedicados.
- Triaje de incidentes: ante escenas anómalas en la vía pública, el VLM produce descripciones textuales que un operador o un sistema de alertas puede revisar, reduciendo el tiempo de identificación de eventos.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, con salida en texto estructurado o libre según el prompt.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre cámaras en directo, usando prompts en lenguaje natural sobre el flujo de vídeo.
- Pipelines de videovigilancia con GStreamer: integración del modelo como elemento `gvagenai` dentro de DLStreamer para añadir descripción semántica a flujos ya existentes de detección y seguimiento.
- Prototipado edge en hardware Intel: validación de un VLM de 7B en CPU/GPU con OpenVINO antes de escalar a despliegues mayores, gracias al script de exportación y cuantización incluido.
- Generación de metadatos para archivado de vídeo: etiquetado automático en inglés de clips de 10 segundos (como el vídeo de ejemplo de una rotonda urbana) para búsqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el modelo base pesa aproximadamente 15,1 GB en precisión original y se comprime a INT4 durante la exportación, lo que reduce el espacio en disco y memoria en tiempo de ejecución (cifra exacta de INT4 no disponible).
- GPU recomendadas: GPU Intel compatibles con OpenVINO (la muestra usa `DEVICE = "GPU"` por defecto); no se especifican modelos concretos como Arc, A100 o H100.
- CPU: soportada (`DEVICE = "CPU"` en la muestra); NPU no soportada.
- Cabe en GPU de consumo: no disponible; depende de la GPU Intel y de la memoria disponible tras la cuantización INT4.
- Opciones de despliegue: OpenVINO GenAI, Intel DLStreamer (plugin GStreamer `gvagenai`), Optimum Intel con NNCF para exportación y cuantización.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11+, FFmpeg, Git LFS, OpenVINO y OpenVINO GenAI 2026.5.0 (probado), DLStreamer con plugin reportado 2026.2.0; el paquete instalado reportó 2026.3.0 sin garantía de compatibilidad con el build oficial 2026.3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| llava-v1.6-mistral-7b-hf-int4-ov-dls | 7B (base Mistral-7B) | No disponible | OpenVINO IR INT4 / OpenVINO GenAI, DLStreamer | MIT | Paquete de ejemplo con scripts de exportación y muestras de vídeo |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B | No disponible | PyTorch / Transformers | No disponible en esta ficha | Modelo base original del que se exporta |
| Otros VLM de 7B (p. ej., familias LLaVA o Qwen-VL) | ~7B | No disponible | GGUF, safetensors, etc. | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas en la información proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio contiene código de ejemplo, no un modelo IR listo para usar: es necesario clonar, descargar los pesos originales (unos 15,1 GB) y ejecutar la exportación y cuantización localmente.
- Solo se soportan CPU y GPU Intel; la NPU no está soportada.
- El idioma soportado es únicamente inglés.
- La cuantización INT4 puede degradar la calidad de las descripciones respecto al modelo en precisión original; no se documentan métricas de esa degradación.
- Riesgo de alucinación inherente a los VLM al describir escenas ambiguas o con poca luz.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Dependencia de versiones concretas de OpenVINO, OpenVINO GenAI y DLStreamer; la model card advierte de que la compatibilidad con el plugin oficial 2026.3.0 no está establecida.
- La licencia MIT del paquete no exime de revisar las condiciones del modelo base `llava-hf/llava-v1.6-mistral-7b-hf` antes de uso comercial.
- El uso en videovigilancia implica obligaciones legales y éticas sobre privacidad y tratamiento de imágenes de personas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- FFmpeg: https://ffmpeg.org/
