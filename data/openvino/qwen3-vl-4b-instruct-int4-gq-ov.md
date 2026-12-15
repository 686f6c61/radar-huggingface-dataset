# OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov

## Resumen

Qwen3-VL-4B-Instruct-int4-gq-ov es una version cuantizada a INT4 del modelo multimodal Qwen3-VL-4B-Instruct, distribuida por el proyecto OpenVINO de Intel. El modelo original lo desarrolla Qwen (Alibaba) y esta disenado para tareas de vision-lenguaje: recibe imagenes y texto y genera respuestas textuales. Esta variante ha sido convertida al formato OpenVINO IR mediante NNCF con compresion de pesos simetrica INT4 por grupos, con el objetivo de ejecutarse en las unidades NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3.

La relevancia de esta ficha radica en que permite ejecutar un modelo VLM de 4.000 millones de parametros en hardware de consumo con NPU, sin necesidad de GPU dedicada, reduciendo el peso del repositorio a 5,8 GB. El modelo base emplea una arquitectura transformer multimodal con un codificador visual acoplado a un decoder de lenguaje, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con encoder visual y decoder de lenguaje, cuantizado a OpenVINO IR |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrica (INT4_SYM), group_size 128, ratio 1.0, sin AWQ |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |
| Tamano del repositorio | 5,8 GB |
| Runtime requerido | OpenVINO 2026.5.1 (baseline) |
| Plataformas NPU objetivo | Intel Core Ultra 200V, Intel Core Ultra Series 3 |
| Driver NPU (Windows) | Intel NPU Driver 32.0.100.4023 (baseline) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un modelo de lenguaje y vision de tipo transformer con un codificador visual que procesa imagenes y las proyecta al espacio de embeddings del decoder de lenguaje. Esta variante concreta no ha sido reentrenada: se ha obtenido aplicando compresion de pesos con `nncf.compress_weights` en modo INT4_SYM con `group_size=128` y `ratio=1.0`, sin AWQ. El resultado es un grafo OpenVINO IR optimizado para inferencia en NPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base mas alla de su naturaleza multimodal. La cuantizacion INT4 por grupos reduce el peso de los pesos lineales a 4 bits por parametro con escalas compartidas cada 128 elementos, lo que permite que el modelo quepa en la memoria de la NPU y en un repositorio de 5,8 GB.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento visual y comprension de escenas, objetos y texto presente en imagenes.
- Conversacion multi-turno en modo chat (pipeline `conversational`).
- Procesamiento conjunto de imagen y texto mediante el pipeline `VLMPipeline` de OpenVINO GenAI.
- Ejecucion en NPU integrada de Intel Core Ultra 200V y Core Ultra Series 3.
- Compatibilidad con el ecosistema OpenVINO GenAI y OpenVINO Notebooks para ejemplos de chat visual.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni generacion de codigo especificas.

## Casos de uso

- Asistencia visual en portatiles con NPU: un portatil con Intel Core Ultra 200V puede ejecutar el modelo en la NPU para describir imagenes o responder preguntas sobre capturas de pantalla sin GPU dedicada, aprovechando la compresion INT4 y el runtime OpenVINO 2026.5.1.
- Accesibilidad para personas con discapacidad visual: el modelo puede narrar el contenido de fotografias o documentos escaneados en tiempo real en un dispositivo de consumo, al estar optimizado para NPU de bajo consumo.
- Clasificacion y extraccion de informacion de documentos: procesar facturas, tickets o formularios escaneados y extraer campos en texto, usando el pipeline image-text-to-text en local.
- Moderacion de contenido visual: analizar imagenes subidas por usuarios para detectar contenido no permitido en un flujo de servidor o edge con NPU Intel, sin enviar datos a la nube.
- Asistente de escritorio offline: integrar el modelo en una aplicacion de escritorio Windows que responda preguntas sobre imagenes locales, aprovechando el driver NPU 32.0.100.4023 y OpenVINO GenAI.
- Prototipado de aplicaciones VLM en edge: desarrolladores que quieran validar pipelines multimodales en hardware Intel antes de escalar a GPU o servidores, usando los notebooks y samples de OpenVINO GenAI.
- Analisis de imagenes medicas o industriales de baja criticidad en local: inspeccion visual preliminar en entornos donde no se permite enviar imagenes a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones visuales para esta variante cuantizada, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 5,8 GB en disco; en NPU la memoria necesaria depende de la asignacion de la NPU integrada y del runtime, no se especifica cifra exacta en la informacion disponible.
- GPU recomendadas: no aplica como requisito principal; el modelo esta optimizado para NPU. Puede ejecutarse en CPU o GPU mediante OpenVINO, pero la model card no documenta rendimiento en esas plataformas.
- NPU objetivo: Intel Core Ultra 200V y Intel Core Ultra Series 3.
- Cabe en hardware de consumo: si, en portatiles y equipos con NPU Intel Core Ultra 200V o Series 3.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`), con `VLMPipeline` y `device="NPU"`; tambien disponible el ecosistema de samples y notebooks de OpenVINO.
- Requisitos de software: OpenVINO 2026.5.1 como baseline; en Windows, Intel NPU Driver 32.0.100.4023 como baseline.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov | 4B | No disponible | OpenVINO IR INT4 | Apache 2.0 | NPU Intel Core Ultra 200V / Series 3 |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | Safetensors (modelo base) | Apache 2.0 | GPU/CPU generica |
| Otros VLM de ~4B en formato OpenVINO | No disponible | No disponible | OpenVINO IR | No disponible | NPU/CPU Intel |

La comparativa se limita al modelo base del que deriva esta variante, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables. Frente al modelo base, esta version reduce el peso a 5,8 GB mediante INT4 y habilita ejecucion en NPU, a costa de una posible perdida de precision, especialmente en prompts solo de texto segun advierte la model card.

## Limitaciones y advertencias

- La model card advierte que el modelo esta pensado para prompts multimodales (imagen + texto); los prompts solo de texto pueden experimentar una precision reducida en NPU.
- El funcionamiento puede variar segun la configuracion de runtime, plataforma y driver.
- La cuantizacion INT4 simetrica por grupos introduce perdida de precision respecto al modelo base en safetensors; no se publican metricas de esa degradacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada; la model card remite a la del modelo original para las limitaciones.
- Requiere OpenVINO 2026.5.1 y, en Windows, el driver NPU 32.0.100.4023 como minimo; versiones anteriores pueden no funcionar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen3-VL-4B-Instruct para condiciones adicionales.
- El modelo esta orientado a NPU Intel; el rendimiento en CPU o GPU no esta documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia generativa en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Samples de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Sample de chat visual: https://github.com/openvinotoolkit/openvino.genai/tree/master/samples/python/visual_language_chat
- Notebooks VLM de OpenVINO: https://openvinotoolkit.github.io/openvino_notebooks/?search=VLM
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
