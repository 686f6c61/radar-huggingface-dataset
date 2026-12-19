# OpenVINO/Qwen4-35B-A3B-int4-ov

## Resumen

Qwen4-35B-A3B-int4-ov es la conversion a formato OpenVINO IR (Intermediate Representation) del modelo multimodal Qwen4-35B-A3B de Qwen, con los pesos comprimidos a INT4 mediante NNCF. El modelo original es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de imagen-texto a texto (image-text-to-text) y conversacion.

La relevancia de esta version radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware Intel (CPU, GPU integrada o NPU) con un footprint de memoria muy reducido gracias a la compresion INT4 de los expertos enrutados y INT8 del resto de componentes. El repositorio ocupa 72,1 GB, lo que refleja el conjunto completo de pesos y componentes auxiliares.

Se trata de un modelo marcado explicitamente como experimental por el autor, que no ha sido completamente validado con OpenVINO y requiere versiones de desarrollo (nightlies) de Optimum Intel, OpenVINO GenAI y OpenVINO Tokenizers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, segun tags del modelo (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (expertos enrutados del LM, group size 64), INT4 simetrico (expertos enrutados MTP, group size 128), INT4 simetrico por fila (embeddings N-gram), INT8 asimetrico por canal (resto de pesos del LM/MTP, embeddings de texto y vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye un modulo de prediccion multi-token (MTP, Multi-Token Prediction) que habilita decodificacion especulativa, y componentes de vision que lo convierten en un modelo multimodal de entrada imagen-texto y salida texto.

La version OpenVINO aplica compresion de pesos diferenciada por componente: los expertos enrutados del modelo de lenguaje se comprimen a INT4 asimetrico con group size 64; los expertos enrutados del modulo MTP a INT4 simetrico con group size 128; los embeddings N-gram a INT4 simetrico por fila (aplicado en fragmentos para reducir el pico de memoria durante la exportacion); y el resto de pesos del LM, MTP, embeddings de texto y modelos de vision a INT8 asimetrico por canal. La conversion se realizo desde el commit `c93e56b` de Qwen/Qwen4-35B-A3B usando Optimum Intel `2d0d633` y NNCF `3.5.0`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento multimodal de imagen y texto: el modelo recibe imagenes junto con prompts de texto y genera respuestas, incluyendo razonamiento visual y resolucion de problemas matematicos con figuras (el ejemplo de la model card muestra un problema de geometria con circulos).
- Razonamiento y matematicas: el ejemplo oficial resuelve un problema de geometria con opciones multiple choice.
- Generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Python para fusionar dos listas enlazadas ordenadas.
- Decodificacion especulativa mediante el modulo MTP integrado, con parametros configurables (`num_assistant_tokens`, `assistant_confidence_threshold`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con entrada de imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario envia capturas de pantalla, fotos de productos o documentos, y el modelo responde en texto. La naturaleza MoE con 3B activos reduce el coste computacional por token en despliegues de alto volumen.
- Analisis de documentos y formularios con vision: extraccion de informacion de imagenes de facturas, tickets o formularios, combinando el componente de vision con el razonamiento del LM. Adecuado en entornos con hardware Intel donde se quiera evitar GPU dedicada.
- Generacion de codigo asistida en IDE o pipelines de CI/CD: el modelo puede generar funciones Python y otro codigo a partir de descripciones en lenguaje natural, y la decodificacion especulativa MTP acelera la generacion en CPU.
- Tutoria educativa con problemas visuales: resolucion de problemas de matematicas o geometria a partir de figuras, como demuestra el ejemplo oficial de la model card con un problema de circulos y opciones multiple choice.
- Despliegue en edge y AI PCs: al estar en formato OpenVINO IR con compresion INT4, el modelo puede ejecutarse en CPU, GPU integrada o NPU de procesadores Intel, habilitando asistentes multimodales locales sin conexion a la nube.
- Servicio de inferencia compatible con API OpenAI: mediante OpenVINO Model Server (OVMS) se puede exponer el modelo como endpoint `/v1` compatible con el cliente OpenAI, facilitando la integracion en aplicaciones existentes sin reescribir el codigo cliente.
- Procesamiento por lotes en servidores sin GPU dedicada: la compresion INT4 reduce el footprint de memoria, permitiendo ejecutar el modelo en servidores CPU con suficiente RAM, aunque con latencias mayores que en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 72,1 GB en disco. Con compresion INT4 de los expertos y INT8 del resto, el modelo requiere del orden de decenas de GB de memoria para cargar los pesos, aunque no se proporcionan cifras exactas de memoria en inferencia.
- GPU recomendadas: no se especifican modelos concretos. El modelo esta disenado para dispositivos Intel: CPU, GPU integrada (via `/dev/dri` en Docker) y NPU, segun la documentacion de OpenVINO.
- Cabe en consumer GPU: no disponible. El foco del formato OpenVINO es hardware Intel (CPU, iGPU, NPU), no GPU NVIDIA consumer.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), OpenVINO Model Server (OVMS) con API compatible OpenAI, y despliegue en Windows (binario) o Docker. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede acelerar la generacion, pero no se publican cifras concretas.
- Compatibilidad de versiones: requiere nightlies de diciembre de 2026: OpenVINO `2027.0.0.dev20261217`, OpenVINO GenAI y OpenVINO Tokenizers `2027.0.0.0.dev20261217`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-int4-ov | 35B totales / 3B activos | no disponible | Si (imagen-texto) | Apache 2.0 | OpenVINO IR INT4/INT8 |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Si (imagen-texto) | Apache 2.0 | safetensors (presumible) |
| Otros MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explicitamente que no ha sido completamente validado con OpenVINO y que usa versiones de desarrollo de Optimum Intel y OpenVINO GenAI.
- Dependencia de nightlies: requiere versiones especificas de desarrollo (diciembre de 2026) de OpenVINO, OpenVINO GenAI y OpenVINO Tokenizers, lo que implica inestabilidad potencial y falta de soporte a largo plazo.
- Contexto e idiomas: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados, lo que limita la evaluacion para casos de uso multilingues o de contexto largo.
- Riesgo de alucinacion: no se proporcionan datos especificos; como todo modelo generativo, existe riesgo de alucinacion, especialmente en tareas de vision y matematicas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a los terminos del modelo base Qwen4-35B-A3B.
- Restricciones de hardware: el formato OpenVINO IR esta orientado a hardware Intel; no es directamente ejecutable en GPU NVIDIA sin conversion adicional.
- Compresion INT4: la cuantizacion agresiva de los expertos enrutados puede degradar la precision respecto al modelo original en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Notebook de Qwen4-35B-A3B con OpenVINO: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen4
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Documentacion de inferencia con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Instalacion de OpenVINO: https://docs.openvino.ai/install
- OpenVINO en Wikipedia: https://en.wikipedia.org/wiki/OpenVINO
