# open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls

## Resumen

Phi-3.5-vision-instruct INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Phi-3.5-vision-instruct de Microsoft, publicada por open-edge-platform (Intel) en formato OpenVINO IR ya cuantizado. El artefacto por defecto emplea INT4 para CPU y GPU, mientras que existe una variante NF4 separada orientada a NPU. El modelo original es un transformer multimodal de 4.200 millones de parametros con ventana de contexto de 128.000 tokens, disenado para comprension de imagenes y video multifotograma.

El problema que resuelve esta publicacion concreta es el despliegue eficiente en hardware de borde: elimina la necesidad de exportar y cuantizar localmente, ofreciendo artefactos listos para OpenVINO GenAI y para el pipeline DLStreamer de Intel. Su caso de uso de referencia es la descripcion automatica de video en entornos de ciudad inteligente, generando subtitulos en lenguaje natural sobre flujos de camaras de trafico.

Es relevante ahora porque permite ejecutar un VLM capaz de razonamiento sobre graficos, documentos y video multifotograma en CPU, GPU integrada y NPU sin GPU dedicada, lo que abarata despliegues de analitica visual en vigilancia urbana, triaje de incidentes y asistencia a operadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + decoder de lenguaje); pesos exportados a OpenVINO IR |
| Parametros totales | 4.200 millones (modelo base Phi-3.5-vision-instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base); en DLStreamer se recomienda `MAX_PROMPT_LEN=4096` |
| Tipos de cuantizacion | INT4 (CPU/GPU), NF4 (NPU) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR pre-exportado (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-3.5-vision-instruct de Microsoft, un transformer multimodal que combina un codificador visual con el decoder de lenguaje de la familia Phi-3.5. Soporta entrada de multiples imagenes y comprension nativa de video multifotograma, ademas de razonamiento sobre graficos y documentos. La model card de esta distribucion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card original de Microsoft y no se reproducen aqui, por lo que se consideran no disponibles en la informacion proporcionada.

La innovacion de esta publicacion es el pipeline de despliegue: los pesos se distribuyen como OpenVINO IR ya cuantizados, sin exportacion ni calibracion local. La variante INT4 esta validada para CPU y GPU mediante OpenVINO GenAI y DLStreamer; la variante NF4 esta optimizada para NPU con OpenVINO GenAI. El artefacto NPU requiere, segun la model card, un tokenizer IR reconvertido para la version 2026.2 de DLStreamer y un limite de prompt de 4096 tokens en las pruebas de humo sobre NPU.

## Capacidades

- Generacion de descripciones en lenguaje natural de contenido visual, incluyendo video multifotograma.
- Comprension de imagenes individuales y de secuencias de fotogramas con continuidad temporal.
- Razonamiento sobre graficos y tablas (chart reasoning).
- Comprension de documentos con maquetacion compleja.
- Respuesta a preguntas visuales en formato conversacional (visual question answering).
- Generacion de texto libre guiada por prompt en lenguaje natural.
- Inferencia en CPU, GPU y NPU mediante OpenVINO GenAI; en DLStreamer, CPU y GPU.
- Integracion con pipelines de video en tiempo real mediante DLStreamer.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa el flujo de una camara de trafico y genera subtitulos continuos describiendo vehiculos, peatones y flujo circulatorio, superponiendo el texto sobre los fotogramas mediante DLStreamer.
- Triaje de incidentes: ante escenas anormales en la via publica, el modelo produce una descripcion textual que permite clasificar y priorizar el evento sin revision humana inicial.
- Analisis de trafico multimodal: registro continuo de densidad de vehiculos, afluencia de peatones y actividad en pasos de cebra, apto para cuadros de mando urbanos.
- Asistencia a operadores: preguntas y respuestas en lenguaje natural sobre una camara en directo, de modo que el operador consulta la escena sin revisar el video manualmente.
- Despliegue en borde sin GPU dedicada: al ejecutarse en CPU o NPU con cuantizacion INT4/NF4, encaja en equipos compactos de campo donde no cabe una GPU de datacenter.
- Procesamiento por lotes de grabaciones: descripcion automatica de archivos de video historicos para indexacion y busqueda semantica posterior.
- Extraccion de informacion de documentos y graficos escaneados en flujos de digitalizacion, aprovechando la comprension de documentos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; con cuantizacion INT4 sobre 4.200 millones de parametros, el peso de los pesos ronda los 2-3 GB, a lo que se suma el codificador visual y las activaciones.
- GPU: soportado en GPU mediante OpenVINO GenAI y DLStreamer; no se especifican modelos concretos de GPU en la informacion.
- CPU: soportado mediante OpenVINO GenAI y DLStreamer.
- NPU: soportado mediante OpenVINO GenAI con el artefacto NF4; DLStreamer no anade soporte NPU segun la model card.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 ni con iGPU concretas en la informacion disponible.
- Despliegue: OpenVINO GenAI (`VLMPipeline`) y DLStreamer 2026.2.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Python 3.11 o superior y FFmpeg para transcodificar el video de muestra.
- Latencia y throughput: no disponibles; la model card solo describe generacion periodica de descripciones con `max_new_tokens=40` y `FRAME_STRIDE=15` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3.5-vision-instruct INT4 (esta ficha) | 4.200 M | 128.000 tokens | OpenVINO IR INT4/NF4 | MIT | Hugging Face (open-edge-platform) |
| Phi-3.5-vision-instruct (Microsoft) | 4.200 M | 128.000 tokens | PyTorch / Transformers | MIT | Hugging Face (microsoft) |
| OpenVINO/Phi-3.5-vision-instruct-int4-ov | 4.200 M | 128.000 tokens | OpenVINO IR INT4 | MIT | Hugging Face (OpenVINO) |
| OpenVINO/Phi-3.5-vision-instruct-nf4-ov | 4.200 M | 128.000 tokens | OpenVINO IR NF4 | MIT | Hugging Face (OpenVINO) |

Las tres alternativas comparten pesos base; la diferencia estriba en el formato y en el hardware objetivo. No se dispone de datos de rendimiento comparado con otros VLM de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language` de la model card; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las descripciones de escenas pueden inventar objetos o actividades no presentes en el fotograma.
- La cuantizacion INT4 y NF4 puede degradar la precision respecto al modelo en punto flotante; no se documenta la perdida exacta.
- El artefacto NPU requiere pasos adicionales (tokenizer IR reconvertido para 2026.2 y `MAX_PROMPT_LEN=4096`) y no esta cubierto por el ejemplo DLStreamer.
- DLStreamer no soporta NPU con este artefacto; las pruebas NPU se limitan a OpenVINO GenAI y a pruebas de humo.
- La validacion se realizo sobre una version RC1 del stack de runtime; conviene fijar versiones en produccion.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Microsoft y de los artefactos OpenVINO de origen.
- El repositorio figura con 0.0 GB y 43 descargas, lo que sugiere un artefacto de distribucion ligero que descarga los pesos mediante script, no un paquete completo.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls
- Modelo base Microsoft: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Artefacto INT4 CPU/GPU: https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-int4-ov
- Artefacto NF4 para NPU: https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-nf4-ov
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
