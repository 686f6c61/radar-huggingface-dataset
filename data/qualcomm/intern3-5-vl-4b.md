# qualcomm/Intern3.5-VL-4B

## Resumen

Intern3.5-VL-4B es un modelo de visión y lenguaje (VLM) de 4.000 millones de parámetros desarrollado originalmente por OpenGVLab y redistribuido por Qualcomm en una versión preexportada y optimizada para sus chipsets. El modelo es capaz de procesar texto e imágenes de forma conjunta para tareas de razonamiento multimodal como respuesta visual a preguntas (*visual question answering*) y generación de descripciones de imágenes (*image captioning*).

El repositorio de Qualcomm no contiene los pesos en formato estándar de PyTorch, sino artefactos ya compilados y cuantizados en precisión w4a16 para los runtimes GENIE y GENIEX_QAIRT (QAIRT 2.51), dirigidos a dispositivos con Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075 y SA8775P. Esto lo convierte en una opción relevante para despliegue en el borde (*edge*) en móviles, portátiles ARM y plataformas embebidas con NPU de Qualcomm, donde el objetivo es ejecutar un VLM de 4B en local sin depender de la nube.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el modelo se distribuye bajo el pipeline `text-generation` de Hugging Face. La información pública disponible no detalla longitud de contexto, idiomas soportados ni datos de entrenamiento del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en InternVL3.5; detalles internos de la arquitectura no disponibles |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) en los artefactos preexportados por Qualcomm |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para GENIE y GENIEX_QAIRT (QAIRT 2.51); exportables mediante la libreria Qualcomm AI Hub Models; el modelo base OpenGVLab/InternVL3_5-4B se distribuye en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

Intern3.5-VL-4B es un modelo de visión y lenguaje de la familia InternVL3.5 de OpenGVLab, con 4.000 millones de parámetros. La model card de Qualcomm no documenta la arquitectura interna (composición del codificador visual, número de capas, mecanismo de atención ni estrategia de fusión multimodal), por lo que esos detalles se consideran no disponibles en esta ficha.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La única información técnica concreta del repositorio de Qualcomm es el proceso de exportación: los pesos se compilan y perfilan con Qualcomm AI Hub Workbench y se distribuyen cuantizados en w4a16 para los runtimes GENIE y GENIEX_QAIRT, con versiones específicas por chipset (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275/IQ-9075, SA8775P, entre otros).

## Capacidades

- Comprensión conjunta de texto e imagen para razonamiento multimodal.
- Respuesta visual a preguntas (*visual question answering*).
- Generación de descripciones de imágenes (*image captioning*).
- Generación de texto en general (el repositorio se etiqueta con el pipeline `text-generation`).
- Despliegue en dispositivo (*on-device*) mediante los runtimes GENIE y GENIEX_QAIRT de Qualcomm.
- Soporte de *tool calling*, agentes, razonamiento multi-paso, modo *thinking*, audio o capacidades adicionales: no disponible en la información proporcionada.

## Casos de uso

