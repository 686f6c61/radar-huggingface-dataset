# open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample

## Resumen

`open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample` es un paquete de ejemplo (sample) publicado por Intel bajo el paraguas open-edge-platform que empaqueta el modelo visión-lenguaje Qwen3-VL-4B-Instruct de Alibaba en formato OpenVINO IR cuantizado a INT4, junto con scripts de descarga y demos de inferencia para OpenVINO GenAI y DLStreamer. El objetivo del repositorio no es distribuir un modelo nuevo, sino demostrar un flujo de trabajo completo de descripción de vídeo en tiempo real orientado a ciudades inteligentes (smart city): vigilancia de tráfico, triaje de incidentes, análisis de flujo peatonal y asistencia a operadores.

El modelo subyacente es un VLM de 4.000 millones de parámetros con arquitectura vision-first, ajustado para grounding visual denso, seguimiento de instrucciones y chat conversacional. La versión cuantizada a INT4 reduce la huella de memoria lo suficiente para ejecutarse en CPU, GPU integrada o NPU de plataformas Intel, sin necesidad de exportar ni cuantizar localmente. El repositorio incluye un vídeo de ejemplo de 10 segundos y dos muestras de código (OpenVINO GenAI y DLStreamer) que generan subtítulos continuos sobre los fotogramas.

Su relevancia actual radica en que muestra una vía práctica de despliegue de VLMs en el edge con hardware Intel, un escenario donde la VRAM de GPU dedicada no está disponible y la eficiencia energética y de memoria es crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal, visión + lenguaje); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 4B (según el nombre del modelo base Qwen3-VL-4B-Instruct) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (weight-compressed); artefacto NPU con cuantización GQ (group quantization) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado, sin necesidad de exportación local) |
| Framework de inferencia | OpenVINO GenAI (GPU, CPU, NPU) y DLStreamer (GPU, CPU) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (Alibaba) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base más allá de describirlo como un vision-language model "vision-first" de Alibaba, ajustado específicamente para grounding visual denso, seguimiento de instrucciones y chat conversacional. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica relevante de este paquete no está en el modelo sino en el pipeline de despliegue: se distribuyen artefactos OpenVINO IR ya exportados y cuantizados a INT4 (uno para CPU/GPU y otro optimizado para NPU con cuantización de grupo), de modo que el usuario no necesita ejecutar exportación ni cuantización. El sample procesa vídeo con un `FRAME_STRIDE` configurable (15 por defecto), generando descripciones periódicas de la escena y superponiendo un banner de subtítulos sobre los fotogramas. La muestra de DLStreamer integra el modelo en un pipeline de vídeo GStreamer para procesamiento de flujo continuo.

## Capacidades

- Descripción de vídeo en texto libre a partir de un prompt en lenguaje natural.
- Comprensión imagen-texto (pipeline `image-text-to-text`).
- Grounding visual denso: localización y descripción de vehículos, peatones y flujo de tráfico.
- Seguimiento de instrucciones y chat conversacional multimodal.
- Respuesta a preguntas visuales sobre fotogramas de cámara (visual question answering).
- Procesamiento de flujo de vídeo continuo con generación periódica de captions.
- Ejecución en CPU, GPU y NPU mediante OpenVINO GenAI; en CPU y GPU mediante DLStreamer.
- Soporte multilingüe: únicamente inglés según los metadatos del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe el flujo de una cámara de tráfico y genera descripciones continuas de vehículos, peatones y flujo circulatorio, lo que permite monitorizar intersecciones sin personal dedicado.
- Triaje de incidentes: al describir automáticamente escenas anómalas (vehículos detenidos, aglomeraciones), el sistema puede priorizar alertas para operadores humanos y reducir el tiempo de respuesta.
- Análisis de tráfico multimodal: registro en texto de densidad de vehículos, flujo peatonal y actividad en pasos de cebra, útil para informes y planificación urbana.
- Asistencia a operadores: preguntas y respuestas visuales en lenguaje natural sobre cámaras en directo, por ejemplo "¿cuántos peatones cruzan ahora?".
- Despliegue en edge con hardware Intel: al estar cuantizado a INT4 y ejecutarse en CPU, GPU integrada o NPU, es adecuado para dispositivos sin GPU dedicada en farolas, semáforos o cámaras inteligentes.
- Integración en pipelines de vídeo GStreamer: la muestra de DLStreamer permite insertar el VLM en un grafo de procesamiento de vídeo existente para añadir capas de descripción semántica.
- Prototipado rápido de aplicaciones VLM: el repositorio incluye script de descarga, vídeo de prueba y dos muestras funcionales, lo que acelera la evaluación del modelo en un entorno local antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 4B en INT4, la huella de pesos ronda los 2-3 GB, aunque el repositorio no publica cifras de memoria.
- GPU recomendadas: no se especifican modelos concretos; el paquete está orientado a GPU integradas y discretas de Intel compatibles con OpenVINO.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU Intel con soporte OpenVINO; no se detallan modelos concretos.
- Aceleradores soportados: CPU, GPU y NPU mediante OpenVINO GenAI; CPU y GPU mediante DLStreamer (DLStreamer no soporta NPU en este sample).
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) y DLStreamer. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisitos de software: Python 3.11+, FFmpeg, OpenVINO GenAI y DLStreamer (guía de instalación en Ubuntu). La validación previa se realizó con el stack de desarrollo RC1.
- Nota sobre NPU: el artefacto NPU pasó una prueba de humo separada con DLStreamer y OpenVINO 2026.4.1, pero no con la imagen oficial de DLStreamer 2026.2.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct INT4 (OpenVINO, este repo) | 4B | No disponible | MIT | Hugging Face, artefacto OpenVINO IR pre-cuantizado |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | No disponible | No disponible en la información proporcionada | Hugging Face, pesos PyTorch/Transformers |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-ov | 4B | No disponible | No disponible en la información proporcionada | Hugging Face, artefacto OpenVINO IR INT4 para CPU/GPU |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov | 4B | No disponible | No disponible en la información proporcionada | Hugging Face, artefacto OpenVINO IR INT4 con cuantización de grupo para NPU |

Los tres artefactos OpenVINO son variantes del mismo modelo base; la diferencia principal es el formato de cuantización y el hardware objetivo. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el repositorio declara únicamente inglés (`en`); no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-VL-4B-Instruct, que no se detalla en la información proporcionada.
- Riesgo de alucinación: como todo VLM, puede generar descripciones plausibles pero incorrectas de la escena; en aplicaciones de vigilancia o triaje de incidentes esto puede derivar en falsos positivos o negativos.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo entrenado principalmente en inglés y orientado a escenas urbanas, su comportamiento en otros contextos culturales o geográficos no está evaluado.
- Contexto: la longitud de contexto no está publicada, lo que dificulta planificar conversaciones multi-turno o vídeos largos.
- Restricciones de despliegue: DLStreamer solo soporta CPU y GPU en este sample; el soporte NPU en DLStreamer es experimental y dependiente de versiones concretas de OpenVINO.
- Dependencia de versiones: la validación se hizo con el stack RC1 y con OpenVINO 2026.4.1 para la prueba NPU; pueden aparecer incompatibilidades con otras versiones.
- El repositorio es un sample, no un modelo de producción: incluye scripts de descarga y demos, pero no garantiza mantenimiento ni soporte a largo plazo.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos, lo que sugiere que los pesos se descargan mediante el script `export_and_quantize.sh` y no están incluidos directamente en el repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Artefacto INT4 CPU/GPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-ov
- Artefacto INT4 NPU (cuantización de grupo): https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
