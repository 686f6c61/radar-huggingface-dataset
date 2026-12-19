# OpenVINO/gemma-4-E4B-it-int4-ov

## Resumen

`OpenVINO/gemma-4-E4B-it-int4-ov` es la conversion al formato OpenVINO IR del modelo multimodal `google/gemma-4-E4B-it`, con los pesos comprimidos a INT4 mediante NNCF. Lo publica el equipo de OpenVINO (Intel) y su proposito es ofrecer una version optimizada para inferencia en CPU, GPU integrada y NPU de Intel, con un pipeline de imagen-texto y soporte adicional de entrada de audio mediante OpenVINO GenAI.

El modelo conserva las capacidades conversacionales y multimodales del Gemma 4 E4B instruct original, incluyendo un modo de razonamiento activable mediante `enable_thinking` en la plantilla de chat. La cuantizacion INT4 asimetrica con `group_size=128` reduce el peso de los pesos para facilitar el despliegue en equipos de consumo y edge, a costa de una posible perdida de precision frente al modelo en punto flotante.

Su relevancia radica en que permite ejecutar un modelo de vision-lenguaje y audio-lenguaje de la familia Gemma 4 en hardware Intel sin GPU dedicada, integrándose con Optimum Intel, OpenVINO Model Server y el cliente compatible con la API de OpenAI. La model card lo marca explicitamente como modelo experimental, no validado completamente con OpenVINO y dependiente de una rama personalizada de `optimum-intel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B, multimodal image-text-to-text) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere aproximadamente 4B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica (INT4_ASYM), group_size 128, ratio 1.0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (XML + BIN), con ficheros `openvino_audio_embeddings_model.xml` y `.bin` para audio |
| Tamano del repositorio | 9.9 GB |
| Libreria | openvino |
| Modelo base | google/gemma-4-E4B-it |
| Version minima de OpenVINO | 2026.4.0 |
| Version minima de Optimum Intel | 2.2.0 |
| Versiones para audio | OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la etiqueta `image-text-to-text` y la presencia de un modelo de embeddings de audio, se trata de un modelo multimodal que acepta imagenes y audio ademas de texto. La nomenclatura "E4B" del modelo base sugiere un modelo de aproximadamente 4.000 millones de parametros efectivos, aunque este dato no aparece confirmado en la informacion disponible.

El proceso de conversion y compresion si esta documentado: los pesos se han comprimido con `nncf.compress_weights` en modo INT4_ASYM con `group_size=128` y `ratio=1.0`, lo que afecta a todos los pesos lineales elegibles. No se indica si hubo calibracion con datos, por lo que se trata de una compresion de pesos sin cuantizacion de activaciones. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO. La model card advierte que la conversion es experimental y que utiliza una rama personalizada de `optimum-intel`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Comprension de imagenes: el pipeline `image-text-to-text` acepta imagenes junto a texto en el mensaje del usuario.
- Entrada de audio: el paquete incluye `openvino_audio_embeddings_model.xml` y `.bin`, lo que permite ejecutar el ejemplo audio-to-text con `VLMPipeline` de OpenVINO GenAI (audio mono a 16 kHz).
- Modo de razonamiento activable mediante `enable_thinking` en `chat_template_kwargs`; el servidor devuelve el razonamiento en el campo `reasoning_content` del stream.
- Soporte de tool calling en la API compatible con OpenAI de OpenVINO Model Server (parametro `tools`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo, matematicas y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual en PC con IA: el modelo puede responder preguntas sobre imagenes capturadas en local usando la GPU integrada o la NPU Intel, sin enviar datos a la nube, gracias al formato OpenVINO IR y a la compresion INT4.
- Transcripcion y analisis de audio en edge: con el modelo de embeddings de audio incluido y `VLMPipeline`, se pueden construir aplicaciones de audio-to-text en dispositivos con OpenVINO 2026.5.1, utiles para notas de voz o grabaciones de reuniones.
- Servicio multimodal compatible con OpenAI: desplegando con OpenVINO Model Server se expone un endpoint `/v1/chat/completions` que acepta `image_url` y texto, lo que permite sustituir un cliente OpenAI existente sin cambiar el codigo de la aplicacion.
- Revision de imagenes en linea de produccion: el modelo puede analizar capturas de camara o fotos de producto para detectar anomalias o describir contenido, ejecutandose en CPU o GPU integrada en entornos industriales con hardware Intel.
- Chatbot con razonamiento visible: activando `enable_thinking` se obtiene un flujo separado de `reasoning_content` y `content`, adecuado para interfaces que muestran el proceso de razonamiento al usuario antes de la respuesta final.
- Prototipado en portatiles sin GPU dedicada: la cuantizacion INT4 y el soporte de CPU/NPU de OpenVINO permiten probar un modelo multimodal de ~4B en equipos de consumo, util para desarrollo y demos.
- Integracion con agentes y herramientas: el soporte de `tools` en el servidor permite conectar el modelo a funciones externas (busqueda, calculo, APIs) en flujos de agentes multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 9.9 GB, aunque el peso efectivo de los pesos INT4 de un modelo de ~4B deberia ser bastante menor; no se proporciona una cifra oficial de memoria en inferencia.
- GPU recomendadas: no se especifican modelos concretos; OpenVINO soporta CPU, GPU (integrada o dedicada Intel) y NPU.
- Cabe en GPU de consumo: si, en el ecosistema Intel (GPU integrada o Arc) y en CPU, segun la documentacion de OpenVINO; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: Optimum Intel (`OVModelForVisualCausalLM`), OpenVINO GenAI (`VLMPipeline`), OpenVINO Model Server (binario en Windows o contenedor Docker) con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenVINO/gemma-4-E4B-it-int4-ov | no disponible (~4B efectivos por nomenclatura) | no disponible | OpenVINO IR INT4 | Apache 2.0 | Conversion experimental de Gemma 4 E4B para hardware Intel |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (presumible) | no disponible en la informacion | Modelo base original en punto flotante |
| Otros modelos multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo marcado como experimental: no ha sido validado completamente con OpenVINO y requiere una rama personalizada de `optimum-intel`.
- La cuantizacion INT4 asimetrica sin calibracion de activaciones puede degradar la precision en tareas sensibles (razonamiento, matematicas, OCR).
- Requiere versiones especificas: OpenVINO 2026.4.0 o superior y Optimum Intel 2.2.0 o superior; para audio, OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0.
- La entrada de audio depende de mantener los ficheros `openvino_audio_embeddings_model.xml` y `.bin` en el directorio del modelo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la documentacion proporcionada.
- Licencia Apache 2.0 en el repositorio de conversion; conviene verificar la licencia del modelo base `google/gemma-4-E4B-it` para uso comercial, ya que no aparece en la informacion disponible.
- El despliegue con OpenVINO Model Server requiere configurar `OVMS_MEDIA_URL_ALLOW_REDIRECTS` y `--allowed_media_domains` para cargar imagenes remotas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo audio-to-text: https://github.com/openvinotoolkit/openvino.genai/blob/2026.5.1.0/samples/python/visual_language_chat/audio_to_text_chat.py
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- NNCF: https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Instalacion de OpenVINO: https://docs.openvino.ai/install
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