- **Asistente visual en móvil sin conexión**: el modelo puede ejecutarse en un Snapdragon 8 Elite Gen 5 con los artefactos w4a16 de GENIE, permitiendo que una aplicación de cámara describa escenas o responda preguntas sobre una foto sin enviar la imagen a la nube.
- **Descripción automática de imágenes en portátiles ARM**: en equipos con Snapdragon X Elite o X2 Elite se puede integrar el modelo en herramientas de accesibilidad que generen texto alternativo para imágenes locales, aprovechando la NPU del chipset.
- **Verificación visual en aplicaciones industriales o de campo**: en plataformas embebidas como Dragonwing IQ-9075 o IQ-8275, el modelo puede clasificar o describir imágenes capturadas por sensores locales en entornos sin conectividad fiable.
- **Procesamiento de documentos en el borde**: para flujos de digitalización en dispositivos con Snapdragon, el VLM puede responder preguntas sobre documentos escaneados o capturas de pantalla manteniendo los datos en el dispositivo por motivos de privacidad.
- **Prototipado con Qualcomm AI Hub Models**: los desarrolladores pueden exportar configuraciones personalizadas del modelo con la librería `qai_hub_models` y medir latencia y rendimiento en dispositivos alojados en Qualcomm AI Hub Workbench antes de un despliegue definitivo.
- **Aplicaciones de automoción o IoT con SA8775P**: el artefacto para SA8775P permite evaluar el modelo en plataformas de Qualcomm orientadas a vehículos o dispositivos conectados, por ejemplo para asistencia visual o interpretación de paneles e indicadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página de Intern3.5-VL-4B en Qualcomm AI Hub para consultar métricas de rendimiento específicas por dispositivo, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los artefactos preexportados usan cuantización w4a16, lo que reduce el peso de los 4B parámetros a aproximadamente 2-2,5 GB de pesos; la memoria total necesaria incluye el estado de activaciones y el codificador visual, no cuantificada en la información disponible.
- GPU recomendadas: no se indica ninguna GPU de escritorio; los destinos documentados son chipsets Qualcomm con NPU (Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, Dragonwing IQ-9075 y SA8775P).
- Compatibilidad con GPU de consumo: los artefactos publicados están compilados para NPU de Qualcomm (QAIRT 2.51) y no se documenta su ejecución en GPU de consumo; para usar el modelo base en PyTorch habría que recurrir al repositorio original OpenGVLab/InternVL3_5-4B, cuyos requisitos no están en la información proporcionada.
- Opciones de despliegue: runtimes GENIE y GENIEX_QAIRT de Qualcomm, con el paquete GenieX disponible vía el quickstart de Qualcomm AI Hub. Se indica que el soporte de Genie será deprecado próximamente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y *throughput* estimados: no disponible en la información proporcionada; las métricas por dispositivo se remiten a la página del modelo en Qualcomm AI Hub.

## Comparativa con modelos similares

La información disponible no incluye datos comparativos de rendimiento con otros modelos. A continuación se comparan características verificables del modelo base de la familia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/Intern3.5-VL-4B | 4B | No disponible | Apache 2.0 | Artefactos w4a16 para chipsets Qualcomm (GENIE / GENIEX_QAIRT) |
| OpenGVLab/InternVL3_5-4B | 4B | No disponible | No disponible en esta ficha | Repositorio de Hugging Face del autor original |
| Otros VLM de ~4B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos; al ser un VLM de 4B entrenado sobre datos no especificados, es esperable el riesgo habitual de sesgos de género, culturales y geográficos, aunque no hay evidencia publicada en la información disponible.
- **Alucinación**: no hay datos publicados de tasa de alucinación; en tareas de descripción de imágenes y VQA conviene validar las salidas antes de usarlas en producción.
- **Contexto e idiomas**: la longitud de contexto y los idiomas soportados no están documentados, por lo que no se puede garantizar su comportamiento en castellano ni en conversaciones largas.
- **Limitaciones de despliegue**: los artefactos publicados son específicos de chipsets Qualcomm y requieren QAIRT 2.51; no funcionarán en GPUs NVIDIA/AMD ni en CPU genéricas sin proceso de exportación adicional. El soporte de Genie será deprecado, por lo que las integraciones deben migrar a GenieX.
- **Cuantización w4a16**: la cuantización a 4 bits puede degradar la calidad respecto al modelo base en tareas finas de razonamiento o lectura de texto en imagen; no se publican comparativas de precisión.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso del modelo base OpenGVLab y de los datasets de entrenamiento, no documentadas aquí.
- **Fecha del repositorio**: el modelo se creó el 23 de septiembre de 2026 y se actualizó el 18 de diciembre de 2026; con 0 descargas y 0 *likes*, aún no hay evidencia de comunidad ni de soporte continuado.

## Enlaces

- Repositorio Hugging Face (Qualcomm): https://huggingface.co/qualcomm/Intern3.5-VL-4B
- Modelo base OpenGVLab: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Qualcomm AI Hub Models (Intern3.5-VL-4B): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/intern3_5_vl_4b
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/intern3_5_vl_4b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Paper asociado (arXiv:2508.18265): https://arxiv.org/abs/2508.18265
- Qualcomm Software Center: https://softwarecenter.qualcomm.com
