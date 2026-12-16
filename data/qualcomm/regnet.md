# qualcomm/RegNet

## Resumen

RegNet es una red neuronal convolucional para clasificación de imágenes, publicada originalmente por Facebook AI Research (el paper arXiv:2003.13678, "Designing Network Design Spaces") y redistribuida aquí por Qualcomm como backbone optimizado para dispositivos con aceleración NPU. El modelo clasifica imágenes del dataset ImageNet a resolución 224x224 y puede emplearse como extractor de características en pipelines de visión por computador más complejos.

Esta versión concreta no es un entrenamiento nuevo, sino un paquete de artefactos ya exportados (ONNX, QNN_DLC y TFLITE, en precisión float y cuantizada w8a8) listos para desplegar sobre chipsets Snapdragon y Dragonwing de Qualcomm. Con 15,3 millones de parámetros, un tamaño de 58,3 MB en float y 15,4 MB en w8a8, está pensada para inferencia en el borde con latencias inferiores a 3 ms en NPU.

Su relevancia radica en que elimina la fricción del despliegue en hardware Qualcomm: el repositorio incluye compilación, perfilado y evaluación mediante Qualcomm AI Hub Workbench, además de la librería `ai-hub-models` para exportar con configuraciones personalizadas (pesos ajustados, formas de entrada propias o dispositivos objetivo distintos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (familia RegNet, implementación de torchvision) |
| Parametros totales | 15,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (librería), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

RegNet es una familia de redes convolucionales cuyo diseño se parametriza de forma explícita mediante un espacio de diseño (ancho, profundidad, grupos y resolución) en lugar de búsqueda arquitectónica discreta. La implementación de referencia es la de `torchvision.models.regnet`, y esta versión de Qualcomm corresponde a un checkpoint entrenado sobre ImageNet. No se dispone en la información proporcionada de detalles sobre el número de tokens o imágenes de entrenamiento, composición del dataset, ni si hubo etapas de ajuste fino adicionales.

La innovación destacable de esta publicación no está en la arquitectura, sino en el proceso de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para cada chipset, y ofrece artefactos precompilados para los runtimes ONNX Runtime (1.30.0) y QAIRT (2.51). El modelo se ejecuta en la NPU de los dispositivos compatibles, con la CPU como unidad principal en los casos en que no hay NPU disponible.

## Capacidades

- Clasificación de imágenes de ImageNet a 224x224 píxeles.
- Extracción de características como backbone para modelos de visión más complejos (detección, segmentación, clasificación de dominio específico).
- Inferencia en el borde sobre NPU de chipsets Snapdragon y Dragonwing.
- Ejecución en tres runtimes: ONNX Runtime, QNN_DLC (Qualcomm) y TFLITE.
- Cuantización w8a8 para reducir el tamaño del modelo de 58,3 MB a 15,4 MB.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo puede etiquetar fotografías capturadas por la cámara del teléfono con latencias de entre 0,7 y 3,2 ms en NPU según el chipset, lo que permite clasificación en tiempo real sin salir del dispositivo.
- Filtrado y moderación de contenido en el borde: al ejecutarse localmente con 15,4 MB en w8a8, puede prefiltrar imágenes antes de enviarlas a un servidor, reduciendo el ancho de banda y preservando la privacidad.
- Backbone para modelos de visión especializados: al ser una CNN genérica preentrenada en ImageNet, se puede reutilizar como extractor de características y ajustar con datos propios para tareas como detección de defectos industriales o reconocimiento de cultivos.
- Visión en cámaras inteligentes y dispositivos IoT: los chipsets Dragonwing (IQ-8275, IQ-9075, QCS8550, QCS8450) están orientados a IoT industrial, y el modelo ofrece inferencia sub-3 ms en esos entornos.
- Prototipado rápido de pipelines de visión: la disponibilidad de artefactos ONNX y TFLITE permite integrar el modelo en prototipos con ONNX Runtime o TensorFlow Lite sin necesidad de compilar desde cero.
- Evaluación comparativa de hardware: las métricas de tiempo de inferencia y memoria pico publicadas por chipset permiten seleccionar el SoC más adecuado para un producto antes de adquirir hardware.
- Clasificación offline en portátiles con Snapdragon X Elite o X2 Elite: el modelo se ejecuta en NPU con latencias de 1,75 ms y 0,89 ms respectivamente, habilitando aplicaciones de visión en equipos Windows on Arm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se publican métricas de inferencia por chipset en la model card. A continuación se recogen las más representativas del runtime ONNX en precisión float:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad principal |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,737 | 1 - 78 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,843 | 0 - 81 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,87 | 1 - 78 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,886 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,986 | 0 - 77 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 1,221 | 0 - 130 | NPU |
| Snapdragon X Elite | ONNX | float | 1,751 | 39 - 39 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,561 | 0 - 122 | NPU |
| Qualcomm QCS8450 | ONNX | float | 2,561 | 0 - 122 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 2,833 | 1 - 5 | NPU |

Con el runtime QNN_DLC los tiempos son ligeramente superiores (por ejemplo, 0,879 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile y 1,306 ms en Snapdragon X2 Elite), manteniendo la NPU como unidad principal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el sentido de GPU de escritorio; el modelo está orientado a NPU. En memoria del dispositivo, el rango de memoria pico observado va de 0 a 130 MB según chipset y runtime.
- GPU recomendadas: no aplica; el despliegue objetivo son chipsets Qualcomm con NPU (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, Q-8750).
- Cabe en cualquier dispositivo con al menos ~130 MB de memoria disponible para la inferencia; el modelo en sí ocupa 58,3 MB en float y 15,4 MB en w8a8.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLITE; la librería `ai-hub-models` permite exportar con configuraciones personalizadas.
- Latencia y throughput estimados: entre 0,737 y 3,175 ms por inferencia en los chipsets listados, lo que equivale a más de 300 inferencias por segundo en los casos más rápidos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Despliegue en NPU Qualcomm | Disponibilidad |
|---|---|---|---|---|---|
| RegNet (esta versión) | 15,3 M | 224x224 | BSD-3-Clause | Sí, artefactos precompilados | Hugging Face + AI Hub |
| RegNet (torchvision, referencia) | ~15,3 M (variante equivalente) | 224x224 | BSD-3-Clause | No (requiere exportación manual) | torchvision |
| MobileNetV3 (referencia) | ~5,4 M (Large) | 224x224 | Apache 2.0 | No disponible en esta búsqueda | torchvision |
| EfficientNet-B0 (referencia) | ~5,3 M | 224x224 | Apache 2.0 | No disponible en esta búsqueda | torchvision |

La ventaja diferencial de esta versión frente a las implementaciones de referencia es la disponibilidad de artefactos compilados y perfilados para NPU Qualcomm, no una mejora en precisión o tamaño.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto, audio ni secuencias; no tiene ventana de contexto ni capacidades multilingües.
- El checkpoint está entrenado sobre ImageNet, por lo que su precisión fuera de ese dominio (imágenes médicas, satelitales, industriales) requerirá ajuste fino.
- No se publican métricas de precisión (top-1/top-5) en la información disponible, lo que impide validar el rendimiento real frente a otras variantes de RegNet.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no aval; conviene revisar los términos exactos antes de redistribuir.
- Los artefactos están optimizados para chipsets Qualcomm; en GPU de escritorio o CPU genérica el rendimiento no está garantizado ni documentado.
- La cuantización w8a8 reduce el tamaño a 15,4 MB pero puede degradar la precisión respecto a float; no se documenta la caída exacta.
- El repositorio ocupa 6,3 GB, muy por encima del tamaño del modelo, debido a los múltiples artefactos y runtimes incluidos.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RegNet
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/regnet
- Repositorio `ai-hub-models` (v0.69.0, RegNet): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/regnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/regnet.py
- Paper RegNet (arXiv:2003.13678): https://arxiv.org/abs/2003.13678
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-qnn_dlc-w8a8.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-tflite-float.zip
- Descarga TFLITE w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/regnet/releases/v0.69.0/regnet-tflite-w8a8.zip
