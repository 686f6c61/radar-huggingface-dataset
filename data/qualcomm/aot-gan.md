# qualcomm/AOT-GAN

## Resumen

AOT-GAN es un modelo de red generativa adversaria (GAN) para *inpainting* de imágenes, es decir, reconstruir o borrar partes de una imagen a partir de una máscara. La implementación original procede del repositorio researchmm/AOT-GAN-for-Inpainting y este repositorio de Hugging Face, publicado por Qualcomm, contiene los pesos pre-exportados y optimizados para ejecutarse en dispositivos Qualcomm (Snapdragon y Dragonwing) a través de Qualcomm AI Hub.

El modelo tiene 15,2 millones de parámetros y trabaja con resolución de entrada de 512x512 píxeles. El checkpoint incluido corresponde a CelebAHQ. Su relevancia ahora radica en que Qualcomm ofrece versiones compiladas en ONNX, QNN_DLC y TFLITE con tiempos de inferencia medidos en NPU de entre 37 y 183 ms según el chipset, lo que facilita el despliegue en móvil, automoción y edge computing sin necesidad de recompilar desde PyTorch.

No es un modelo de lenguaje ni un transformer generativo: es un modelo de visión por computador especializado en edición de imagen, con licencia MIT y distribución orientada a la inferencia en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN para inpainting (AOT-GAN, basada en la implementación de researchmm/AOT-GAN-for-Inpainting) |
| Parametros totales | 15,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolución de entrada 512x512) |
| Tipos de cuantizacion | float (versiones ONNX, QNN_DLC y TFLITE en precisión float) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería pytorch), ONNX, QNN_DLC, TFLITE |
| Tamaño del checkpoint (float) | 58,0 MB |
| Tamaño del repositorio | 5,4 GB |
| Resolución de entrada | 512x512 |
| Checkpoint | CelebAHQ |
| Pipeline | image-to-image |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

AOT-GAN (Aggregation of Contextual Transformers for GAN-based inpainting, según la implementación referenciada) es una arquitectura de tipo GAN diseñada específicamente para la tarea de inpainting de imágenes. El modelo recibe una imagen y una máscara que indica la región a reconstruir, y genera el contenido faltante. La implementación de referencia emplea bloques de agregación contextual y mecanismos de atención para capturar información de contexto a distintas escalas, lo que permite rellenar huecos de forma coherente con el entorno.

Los pesos distribuidos en este repositorio corresponden al checkpoint CelebAHQ. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión de este tipo). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El trabajo de Qualcomm consiste en la exportación y optimización del modelo para NPU de sus chipsets, no en el entrenamiento del modelo base.

## Capacidades

- Inpainting de imágenes: reconstrucción de regiones ocultas o enmascaradas de una imagen de entrada de 512x512 píxeles.
- Borrado de objetos: eliminación de elementos de una imagen rellenando el área con contenido coherente.
- Edición de imagen a nivel de píxel condicionada por máscara.
- Inferencia en dispositivo (on-device) sobre NPU de chipsets Qualcomm.
- Ejecución en múltiples runtimes: ONNX, QNN_DLC y TFLITE.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.
- No dispone de modo de razonamiento (*thinking mode*) ni capacidades de audio.

## Casos de uso

