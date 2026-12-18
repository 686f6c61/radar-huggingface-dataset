# OpenVINO/Qwen3.5-0.8B-nf4-ov

## Resumen

Qwen3.5-0.8B-nf4-ov es una version cuantizada y convertida al formato OpenVINO IR del modelo multimodal Qwen3.5-0.8B, desarrollado originalmente por Qwen (Alibaba) y adaptado por el equipo de OpenVINO para su despliegue sobre aceleradores Intel, en particular la NPU integrada en los procesadores Intel Core Ultra Series 3. El modelo resuelve el problema de ejecutar un modelo vision-lenguaje (image-text-to-text) de forma local y con muy baja huella de memoria, comprimiendo los pesos a NF4 mediante NNCF.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo artefacto: un modelo multimodal de 0,8 mil millones de parametros, una cuantizacion de 4 bits con ratio 1.0 (todos los pesos comprimidos) y un backend de inferencia especifico para NPU Intel. El repositorio ocupa aproximadamente 0,9 GB, lo que permite ejecutarlo en equipos portatiles sin GPU dedicada.

Al tratarse de una conversion de un modelo base, la arquitectura, los datos de entrenamiento y las capacidades heredan las del Qwen3.5-0.8B original; esta ficha documenta tanto los datos confirmados en la model card como los aspectos que no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (ratio 1.0, group_size -1, compresion channel-wise con NNCF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation), libreria openvino |

## Arquitectura y entrenamiento

El modelo es una conversion del Qwen3.5-0.8B original al formato OpenVINO IR, con compresion de pesos a NF4 realizada mediante `nncf.compress_weights` con los parametros mode NF4, ratio 1.0 y group_size -1. La cuantizacion channel-wise se aplica a la totalidad de los pesos, lo que explica el tamano de repositorio de aproximadamente 0,9 GB. El pipeline declarado es image-text-to-text, por lo que el modelo procesa conjuntamente imagenes y texto.

No se dispone de informacion sobre la arquitectura interna concreta (tipo de atencion, capas, mecanismo de fusion vision-lenguaje), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La model card remite a la ficha original de Qwen3.5-0.8B para estos detalles.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Comprension de imagenes y respuesta en formato image-text-to-text: el ejemplo oficial pide al modelo describir que hay de inusual en una imagen.
- Razonamiento multimodal basico dentro de las limitaciones de un modelo de 0,8B parametros.
- Soporte de inferencia sobre NPU Intel mediante OpenVINO GenAI (`VLMPipeline` con dispositivo "NPU").
- Capacidades de codigo, matematicas, tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Asistente visual en portatil con NPU: ejecutar un VLM local sobre Intel Core Ultra Series 3 para describir imagenes, responder preguntas sobre capturas de pantalla o documentos escaneados sin conexion a la nube, aprovechando la compresion NF4 y el backend OpenVINO.
- Accesibilidad en tiempo real: integrar el modelo en una aplicacion de escritorio que describa el contenido de la camara o de imagenes seleccionadas por el usuario, con latencia baja al delegar la inferencia en la NPU y liberar la CPU.
- Clasificacion y etiquetado de imagenes en lotes pequenos: procesar carpetas de imagenes para generar descripciones o etiquetas textuales en un flujo de trabajo local, util cuando no se permite enviar datos a servicios externos.
- Prototipado de aplicaciones multimodales: servir como modelo de referencia para desarrolladores que quieran validar pipelines OpenVINO GenAI con `VLMPipeline` antes de escalar a modelos mayores.
- Automatizacion de soporte tecnico con capturas: recibir una captura de pantalla de un error y devolver una explicacion textual, integrado en un chatbot de escritorio.
- Educacion y demos offline: desplegar un asistente visual en aulas o entornos sin conectividad, donde el tamano de 0,9 GB facilita la distribucion del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa aproximadamente 0,9 GB en formato NF4; la memoria en tiempo de ejecucion sera algo superior por el contexto y los buffers de la pipeline, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se documentan; el modelo esta optimizado para NPU, no para GPU.
- Plataforma objetivo: Intel Core Ultra Series 3 (NPU integrada).
- Requisitos de software: OpenVINO 2026.5.1 como version minima; en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Cabe en hardware consumer: si, al estar disenado para NPU integrada en procesadores Intel Core Ultra Series 3.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline` con dispositivo "NPU"); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| OpenVINO/Qwen3.5-0.8B-nf4-ov | 0,8B | no disponible | image-text-to-text | Apache 2.0 | OpenVINO IR, NPU Intel |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | multimodal | Apache 2.0 | pesos originales (no confirmado) |
| Otros VLM de ~1B | no disponible | no disponible | vision-lenguaje | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se detallan alternativas concretas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Modelo de 0,8B parametros: capacidad de razonamiento y conocimiento limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion elevado en preguntas abiertas o imagenes complejas.
- La model card remite a la ficha original de Qwen3.5-0.8B para las limitaciones; no se detallan sesgos conocidos en la informacion disponible.
- Longitud de contexto e idiomas soportados no informados, lo que impide garantizar un rendimiento multilingue o conversaciones largas.
- Dependencia fuerte de plataforma: requiere OpenVINO 2026.5.1 o superior y, para NPU, Intel Core Ultra Series 3 y el driver Intel NPU 32.0.100.4023 en Windows; el comportamiento puede variar segun runtime, plataforma y driver.
- La cuantizacion NF4 con ratio 1.0 y group_size -1 puede degradar la calidad respecto al modelo original en tareas sensibles.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de Intel recogidas en el descargo de responsabilidad.
- No se han publicado benchmarks que permitan validar el impacto de la cuantizacion en la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3.5-0.8B-nf4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo de chat visual: https://github.com/openvinotoolkit/openvino.genai/tree/master/samples/python/visual_language_chat
- Notebooks VLM de OpenVINO: https://openvinotoolkit.github.io/openvino_notebooks/?search=VLM
- NNCF: https://github.com/openvinotoolkit/nncf
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
