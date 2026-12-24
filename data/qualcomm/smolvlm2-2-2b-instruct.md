# qualcomm/SmolVLM2-2.2B-Instruct

## Resumen

SmolVLM2-2.2B-Instruct es un modelo de lenguaje y visión (VLM) ligero desarrollado originalmente por Hugging Face, capaz de comprender texto e imágenes para tareas como respuesta visual a preguntas, subtitulado de imágenes y reconocimiento óptico de caracteres. Qualcomm distribuye en este repositorio una versión preexportada y optimizada para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing mediante el runtime GenieX sobre llama.cpp.

El modelo resuelve el problema de desplegar capacidades multimodales en dispositivo (on-device) con recursos limitados: con aproximadamente 2.2B de parámetros, puede ejecutarse en dispositivos móviles y portátiles con NPU/CPU Qualcomm sin depender de la nube. Es relevante ahora porque permite inferencia local de visión-lenguaje con licencia Apache 2.0, un contexto declarado de hasta 4096 tokens y tasas de generación medidas de entre 6 y casi 50 tokens por segundo según el chipset.

La ficha se centra en el paquete de Qualcomm, que incluye activos preexportados en cuantización q8_0 y herramientas de exportación personalizada a través de la librería Qualcomm AI Hub Models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje y visión basado en SmolVLM2 (detalle interno no disponible en la información proporcionada) |
| Parametros totales | 2.2B (según denominación del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens (medido en benchmarks; también evaluado a 512) |
| Tipos de cuantizacion | q8_0 (GGUF) en los activos preexportados; exportación personalizada vía AI Hub Models |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime GENIEX_LLAMACPP) y formato de exportación de Qualcomm AI Hub; librería pytorch |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna, el número de tokens de entrenamiento ni si se empleó RLHF o DPO. Se sabe que el modelo base es SmolVLM2-2.2B-Instruct de Hugging Face, un modelo de lenguaje y visión que procesa entradas de texto e imagen y genera texto, orientado a tareas de comprensión visual.

La aportación de Qualcomm consiste en la compilación, perfilado y evaluación del modelo mediante Qualcomm AI Hub Workbench, generando activos ejecutables con el runtime GENIEX_LLAMACPP en precisión q8_0. La librería Qualcomm AI Hub Models permite exportar con pesos personalizados (por ejemplo, checkpoints afinados), formas de entrada a medida y configuraciones de dispositivo y runtime específicas.

## Capacidades

- Generación de texto a partir de entradas multimodales (texto e imagen).
- Respuesta visual a preguntas (VQA).
- Subtitulado y descripción de imágenes (image captioning).
- Reconocimiento óptico de caracteres (OCR).
- Comprensión conjunta de texto e imagen en una misma conversación.
- Ejecución en dispositivo (on-device) en chipsets Qualcomm con el runtime GenieX.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente móvil de accesibilidad: el modelo puede describir en voz alta el contenido de una fotografía capturada por el usuario directamente en el dispositivo, sin enviar la imagen a la nube, gracias a su tamaño de 2.2B y a la ejecución con GenieX en Snapdragon.
- Digitalización de documentos en movilidad: con capacidades de OCR, permite extraer texto de recibos, cartas o etiquetas desde la cámara del móvil y generar un resumen o campos estructurados localmente.
- Atención al cliente con soporte visual: el modelo puede interpretar capturas de pantalla o fotos de productos enviadas por el usuario y responder preguntas sobre ellas en conversaciones multi-turno dentro de una ventana de hasta 4096 tokens.
- Verificación de calidad en línea de producción: en dispositivos industriales con Dragonwing o Snapdragon, el modelo puede inspeccionar imágenes de componentes y responder consultas sobre defectos visibles, reduciendo la dependencia de conectividad.
- Subtitulado automático de contenidos en aplicaciones de edición: el modelo genera descripciones de imágenes para mejorar la accesibilidad de galerías o publicaciones generadas en el propio dispositivo.
- Prototipado e investigación de VLMs en local: investigadores pueden usar los activos GGUF q8_0 con llama.cpp o GenieX para evaluar el comportamiento del modelo sin infraestructura GPU, y la librería de AI Hub Models para reexportar checkpoints afinados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia (tokens por segundo) por chipset y longitud de contexto con runtime GENIEX_LLAMACPP y precisión q8_0:

