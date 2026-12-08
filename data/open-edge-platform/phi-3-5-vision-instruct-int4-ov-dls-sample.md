# open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample

## Resumen

Phi-3.5-vision-instruct INT4 (OpenVINO) es un artefacto de inferencia pre-exportado y cuantizado del modelo vision-lenguaje Phi-3.5-vision-instruct de Microsoft, publicado por open-edge-platform (Intel) bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de una conversión a formato OpenVINO IR en precisión INT4 (y una variante NF4 para NPU) que elimina la necesidad de exportar o cuantizar localmente, permitiendo ejecutar el VLM original en CPU, GPU y NPU de Intel mediante OpenVINO GenAI y en CPU/GPU mediante DLStreamer.

El caso de uso que motiva este artefacto es la descripción automática de vídeo en entornos de ciudad inteligente: dada una secuencia de vídeo de una cámara de tráfico y un prompt en lenguaje natural, el modelo genera subtítulos continuos que describen vehículos, peatones y flujo de tráfico. El paquete incluye scripts de descarga, una muestra de inferencia con OpenVINO GenAI y una integración con el pipeline de Intel DLStreamer, junto con un vídeo de ejemplo de 10 segundos.

La relevancia actual reside en que demuestra el despliegue de un VLM multimodal de tamaño medio en hardware de borde (edge) sin GPU de datacenter, con soporte nativo de comprensión multi-frame de vídeo, razonamiento sobre gráficos y comprensión de documentos. El repositorio tiene un tamaño de 0,0 GB (solo metadatos y scripts; los pesos se descargan desde los repositorios OpenVINO referenciados) y 43 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base Phi-3.5-vision-instruct de Microsoft), exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (CPU/GPU), NF4 (NPU) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); variantes INT4 y NF4 |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: es una exportacion del Phi-3.5-vision-instruct de Microsoft a formato OpenVINO IR, con cuantizacion INT4 para CPU/GPU y NF4 para NPU. La arquitectura subyacente es la del modelo original de Microsoft, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica de este repositorio es el propio pipeline de despliegue: los artefactos vienen pre-exportados y pre-cuantizados, de modo que el usuario no necesita ejecutar conversion ni calibracion. La inferencia se realiza con OpenVINO GenAI (dispositivos GPU, CPU y NPU) o con Intel DLStreamer (solo GPU y CPU). La muestra procesa el vídeo con un `FRAME_STRIDE` configurable (15 por defecto) y genera descripciones periódicas con `max_new_tokens` ajustable, dibujando un banner de subtítulos sobre los fotogramas. Para NPU se requiere el artefacto NF4 y, en el caso de DLStreamer, un tokenizer IR reconvertido para la version 2026.2 y `MAX_PROMPT_LEN=4096`.

## Capacidades

