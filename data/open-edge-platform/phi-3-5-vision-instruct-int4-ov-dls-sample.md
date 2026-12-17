# open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample

## Resumen
`open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample` es un artefacto de despliegue de Intel (organización open-edge-platform) que empaqueta el modelo vision-language Phi-3.5-vision-instruct de Microsoft en formato OpenVINO INT4, junto con scripts de ejemplo para OpenVINO GenAI y DLStreamer. No es un modelo entrenado desde cero: es una conversión pre-cuantizada y lista para ejecutar en CPU, GPU y NPU de Intel, orientada a la descripción automática de vídeo en entornos de ciudad inteligente (tráfico, peatones, flujo vehicular).

El repositorio proporciona el pipeline completo: descarga del IR OpenVINO, vídeo de ejemplo de 10 segundos y código Python que genera subtítulos continuos sobre los fotogramas. La propuesta de valor es la ausencia de exportación o cuantización local: el usuario clona, ejecuta `export_and_quantize.sh` y obtiene inferencia en hardware de borde sin necesidad de GPU de datacenter.

Es relevante para desarrolladores que despliegan modelos multimodales en el edge con requisitos de latencia y consumo ajustados, y que necesitan una alternativa cuantizada en INT4/NF4 con soporte oficial de OpenVINO GenAI y DLStreamer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Phi-3.5-vision-instruct de Microsoft); no se detalla en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo DLStreamer usa `MAX_PROMPT_LEN=4096` |
| Tipos de cuantizacion | INT4 (CPU/GPU), NF4 (NPU) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado y pre-cuantizado); sin necesidad de exportación local |

## Arquitectura y entrenamiento
El artefacto envuelve Phi-3.5-vision-instruct, un modelo vision-language de Microsoft con comprensión nativa de vídeo multifotograma, razonamiento sobre gráficos y comprensión de documentos. La model card no aporta detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el empaquetado: se distribuyen dos IRs OpenVINO pre-cuantizados (`OpenVINO/Phi-3.5-vision-instruct-int4-ov` para CPU/GPU y `OpenVINO/Phi-3.5-vision-instruct-nf4-ov` para NPU), con scripts de ejemplo para OpenVINO GenAI y para DLStreamer. El sample de DLStreamer se limita a CPU y GPU; el soporte NPU se ofrece únicamente a través de OpenVINO GenAI, con una prueba de humo documentada sobre la imagen oficial DLStreamer 2026.2.0 usando el artefacto NF4 y `pipeline-config=MAX_PROMPT_LEN=4096`.

## Capacidades
- Generación de descripciones en texto libre de contenido de vídeo a partir de un prompt en lenguaje natural.
- Comprensión de vídeo multifotograma (multi-frame video understanding).
- Razonamiento sobre gráficos (chart reasoning) y comprensión de documentos.
- Respuesta a preguntas visuales conversacionales sobre secuencias de vídeo.
- Soporte de inferencia en CPU, GPU y NPU de Intel mediante OpenVINO GenAI.
- Integración con DLStreamer para pipelines de vídeo (CPU/GPU).
- Capacidad multilingüe: limitada al inglés según la etiqueta de idioma del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso
- Vigilancia de ciudad inteligente: el modelo recibe el flujo de una cámara de tráfico y un prompt en lenguaje natural y genera subtítulos continuos describiendo vehículos, peatones y flujo circulatorio; es adecuado porque el artefacto INT4 reduce el consumo en hardware de borde.
- Triaje y monitorización de incidentes: descripción automática de escenas anómalas en la vía pública, aprovechando la comprensión de vídeo multifotograma para detectar cambios entre fotogramas consecutivos.
- Análisis de tráfico: registro multimodal de densidad vehicular, flujo de peatones y actividad en pasos de cebra, integrándolo en pipelines DLStreamer sobre CPU o GPU.
- Asistencia al operador: preguntas y respuestas visuales conversacionales sobre cámaras en directo, usando el modelo como capa de descripción en lenguaje natural sobre el feed.
- Despliegue en edge sin GPU de datacenter: el artefacto NF4 permite ejecutar el modelo en NPU de Intel con OpenVINO GenAI, útil en equipos embebidos con presupuesto térmico y energético limitado.
- Prototipado rápido de aplicaciones VLM: el script `export_and_quantize.sh` y el vídeo de ejemplo permiten validar el pipeline completo en minutos sin exportar ni cuantizar manualmente.
- Análisis de documentos y gráficos en flujos industriales: la capacidad de chart reasoning y document comprehension del modelo base permite extraer descripciones de paneles e informes capturados por cámara.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible en la información proporcionada; el artefacto está cuantizado a INT4 (CPU/GPU) y NF4 (NPU), lo que reduce sustancialmente el footprint frente al modelo en precisión completa.
- GPU recomendadas: no se especifican modelos concretos; el artefacto soporta GPU de Intel a través de OpenVINO GenAI y DLStreamer.
- CPU: soportada mediante OpenVINO GenAI y DLStreamer.
- NPU: soportada únicamente mediante OpenVINO GenAI con el artefacto NF4; DLStreamer no añade soporte NPU en este sample (aunque se documenta una prueba de humo con la imagen DLStreamer 2026.2.0).
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: OpenVINO GenAI, DLStreamer (CPU/GPU), Python 3.11+ y FFmpeg como dependencias.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample | no disponible | no disponible (ejemplo con `MAX_PROMPT_LEN=4096`) | MIT | OpenVINO IR INT4/NF4, OpenVINO GenAI, DLStreamer | Sample de despliegue de Intel para vídeo en edge |
| microsoft/Phi-3.5-vision-instruct | no disponible en esta ficha | no disponible en esta ficha | MIT (modelo base) | PyTorch/Transformers | Modelo base original de Microsoft |
| OpenVINO/Phi-3.5-vision-instruct-int4-ov | no disponible | no disponible | MIT | OpenVINO IR INT4 | IR pre-cuantizado sin los scripts de sample |
| OpenVINO/Phi-3.5-vision-instruct-nf4-ov | no disponible | no disponible | MIT | OpenVINO IR NF4 | IR pre-cuantizado para NPU |

## Limitaciones y advertencias
- Idioma: el repositorio está etiquetado únicamente como inglés; no se garantiza un rendimiento equivalente en castellano.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; al ser un modelo de descripción de escenas urbanas, puede heredar sesgos del modelo base de Microsoft.
- Alucinación: como todo VLM generativo, puede producir descripciones plausibles pero incorrectas de objetos o eventos no presentes en el fotograma; conviene validar en producción.
- Licencia MIT: permite uso comercial, pero el modelo base Phi-3.5-vision-instruct tiene su propia licencia que debe revisarse por separado.
- Soporte NPU: el sample de DLStreamer no añade soporte NPU; solo OpenVINO GenAI lo ofrece con el artefacto NF4.
- Dependencias: requiere Python 3.11+, FFmpeg y drivers de dispositivo de Intel; la validación previa se realizó con el stack RC1 de desarrollo.
- Repositorio de tamaño 0.0 GB y solo 64 descargas: ecosistema muy incipiente, con riesgo de falta de mantenimiento o cambios en la API de OpenVINO.
- El script `export_and_quantize.sh` solicita aprobación antes de descargar el modelo y el vídeo de ejemplo; hay que ejecutarlo desde el directorio que contiene el script.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- IR INT4 (CPU/GPU): https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-int4-ov
- IR NF4 (NPU): https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-nf4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
