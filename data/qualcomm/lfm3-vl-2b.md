# qualcomm/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros desarrollado por Liquid AI y redistribuido por Qualcomm en su repositorio oficial de Hugging Face. El modelo es capaz de comprender texto e imagenes simultaneamente, lo que le permite resolver tareas como respuesta visual a preguntas (VQA), descripcion de imagenes y reconocimiento optico de caracteres (OCR).

La version publicada por Qualcomm no es el modelo original, sino un paquete de ficheros pre-exportados y optimizados para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing de Qualcomm. La exportacion se realiza mediante la libreria Qualcomm AI Hub Models y el runtime GenieX sobre llama.cpp, con cuantizacion q4_0 y soporte para ventanas de contexto de 512 y 4096 tokens.

Su relevancia actual radica en que demuestra que un VLM de 2B puede ejecutarse en movil, portatil o dispositivo embebido con tasas de generacion de entre 6 y 85 tokens por segundo segun el chipset, lo que abre la puerta a aplicaciones de vision por computador en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 2B (segun el identificador del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 y 4096 tokens (configuraciones evaluadas) |
| Tipos de cuantizacion | q4_0 (formato QAD GGUF) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; consultar terminos del autor) |
| Formato de pesos | PyTorch (repositorio base) y GGUF q4_0 (assets pre-exportados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, encoder visual empleado ni integracion multimodal). Se sabe que es un VLM capaz de procesar entrada de texto e imagen, y que el modelo base procede de Liquid AI bajo el identificador `LiquidAI/LFM3-VL-2B`.

Tampoco se han publicado en la informacion proporcionada datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La innovacion destacable de esta publicacion concreta es la optimizacion para hardware Qualcomm: exportacion a GGUF q4_0, compilacion con Qualcomm AI Hub Workbench y ejecucion mediante el runtime GenieX sobre llama.cpp en chipsets Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075 e IQ-X7181.

## Capacidades

- Comprension conjunta de texto e imagen: respuesta visual a preguntas (VQA), descripcion de imagenes y OCR.
- Generacion de texto condicionada por imagen (pipeline declarado como text-generation con etiqueta vlm).
- Ejecucion en dispositivo (on-device) con cuantizacion q4_0 y contexto de hasta 4096 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia visual en movil: el modelo puede responder preguntas sobre una fotografia capturada por la camara del telefono en local, sin enviar imagenes a la nube, gracias a su tamano de 2B y a las tasas de 39-57 tokens/s medidas en Snapdragon 8 Elite Gen 5.
- OCR en documentos de empresa: extraccion de texto de facturas, albaranes o formularios escaneados directamente en un dispositivo Dragonwing o Snapdragon X, evitando la exposicion de datos sensibles en servicios externos.
- Descripcion automatica de imagenes para accesibilidad: generacion de descripciones en tiempo real de fotografias para usuarios con discapacidad visual, aprovechando la baja latencia del despliegue on-device.
- Clasificacion y etiquetado de imagenes en el borde: procesamiento de lotes de imagenes en dispositivos industriales o IoT con chipset Dragonwing IQ-8275/IQ-9075 para tareas de control de calidad o inventario.
- Asistentes de escritorio en portatiles Snapdragon X: integracion en aplicaciones de productividad que necesitan interpretar capturas de pantalla o documentos escaneados con contexto de hasta 4096 tokens.
- Verificacion de identidad y lectura de documentos en kioscos o terminales de autoservicio: combinacion de OCR y VQA para validar documentos presentados fisicamente, ejecutandose en el propio terminal sin conectividad.
- Prototipado de aplicaciones multimodales sin GPU dedicada: uso de los assets GGUF q4_0 con llama.cpp en equipos de desarrollo para evaluar flujos VLM antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, VQA, etc.) en la informacion disponible. Si se incluyen datos de rendimiento de inferencia medidos por Qualcomm AI Hub Workbench con runtime GENIEX_LLAMACPP y precision q4_0:

| Chipset | Contexto | Tokens por segundo (rango observado) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | 512 | 43,9 - 57,9 |
| Snapdragon 8 Elite Gen 5 for Galaxy | 4096 | 39,3 - 51,1 |
| Snapdragon 8 Elite for Galaxy | 512 | 44,3 - 54,0 |
| Snapdragon 8 Elite for Galaxy | 4096 | 33,6 - 47,3 |
| Snapdragon X2 Elite | 512 | 64,7 - 85,8 |
| Snapdragon X2 Elite | 4096 | 62,0 - 75,2 |
| Snapdragon X Elite | 512 | 44,6 - 69,7 |
| Snapdragon X Elite | 4096 | 39,1 - 43,1 |
| Dragonwing IQ-8275 | 512 | 7,4 - 36,1 |
| Dragonwing IQ-8275 | 4096 | 6,8 - 31,9 |
| Dragonwing IQ-9075 | 512 | 17,7 - 54,5 |
| Dragonwing IQ-X7181 | 512 | 47,1 - 69,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con cuantizacion q4_0 un modelo de 2B ocupa del orden de 1,2-1,5 GB de pesos, aunque la informacion proporcionada no confirma la cifra exacta ni el overhead del encoder visual.
- GPU recomendadas: el paquete esta optimizado para chipsets Qualcomm Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-8275, IQ-9075 e IQ-X7181.
- GPU de consumo (NVIDIA/AMD): no se documenta soporte especifico; el asset GGUF q4_0 podria ejecutarse con llama.cpp en GPUs de consumo, pero no hay datos de rendimiento publicados para esas plataformas.
- Opciones de despliegue: runtime GenieX sobre llama.cpp (GENIEX_LLAMACPP) mediante la guia de inicio rapido de GenieX; exportacion personalizada con la libreria Qualcomm AI Hub Models (v0.70.0); compilacion, perfilado y evaluacion con Qualcomm AI Hub Workbench.
- Latencia y throughput: 6,8-85,8 tokens/s segun chipset y contexto (ver tabla de rendimiento). No se proporcionan datos de latencia de primer token ni de prefill.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. A nivel de especificaciones verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B (Qualcomm) | 2B | 512 / 4096 | other | Hugging Face y Qualcomm AI Hub |
| LFM3-VL-2B (Liquid AI, base) | 2B | No disponible | No disponible | Hugging Face (LiquidAI/LFM3-VL-2B) |
| Alternativas VLM de ~2B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad visual ni de tasas de alucinacion para este modelo.
- Limitaciones de contexto: las configuraciones evaluadas son de 512 y 4096 tokens; no se documenta soporte para ventanas mayores.
- Limitaciones de idioma: los idiomas soportados no estan declarados, por lo que no se garantiza un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Restricciones de licencia: la licencia es "other" (personalizada); es imprescindible revisar los terminos del autor antes de cualquier uso comercial o redistribucion.
- Caveat de produccion: el repositorio contiene assets pre-exportados para hardware Qualcomm; el uso en otras plataformas requiere exportacion propia y no hay datos de rendimiento publicados fuera de los chipsets listados.
- El pipeline declarado es text-generation pese a ser un VLM; conviene verificar la integracion multimodal en la aplicacion que lo consuma.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/LFM3-VL-2B
- Modelo base en Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Assets GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF/resolve/main/LFM3-VL-2B-QAD-Q4_0.gguf
- Libreria Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/lfm3_vl_2b
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/lfm3_vl_2b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Guia de inicio rapido de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Sitio de Qualcomm: https://www.qualcomm.com/