| Chipset | Contexto | Tokens por segundo (rango observado) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 512 | 27.65 - 31.81 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 4096 | 7.17 - 17.08 |
| Snapdragon 8 Elite For Galaxy Mobile | 512 | 28.41 - 29.30 |
| Snapdragon 8 Elite For Galaxy Mobile | 4096 | 6.78 - 16.91 |
| Snapdragon X2 Elite | 512 | 42.55 - 49.61 |
| Snapdragon X2 Elite | 4096 | 6.69 - 25.01 |
| Snapdragon X Elite | 512 | 20.16 - 34.71 |
| Snapdragon X Elite | 4096 | 6.74 - 13.71 |
| Qualcomm Dragonwing IQ-8275 | 512 | 5.13 - 16.80 |
| Qualcomm Dragonwing IQ-8275 | 4096 | 2.47 - 8.47 |

Los rangos reflejan las distintas mediciones publicadas por el autor para cada combinación de dispositivo y contexto.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; con 2.2B parámetros en q8_0 el peso del modelo ronda los 2-3 GB, aunque el dato no está confirmado en la información proporcionada.
- Dispositivos objetivo declarados: Snapdragon 8 Elite Gen 5 For Galaxy Mobile, Snapdragon 8 Elite For Galaxy Mobile, Snapdragon X2 Elite, Snapdragon X Elite y Qualcomm Dragonwing IQ-8275.
- GPU de escritorio (A100, H100, RTX 4090): no se proporcionan requisitos ni métricas para estas GPU en la información disponible.
- Cabe en dispositivos móviles y portátiles con chipsets Qualcomm; no se indica compatibilidad con GPU de consumo de NVIDIA o AMD.
- Opciones de despliegue: runtime GenieX (GENIEX_LLAMACPP), activos GGUF q8_0 compatibles con llama.cpp, y exportación personalizada mediante la librería Qualcomm AI Hub Models. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: según la tabla de rendimiento anterior, entre 2.47 y 49.61 tokens por segundo según chipset y contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-2.2B-Instruct (Qualcomm) | 2.2B | Hasta 4096 tokens | Apache 2.0 | Hugging Face (este repositorio) y AI Hub de Qualcomm |
| SmolVLM2-2.2B-Instruct (Hugging Face) | 2.2B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| SmolVLM2-2.2B-Instruct-GGUF (ggml-org) | 2.2B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de otros fabricantes para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la información disponible; como modelo generativo de 2.2B, debe validarse en aplicaciones críticas.
- Idiomas soportados: no disponible; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Contexto máximo medido de 4096 tokens; a esa longitud el throughput cae de forma notable frente a 512 tokens (por ejemplo, de 27.65-31.81 a 7.17-17.08 tokens por segundo en Snapdragon 8 Elite Gen 5).
- Los activos preexportados están orientados a chipsets Qualcomm; su uso en otras plataformas requeriría reexportación o el GGUF genérico.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones de las herramientas y runtimes de Qualcomm (GenieX, AI Hub Workbench) que acompañan al modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; conviene verificar la vigencia de los enlaces de descarga y las versiones del SDK.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/SmolVLM2-2.2B-Instruct
- Modelo base en Hugging Face: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- GGUF q8_0 (ggml-org): https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/resolve/main/SmolVLM2-2.2B-Instruct-Q8_0.gguf
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/smolvlm2_2_2b_instruct
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/smolvlm2_2_2b_instruct
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Artículo arXiv referenciado en las etiquetas: arxiv:2504.05299 (https://arxiv.org/abs/2504.05299)