- Eliminación de objetos en aplicaciones móviles de retoque fotográfico: el modelo puede recibir una foto de 512x512 y una máscara dibujada por el usuario para rellenar la zona seleccionada, ejecutándose en la NPU del dispositivo en menos de 200 ms en la mayoría de chipsets Snapdragon.
- Restauración de fotografías dañadas: reconstrucción de zonas con rasguños, manchas o pérdidas de información en imágenes de 512x512, útil en aplicaciones de escaneo y digitalización.
- Edición en tiempo real en cámaras y apps de mensajería: gracias a los tiempos de inferencia medidos (40-70 ms en Snapdragon 8 Elite Gen 5/Gen 6 y X2 Elite), es viable integrar el inpainting en flujos interactivos de edición.
- Automoción y sistemas de visión en vehículo: los chipsets Dragonwing (QCS8550, SA8295P, IQ-8275, IQ-9075) permiten ejecutar el modelo en NPU para tareas de limpieza o reconstrucción de imágenes de cámaras, con latencias de 114-183 ms.
- Procesamiento en edge computing para IoT industrial: el modelo cabe en 58 MB en float, lo que permite desplegarlo en dispositivos con memoria limitada para tareas de preprocesado de imagen en fábrica o inspección.
- Integración en pipelines de edición por lotes: mediante la librería Qualcomm AI Hub Models se pueden exportar variantes con formas de entrada personalizadas o pesos ajustados, lo que permite adaptar el modelo a flujos de procesamiento de imágenes en servidor o en dispositivo.
- Aplicaciones de privacidad: borrado de datos sensibles (rostros, matrículas, texto) en imágenes antes de compartirlas, ejecutando el modelo localmente en el dispositivo sin enviar la imagen a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, FID) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia por chipset y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 44,007 | 5 - 468 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy | 69,818 | 34 - 570 | NPU |
| ONNX | Snapdragon X2 Elite | 47,425 | 8 - 8 | NPU |
| ONNX | Snapdragon X Elite | 124,445 | 32 - 32 | NPU |
| ONNX | Snapdragon 8 Gen 3 | 87,764 | 0 - 645 | NPU |
| ONNX | Snapdragon 8 Gen 1 | 180,084 | 2 - 580 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 | 40,471 | 12 - 540 | NPU |
| ONNX | Snapdragon 8 Elite Gen 6 | 53,361 | 10 - 381 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy | 44,712 | 0 - 453 | NPU |
| QNN_DLC | Snapdragon 8 Elite For Galaxy | 67,73 | 32 - 565 | NPU |
| QNN_DLC | Snapdragon X2 Elite | 45,895 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon X Elite | 120,658 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 | 85,525 | 3 - 649 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 | 181,222 | 0 - 578 | NPU |
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 | 37,127 | 0 - 516 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 | 54,347 | 0 - 365 | NPU |
| QNN_DLC | SA8295P | 183,255 | 0 - 441 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | 44,828 | 2 - 465 | NPU |
| TFLITE | Snapdragon 8 Elite For Galaxy | 67,528 | 33 - 574 | NPU |
| TFLITE | Snapdragon 8 Gen 3 | 85,94 | 3 - 677 | NPU |
| TFLITE | Snapdragon 8 Gen 1 | 181,516 | 4 - 610 | NPU |

## Requisitos de hardware

- VRAM estimada: el checkpoint en float ocupa 58,0 MB, por lo que la inferencia requiere muy poca memoria; en los chipsets medidos la memoria pico va de 0 a 677 MB según runtime y dispositivo.
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8295P). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: no hay datos específicos de ejecución en GPU consumer; el modelo puede ejecutarse en PyTorch/ONNX en cualquier GPU con memoria suficiente (58 MB de pesos), pero las métricas publicadas son solo para NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE, y exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.69.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: latencias de 37 a 183 ms por inferencia en NPU según chipset y runtime; no se proporciona throughput en imágenes por segundo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de inpainting (como LaMa, MAT o modelos de difusión para inpainting). Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parametros | Contexto/Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| AOT-GAN (Qualcomm) | 15,2 M | 512x512 | MIT | Hugging Face, ONNX/QNN_DLC/TFLITE |
| Alternativas de inpainting | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar entrenado con CelebAHQ (rostros humanos), el modelo puede presentar sesgos en la reconstrucción de rostros y escenas no representadas en ese dataset.
- Riesgo de alucinación visual: como todo modelo generativo de inpainting, puede generar contenido plausible pero incorrecto en las regiones reconstruidas; no debe usarse en contextos donde la fidelidad factual de la imagen sea crítica (por ejemplo, evidencia forense o médica).
- Limitaciones de resolución: la entrada está fijada a 512x512 píxeles; imágenes de mayor resolución requieren redimensionado o procesamiento por parches.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; sin embargo, el uso de los runtimes y SDK de Qualcomm (QAIRT, AI Hub) puede estar sujeto a sus propios términos.
- Caveats para producción: las métricas de rendimiento publicadas son exclusivamente para NPU Qualcomm; el rendimiento en CPU o GPU no está documentado. El modelo no incluye componente de texto ni soporte multilingüe. El tamaño del repositorio (5,4 GB) incluye múltiples artefactos exportados, no solo los pesos del modelo.
- Dependencia de hardware: el despliegue optimizado requiere chipsets Qualcomm compatibles y las versiones de SDK indicadas (QAIRT 2.51, ONNX Runtime 1.30.0).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/AOT-GAN
- Implementación original AOT-GAN: https://github.com/researchmm/AOT-GAN-for-Inpainting
- Librería Qualcomm AI Hub Models (AOT-GAN): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/aotgan
- Qualcomm AI Hub (modelo AOT-GAN): https://aihub.qualcomm.com/models/aotgan
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Artículo arXiv referenciado: https://arxiv.org/abs/2104.01431
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.69.0/aotgan-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.69.0/aotgan-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.69.0/aotgan-tflite-float.zip
- Web de Qualcomm: https://www.qualcomm.com/
