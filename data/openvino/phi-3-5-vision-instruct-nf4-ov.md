# OpenVINO/Phi-3.5-vision-instruct-nf4-ov

## Resumen

Phi-3.5-vision-instruct-nf4-ov es la conversión a formato OpenVINO IR del modelo multimodal Phi-3.5-vision-instruct de Microsoft, con los pesos comprimidos a NF4 mediante NNCF (Neural Network Compression Framework). Lo publica la organización OpenVINO en Hugging Face y está pensado específicamente para ejecutar inferencia de visión-lenguaje sobre las NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3.

El modelo original es un transformer multimodal de tipo decoder-only que combina un codificador de visión con el modelo de lenguaje Phi-3.5-mini (3.800 millones de parámetros), lo que permite tareas de image-text-to-text, razonamiento visual, OCR y conversación multi-turno sobre imágenes. La versión nf4-ov reduce el peso del repositorio a 4,5 GB, lo que facilita su despliegue en equipos portátiles con NPU sin necesidad de GPU dedicada.

Su relevancia actual radica en que lleva un VLM de 3.800 millones de parámetros a PC con aceleración NPU, usando la librería OpenVINO GenAI y el pipeline `VLMPipeline`, lo que habilita casos de uso locales con privacidad de datos y sin coste de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (codificador de visión + LLM Phi-3.5-mini) |
| Parametros totales | 3.800 millones (modelo base Phi-3.5-vision-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base soporta 128k tokens) |
| Tipos de cuantizacion | NF4 con group_size=-1 y ratio=1.0 (compresión de pesos NNCF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (Intermediate Representation) con pesos comprimidos NF4 |
| Libreria | openvino |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,5 GB |
| Runtime minimo | OpenVINO 2026.5.1 |
| Plataformas NPU objetivo | Intel Core Ultra 200V, Intel Core Ultra Series 3 |
| Driver NPU en Windows | Intel NPU Driver 32.0.100.4023 (minimo) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Phi-3.5-vision-instruct de Microsoft: un transformer decoder-only multimodal que empareja un codificador de visión con el LLM Phi-3.5-mini de 3.800 millones de parámetros. El modelo procesa entradas de imagen y texto de forma conjunta y genera texto como salida. La conversión publicada por OpenVINO no modifica la arquitectura, solo transforma los pesos a formato OpenVINO IR y los comprime a NF4 con NNCF (`nncf.compress_weights`, group_size=-1, ratio=1.0).

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si se aplicaron técnicas de RLHF o DPO en la versión original. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la compresión NF4 channel-wise para NPU. Para detalles de entrenamiento del modelo base, la model card remite a la ficha original de `microsoft/Phi-3.5-vision-instruct`.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Generación de texto condicionada por una o varias imágenes.
- Conversación multi-turno con contexto visual e histórico textual.
- Razonamiento visual: descripción de escenas, respuesta a preguntas sobre imágenes, extracción de información.
- OCR y lectura de documentos escaneados o capturas de pantalla (capacidad heredada del modelo base).
- Soporte de etiquetas think para modos de razonamiento según el modelo base (no confirmado en esta conversión).
- Inferencia local sobre NPU integrada en procesadores Intel Core Ultra, sin GPU dedicada.
- Integración con OpenVINO GenAI mediante `VLMPipeline` y dispositivo `NPU`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual en portátiles con NPU: ejecutar un VLM localmente en un Intel Core Ultra 200V para describir imágenes, responder preguntas sobre capturas de pantalla o documentos, sin enviar datos a la nube y sin GPU dedicada, aprovechando el formato NF4 y el pipeline `VLMPipeline`.
- Digitalización de documentos en escritorio: usar el modelo para extraer texto e información estructurada de facturas, tickets o formularios escaneados en aplicaciones de productividad locales, con inferencia en NPU y latencia aceptable para uso interactivo.
- Accesibilidad visual: integrar el modelo en aplicaciones que describan el contenido de imágenes o lean texto en pantalla para usuarios con discapacidad visual, ejecutándose en el propio equipo del usuario.
- Automatización de flujos de trabajo con imágenes: clasificar y resumir capturas de pantalla o fotos dentro de pipelines de RPA en Windows, usando el modelo como componente de comprensión visual sin depender de servicios externos.
- Soporte técnico con capturas: en una herramienta de helpdesk local, el modelo puede analizar capturas de error enviadas por el usuario y generar una descripción o posibles causas, manteniendo la privacidad de las imágenes en el dispositivo.
- Prototipado de aplicaciones VLM en PC: usar el modelo como referencia para desarrolladores que quieran validar flujos de visión-lenguaje en NPU antes de escalar a modelos mayores o a despliegues en servidor.
- Análisis de imágenes en entornos con requisitos de privacidad: aplicaciones sanitarias, legales o industriales donde las imágenes no pueden salir del equipo, aprovechando la ejecución local sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,5 GB en disco con pesos NF4; la inferencia se ejecuta sobre NPU integrada, por lo que no requiere VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU Intel, no para GPU.
- Plataformas NPU soportadas: Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Requisitos de software: OpenVINO 2026.5.1 como mínimo; en Windows, Intel NPU Driver 32.0.100.4023 o superior.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline` con `device="NPU"`), ejemplos en OpenVINO Notebooks y en el repositorio `openvinotoolkit/openvino.genai`.
- Latencia y throughput: no disponibles en la información proporcionada.
- No cabe en GPU consumer mediante este formato; para GPU habría que usar el modelo original en safetensors o una conversión GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Phi-3.5-vision-instruct-nf4-ov (este) | 3.800 M | no disponible (base: 128k) | OpenVINO IR NF4 | MIT | NPU Intel Core Ultra |
| microsoft/Phi-3.5-vision-instruct | 3.800 M | 128k | safetensors | MIT | GPU/CPU genérica |
| Otros VLM de ~3-4B (p. ej. Qwen2-VL-2B, InternVL2-4B) | 2.000-4.000 M | variable | safetensors/GGUF | variable | GPU/CPU |

La comparativa detallada con modelos alternativos no está disponible en la información proporcionada. La diferencia clave de esta versión frente al modelo original es el formato OpenVINO IR con compresión NF4 y la optimización para NPU Intel, a cambio de quedar restringida al runtime OpenVINO y a las plataformas NPU indicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se remite a la model card del modelo base.
- Riesgo de alucinación: inherente a los VLM de este tamaño; conviene validar salidas en aplicaciones críticas.
- Limitaciones de contexto e idioma: no documentadas en esta ficha; consultar la model card de `microsoft/Phi-3.5-vision-instruct`.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base también es MIT.
- Dependencia fuerte del runtime: requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU 32.0.100.4023 o superior; el comportamiento puede variar según la configuración de runtime, plataforma y driver.
- Plataformas soportadas limitadas: solo NPU de Intel Core Ultra 200V y Core Ultra Series 3; no está pensado para GPU ni para NPU de otros fabricantes.
- El modelo es una conversión de terceros (OpenVINO) del modelo de Microsoft; la responsabilidad sobre el comportamiento del modelo base recae en la ficha original.
- El repositorio tiene pocas descargas y likes (40 descargas, 0 likes en el momento de la consulta), lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-nf4-ov
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-3.5-vision-instruct/resolve/main/LICENSE
- Documentación OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guía de optimización de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo visual language chat: https://github.com/openvinotoolkit/openvino.genai/tree/master/samples/python/visual_language_chat
- OpenVINO Notebooks (VLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=VLM
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
