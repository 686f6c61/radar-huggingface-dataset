# open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample

## Resumen

El modelo `open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample` es una distribución pre-empaquetada y cuantizada a INT4 de Gemma 3 4B Instruct de Google, convertida a formato OpenVINO IR y orientada a la descripción automática de vídeo en entornos de ciudad inteligente. Lo publica la organización `open-edge-platform` (impulsada por Intel) y no es un modelo entrenado desde cero, sino un artefacto de despliegue que combina los pesos oficiales de Gemma 3 con la cadena de herramientas de OpenVINO GenAI y DLStreamer.

El objetivo es permitir la inferencia de un modelo visión-lenguaje en hardware de borde (CPU, GPU integrada o NPU) sin necesidad de exportar ni cuantizar localmente. El artefacto por defecto soporta CPU y GPU con OpenVINO GenAI y DLStreamer, mientras que una variante separada optimizada para NPU está disponible en otro repositorio de OpenVINO. La tarea principal es generar descripciones en lenguaje natural de flujos de vídeo de cámaras de tráfico, superponiendo subtítulos sobre los fotogramas.

La relevancia actual reside en la combinación de un VLM de 4B parámetros con cuantización INT4 y un runtime de inferencia optimizado para hardware heterogéneo, lo que facilita despliegues de análisis de vídeo en tiempo real en infraestructura de borde sin depender de GPUs de datacenter. La licencia MIT del artefacto facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), basada en Gemma 3 |
| Parámetros totales | 4B (heredados de gemma-3-4b-it) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT4 (compresión de pesos); variante NPU optimizada disponible por separado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado, sin necesidad de exportación local) |
| Motor de inferencia | OpenVINO GenAI; DLStreamer (solo CPU/GPU) |
| Hardware soportado | CPU, GPU, NPU (NPU solo con el artefacto optimizado y vía OpenVINO GenAI) |
| Tarea | image-text-to-text, descripción de vídeo |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer multimodal que combina un codificador de visión con un decodificador de lenguaje. Esta distribución no aporta entrenamiento propio: reutiliza los pesos oficiales de Google y los somete a un proceso de conversión a OpenVINO IR y cuantización INT4 para reducir el espacio y acelerar la inferencia en hardware de Intel. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de este artefacto no está en la arquitectura del modelo, sino en el pipeline de despliegue: exportación previa a OpenVINO IR, cuantización INT4 verificada, y una variante específica para NPU (`gemma-3-4b-it-int4-cw-ov`) que ha pasado pruebas de humo con DLStreamer 2026.2.0 y OpenVINO 2026.4.1. El sample incluye scripts de descarga (`export_and_quantize.sh`), un ejemplo de inferencia con OpenVINO GenAI (`openvino_sample.py`) y un pipeline de DLStreamer que superpone subtítulos generados sobre los fotogramas de vídeo.

## Capacidades

- Descripción en lenguaje natural de contenido de vídeo: vehículos, peatones, flujo de tráfico y actividad en escenas urbanas.
- Comprensión visión-lenguaje zero-shot mediante prompts en lenguaje natural.
- Generación de texto instruccional heredada de Gemma 3 4B Instruct.
- Procesamiento de flujos de vídeo con muestreo de fotogramas configurable (por ejemplo, `FRAME_STRIDE = 15`).
- Integración con OpenVINO GenAI para inferencia en CPU, GPU y NPU.
- Integración con DLStreamer para pipelines de vídeo en CPU y GPU.
- Soporte de prompt en inglés (único idioma declarado).
- Capacidad de superponer subtítulos generados sobre los fotogramas mediante OpenCV en el sample incluido.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y genera descripciones continuas de vehículos, peatones y flujo circulatorio, adecuado por su naturaleza VLM y su despliegue en hardware de borde.
- Triaje y monitorización de incidentes: descripción automática de escenas anómalas en la vía pública, aprovechando la inferencia en CPU/GPU sin necesidad de GPUs dedicadas.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, con salida textual apta para indexación y búsqueda.
- Asistencia a operadores: preguntas y respuestas visuales sobre feeds de cámara en directo, usando el modelo como motor conversacional multimodal.
- Despliegue en dispositivos de borde sin GPU: la variante INT4 y el soporte de CPU/NPU permiten ejecutar el VLM en equipos con recursos limitados.
- Pipelines de vídeo con DLStreamer: integración en cadenas GStreamer/DLStreamer existentes para añadir capas de descripción semántica sobre detección de objetos.
- Prototipado rápido de aplicaciones VLM: el sample incluye descarga, vídeo de prueba y script de inferencia listos para ejecutar, lo que acelera la evaluación en entornos Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser INT4 sobre 4B parámetros, el peso comprimido ronda los 2-3 GB, aunque la información proporcionada no lo confirma.
- GPU recomendadas: no se especifican modelos concretos; el artefacto soporta GPU vía OpenVINO GenAI y DLStreamer.
- CPU: soportada por OpenVINO GenAI y DLStreamer.
- NPU: soportada únicamente mediante la variante `gemma-3-4b-it-int4-cw-ov` y OpenVINO GenAI; DLStreamer no soporta NPU.
- Cabe en GPU de consumo: probable por el tamaño INT4, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), DLStreamer; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de software: Python 3.11+, FFmpeg, entorno virtual con `--system-site-packages`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-int4-ov-dls-sample (este) | 4B | No disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| OpenVINO/gemma-3-4b-it-int4-ov | 4B | No disponible | OpenVINO IR INT4 | Según modelo base | Hugging Face (OpenVINO) |
| OpenVINO/gemma-3-4b-it-int4-cw-ov | 4B | No disponible | OpenVINO IR INT4 (NPU) | Según modelo base | Hugging Face (gated) |
| google/gemma-3-4b-it | 4B | No disponible | Safetensors (PyTorch) | Términos de Gemma | Hugging Face (Google) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El artefacto está orientado a un caso de uso concreto (descripción de vídeo en ciudad inteligente) y no se presenta como un modelo de propósito general.
- La cuantización INT4 puede degradar la calidad de las descripciones frente a los pesos originales en FP16/BF16; no se documenta la magnitud de la pérdida.
- El soporte de NPU requiere un artefacto distinto y gated, con aceptación de condiciones y autenticación en Hugging Face.
- DLStreamer no soporta NPU; el sample de DLStreamer es solo CPU/GPU.
- La validación previa se realizó con un stack de desarrollo RC1; pueden requerirse versiones específicas de OpenVINO y DLStreamer.
- Riesgo de alucinación inherente a los modelos de lenguaje: las descripciones pueden incluir elementos no presentes en la escena.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- La licencia MIT del artefacto no exime de cumplir los términos del modelo base de Google (Gemma).
- El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos se descargan desde repositorios externos mediante el script incluido.

## Enlaces

- [Hugging Face: open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample](https://huggingface.co/open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample)
- [Modelo base: google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it)
- [OpenVINO/gemma-3-4b-it-int4-ov (CPU/GPU)](https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-ov)
- [OpenVINO/gemma-3-4b-it-int4-cw-ov (NPU, gated)](https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-cw-ov)
- [Documentación de OpenVINO GenAI](https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html)
- [FFmpeg](https://ffmpeg.org/)
