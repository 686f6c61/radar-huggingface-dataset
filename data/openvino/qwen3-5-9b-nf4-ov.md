# OpenVINO/Qwen3.5-9B-nf4-ov

## Resumen

Qwen3.5-9B-nf4-ov es la conversion a formato OpenVINO IR del modelo multimodal Qwen3.5-9B de Qwen, con los pesos comprimidos a NF4 mediante NNCF. El artefacto lo publica el equipo de OpenVINO (Intel) en Hugging Face y esta pensado para ejecutar inferencia de vision-lenguaje en la NPU integrada de los procesadores Intel Core Ultra Series 3, no en GPU.

El modelo base es un transformer multimodal de 9.000 millones de parametros, con capacidad de entrada imagen-texto y salida de texto (pipeline `image-text-to-text`). La cuantizacion NF4 con `group_size=-1` y `ratio=1.0` reduce el repositorio a 11,2 GB, lo que permite desplegar un VLM de 9B en un portatil o mini-PC con NPU Intel sin depender de una GPU dedicada.

Su relevancia actual es practica: ofrece una via de despliegue local de un VLM de 9B sobre aceleradores de bajo consumo, con licencia Apache 2.0 y soporte directo en OpenVINO GenAI, lo que facilita integrarlo en aplicaciones de escritorio y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), arquitectura exacta no disponible |
| Parametros totales | 9B (segun nombre del modelo base Qwen3.5-9B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (weight compression NNCF, group_size=-1, ratio=1.0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (formato intermedio de OpenVINO) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que acepta imagenes y texto como entrada y genera texto. La model card de esta conversion no detalla la arquitectura interna (atencion, capas, tipo de encoder visual) ni los datos de entrenamiento del modelo original: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones como decodificacion especulativa, no estan disponibles en la informacion proporcionada.

La innovacion de este artefacto concreto es la conversion y compresion: los pesos se transforman a OpenVINO IR y se cuantizan a NF4 con `nncf.compress_weights` (modo NF4, `group_size=-1`, `ratio=1.0`). El resultado esta optimizado para inferencia en NPU con compresion de pesos channel-wise, lo que reduce el peso del modelo a 11,2 GB y permite ejecutarlo en el acelerador NPU de Intel Core Ultra Series 3.

## Capacidades

- Generacion de texto conversacional a partir de instrucciones.
- Comprension de imagenes y respuesta visual-lenguaje (pipeline `image-text-to-text`).
- Conversaciones multi-turno (tag `conversational`).
- Ejecucion en NPU Intel Core Ultra Series 3 mediante OpenVINO GenAI (`VLMPipeline`).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de escritorio con vision en portatiles Intel Core Ultra Series 3: el modelo se ejecuta en la NPU integrada con OpenVINO GenAI, permitiendo responder preguntas sobre imagenes sin GPU dedicada ni conexion a la nube.
- Analisis de capturas de pantalla en herramientas de productividad: el pipeline `VLMPipeline` acepta imagenes y texto, adecuado para describir o extraer informacion de capturas en aplicaciones locales.
- Accesibilidad: descripcion de imagenes en tiempo real en un equipo de bajo consumo, aprovechando que la inferencia corre en NPU y libera CPU y GPU.
- Clasificacion y etiquetado visual en edge: procesamiento de imagenes en mini-PC o dispositivos industriales con Core Ultra Series 3, sin depender de servicios externos.
- Prototipado de aplicaciones VLM en local: los ejemplos de OpenVINO Notebooks permiten validar casos de uso de chat visual antes de escalar a produccion.
- Documentacion y soporte tecnico con imagenes: el modelo puede recibir una imagen (por ejemplo, un diagrama o error de pantalla) y generar una explicacion textual en un flujo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta orientado a NPU. El repositorio ocupa 11,2 GB en disco.
- Acelerador recomendado: NPU de Intel Core Ultra Series 3 (plataforma objetivo declarada).
- Cabe en consumer: si, en equipos con Intel Core Ultra Series 3; no se indica soporte para GPU consumer.
- Runtime: OpenVINO 2026.5.1 como requisito base; en Windows, Intel NPU Driver 32.0.100.4023 como requisito base.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`), con `VLMPipeline` y `device="NPU"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenVINO/Qwen3.5-9B-nf4-ov | 9B | No disponible | OpenVINO IR (NF4) | Apache 2.0 | Optimizado para NPU Intel Core Ultra Series 3 |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Apache 2.0 | Modelo base sin cuantizar; ejecucion general |
| Otras conversiones OpenVINO de Qwen | No disponible | No disponible | OpenVINO IR | Apache 2.0 | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- La model card remite a la model card original de Qwen3.5-9B para limitaciones; no se detallan sesgos conocidos ni riesgo de alucinacion en la informacion disponible.
- El artefacto esta optimizado especificamente para NPU Intel Core Ultra Series 3; el comportamiento puede variar segun runtime, plataforma y version de driver.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU 32.0.100.4023 o superior.
- La cuantizacion NF4 puede introducir perdida de precision frente al modelo base en tareas sensibles; no se publican metricas de degradacion.
- No se especifican idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-9B.
- El numero de descargas (253) y likes (1) es bajo, por lo que el ecosistema de validacion comunitaria es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Qwen3.5-9B-nf4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Ejemplo visual language chat: https://github.com/openvinotoolkit/openvino.genai/tree/master/samples/python/visual_language_chat
- OpenVINO Notebooks (VLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=VLM
