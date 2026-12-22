# OpenVINO/Qwen3-ASR-0.6B-int8-ov

## Resumen

Qwen3-ASR-0.6B-int8-ov es la version cuantizada a INT8 y convertida al formato OpenVINO IR del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado originalmente por Qwen (Alibaba) y empaquetado por el equipo de OpenVINO. El modelo realiza transcripcion de audio a texto (pipeline `automatic-speech-recognition`) con un tamano de 0.6 mil millones de parametros, lo que lo situa en la gama ligera para despliegue en CPU y dispositivos con recursos limitados.

La relevancia de esta variante radica en la optimizacion: los pesos se han comprimido a INT8 mediante NNCF (`compress_weights` con modo INT8_ASYM y `group_size=-1`), reduciendo el repositorio a aproximadamente 1.0 GB. Esto permite ejecutar inferencia de ASR en hardware Intel sin GPU dedicada, usando OpenVINO GenAI u Optimum Intel, con una API de chat multimodal que acepta audio como entrada.

Se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. Al ser una conversion de un modelo base de Qwen, sus capacidades y limitaciones heredan las del modelo original Qwen/Qwen3-ASR-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B; pipeline speech-to-text seq2seq) |
| Parametros totales | 0.6B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimetrica (INT8_ASYM, group_size=-1) mediante NNCF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base es Qwen/Qwen3-ASR-0.6B, un modelo de reconocimiento automatico del habla de la familia Qwen3, y esta variante es una conversion a OpenVINO IR con compresion de pesos INT8 asimetrica realizada con NNCF (`nncf.compress_weights`, modo INT8_ASYM, group_size=-1).

La innovacion tecnica destacable de esta ficha es la propia conversion: el modelo resultante es compatible con OpenVINO 2026.5.0 o superior y con Optimum Intel 2.4.0 o superior, y se ejecuta mediante `OVModelForSpeechSeq2Seq` o mediante `openvino_genai.ASRPipeline`. La interfaz de inferencia utiliza una plantilla de chat con un mensaje de sistema y un mensaje de usuario que incluye un bloque de tipo audio, y la salida se extrae tras la etiqueta `<asr_text>`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) como tarea principal.
- Entrada multimodal basada en plantilla de chat: acepta mensajes con contenido de tipo audio junto con texto.
- Inferencia en CPU mediante el backend OpenVINO, sin necesidad de GPU.
- Compatibilidad con el ecosistema Optimum Intel y con OpenVINO GenAI.
- Ejecucion con `max_new_tokens` configurable y decodificacion greedy (`do_sample=False` en el ejemplo de la model card).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en servidores sin GPU: el modelo puede procesar audio de 16 kHz en CPU usando OpenVINO GenAI, lo que permite desplegar ASR en entornos corporativos con hardware Intel estandar y sin aceleradores dedicados.
- Subtitulado y generacion de actas en tiempo casi real: con 0.6B de parametros y pesos INT8, la huella de memoria es reducida (repositorio de 1.0 GB), adecuada para servicios de transcripcion continua en edge o en contenedores con memoria limitada.
- Procesamiento de audio en el dispositivo (edge computing): al ejecutarse sobre OpenVINO en CPU, encaja en equipos industriales, kioscos o portatiles Intel donde no se quiere enviar audio a la nube por privacidad.
- Integracion en pipelines de accesibilidad: generacion de transcripciones para contenido audiovisual o asistencia a personas con discapacidad auditiva, aprovechando la licencia Apache 2.0 para uso comercial.
- Preprocesado de voz para asistentes y agentes: servir como primer eslabon (voz a texto) en un pipeline mayor donde el texto transcrito se pasa a un LLM para razonamiento o ejecucion de acciones.
- Analisis de grabaciones de atencion al cliente: transcripcion por lotes de llamadas almacenadas para su posterior indexacion, busqueda y analisis de calidad, ejecutandose en CPU para reducir costes de infraestructura.
- Prototipado rapido con Optimum Intel: validacion de flujos de ASR en notebooks de OpenVINO antes de decidir el despliegue en produccion, gracias a la API de chat multimodal del procesador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa aproximadamente 1.0 GB en pesos INT8; la memoria en tiempo de ejecucion sera del orden de 1 a 2 GB, dependiendo del buffer de audio y de los tokens generados (no se proporcionan cifras exactas en la informacion disponible).
- GPU recomendadas: no se especifican; el ejemplo de la model card usa `device="CPU"` y `ASRPipeline(model_path, "CPU")`. Al ser un modelo OpenVINO, es compatible con aceleradores Intel (CPU, iGPU, NPU) segun la documentacion de OpenVINO, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: no se indica compatibilidad con GPU NVIDIA; el formato OpenVINO IR esta orientado a hardware Intel.
- Opciones de despliegue: Optimum Intel (`OVModelForSpeechSeq2Seq`), OpenVINO GenAI (`ASRPipeline`), y los notebooks de OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-int8-ov (este) | 0.6B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Conversion INT8 para CPU Intel |
| Qwen/Qwen3-ASR-0.6B | 0.6B | no disponible | no disponible | Apache 2.0 | Modelo base original; sin cuantizar |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

La unica comparacion directa disponible es con el modelo base Qwen/Qwen3-ASR-0.6B, del que esta ficha es una version cuantizada a INT8 y convertida a OpenVINO IR. No se han proporcionado datos de otros modelos ASR comparables.

## Limitaciones y advertencias

- Las limitaciones del modelo no se detallan en esta ficha; la model card remite a la del modelo original Qwen/Qwen3-ASR-0.6B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la transcripcion: no se documenta, pero al tratarse de un modelo generativo de audio a texto conviene validar las salidas en produccion.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingue sin consultar la model card original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Requisitos de version: necesita OpenVINO 2026.5.0 o superior y Optimum Intel 2.4.0 o superior; versiones anteriores no son compatibles.
- Dependencias especificas: el ejemplo de Optimum Intel fija `transformers==4.57.6` y `qwen-asr==0.0.6`, lo que puede generar conflictos en entornos con otras versiones de transformers.
- Formato propietario de ejecucion: los pesos en OpenVINO IR no son directamente utilizables en otros runtimes (PyTorch, vLLM, llama.cpp); para esos casos debe usarse el modelo base.
- El parametro `group_size=-1` implica compresion por canal completo, lo que puede afectar ligeramente la precision frente a compresion por grupos; no se aportan metricas de degradacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-ASR-0.6B-int8-ov
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de transcripcion de audio con Qwen3-ASR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen3-asr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
