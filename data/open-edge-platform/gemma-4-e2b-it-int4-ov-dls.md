# open-edge-platform/gemma-4-e2b-it-int4-ov-dls

## Resumen

El modelo `gemma-4-e2b-it-int4-ov-dls` es una exportación a OpenVINO en precisión INT4 de Gemma-4-E2B-it, el modelo de visión-lenguaje de Google orientado a razonamiento multimodal en cliente (edge). Lo publica el repositorio `open-edge-platform` de Intel como artefacto listo para usar con OpenVINO GenAI y DLStreamer, sin necesidad de exportar ni cuantizar localmente. El caso de uso principal es la descripción en lenguaje natural de vídeo procedente de cámaras de tráfico en escenarios de ciudad inteligente.

La relevancia de esta ficha radica en que empaqueta un VLM de Google en un formato de inferencia optimizado para hardware Intel (CPU, GPU y NPU), lo que permite desplegar descripción de vídeo en tiempo real en equipos de borde sin GPU dedicada de gran tamaño. La arquitectura subyacente es la de Gemma-4-E2B-it (modelo multimodal de la familia Gemma 4 con tamaño "E2B"), aunque la model card no detalla parámetros, contexto ni composición del entrenamiento.

Se trata de un artefacto de muestra (sample) con licencia MIT y soporte únicamente en inglés, pensado como punto de partida para pipelines de DLStreamer y OpenVINO GenAI en aplicaciones de videovigilancia y análisis de tráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) de la familia Gemma 4; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (weight-compressed); artefactos separados para CPU/GPU y para NPU |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); tokenizador OpenVINO (`openvino_tokenizer` / `openvino_detokenizer`) |
| Motor de inferencia | OpenVINO GenAI (GPU, CPU, NPU); DLStreamer (GPU, CPU) |
| Modelo base | `google/gemma-4-E2B-it` |
| Tarea | image-text-to-text; descripción de vídeo con prompt en lenguaje natural |
| Hardware soportado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Descargas | 56 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base `gemma-4-E2B-it` (número de capas, atención, mecanismo de visión, etc.). Se describe como un "Google Gemma 4 edge client architecture designed for efficient client-side multimodal reasoning on modern AI PCs", es decir, un modelo multimodal de la familia Gemma 4 optimizado para razonamiento en el cliente. El artefacto publicado es una conversión a OpenVINO IR en INT4 con compresión de pesos, pre-exportada desde PyTorch/Transformers, sin información sobre el proceso de cuantización más allá de la precisión resultante.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información disponible. Lo único relevante a nivel de despliegue es que existen dos artefactos: uno por defecto para CPU/GPU (`OpenVINO/gemma-4-E2B-it-int4-ov`) y otro optimizado para NPU (`OpenVINO/gemma-4-E2B-it-int4-cw-ov`), ambos pre-exportados y sin necesidad de cuantización local.

## Capacidades

- Descripción en lenguaje natural de contenido de vídeo a partir de un prompt de texto (image-text-to-text / video-description).
- Generación de subtítulos continuos sobre flujos de vídeo de cámaras de tráfico: vehículos, peatones y flujo de tráfico.
- Respuesta a preguntas visuales conversacionales sobre feeds de cámara en directo (operator assistance).
- Procesamiento multimodal imagen + texto con prompts en lenguaje natural.
- Integración con pipelines de DLStreamer para superponer subtítulos visuales sobre los fotogramas de vídeo.
- Ejecución en hardware Intel de borde: CPU, GPU y NPU mediante OpenVINO GenAI.
- Soporte de inferencia en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito (thinking) en la información disponible.

## Casos de uso

