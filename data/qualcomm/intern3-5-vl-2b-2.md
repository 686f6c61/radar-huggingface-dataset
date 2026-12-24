# qualcomm/Intern3.5-VL-2B

## Resumen
Intern3.5-VL-2B es un modelo de lenguaje y visión (VLM) de 2.000 millones de parámetros desarrollado originalmente por OpenGVLab y redistribuido por Qualcomm como artefacto optimizado para dispositivos con chipsets Snapdragon y Dragonwing. El modelo es capaz de comprender texto e imágenes para tareas de razonamiento multimodal como respuesta visual a preguntas (VQA) y generación de descripciones de imágenes (image captioning).

Esta ficha corresponde a la variante publicada por Qualcomm en Hugging Face, que no contiene pesos en formato estándar (safetensors o GGUF) sino artefactos pre-exportados en precisión w4a16 para el runtime Genie/GenieX de Qualcomm, junto con la librería `ai-hub-models` para exportar configuraciones personalizadas. El pipeline declarado en Hugging Face es `text-generation`, aunque el modelo es multimodal.

Su relevancia radica en que permite ejecutar un VLM de 2B en hardware móvil y de borde (Snapdragon 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, SA8775P) con cuantización de 4 bits en pesos y 16 bits en activaciones, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje, VLM) |
| Parametros totales | 2B (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a16 (4 bits pesos, 16 bits activaciones) en los artefactos pre-exportados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos pre-exportados para Genie/GenieX (QAIRT 2.51); no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, encoder visual ni configuración de capas). Se sabe que es un modelo de visión-lenguaje de la familia InternVL3.5 de OpenGVLab, diseñado para tareas de razonamiento multimodal, y que la implementación de referencia se encuentra en el repositorio de OpenGVLab (`OpenGVLab/InternVL3_5-2B`).

Tampoco se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La contribución específica de este repositorio de Qualcomm es la exportación y compilación del modelo mediante Qualcomm AI Hub Workbench para su ejecución en dispositivos Qualcomm con el runtime Genie, incluyendo perfiles de rendimiento por chipset.

## Capacidades
- Comprensión de texto e imágenes (modelo multimodal VLM).
- Respuesta visual a preguntas (VQA): responder preguntas sobre el contenido de una imagen.
- Generación de descripciones de imágenes (image captioning).
- Razonamiento multimodal (según la model card, "multimodal reasoning tasks").
- Generación de texto (pipeline declarado: `text-generation`).
- Ejecución en dispositivo (on-device) en chipsets Qualcomm mediante Genie/GenieX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso
- Asistente visual en móvil: integrar el modelo en una aplicación Android para describir escenas o responder preguntas sobre fotos del usuario, aprovechando la exportación w4a16 para Snapdragon 8 Elite y evitando el envío de imágenes a la nube.
- Accesibilidad para personas con discapacidad visual: generar descripciones de imágenes capturadas por la cámara del dispositivo en tiempo real, con inferencia local en el chipset.
- Etiquetado automático de imágenes en el borde: clasificar y describir imágenes en cámaras inteligentes o dispositivos IoT con Dragonwing IQ-8275/IQ-9075 sin conexión a internet.
- Verificación visual en industria: inspección de componentes mediante VQA sobre imágenes de cámara en equipos con Snapdragon X Elite o X2 Elite.
- Asistente de documentación en portátiles ARM: responder preguntas sobre capturas de pantalla o documentos escaneados en equipos con Snapdragon X Plus/Elite.
- Prototipado de aplicaciones multimodales: usar la librería `ai-hub-models` para exportar configuraciones personalizadas y evaluar el modelo en dispositivos Qualcomm antes de integrarlo en producción.
- Automatización de atención al cliente con imágenes: el usuario envía una foto de un producto o error y el modelo responde con texto; adecuado por su tamaño reducido y ejecución local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de rendimiento por dispositivo en Qualcomm AI Hub, pero no se incluyen cifras concretas en el contenido proporcionado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con cuantización w4a16 y 2B de parámetros, el peso del modelo ronda los 1 GB, aunque no se confirma en la documentación.
- GPU recomendadas: no aplica en el sentido habitual; los artefactos están orientados a NPU/CPU de chipsets Qualcomm.
- Chipsets soportados (artefactos pre-exportados): Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, SA8775P, Dragonwing IQ-9075.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible en este repositorio; habría que acudir al modelo original de OpenGVLab.
- Opciones de despliegue: runtime Genie (con aviso de deprecación próxima) y GenieX/QAIRT 2.51; exportación personalizada con Qualcomm AI Hub Models (`ai-hub-models` v0.70.0); Qualcomm AI Hub Workbench para compilar, perfilar y evaluar.
- Latencia y throughput: no disponible (se remite a la página de Qualcomm AI Hub del modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intern3.5-VL-2B (Qualcomm) | 2B | no disponible | Si (texto + imagen) | Apache 2.0 | Artefactos Genie/GenieX para chipsets Qualcomm |
| InternVL3_5-2B (OpenGVLab) | 2B | no disponible | Si (texto + imagen) | no disponible en la informacion | Hugging Face (implementacion de referencia) |
| Alternativas de 2B VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias
- Los artefactos de este repositorio están bloqueados a chipsets Qualcomm y al runtime Genie/GenieX; no son pesos portables a PyTorch estándar, vLLM o llama.cpp.
- Genie tiene soporte marcado como próximo a deprecarse; se recomienda migrar a GenieX.
- La cuantización w4a16 puede degradar la precisión respecto al modelo original en tareas de razonamiento visual fino.
- Riesgo de alucinación inherente a modelos de 2B; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se especifican idiomas soportados; el comportamiento multilingüe es desconocido.
- No se detalla la longitud de contexto; puede ser limitada para conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de uso del runtime Genie/GenieX y de Qualcomm AI Hub deben revisarse por separado.
- El pipeline declarado (`text-generation`) no refleja la naturaleza multimodal; pueden producirse problemas de integración en herramientas que lo detecten automáticamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/qualcomm/Intern3.5-VL-2B
- Modelo original de OpenGVLab: https://huggingface.co/OpenGVLab/InternVL3_5-2B
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/intern3_5_vl_2b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/intern3_5_vl_2b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Paper (arXiv:2508.18265): https://arxiv.org/abs/2508.18265
