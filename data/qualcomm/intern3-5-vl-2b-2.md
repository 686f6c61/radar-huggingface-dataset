# qualcomm/Intern3.5-VL-2B

## Resumen

Intern3.5-VL-2B es un modelo vision-lenguaje (VLM) de 2.000 millones de parametros desarrollado originalmente por OpenGVLab y distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para ejecucion en dispositivos con chipset Snapdragon. El modelo base (OpenGVLab/InternVL3_5-2B) es capaz de procesar simultaneamente texto e imagen para tareas de razonamiento multimodal, como respuesta a preguntas visuales y descripcion de imagenes.

La relevancia de esta publicacion concreta reside en el empaquetado: Qualcomm ofrece artefactos compilados en precision w4a16 (pesos de 4 bits, activaciones de 16 bits) listos para desplegar mediante los runtimes Genie y GenieX sobre plataformas moviles y de borde (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275 e IQ-9075, entre otras). Esto permite ejecutar un VLM de forma totalmente local en telefono, PC ARM o dispositivo embebido, sin depender de la nube.

Se trata, por tanto, de una ficha orientada a despliegue on-device mas que a entrenamiento o investigacion: el repositorio no incluye pesos en formato estandar (safetensors/GGUF) sino binarios compilados para el SDK QAIRT 2.51. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM); arquitectura interna del backbone no detallada en la informacion disponible |
| Parametros totales | 2B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para QAIRT 2.51 (Genie / GenieX); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La model card identifica el modelo como un VLM derivado de InternVL3.5, capaz de comprender texto e imagen de forma conjunta. No se detalla en la informacion proporcionada la arquitectura interna del backbone (tipo de transformer, mecanismo de atencion, codificador visual ni estrategia de fusion multimodal), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta de la version 3.5 mas alla de su naturaleza multimodal.

Lo que si documenta el repositorio es el proceso de optimizacion para hardware: el modelo se compila mediante Qualcomm AI Hub Workbench y se exporta en precision w4a16 para los runtimes Genie y GenieX sobre QAIRT 2.51. La libreria `ai-hub-models` (version 0.68.0) permite reexportar con configuraciones personalizadas. Se advierte que el soporte de Genie sera deprecado proximamente en favor de GenieX.

## Capacidades

- Comprension de imagen y texto de forma conjunta (vision-lenguaje).
- Respuesta a preguntas visuales (visual question answering).
- Descripcion y etiquetado de imagenes (image captioning).
- Razonamiento multimodal sobre contenido visual.
- Generacion de texto (pipeline declarado: text-generation).
- Ejecucion local on-device en chipsets Snapdragon y Dragonwing.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia visual en movil sin conexion: el modelo puede responder preguntas sobre fotos capturadas por la camara del telefono ejecutandose localmente en un Snapdragon 8 Elite, evitando enviar imagenes a la nube y preservando la privacidad.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas en tiempo real a partir de la camara, con inferencia en el propio dispositivo y baja dependencia de red.
- Digitalizacion de documentos en campo: lectura y descripcion de formularios, etiquetas o tickets mediante un dispositivo de borde (por ejemplo, Dragonwing IQ-8275) en entornos sin conectividad.
- Inspeccion visual industrial en el borde: clasificacion y descripcion de imagenes de producto o defectos en lineas de fabricacion con hardware embebido Qualcomm.
- Asistentes de PC ARM: integracion en portatiles con Snapdragon X Elite o X Plus para tareas de analisis de capturas de pantalla y documentos sin coste de API.
- Prototipado rapido de aplicaciones VLM: uso de los artefactos pre-exportados y de la libreria `ai-hub-models` para validar flujos multimodales en dispositivo antes de invertir en infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de Qualcomm AI Hub del modelo para consultar metricas de rendimiento por dispositivo, pero no incluye cifras concretas (latencia, throughput ni puntuaciones en MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El modelo esta disenado para ejecucion on-device, no para GPU de servidor; los requisitos se expresan en terminos de chipset, no de VRAM.
- Chipsets soportados con artefactos pre-exportados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, SA8775P y Dragonwing IQ-9075.
- SDK: QAIRT 2.51; runtimes Genie (deprecacion proxima) y GenieX.
- Cuantizacion unica disponible en los artefactos publicados: w4a16.
- Despliegue en GPU de escritorio (A100, H100, RTX 4090) o con vLLM, llama.cpp, Ollama o TGI: no disponible en este repositorio; requeriria partir de los pesos originales de OpenGVLab.
- Latencia y throughput: no disponible en la informacion proporcionada (consultar la pagina de Qualcomm AI Hub del modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Intern3.5-VL-2B (este repositorio) | 2B | no disponible | Apache 2.0 | VLM optimizado para Snapdragon (w4a16, QAIRT) |
| InternVL3_5-2B (OpenGVLab) | 2B | no disponible | no disponible en esta ficha | VLM original, pesos estandar para investigacion |
| Otros VLM pequenos de 2B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con alternativas de la misma categoria. La comparacion se limita al origen (modelo base frente a export de Qualcomm) y al formato de distribucion.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formato estandar: solo artefactos compilados para QAIRT 2.51, lo que limita su uso fuera de hardware Qualcomm.
- La cuantizacion w4a16 puede degradar la precision respecto al modelo original en tareas visuales finas.
- El runtime Genie sera deprecado; conviene planificar la migracion a GenieX.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma; deben asumirse los del modelo base InternVL3.5-2B.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que cubre los artefactos compilados y las dependencias del SDK Qualcomm, que pueden tener terminos propios.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Para produccion en servidor se recomienda partir del modelo original de OpenGVLab en lugar de estos artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Intern3.5-VL-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-2B
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/intern3_5_vl_2b
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/intern3_5_vl_2b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2508.18265