- **Vigilancia de ciudad inteligente**: el modelo recibe un flujo de vídeo de una cámara de tráfico y un prompt en lenguaje natural, y genera descripciones continuas de vehículos, peatones y flujo circulatorio. Es adecuado porque está empaquetado en INT4 para ejecutarse en CPU/GPU/NPU de borde sin GPU de datacenter.
- **Triaje y monitorización de incidentes**: descripción automática de escenas anómalas en la calle para priorizar la revisión humana. El modelo genera texto libre sobre lo que ve en el fotograma, lo que permite alimentar sistemas de alerta con descripciones legibles.
- **Análisis de tráfico multimodal**: registro en lenguaje natural de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, combinable con metadatos de la cámara para análisis posterior.
- **Asistencia a operadores**: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, permitiendo a un operador consultar en lenguaje natural qué ocurre en una intersección concreta.
- **Procesamiento de vídeo con DLStreamer**: integración del modelo como elemento `gvagenai` en un pipeline de DLStreamer que superpone subtítulos sobre los fotogramas, útil para generar vídeo anotado automáticamente.
- **Prototipado en AI PCs**: el artefacto NPU permite probar razonamiento multimodal en equipos con NPU Intel sin necesidad de exportar ni cuantizar el modelo, acelerando la evaluación de casos de uso de borde.
- **Generación de metadatos para archivado de vídeo**: descripción automática de clips de 10 segundos (como el vídeo de muestra incluido) para indexar y buscar contenido de videovigilancia por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la model card. Al ser un artefacto INT4 de un modelo "E2B" (edge, 2B aproximados por nomenclatura, aunque no confirmado), el consumo debería ser bajo, pero no se proporcionan cifras.
- **GPU recomendadas**: el artefacto por defecto soporta GPU y CPU con OpenVINO GenAI y DLStreamer; el artefacto NPU soporta NPU con OpenVINO GenAI. No se listan modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- **Consumer GPU**: no se especifica compatibilidad con GPU de consumo; el enfoque es hardware Intel de borde (CPU, GPU integrada, NPU).
- **Opciones de despliegue**: OpenVINO GenAI (GPU, CPU, NPU) y DLStreamer (GPU, CPU). Requiere Python 3.11+ y FFmpeg para transcodificar el vídeo de muestra.
- **Latencia y throughput**: no disponibles. La model card menciona que el sample genera descripciones periódicas sobre un clip de 10 segundos, pero no aporta métricas.
- **Notas de despliegue**: si el tokenizador incluido es más nuevo que el runtime de OpenVINO activo, el script reconvierte `openvino_tokenizer` y `openvino_detokenizer`; sin este paso, el elemento `gvagenai` falla al cargar el tokenizador. El artefacto NPU pasó una prueba de humo separada con DLStreamer y OpenVINO 2026.4.1, pero no con la imagen oficial de DLStreamer 2026.2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `open-edge-platform/gemma-4-e2b-it-int4-ov-dls` | no disponible | no disponible | MIT | Hugging Face (56 descargas) | Artefacto OpenVINO INT4 para CPU/GPU/NPU con sample DLStreamer |
| `google/gemma-4-E2B-it` | no disponible | no disponible | no disponible | Hugging Face | Modelo base en PyTorch/Transformers |
| `OpenVINO/gemma-4-E2B-it-int4-ov` | no disponible | no disponible | no disponible | Hugging Face | Build INT4 para CPU/GPU |
| `OpenVINO/gemma-4-E2B-it-int4-cw-ov` | no disponible | no disponible | no disponible | Hugging Face | Build INT4 optimizado para NPU |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a disponibilidad y formato de distribución.

## Limitaciones y advertencias

- **Idioma**: solo soporta inglés (`en`); no se garantiza un rendimiento correcto en castellano u otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos en la model card; al ser un modelo de descripción de vídeo, puede reflejar sesgos presentes en los datos de entrenamiento del modelo base.
- **Alucinación**: no se aportan datos sobre tasas de alucinación; en descripción de vídeo, el modelo podría generar descripciones plausibles pero incorrectas de objetos o eventos no presentes.
- **Licencia**: MIT para este artefacto; sin embargo, el modelo base `google/gemma-4-E2B-it` tiene su propia licencia que debe revisarse antes de uso comercial.
- **Madurez**: es un artefacto de muestra (sample) con 56 descargas y 0 likes; no está validado para producción a gran escala.
- **Dependencias de runtime**: requiere OpenVINO GenAI y/o DLStreamer con versiones específicas; el artefacto NPU no funcionó con la imagen oficial de DLStreamer 2026.2.0 y necesitó OpenVINO 2026.4.1 en una prueba de humo separada.
- **Tokenizador**: puede requerir reconversión si el tokenizador incluido es más nuevo que el runtime activo, lo que provoca fallos de carga en `gvagenai`.
- **Hardware**: el soporte NPU en DLStreamer no está incluido; DLStreamer solo funciona en CPU/GPU.
- **Contexto**: no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones largas o vídeos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e2b-it-int4-ov-dls
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build INT4 CPU/GPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Build INT4 NPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-cw-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentación de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Repositorio de sample: https://huggingface.co/open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample
