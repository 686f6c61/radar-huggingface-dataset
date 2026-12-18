# OpenVINO/InternVL2-4B-int4-gq-ov

## Resumen

InternVL2-4B-int4-gq-ov es la conversion a formato OpenVINO IR del modelo multimodal InternVL2-4B de OpenGVLab, con los pesos comprimidos a INT4 simetrico mediante NNCF (Neural Network Compression Framework) por parte del equipo de OpenVINO. Se trata de un modelo vision-language de 4.000 millones de parametros que recibe imagenes y texto y genera texto, pensado para ejecutarse en las NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3.

La relevancia de esta ficha radica en que permite desplegar un VLM de tamano medio en hardware consumer con NPU dedicada, sin necesidad de GPU, con un repositorio de solo 2,4 GB gracias a la cuantizacion INT4 con group_size 128. Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU de Intel 32.0.100.4023 como minimo.

La arquitectura subyacente es la del InternVL2-4B original (vision encoder + LLM decoder de tipo transformer), aunque la model card de esta conversion no detalla la arquitectura interna ni los datos de entrenamiento, remitiendo a la ficha del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + LLM decoder), segun el modelo base InternVL2-4B; detalles internos no disponibles en esta ficha |
| Parametros totales | 4B (modelo base InternVL2-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), ratio 1.0, group_size 128, mediante NNCF `compress_weights` |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

Esta publicacion es una conversion de formato y cuantizacion, no un entrenamiento nuevo. El modelo base es InternVL2-4B de OpenGVLab, un VLM de tipo transformer que combina un codificador visual con un decodificador de lenguaje; la model card de la conversion no especifica el numero de capas, dimensiones ocultas ni el esquema exacto de atencion, remitiendo al modelo original para esos detalles.

El proceso de compresion se realizo con `nncf.compress_weights` en modo INT4_SYM con ratio 1.0 y group_size 128, lo que reduce el repositorio a 2,4 GB. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta version es la optimizacion especifica para inferencia en NPU de Intel con compresion group-wise, lo que habilita la ejecucion en equipos con Core Ultra 200V y Series 3.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Conversacion multi-turno con contexto visual (etiqueta `conversational`).
- Capacidades multilingues segun la etiqueta `multilingual` del modelo base.
- Inferencia optimizada en NPU de Intel (Core Ultra 200V y Core Ultra Series 3) mediante OpenVINO GenAI.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision avanzada mas alla del pipeline image-text-to-text.

## Casos de uso

- Asistente visual en portatil con NPU: ejecutar un VLM de 4B en un portatil con Core Ultra 200V usando `ov_genai.VLMPipeline(model_path, "NPU")`, aprovechando la NPU para no consumir GPU ni CPU y mantener baja la latencia en tareas de descripcion de imagenes.
- Accesibilidad en tiempo real: describir el contenido de capturas o fotos para usuarios con discapacidad visual en aplicaciones de escritorio, con un modelo de 2,4 GB que cabe en el almacenamiento local y no requiere conexion a la nube.
- Clasificacion y moderacion de imagenes en el borde: analizar imagenes subidas por usuarios en una aplicacion local para detectar contenido inapropiado o extraer etiquetas, usando el modelo en modo conversacional con prompts especificos.
- Extraccion de informacion de documentos escaneados: preguntas sobre facturas, tickets o formularios fotografiados, aprovechando el pipeline image-text-to-text para obtener campos en texto.
- Prototipado de asistentes multimodales en investigacion: evaluar el comportamiento de un VLM cuantizado a INT4 en NPU frente a la version en GPU, midiendo degradacion de calidad y throughput en OpenVINO GenAI.
- Automatizacion de soporte tecnico con imagenes: el usuario envia una captura de pantalla de un error y el modelo responde con pasos de resolucion, integrado en una aplicacion de escritorio mediante OpenVINO GenAI.
- Demos educativas de cuantizacion: usar el repositorio como ejemplo practico de compresion INT4 group-wise con NNCF y despliegue en NPU, documentado en los notebooks de OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en NPU; el repositorio ocupa 2,4 GB en disco con pesos INT4. El modelo esta pensado para ejecutarse en la NPU integrada, no en GPU.
- GPU recomendadas: no se documentan; la model card esta orientada a NPU de Intel.
- NPU objetivo: Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Requisitos de software: OpenVINO 2026.5.1 (minimo) y, en Windows, Intel NPU Driver 32.0.100.4023 (minimo).
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline` con dispositivo `"NPU"`), con ejemplos en los samples de `openvino.genai` y en los notebooks de OpenVINO.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card advierte de que el rendimiento puede variar segun la configuracion de runtime, plataforma y driver.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/InternVL2-4B-int4-gq-ov | 4B | No disponible | OpenVINO IR (INT4) | MIT | Hugging Face (OpenVINO) |
| OpenGVLab/InternVL2-4B | 4B | No disponible en esta ficha | Pesos originales (formato no disponible en esta ficha) | MIT | Hugging Face (OpenGVLab) |
| Otros VLM de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas concretas como Qwen2-VL o Phi-3-Vision; la unica comparacion directa posible es con el modelo base InternVL2-4B, del que esta version es una conversion cuantizada a INT4 para NPU.

## Limitaciones y advertencias

- La cuantizacion INT4 simetrica con group_size 128 puede introducir degradacion en la calidad de las respuestas frente al modelo base en FP16/BF16; no se publican metricas de esa degradacion.
- El modelo esta optimizado para NPU de Intel Core Ultra 200V y Series 3; en otras plataformas el soporte y el rendimiento no estan garantizados.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU 32.0.100.4023 o superior; versiones anteriores pueden fallar o comportarse de forma distinta.
- La model card remite a la ficha del modelo base para las limitaciones de sesgo, alucinacion y contexto, que no se detallan aqui.
- No se documentan en esta ficha la longitud de contexto, los idiomas concretos soportados ni las capacidades de tool calling, por lo que no deben asumirse en produccion sin verificar el modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base y de las dependencias (OpenVINO, NNCF).
- El rendimiento puede variar segun runtime, plataforma y driver, segun advierte explicitamente la model card.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/InternVL2-4B-int4-gq-ov
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-4B
- OpenVINO IR format: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Sample de chat visual: https://github.com/openvinotoolkit/openvino.genai/tree/master/samples/python/visual_language_chat
- Notebooks VLM de OpenVINO: https://openvinotoolkit.github.io/openvino_notebooks/?search=VLM
- Licencia MIT: https://huggingface.co/datasets/chooseaclicense/licenses/blob/main/markdown/mit.md
