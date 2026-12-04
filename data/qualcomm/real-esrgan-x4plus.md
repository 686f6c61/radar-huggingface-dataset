# qualcomm/Real-ESRGAN-x4plus

## Resumen

Real-ESRGAN-x4plus es un modelo de superresolución de imágenes (image-to-image) que escala una imagen de entrada por un factor de 4 con una pérdida de calidad mínima. La implementación original procede del repositorio Real-ESRGAN de xinntao, y esta variante concreta ha sido publicada por Qualcomm dentro de su catálogo Qualcomm AI Hub Models, con el objetivo de ofrecer pesos pre-exportados y optimizados para ejecutarse en la NPU de dispositivos con chipsets Snapdragon y Dragonwing.

El modelo sigue la arquitectura Real-ESRGAN-x4plus, una red generativa adversarial (GAN) basada en RRDB (Residual-in-Residual Dense Block) con un generador de tipo ESRGAN y un discriminador U-Net, entrenada para restaurar y ampliar imágenes reales degradadas. Frente a la variante general-x4v3, esta versión x4plus es más grande y de mayor calidad. Cuenta con 16,7 millones de parámetros y un tamaño de checkpoint de 63,9 MB en float, lo que lo hace muy ligero para despliegue en dispositivos móviles y de borde.

La relevancia actual de esta ficha radica en que no es un modelo de lenguaje, sino un modelo de visión orientado a producción en hardware Qualcomm: se distribuye en formatos ONNX, QNN_DLC y TFLITE, en precisión float y cuantización w8a8, con latencias medidas en NPU que van desde los 8,6 ms hasta los 127 ms según el chipset. Está pensado para integrarse en aplicaciones Android y en pipelines de Qualcomm AI Hub Workbench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN de superresolución (generador RRDB tipo ESRGAN, discriminador U-Net) |
| Parametros totales | 16,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Resolución de entrada | 128x128 (factor de escala x4) |
| Tipos de cuantizacion | float y w8a8 |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (float y w8a8); checkpoint PyTorch |
| Tamano del modelo | 63,9 MB (float), 16,7 MB (w8a8) |
| Tamano del repo | 6,9 GB |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo es una red generativa adversarial para superresolución. El generador emplea bloques residuales en residual (RRDB) propios de ESRGAN, y el discriminador es una U-Net que guía el entrenamiento adversarial. La variante x4plus es la versión grande del modelo Real-ESRGAN, diseñada para restaurar imágenes del mundo real con degradaciones complejas (ruido, desenfoque, compresión JPEG) además de ampliar por 4. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

La innovación relevante en esta publicación no está en la arquitectura, sino en la optimización para hardware Qualcomm: Qualcomm AI Hub Models compila, perfila y evalúa el modelo con Qualcomm AI Hub Workbench, generando artefactos pre-exportados para ONNX, QNN_DLC y TFLITE, en precisión float y cuantización w8a8. Esto permite ejecutar la inferencia en la NPU de los chipsets Snapdragon y Dragonwing con latencias de decenas de milisegundos, algo crítico para aplicaciones móviles en tiempo real.

## Capacidades

- Superresolución de imágenes con factor de escala x4 (entrada 128x128, salida 512x512).
- Restauración de imágenes degradadas del mundo real: reducción de ruido, corrección de desenfoque y artefactos de compresión.
- Mejora de calidad de imágenes de baja resolución en flujos image-to-image.
- Ejecución en NPU de dispositivos Qualcomm con soporte para cuantización w8a8.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada y dispositivos objetivo) mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo exclusivamente de visión.

## Casos de uso

