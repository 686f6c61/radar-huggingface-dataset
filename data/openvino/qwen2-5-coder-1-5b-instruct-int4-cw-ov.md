# OpenVINO/Qwen2.5-Coder-1.5B-Instruct-int4-cw-ov

## Resumen

OpenVINO/Qwen2.5-Coder-1.5B-Instruct-int4-cw-ov es una conversion a formato OpenVINO IR del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, con los pesos comprimidos a INT4 simetrico mediante NNCF (Neural Network Compression Framework). El modelo original es un transformer decoder-only de 1.500 millones de parametros especializado en generacion de codigo e instrucciones conversacionales, y esta version esta optimizada para inferencia en NPU de Intel (Core Ultra Series 1, Core Ultra 200V, Core Ultra Series 3 y Core Series 3).

La relevancia de esta variante radica en que permite ejecutar un modelo de codigo de 1,5B parametros en hardware consumer de Intel sin GPU dedicada, con un tamano de repositorio de 0,9 GB gracias a la compresion INT4. Mantiene la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial y su integracion en herramientas locales de asistencia a la programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), ratio 1.0, group_size -1, channel-wise |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B-Instruct emplea una arquitectura transformer decoder-only de la familia Qwen2, con 1.500 millones de parametros. La model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se incluye en la informacion proporcionada.

La innovacion tecnica de esta version concreta es la compresion de pesos: se aplico `nncf.compress_weights` en modo INT4_SYM con ratio 1.0 y group_size -1, lo que produce una compresion channel-wise orientada a la inferencia en NPU de Intel. El modelo esta empaquetado como OpenVINO IR y requiere OpenVINO 2026.5.1 como version base del runtime, con Intel NPU Driver 32.0.100.4023 en Windows como requisito minimo de driver.

## Capacidades

- Generacion de texto y codigo en ingles, con especializacion en tareas de programacion (el modelo base pertenece a la familia Qwen2.5-Coder).
- Instrucciones conversacionales: la variante Instruct esta ajustada para seguir instrucciones y mantener conversaciones multi-turno.
- Generacion de funciones y snippets en lenguajes habituales (el ejemplo de la model card es un algoritmo de quicksort en Python).
- Inferencia en NPU de Intel con OpenVINO GenAI mediante `LLMPipeline`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso avanzado.

## Casos de uso

- Autocompletado y generacion de codigo en el IDE: el modelo puede integrarse en extensiones locales de editor para sugerir funciones y snippets en Python y otros lenguajes, ejecutandose en la NPU del portatil sin depender de la nube.
- Asistente de programacion offline: al caber en 0,9 GB y ejecutarse en NPU, es adecuado para entornos sin conexion o con requisitos de privacidad, donde el codigo no puede salir de la maquina.
- Generacion de tests unitarios y documentacion tecnica: el modelo puede producir pruebas y comentarios a partir de fragmentos de codigo, como parte de un flujo de desarrollo local.
- Explicacion de codigo y refactorizacion asistida: al estar ajustado a instrucciones, puede responder preguntas sobre fragmentos de codigo y proponer reescrituras.
- Prototipado rapido en notebooks: con OpenVINO GenAI y los notebooks oficiales, permite experimentar con generacion de codigo en portatiles Intel Core Ultra sin GPU.
- Educacion y aprendizaje de programacion: puede generar ejemplos didacticos y resolver ejercicios basicos en local, con coste cero de API.
- Pipelines de RAG sobre documentacion tecnica: la model card enlaza ejemplos de generacion de texto con RAG en OpenVINO Notebooks, aplicables a busqueda y sintesis sobre repositorios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,9 GB en disco con pesos INT4; la memoria en tiempo de ejecucion para un modelo de 1,5B en INT4 es del orden de 1-2 GB, aunque no se proporciona una cifra oficial.
- Hardware objetivo: NPU integrada en Intel Core Ultra Series 1, Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- GPU dedicadas: no se documentan requisitos ni recomendaciones de GPU en la informacion disponible.
- Cabe en hardware consumer: si, en portatiles y equipos con las NPU Intel listadas, sin necesidad de GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`) con dispositivo `NPU`; el formato OpenVINO IR tambien puede ejecutarse en CPU con el runtime de OpenVINO, aunque la model card esta orientada a NPU.
- Software requerido: OpenVINO 2026.5.1 o superior; en Windows, Intel NPU Driver 32.0.100.4023 o superior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenVINO/Qwen2.5-Coder-1.5B-Instruct-int4-cw-ov | 1.5B | no disponible | OpenVINO IR INT4 | Apache 2.0 | Optimizado para NPU Intel |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Otros modelos de codigo de ~1.5B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo original, ya que la informacion proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; la model card remite a la del modelo original para limitaciones.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1,5B parametros, puede generar codigo incorrecto o APIs inexistentes; se recomienda validacion humana y ejecucion de tests.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se indica en la informacion proporcionada; conviene consultar la model card del modelo original antes de usarlo en tareas que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo original de Qwen.
- Dependencia de plataforma: el modelo esta optimizado para NPU Intel y requiere versiones concretas de OpenVINO y del driver NPU; el comportamiento puede variar segun runtime, plataforma y driver.
- Cuantizacion INT4: la compresion a 4 bits puede degradar la calidad respecto al modelo original en tareas sensibles; no se aportan metricas de la perdida de precision.
- Uso en produccion: al ser una conversion de terceros (OpenVINO), conviene validar el modelo frente al original antes de desplegarlo en entornos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Qwen2.5-Coder-1.5B-Instruct-int4-cw-ov
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia original: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
