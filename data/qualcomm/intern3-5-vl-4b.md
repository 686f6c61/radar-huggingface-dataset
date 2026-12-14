# qualcomm/Intern3.5-VL-4B

## Resumen

Intern3.5-VL-4B es un modelo vision-lenguaje (VLM) multimodal desarrollado originalmente por OpenGVLab (InternVL3.5) y redistribuido por Qualcomm en formato optimizado para ejecución en dispositivos con hardware Snapdragon. El modelo es capaz de comprender simultáneamente texto e imágenes para tareas de razonamiento multimodal como respuesta visual a preguntas (VQA) y generación de descripciones de imágenes. Qualcomm publica esta variante pre-exportada con cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits) para su despliegue en chipset móviles y de borde mediante los runtimes Genie y GenieX.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado por Qualcomm, sino de un artefacto de despliegue: los pesos están compilados para QAIRT 2.51 y orientados a aceleradores Hexagon NPU de la familia Snapdragon. Esto lo hace especialmente interesante para desarrolladores que necesitan llevar capacidades de razonamiento visual a móviles, portátiles ARM o plataformas embebidas sin depender de la nube.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla parámetros totales, longitud de contexto ni composición del dataset de entrenamiento. La información disponible se limita a los artefactos de despliegue y a la referencia al modelo base de OpenGVLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM); arquitectura interna del backbone no detallada en la informacion disponible |
| Parametros totales | 4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) para runtime Genie/GenieX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos pre-exportados para QAIRT 2.51 (no safetensors ni GGUF estandar); exportables mediante la libreria Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (número de capas, tipo de atención, estrategia de fusión visión-lenguaje). Se sabe que InternVL3.5 es la familia de VLMs de OpenGVLab sobre la que se construye esta variante de 4B parámetros, y que el modelo combinado procesa entradas de texto e imagen para tareas de razonamiento multimodal. Cualquier detalle sobre tokens de entrenamiento, composición del dataset o uso de RLHF/DPO no está disponible en la información proporcionada.

La innovación técnica relevante aquí no es de entrenamiento, sino de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para ejecutarse en NPU Hexagon de chipsets Snapdragon. La cuantización w4a16 reduce la huella de memoria para que un modelo de 4B quepa en dispositivos móviles, y los artefactos se distribuyen en dos formatos de runtime (Genie, en deprecación, y GenieX con backend QAIRT). La exportación con configuraciones personalizadas es posible mediante la librería `qai_hub_models`.

## Capacidades

- Comprensión de imágenes y texto de forma conjunta para razonamiento multimodal.
- Respuesta visual a preguntas (VQA) sobre imágenes.
- Generación de descripciones de imágenes (image captioning).
- Generación de texto condicionada por entrada visual.
- Despliegue en dispositivo (on-device) sin conexión a la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en movilidad: el modelo puede responder preguntas sobre una foto capturada por la cámara del dispositivo directamente en el terminal, sin enviar la imagen a un servidor, lo que resulta adecuado para aplicaciones de accesibilidad (descripción de escenas para personas con discapacidad visual).
- Digitalización de documentos en campo: captura y descripción de formularios, etiquetas o tickets mediante la cámara de un portátil Snapdragon X Elite, aprovechando la NPU para inferencia local y la ventana de contexto del modelo base.
- Análisis de imágenes en entornos con conectividad limitada: despliegue en plataformas Dragonwing (IQ-8275, IQ-9075) para inspección visual en industria o logística donde no hay red disponible.
- Prototipado de aplicaciones Android con IA generativa: integración mediante GenieX en apps que necesiten describir o razonar sobre imágenes del usuario, con la ventaja de que el modelo ya está compilado para el chipset objetivo.
- Evaluación comparativa de hardware: uso del modelo como carga de trabajo de referencia para medir rendimiento de NPU en distintos Snapdragon (8 Elite, X2 Elite, X Plus) mediante Qualcomm AI Hub.
- Investigación en VLMs de borde: estudio del impacto de la cuantización w4a16 en la calidad de razonamiento visual, comparando los artefactos pre-exportados con el modelo original de OpenGVLab en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página de Qualcomm AI Hub para métricas de rendimiento por dispositivo, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización w4a16 un modelo de 4B ocupa aproximadamente 2 GB de pesos, pero la memoria real depende de la implementación del runtime y del tamaño de las activaciones.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está optimizado para NPU Hexagon de Qualcomm, no para GPU NVIDIA.
- Chipsets soportados (artefactos pre-exportados): Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, SA8775P, Dragonwing IQ-9075.
- ¿Cabe en consumer GPU? No es el objetivo; el despliegue previsto es en dispositivos con SoC Snapdragon.
- Opciones de despliegue: Genie (runtime en deprecación), GenieX con backend QAIRT, y exportación personalizada mediante la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; se remite a Qualcomm AI Hub para métricas por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Intern3.5-VL-4B (Qualcomm) | 4B | no disponible | Apache 2.0 | Artefactos QAIRT para Snapdragon | Variante de despliegue optimizada para NPU |
| InternVL3_5-4B (OpenGVLab) | 4B | no disponible | Apache 2.0 | Pesos PyTorch en Hugging Face | Modelo base sin optimizar para borde |
| Otros VLMs de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en el material consultado. La diferencia principal frente al modelo base de OpenGVLab es el formato: pesos compilados y cuantizados para hardware Qualcomm, no pesos estándar para GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base de OpenGVLab, los sesgos de este podrían trasladarse, pero no se detallan.
- Riesgo de alucinación: no cuantificado; los VLMs pueden generar descripciones plausibles pero incorrectas de imágenes, especialmente con cuantización agresiva w4a16.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenGVLab y de los runtimes Qualcomm (Genie/GenieX, QAIRT) que pueden tener sus propios términos.
- Dependencia de hardware: los artefactos pre-exportados solo funcionan en los chipsets listados; para otros destinos hay que reexportar con la librería AI Hub Models.
- Deprecación: el runtime Genie será retirado próximamente; se recomienda migrar a GenieX.
- Madurez del repositorio: 0 descargas y 0 likes sugieren poca validación comunitaria; conviene probar exhaustivamente antes de producción.
- La model card está truncada en el material proporcionado, por lo que podrían faltar secciones relevantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Intern3.5-VL-4B
- Modelo base en Hugging Face: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/intern3_5_vl_4b
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/intern3_5_vl_4b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2508.18265): https://arxiv.org/abs/2508.18265
