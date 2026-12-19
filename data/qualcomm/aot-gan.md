# qualcomm/AOT-GAN

## Resumen

AOT-GAN es un modelo de *inpainting* de imágenes que elimina y reconstruye regiones de una imagen de entrada. El modelo original procede del repositorio de investigación del grupo ResearchMM (arXiv:2104.01431), y esta ficha corresponde a la versión publicada por Qualcomm en su catálogo Qualcomm AI Hub Models, preexportada y optimizada para ejecutarse en dispositivos con aceleradores Qualcomm (Snapdragon, Dragonwing y QCS).

La relevancia de esta publicación no está en la arquitectura en sí, sino en el empaquetado: Qualcomm distribuye pesos y binarios compilados en ONNX, QNN_DLC y TFLITE, todos en precisión float, listos para desplegar en NPU. El modelo tiene 15,2 millones de parámetros y un checkpoint de 58 MB en float, con resolución de entrada fija de 512x512. El checkpoint publicado se entrenó sobre CelebAHQ, por lo que su dominio natural son rostros humanos.

Al tratarse de una exportación de inferencia y no de un modelo de lenguaje, no dispone de contexto, tokenizador ni capacidades multilingües; su única tarea es la edición de imagen a imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN para inpainting (AOT-GAN, *Aggregated Contextual Transformations*) |
| Parametros totales | 15,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | float (ONNX, QNN_DLC y TFLITE); no se publican variantes cuantizadas |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repositorio), ONNX, QNN_DLC, TFLITE |
| Resolucion de entrada | 512x512 |
| Checkpoint | CelebAHQ |
| Tamano del repositorio | 5,4 GB |
| Pipeline | image-to-image |
| Libreria | pytorch |

## Arquitectura y entrenamiento

AOT-GAN es una red generativa adversarial diseñada específicamente para *inpainting* de imágenes. Su innovación principal es el módulo de agregación de contexto (*Aggregated Contextual Transformations*), que combina múltiples ramas de convolución dilatada para capturar información de contexto a distintas escalas, algo crítico cuando el hueco a rellenar es grande y la red debe inferir estructura global a partir de los bordes disponibles. El entrenamiento adversarial se complementa con una pérdida de reconstrucción perceptual que favorece texturas coherentes en la región generada.

La model card no detalla el número de tokens de entrenamiento (no aplica), la composición del dataset ni si hubo etapas de ajuste fino adicionales. Sí indica que el checkpoint exportado es el de CelebAHQ, un conjunto de rostros de celebridades, lo que implica que el modelo está especializado en caras y no en escenas generales. Qualcomm no aporta información sobre el proceso de compilación más allá de las versiones de SDK (QAIRT 2.51, ONNX Runtime 1.30.0) y de que la inferencia se ejecuta en la NPU.

## Capacidades

- *Inpainting* de imágenes: elimina el contenido de una región enmascarada y genera una reconstrucción coherente con el resto de la imagen.
- Resolución fija de 512x512 píxeles en la entrada.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Elite, X Elite, X2 Elite, 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8295P, SA8650P).
- Exportación a tres runtimes: ONNX, QNN_DLC y TFLITE.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, *tool calling*, agentes ni capacidades multilingües.
- No dispone de modo *thinking* ni de procesamiento de audio.

## Casos de uso

- Eliminación de objetos en aplicaciones móviles de edición fotográfica: el modelo recibe la imagen y una máscara de la zona a borrar y devuelve la imagen rellena en decenas de milisegundos sobre NPU, lo que permite una experiencia interactiva en el propio dispositivo sin enviar la foto a la nube.
- Retoque de retratos en apps de cámara: al estar entrenado sobre CelebAHQ, es adecuado para borrar imperfecciones, objetos que tapan el rostro o elementos de fondo en retratos de 512x512.
- Restauración de fotos antiguas o dañadas: la máscara cubre las zonas con rasguños o manchas y el modelo reconstruye la textura subyacente.
- Eliminación de marcas de agua o logotipos en imágenes propias: útil en flujos de publicación donde se necesita limpiar una imagen antes de distribuirla.
- Preprocesado en pipelines de visión por computador: borrar personas u objetos no deseados antes de pasar la imagen a un detector o clasificador, reduciendo falsos positivos.
- Edición en dispositivos de automoción o IoT con chipsets Dragonwing y QCS: el modelo se ejecuta en NPU con tiempos de 114 a 183 ms, adecuado para tareas de limpieza de imagen en cabina o en cámaras de vigilancia.
- Integración en flujos de generación de contenido: como paso intermedio para rellenar regiones tras una segmentación automática, por ejemplo en composición de escenas.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de imagen (PSNR, SSIM, FID) sobre los conjuntos de evaluación del paper original. Lo que sí publica son tiempos de inferencia y memoria pico por chipset y runtime. Se muestran los valores más relevantes:

