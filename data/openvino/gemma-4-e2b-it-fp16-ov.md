# OpenVINO/gemma-4-E2B-it-fp16-ov

## Resumen

`OpenVINO/gemma-4-E2B-it-fp16-ov` es la conversion a formato OpenVINO IR (Intermediate Representation) del modelo multimodal `google/gemma-4-E2B-it` de Google, una variante de la familia Gemma 4 orientada a conversacion image-text-to-text e instrucciones. El paquete lo publica el equipo de OpenVINO (Intel) y esta pensado para ejecutar inferencia optimizada sobre CPU, GPU integrada y NPU de Intel, sin depender de CUDA ni de PyTorch en tiempo de ejecucion.

El modelo base es un modelo de Google con pipeline `image-text-to-text`, lo que implica soporte para entradas de imagen (y, segun la model card del paquete OpenVINO, tambien audio mediante un modulo de embeddings adicional incluido en el repositorio). Se distribuye en precision fp16 dentro de OpenVINO IR, con un tamano de repositorio de 16,0 GB, y esta etiquetado con licencia Apache 2.0.

Su relevancia practica reside en que permite desplegar un modelo multimodal conversacional de Google en hardware Intel heterogeneo (CPU, iGPU, NPU) usando OpenVINO GenAI, Optimum Intel o OpenVINO Model Server con API compatible con OpenAI, lo que facilita integrarlo en aplicaciones locales y en entornos sin GPU dedicada NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text de la familia Gemma 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (formato OpenVINO IR); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); incluye `openvino_audio_embeddings_model.xml` y `.bin` para entrada de audio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it`: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros, ni la longitud de contexto. Lo unico documentado en este repositorio es que el modelo es multimodal con pipeline `image-text-to-text`, que admite conversacion multi-turno con plantilla de chat (`apply_chat_template`) y que soporta un modo de razonamiento activable mediante `chat_template_kwargs` con `enable_thinking`.

El proceso de conversion consiste en transformar los pesos originales de PyTorch/safetensors al formato OpenVINO IR en fp16. El paquete incluye un modulo adicional de embeddings de audio (`openvino_audio_embeddings_model.xml` y `.bin`) que habilita la entrada de audio a traves de `VLMPipeline` de OpenVINO GenAI con audio mono de 16 kHz. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Comprension de imagenes (image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y razonamiento visual.
- Entrada de audio (audio-to-text) mediante el modulo de embeddings de audio incluido, usando OpenVINO GenAI y audio mono a 16 kHz.
- Modo de razonamiento activable (`enable_thinking`), con separacion entre contenido de razonamiento y contenido final en la respuesta (etiquetas think).
- Soporte de tool calling a traves de la API compatible con OpenAI de OpenVINO Model Server (parametro `tools` en la peticion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de generacion de codigo, matematicas ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente visual local en PC con CPU o iGPU Intel: el modelo puede responder preguntas sobre imagenes capturadas por el usuario (capturas de pantalla, fotos, documentos escaneados) ejecutandose en local con Optimum Intel, sin GPU NVIDIA ni conexion a la nube, gracias a la conversion a OpenVINO IR en fp16.
- Atencion al cliente multimodal: integrado como servidor con OpenVINO Model Server y API compatible con OpenAI, puede gestionar conversaciones donde el cliente envia imagenes (por ejemplo, fotos de un producto defectuoso) y el modelo responde con texto, manteniendo el contexto de la conversacion.
- Transcripcion y analisis de audio corto: usando el modulo `openvino_audio_embeddings_model` y el ejemplo `audio_to_text_chat.py` de OpenVINO GenAI, se pueden procesar notas de voz de 16 kHz mono y generar resumenes o respuestas textuales.
- Automatizacion de accesibilidad: descripcion automatica de imagenes para usuarios con discapacidad visual en aplicaciones de escritorio, aprovechando la inferencia en NPU o iGPU Intel para baja latencia y consumo reducido.
- Procesamiento de documentos en el borde (edge): extraccion de informacion de fotografias de documentos o formularios en dispositivos industriales o de punto de venta con hardware Intel, donde no hay GPU dedicada y se requiere ejecucion local por privacidad.
- Prototipado de agentes con tool calling: desplegando el modelo en OpenVINO Model Server con la API OpenAI y el parametro `tools`, se pueden construir prototipos de asistentes que invocan funciones externas (busqueda, calculo, consultas a bases de datos) con el modo de razonamiento activado para tareas de varios pasos.
- Evaluacion y benchmarking de modelos multimodales en hardware Intel: el paquete sirve como referencia para medir latencia y throughput de Gemma 4 en CPU, iGPU y NPU con OpenVINO 2026.4.0 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 16,0 GB en fp16; la inferencia requiere espacio en memoria proporcional al peso del modelo mas el estado de la cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; el paquete esta orientado a hardware Intel (CPU, GPU integrada via `/dev/dri` y NPU) con OpenVINO 2026.4.0 o superior.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPUs NVIDIA; el despliegue documentado usa CPU, iGPU Intel o NPU Intel. No hay datos para afirmar que quepa en una GPU de consumo concreta.
- Opciones de despliegue:
  - Optimum Intel (`OVModelForVisualCausalLM`) con Transformers 5.5.4.
  - OpenVINO GenAI (`VLMPipeline`) para chat visual y audio-to-text.
  - OpenVINO Model Server (binario para Windows o contenedor Docker `openvino/model_server:weekly`) con API compatible con OpenAI.
  - OpenVINO Notebooks (ejemplos de Gemma 4).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| OpenVINO/gemma-4-E2B-it-fp16-ov | no disponible | no disponible | imagen + texto + audio | Apache 2.0 | OpenVINO IR (fp16) |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | imagen + texto | Apache 2.0 | PyTorch / safetensors (no confirmado) |
| Otras variantes OpenVINO de Gemma 4 | no disponible | no disponible | no disponible | no disponible | OpenVINO IR |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La model card remite a la model card original de `google/gemma-4-E2B-it` para las limitaciones; no se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- No se documentan los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- La longitud de contexto y el numero de parametros no estan disponibles, lo que impide estimar con precision los requisitos de memoria en produccion.
- El repositorio ocupa 16,0 GB en fp16, lo que limita su despliegue en dispositivos con poca memoria; no se ofrecen variantes cuantizadas en este paquete.
- Requiere OpenVINO 2026.4.0 o superior y Optimum Intel 2.2.0 o superior; para audio se necesita OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0, lo que puede suponer una restriccion en entornos con versiones antiguas.
- El soporte de audio depende de mantener `openvino_audio_embeddings_model.xml` y `.bin` en el directorio del modelo; si se eliminan, la entrada de audio deja de funcionar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de la model card original de Google para el modelo base.
- El despliegue con OpenVINO Model Server en Docker requiere acceso a `/dev/dri` para aceleracion GPU y la variable `OVMS_MEDIA_URL_ALLOW_REDIRECTS=1` si se usan URLs de imagen remotas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/gemma-4-E2B-it-fp16-ov
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia del modelo base: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo audio-to-text chat: https://github.com/openvinotoolkit/openvino.genai/blob/2026.5.1.0/samples/python/visual_language_chat/audio_to_text_chat.py
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Documentacion de despliegue de OVMS: https://docs.openvino.ai/ovms_baremetal
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
