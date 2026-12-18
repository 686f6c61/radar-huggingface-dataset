# OpenVINO/Qwen2-VL-7B-Instruct-int4-gq-ov

## Resumen

OpenVINO/Qwen2-VL-7B-Instruct-int4-gq-ov es una version cuantizada a INT4 del modelo multimodal Qwen2-VL-7B-Instruct, desarrollado originalmente por Qwen (Alibaba) y convertido al formato OpenVINO IR por el equipo de OpenVINO. El modelo procesa entradas de imagen y texto para generar respuestas de texto, y esta optimizado especificamente para inferencia en la unidad de procesamiento neuronal (NPU) integrada en los procesadores Intel Core Ultra 200V y Core Ultra Series 3.

La relevancia de esta variante radica en que comprime los pesos del modelo original (7.000 millones de parametros) a INT4 simetrico con compresion por grupos de 128, reduciendo el repositorio a 5,2 GB. Esto permite ejecutar un modelo de vision-lenguaje de 7B en hardware cliente con NPU dedicada, sin necesidad de GPU discreta, lo que habilita aplicaciones de IA local en portatiles y equipos de escritorio con procesadores Intel de ultima generacion.

La licencia Apache 2.0 del modelo original se mantiene en esta conversion, lo que facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), Qwen2-VL |
| Parametros totales | 7.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), group_size=128, ratio=1.0 |
| Idiomas soportados | Ingles (segun metadatos); el modelo base Qwen2-VL soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

El modelo base Qwen2-VL-7B-Instruct emplea una arquitectura de transformer multimodal que combina un codificador visual con un modelo de lenguaje. El modelo original fue entrenado por Qwen con datos de imagen-texto y ajustado mediante instrucciones para tareas conversacionales. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion realizada por OpenVINO consiste en transformar los pesos del modelo original al formato Intermediate Representation (IR) de OpenVINO y aplicar compresion de pesos mediante NNCF (`nncf.compress_weights`) con modo INT4_SYM, ratio 1.0 y group_size 128. Esta cuantizacion reduce el tamano del modelo de aproximadamente 14-15 GB (en precision original) a 5,2 GB, manteniendo la estructura del modelo pero con pesos de 4 bits. El modelo esta optimizado para ejecutarse en la NPU de los procesadores Intel Core Ultra 200V y Core Ultra Series 3, con requisito de OpenVINO version 2026.5.1 como minimo.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (image-text-to-text).
- Comprension de imagenes: descripcion de contenido visual, respuesta a preguntas sobre imagenes.
- Conversacion multimodal multi-turno (pipeline conversational).
- Razonamiento visual basico: identificar objetos, escenas y elementos inusuales en imagenes.
- Capacidades heredadas del modelo base Qwen2-VL-7B-Instruct, que incluye comprension de documentos, OCR y razonamiento visual, aunque la model card de esta conversion no las detalla explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos indican solo ingles; el modelo base soporta multiples idiomas pero esta conversion no lo especifica.

## Casos de uso

- Asistencia visual en portatiles con NPU Intel: el modelo permite responder preguntas sobre imagenes capturadas por la camara o presentes en el escritorio, ejecutandose en la NPU del procesador Core Ultra 200V sin GPU discreta, lo que reduce el consumo energetico y permite uso en movilidad.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes en tiempo real mediante la NPU local, sin enviar datos a la nube, lo que preserva la privacidad y funciona sin conexion a internet.
- Clasificacion y revision de documentos escaneados: el modelo puede procesar imagenes de documentos y extraer informacion textual o responder preguntas sobre su contenido, integrandose en flujos de trabajo locales de oficina.
- Moderacion de contenido visual en entornos locales: analisis de imagenes para detectar elementos inusuales o no deseados, con inferencia en el dispositivo y sin dependencia de servicios externos.
- Prototipado de aplicaciones multimodales en IA de borde: desarrolladores que necesitan validar pipelines de vision-lenguaje en hardware Intel antes de desplegar en produccion, usando OpenVINO GenAI como runtime.
- Automatizacion de tareas de escritorio con entrada visual: integracion en asistentes que analizan capturas de pantalla para guiar al usuario en tareas de software, aprovechando la ventana de contexto del modelo base (no especificada en esta conversion).
- Educacion y demostraciones de IA local: ejecucion de un VLM de 7B en equipos cliente para talleres y formacion, sin requerir infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 5,2 GB en disco; la inferencia en NPU requiere cargar los pesos cuantizados en memoria, por lo que se estima un uso de memoria en torno a 5-6 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU integrada en Intel Core Ultra 200V y Core Ultra Series 3.
- Cabe en consumer GPU: no esta disenado para GPU discreta; su objetivo es la NPU integrada en procesadores Intel.
- Opciones de despliegue: OpenVINO GenAI (version 2026.5.1 o superior) con `VLMPipeline` y dispositivo "NPU"; tambien es posible usar OpenVINO Runtime directamente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Requisitos de sistema: Windows con Intel NPU Driver 32.0.100.4023 como minimo; OpenVINO 2026.5.1 como baseline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/Qwen2-VL-7B-Instruct-int4-gq-ov | 7B (INT4) | no disponible | OpenVINO IR | Apache 2.0 | Hugging Face (OpenVINO) |
| Qwen/Qwen2-VL-7B-Instruct (original) | 7B | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Otros VLM de 7B (p. ej. LLaVA-1.6-7B) | 7B | no disponible | safetensors | variable | Hugging Face |

La comparativa se limita a la variante original y a la conversion OpenVINO, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas. La diferencia clave frente al modelo original es el formato (OpenVINO IR frente a safetensors) y la cuantizacion INT4, que reduce el tamano a 5,2 GB y habilita la ejecucion en NPU Intel.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; se remite a la model card del modelo original Qwen2-VL-7B-Instruct.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; no se cuantifica en la informacion disponible.
- Limitaciones de contexto o idioma: los metadatos indican solo ingles; la longitud de contexto no se especifica en esta conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, con atribucion y aviso de licencia.
- Caveats para produccion: el modelo requiere OpenVINO 2026.5.1 como minimo y el driver NPU de Intel 32.0.100.4023 en Windows; el funcionamiento puede variar segun la configuracion de runtime, plataforma y driver. Esta optimizado exclusivamente para NPU Intel Core Ultra 200V y Series 3, por lo que no es portable a otras plataformas sin reconversion. La cuantizacion INT4 puede degradar la precision respecto al modelo original en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen2-VL-7B-Instruct-int4-gq-ov
- Modelo base Qwen2-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