- Mejora de fotos en aplicaciones móviles Android: el modelo puede ampliar capturas de baja resolución directamente en la NPU del dispositivo, con latencias de 8,6 a 38 ms en chipsets Snapdragon de gama alta, sin enviar datos a la nube.
- Restauración de imágenes antiguas o dañadas: al estar entrenado para degradaciones reales, corrige ruido y artefactos de compresión en fotografías escaneadas o comprimidas.
- Preprocesado en pipelines de visión por computador: ampliar imágenes de entrada de 128x128 a 512x512 antes de tareas de detección o segmentación que requieren mayor resolución.
- Mejora de miniaturas y previsualizaciones en galerías: generar versiones de alta calidad bajo demanda en el propio dispositivo, reduciendo el consumo de ancho de banda.
- Procesamiento de imágenes satelitales o médicas de bajo coste: aumentar la resolución de capturas de sensores con limitaciones físicas antes de su análisis.
- Integración en aplicaciones de edición fotográfica: ofrecer una función de "mejorar calidad" con inferencia local en dispositivos Qualcomm, sin depender de servicios externos.
- Despliegue en dispositivos de borde (Dragonwing IQ-8275, QCS8550, QCS8450): superresolución en cámaras industriales o IoT con latencias de 65 a 127 ms por fotograma.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de imagen (PSNR, SSIM, LPIPS) en la información disponible. Sí se incluyen métricas de latencia y memoria por chipset, que se resumen a continuación para una selección representativa:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 22,436 | 7 - 331 |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 24,745 | 1 - 337 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 25,693 | 5 - 339 |
| Snapdragon X2 Elite | ONNX | float | 35,02 | 8 - 8 |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 38,063 | 10 - 336 |
| Snapdragon 8 Gen 3 | ONNX | float | 49,905 | 0 - 718 |
| Snapdragon X Elite | ONNX | float | 65,251 | 38 - 38 |
| Snapdragon 8 Gen 1 | ONNX | float | 116,883 | 3 - 720 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 8,629 | 2 - 465 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 12,354 | 6 - 462 |
| Snapdragon X2 Elite | ONNX | w8a8 | 9,593 | 3 - 3 |
| Snapdragon X Elite | ONNX | w8a8 | 23,542 | 21 - 21 |
| Snapdragon 8 Gen 3 | ONNX | w8a8 | 15,407 | 2 - 727 |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 37,783 | 2 - 741 |

La cuantización w8a8 reduce la latencia aproximadamente a un tercio respecto a float en los chipsets medidos, con un incremento moderado de memoria pico en algunos casos.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo es de 63,9 MB en float y 16,7 MB en w8a8, por lo que cabe holgadamente en memoria de dispositivos móviles.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. En servidor podría ejecutarse en GPU convencional vía ONNX Runtime, pero no hay métricas publicadas para ese escenario.
- Cabe en hardware de consumo: sí, en cualquier dispositivo con chipset Snapdragon o Dragonwing soportado; también en GPU de consumo mediante ONNX Runtime (sin datos de rendimiento disponibles).
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada con la librería Qualcomm AI Hub Models.
- Latencia y throughput: 8,6 a 127 ms por inferencia de 128x128 según chipset y precisión; en w8a8 los chipsets de gama alta bajan de 10 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Enfoque |
|---|---|---|---|---|
| Real-ESRGAN-x4plus (este) | 16,7 M | x4 | BSD-3-Clause | Superresolución general, optimizado para NPU Qualcomm |
| Real-ESRGAN-general-x4v3 | No disponible | x4 | BSD-3-Clause | Versión más pequeña y ligera de Real-ESRGAN |
| ESRGAN (original) | No disponible | x4 | Licencia del proyecto original | Base arquitectónica de Real-ESRGAN |

No se dispone en la información proporcionada de datos comparativos de calidad (PSNR/SSIM) frente a estas alternativas, ni de otros modelos de superresolución como SwinIR o HAT.

## Limitaciones y advertencias

- Modelo especializado en superresolución: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La entrada está fijada a 128x128 en la configuración por defecto; imágenes mayores requieren procesamiento por parches o exportación con formas personalizadas.
- La cuantización w8a8 puede introducir una ligera pérdida de calidad de imagen frente a float; no se han publicado métricas de esa degradación.
- Las latencias publicadas corresponden a la NPU de chipsets Qualcomm concretos; el rendimiento en otros hardware no está documentado.
- Riesgo de artefactos o alucinación visual en imágenes con degradaciones extremas o contenido fuera de la distribución de entrenamiento.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar los términos del proyecto original Real-ESRGAN para los pesos base.
- El repositorio ocupa 6,9 GB, aunque los artefactos desplegables son mucho más pequeños (16,7 a 63,9 MB).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Real-ESRGAN-x4plus
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/real_esrgan_x4plus
- Repositorio GitHub Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/real_esrgan_x4plus
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper Real-ESRGAN (arXiv:2107.10833): https://arxiv.org/abs/2107.10833
- Sitio de Qualcomm: https://www.qualcomm.com/
