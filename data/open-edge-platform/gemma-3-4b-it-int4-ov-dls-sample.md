# open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample

## Resumen

El repositorio `open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample` es un artefacto de ejemplo publicado por Intel (organización open-edge-platform) que empaqueta el modelo Gemma 3 4B instruct en cuantización INT4 y formato OpenVINO IR, listo para su uso en pipelines de descripción de vídeo para ciudades inteligentes. No es un modelo entrenado desde cero, sino un build pre-cuantizado y pre-exportado del modelo multimodal de Google Gemma 3 4B, orientado a inferencia en el borde (CPU, GPU y NPU) mediante OpenVINO GenAI y DLStreamer.

El paquete incluye scripts de descarga, un vídeo de ejemplo de 10 segundos y dos muestras de código (OpenVINO GenAI y DLStreamer) que generan descripciones en lenguaje natural de escenas de tráfico urbano: vehículos, peatones y flujo de tráfico. Su relevancia radica en que elimina la necesidad de exportar y cuantizar localmente, ofreciendo un punto de partida reproducible para despliegues de visión-lenguaje en hardware Intel de borde.

El modelo base es Gemma 3 4B, un transformer multimodal con capacidad de procesamiento de imagen y texto, cuantizado a INT4 para reducir el consumo de memoria y facilitar la inferencia en dispositivos sin GPU de gran tamaño. El repositorio está etiquetado únicamente para inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), modelo base Gemma 3 4B de Google |
| Parametros totales | 4B (modelo base Gemma 3 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (weight-compressed); artefacto NPU-optimizado separado (int4-cw) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado, sin necesidad de exportacion local) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B en su variante instruct (`gemma-3-4b-it`), un transformer multimodal de Google que acepta entradas de imagen y texto y genera texto. El artefacto de este repositorio no incluye entrenamiento propio: es una conversión del modelo base a OpenVINO IR con cuantización INT4 de pesos, realizada por Intel y publicada en los repositorios `OpenVINO/gemma-3-4b-it-int4-ov` (CPU/GPU) y `OpenVINO/gemma-3-4b-it-int4-cw-ov` (NPU).

La innovación técnica principal de este paquete es la integración con el stack de inferencia de Intel: OpenVINO GenAI para ejecución en CPU, GPU y NPU, y DLStreamer para pipelines de vídeo en CPU y GPU. El artefacto NPU pasa pruebas de humo separadas en DLStreamer 2026.2.0 y en builds nativos con OpenVINO 2026.4.1. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de descripciones en lenguaje natural de contenido de vídeo e imagen (image-text-to-text).
- Comprensión de escenas urbanas: vehículos, peatones, flujo de tráfico y actividad en cruces.
- Respuesta a prompts en lenguaje natural para describir eventos en tiempo real.
- Soporte de preguntas visuales sobre secuencias de vídeo (visual question answering) según los casos de uso descritos.
- Capacidad de instrucción zero-shot para descripción de eventos de vídeo.
- Procesamiento multimodal imagen + texto.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Vigilancia de ciudades inteligentes: el modelo genera descripciones continuas en lenguaje natural de cámaras de tráfico urbano, identificando vehículos, peatones y flujo circulatorio, lo que permite monitorizar intersecciones sin revisión humana constante.
- Triaje de incidentes: ante escenas anómalas en la vía pública, el modelo produce descripciones automáticas que ayudan a clasificar y priorizar eventos para operadores.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, útil para informes y planificación urbana.
- Asistencia a operadores: preguntas visuales conversacionales sobre feeds de cámara en directo, permitiendo consultar el estado de una escena mediante prompts en lenguaje natural.
- Despliegue en el borde con NPU: el artefacto NPU-optimizado permite ejecutar el modelo en dispositivos Intel con NPU, reduciendo el consumo energético en instalaciones remotas.
- Pipelines de vídeo con DLStreamer: integración en cadenas de procesamiento de vídeo en CPU/GPU para superponer subtítulos descriptivos sobre los fotogramas, como demuestra la muestra incluida.
- Prototipado de aplicaciones VLM: el repositorio sirve como punto de partida reproducible con scripts de descarga y ejemplos de código para evaluar Gemma 3 4B INT4 en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 4B en INT4, el peso comprimido ocupa del orden de 2-3 GB, aunque la información proporcionada no confirma cifras exactas.
- Hardware soportado: OpenVINO GenAI en GPU, CPU y NPU; DLStreamer en GPU y CPU (el artefacto DLStreamer no añade soporte NPU).
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: OpenVINO GenAI (CPU/GPU/NPU) y DLStreamer (CPU/GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11+, FFmpeg, drivers de dispositivo y dependencias Python según las guías de instalación de OpenVINO GenAI y DLStreamer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B IT INT4 (OpenVINO, este repo) | 4B | no disponible | Imagen + texto | MIT | Hugging Face (gated en repos OpenVINO) |
| Gemma 3 4B IT (base, Google) | 4B | no disponible | Imagen + texto | Licencia Gemma (no MIT) | Hugging Face |
| OpenVINO/gemma-3-4b-it-int4-ov | 4B | no disponible | Imagen + texto | MIT | Hugging Face (gated) |
| OpenVINO/gemma-3-4b-it-int4-cw-ov (NPU) | 4B | no disponible | Imagen + texto | MIT | Hugging Face (gated) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un artefacto de ejemplo y muestra, no un modelo entrenado de forma independiente; su comportamiento depende íntegramente de Gemma 3 4B de Google.
- Idioma limitado al inglés según la etiqueta del repositorio; no se garantiza calidad en castellano u otros idiomas.
- Los repositorios de modelos OpenVINO subyacentes están gated: es necesario aceptar los términos y autenticarse con `hf auth login` antes de descargar.
- El artefacto DLStreamer solo soporta CPU y GPU; el soporte NPU se limita a OpenVINO GenAI.
- La validación previa se realizó con un stack de desarrollo RC1, por lo que pueden existir incompatibilidades con versiones estables.
- Riesgo de alucinación inherente a los modelos de lenguaje: las descripciones generadas de escenas de vídeo pueden contener detalles inexactos y no deben usarse como única fuente en aplicaciones críticas de seguridad.
- Licencia MIT del repositorio, pero el modelo base Gemma 3 tiene su propia licencia de Google que debe revisarse para uso comercial.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample
- Modelo base Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Build INT4 OpenVINO CPU/GPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-ov
- Build INT4 OpenVINO NPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-cw-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
