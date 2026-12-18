# OpenVINO/Qwen3-VL-4B-Instruct-int4-cw-ov

## Resumen

`OpenVINO/Qwen3-VL-4B-Instruct-int4-cw-ov` es la conversion a OpenVINO IR del modelo multimodal Qwen3-VL-4B-Instruct de Qwen, con los pesos comprimidos a INT4 mediante NNCF (`nncf.compress_weights`, modo INT4_SYM, ratio 1.0, group_size -1). El objetivo del artefacto no es mejorar el modelo original, sino hacerlo ejecutable en la NPU integrada de los procesadores Intel Core Ultra 200V y Core Ultra Series 3, con un requisito base de OpenVINO 2026.5.1.

El modelo base es un modelo vision-lenguaje de 4.000 millones de parametros, con pipeline `image-text-to-text`, capaz de recibir imagenes y texto y generar respuestas conversacionales. Al comprimir los pesos a INT4, el repositorio ocupa 3,0 GB, lo que lo hace viable en equipos cliente con NPU y memoria compartida, sin necesidad de GPU dedicada.

Su relevancia actual es la inferencia multimodal local en portatiles y mini-PC con acelerador NPU de Intel: permite prototipar asistentes que analizan imagenes sin depender de la nube, usando el stack OpenVINO GenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje Qwen3-VL; detalles de la arquitectura base no incluidos en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla el desglose vision/lenguaje) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_SYM, channel-wise, ratio 1.0, group_size -1 (NNCF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio contiene una conversion del modelo `Qwen/Qwen3-VL-4B-Instruct` al formato OpenVINO IR (Intermediate Representation), realizada con NNCF. La compresion de pesos se aplica en modo simetrico INT4 con ratio 1.0 y group_size -1, es decir, compresion canal a canal sin agrupacion adicional, orientada a la ejecucion en NPU.

No se proporcionan en la informacion disponible datos sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, encoder visual), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original. Lo unico especifico de esta conversion es el pipeline de cuantizacion: `nncf.compress_weights` con INT4_SYM, pensado para reducir la huella de memoria y habilitar inferencia en NPU con OpenVINO GenAI.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`), con soporte de conversacion multi-turno segun el tag `conversational`.
- Comprension de imagenes: el ejemplo de la model card consulta que hay de inusual en una imagen, lo que confirma capacidad de analisis visual y respuesta en lenguaje natural.
- Ejecucion en NPU de Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI (`VLMPipeline` con dispositivo `"NPU"`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual local en portatiles Intel Core Ultra: usar `VLMPipeline` sobre NPU para responder preguntas sobre imagenes capturadas por el usuario sin enviar datos a la nube, aprovechando la compresion INT4 para caber en memoria compartida.
- Clasificacion y descripcion de imagenes en aplicaciones de escritorio: integrar el pipeline en una app Windows que procese capturas o fotos y genere descripciones o etiquetas, con la ventaja de no requerir GPU dedicada.
- Accesibilidad: generar descripciones en lenguaje natural de imagenes para usuarios con discapacidad visual en tiempo de ejecucion sobre el propio equipo.
- Revision de documentos escaneados o capturas de pantalla: extraer informacion relevante de imagenes de documentos y responder preguntas sobre su contenido en un flujo conversacional.
- Prototipado de agentes multimodales en el borde: validar flujos de pregunta-respuesta sobre imagenes antes de escalar a modelos mayores en servidor, usando el mismo formato OpenVINO.
- Automatizacion de soporte tecnico con capturas de error: el usuario adjunta una captura y el modelo responde con una interpretacion del mensaje de error, ejecutandose localmente en el dispositivo.
- Demos y pruebas de concepto en entornos con requisitos de privacidad: al ejecutarse en NPU local con OpenVINO, el contenido de las imagenes no sale del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 3,0 GB en disco; la inferencia se ejecuta en NPU con memoria compartida, por lo que se necesita al menos ese orden de memoria disponible para los pesos comprimidos mas el overhead de activaciones y del runtime.
- GPU recomendadas: no aplica; el artefacto esta optimizado para NPU. No se proporcionan recomendaciones de GPU en la informacion disponible.
- NPU compatibles: Intel Core Ultra 200V e Intel Core Ultra Series 3, segun la model card.
- Requisitos de software: OpenVINO 2026.5.1 como version base; en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Despliegue: OpenVINO GenAI (`openvino-genai`), con `VLMPipeline(model_path, "NPU")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-VL-4B-Instruct-int4-cw-ov | 4B | no disponible | OpenVINO IR INT4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base sin cuantizar `Qwen/Qwen3-VL-4B-Instruct`: misma familia y licencia, pero este artefacto anade la conversion a OpenVINO IR y la compresion INT4 para NPU. No se dispone de datos de rendimiento comparado entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card remite a la model card original de `Qwen/Qwen3-VL-4B-Instruct` para las limitaciones; no se detallan sesgos ni riesgos de alucinacion en la informacion disponible.
- La cuantizacion INT4_SYM puede degradar la calidad respecto al modelo base en tareas sensibles; no se aportan mediciones de esa perdida.
- El funcionamiento puede variar segun la configuracion de runtime, plataforma y driver, segun advierte la propia model card.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU 32.0.100.4023 o superior; versiones anteriores pueden no funcionar.
- El artefacto esta orientado a NPU; no se documenta su uso en GPU ni en CPU.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base enlazada por el autor.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-cw-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion y compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