| Runtime | Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 40,471 | 12 - 540 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 44,007 | 5 - 468 | NPU |
| ONNX | Snapdragon X2 Elite | 47,425 | 8 - 8 | NPU |
| ONNX | Snapdragon X Elite | 124,445 | 32 - 32 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 180,084 | 2 - 580 | NPU |
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 37,127 | 0 - 516 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 44,712 | 0 - 453 | NPU |
| QNN_DLC | Snapdragon X2 Elite | 45,895 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon SA8295P | 183,255 | 0 - 441 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 44,828 | 2 - 465 | NPU |
| TFLITE | Snapdragon SA8650P | 3232,104 | 3 - 36 | GPU |

En todos los casos la unidad de cómputo principal es la NPU salvo en el SA8650P con TFLITE, donde se ejecuta en GPU con un tiempo tres órdenes de magnitud mayor. El rango de memoria pico varía de forma notable entre chipsets (de 0 a 580 MB según el dispositivo y el runtime).

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: el modelo está compilado para Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8295P y SA8650P.
- Memoria pico observada: entre 0 y 580 MB según chipset y runtime; en la mayoría de configuraciones ONNX se sitúa en el rango de 400 a 580 MB.
- No se proporcionan requisitos para GPU de escritorio (A100, H100, RTX 4090); el repositorio incluye pesos PyTorch que podrían ejecutarse en GPU convencional, pero Qualcomm no publica métricas para ese escenario.
- Opciones de despliegue: Qualcomm AI Hub Workbench, librería `ai-hub-models` (v0.70.0) para exportación con configuraciones personalizadas, ONNX Runtime 1.30.0, QAIRT 2.51.
- Latencia: de 37 ms (QNN_DLC en Snapdragon 8 Elite Extreme Gen 6) a 183 ms (QNN_DLC en SA8295P) en NPU; 3232 ms en GPU con TFLITE sobre SA8650P.
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de *inpainting* (como LaMa, MAT o el AOT-GAN original de ResearchMM). La model card solo referencia el repositorio de origen del modelo, sin tabla comparativa de calidad ni de rendimiento frente a alternativas.

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| AOT-GAN (Qualcomm) | 15,2 M | 512x512 | MIT | Hugging Face + Qualcomm AI Hub |
| AOT-GAN original (ResearchMM) | no disponible en la informacion | no disponible | no disponible | GitHub |
| LaMa | no disponible | no disponible | no disponible | no disponible |
| MAT | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint publicado se entrenó sobre CelebAHQ, por lo que su rendimiento en escenas generales, paisajes o interiores no está garantizado y probablemente sea inferior al de modelos entrenados con datasets más amplios.
- La resolución de entrada está fijada en 512x512; imágenes de mayor tamaño requieren redimensionado o procesado por parches, lo que puede introducir artefactos en los bordes.
- No se publican métricas de calidad (PSNR, SSIM, FID) en la información disponible, por lo que no es posible evaluar objetivamente la fidelidad de la reconstrucción.
- Riesgo de artefactos y alucinación visual en huecos grandes: como cualquier GAN de *inpainting*, puede generar texturas plausibles pero incorrectas cuando la máscara cubre una porción extensa de la imagen.
- La licencia MIT permite uso comercial, pero el modelo original y el checkpoint CelebAHQ pueden tener restricciones adicionales derivadas del dataset de entrenamiento que no se detallan en la model card.
- El repositorio ocupa 5,4 GB pese a que el checkpoint en float es de 58 MB, debido a los múltiples artefactos preexportados y assets asociados; conviene revisar qué ficheros se descargan.
- El rendimiento depende fuertemente del chipset: la diferencia entre el modelo más rápido (37 ms) y el más lento en NPU (183 ms) es de casi 5x, y en GPU con TFLITE sobre SA8650P supera los 3 segundos.
- No hay soporte para otros idiomas ni tareas de texto; no debe confundirse con un modelo de lenguaje pese a aparecer en el catálogo de Hugging Face con pipeline `image-to-image`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/AOT-GAN
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/aotgan
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/aotgan
- Implementación original de AOT-GAN (ResearchMM): https://github.com/researchmm/AOT-GAN-for-Inpainting
- Paper (arXiv:2104.01431): https://arxiv.org/abs/2104.01431
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.70.0/aotgan-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.70.0/aotgan-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.70.0/aotgan-tflite-float.zip