- Generacion de descripciones de vídeo multi-frame nativas: el modelo procesa varias imagenes de una secuencia y produce texto continuo sobre la escena.
- Comprension de imagenes y texto (image-text-to-text) con prompts en lenguaje natural.
- Razonamiento sobre graficos (chart reasoning) y comprension de documentos, segun la model card.
- Descripcion de escenas urbanas: vehiculos, peatones, flujo de trafico y actividades en intersecciones.
- Respuesta a preguntas visuales (visual question answering) sobre fotogramas o secuencias.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO GenAI; CPU y GPU mediante DLStreamer.
- Soporte de integracion en pipelines de videovigilancia con superposicion de subtitulos sobre el flujo de vídeo.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de una camara de trafico y genera descripciones en tiempo real de vehiculos, peatones y cruces, adecuado por su comprension multi-frame y su despliegue en hardware de borde sin GPU de datacenter.
- Triaje y monitorizacion de incidentes: ante escenas anómalas en la calle, el modelo produce una descripcion textual que permite priorizar la revision por parte de operadores, reduciendo el volumen de video que debe revisarse manualmente.
- Analisis de trafico multimodal: registro continuo en lenguaje natural de la densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes y auditorias de movilidad.
- Asistencia a operadores: preguntas y respuestas conversacionales sobre feeds de camara en directo, usando el modelo como capa de comprension visual sobre el pipeline de DLStreamer.
- Procesamiento de video en el borde: despliegue en equipos con CPU o NPU Intel gracias a las variantes INT4 y NF4, sin necesidad de exportar ni cuantizar el modelo localmente.
- Prototipado de pipelines de vision-lenguaje: la muestra incluida (`openvino_sample.py`) y el script `export_and_quantize.sh` permiten validar rapidamente un flujo completo de descarga, inferencia y superposicion de subtitulos sobre un vídeo de ejemplo.
- Analisis de documentos y graficos en flujos de trabajo con OpenVINO: el modelo base soporta comprension de documentos y graficos, por lo que puede reutilizarse en tareas de extraccion y descripcion de contenido visual estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al ser cuantizacion INT4/NF4 y ejecutarse en CPU, GPU y NPU de Intel, el requisito de memoria dedicada no se especifica.
- GPU recomendadas: no se listan modelos concretos; el artefacto soporta GPU Intel a traves de OpenVINO GenAI y DLStreamer.
- Soporte en NPU: requiere el artefacto NF4 (`OpenVINO/Phi-3.5-vision-instruct-nf4-ov`) y OpenVINO GenAI; DLStreamer no soporta NPU en este ejemplo.
- Cabe en GPU de consumo: no disponible (no se especifican modelos de GPU de consumo validados).
- Opciones de despliegue: OpenVINO GenAI (GPU, CPU, NPU) y Intel DLStreamer (GPU, CPU); se ha validado con la imagen oficial DLStreamer 2026.2.0 y una build nativa con OpenVINO 2026.4.1.
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el vídeo de ejemplo, y el stack de runtime indicado en la matriz de soporte de dispositivos del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Phi-3.5-vision-instruct INT4 (OpenVINO, este artefacto) | no disponible | no disponible | MIT | OpenVINO IR INT4/NF4; GenAI y DLStreamer | Pre-exportado, orientado a CPU/GPU/NPU Intel y a descripcion de vídeo |
| Phi-3.5-vision-instruct (Microsoft) | no disponible | no disponible | MIT | PyTorch/Transformers | Modelo base original; requiere exportacion y cuantizacion propias |
| OpenVINO/Phi-3.5-vision-instruct-int4-ov | no disponible | no disponible | no disponible | OpenVINO IR INT4 | Artefacto INT4 de referencia para CPU/GPU del que depende este repositorio |
| OpenVINO/Phi-3.5-vision-instruct-nf4-ov | no disponible | no disponible | no disponible | OpenVINO IR NF4 | Variante optimizada para NPU |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las descripciones y prompts en otros idiomas no estan garantizados.
- Es un artefacto de despliegue, no un modelo nuevo: sus capacidades y sesgos son los del Phi-3.5-vision-instruct de Microsoft, cuyos detalles no se recogen en esta model card.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: las descripciones de escenas pueden incluir objetos o acciones no presentes en el vídeo, algo critico en vigilancia.
- La descripcion se genera por muestreo de fotogramas (`FRAME_STRIDE`), por lo que eventos entre fotogramas pueden no detectarse.
- El soporte de NPU esta limitado a OpenVINO GenAI con el artefacto NF4; DLStreamer no soporta NPU en este ejemplo.
- La validacion con DLStreamer 2026.2.0 requirio un tokenizer IR reconvertido y `MAX_PROMPT_LEN=4096`; otras combinaciones de versiones pueden no funcionar.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base de Microsoft y de los artefactos OpenVINO referenciados.
- El repositorio no incluye los pesos (tamano 0,0 GB); la descarga se realiza desde repositorios externos mediante el script incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Artefacto INT4 para CPU/GPU: https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-int4-ov
- Artefacto NF4 para NPU: https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-nf4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
