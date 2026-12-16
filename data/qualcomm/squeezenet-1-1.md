# qualcomm/SqueezeNet-1.1

## Resumen

SqueezeNet-1.1 es una red neuronal convolucional (CNN) ligera para clasificación de imágenes, publicada originalmente por Forrest Iandola et al. (arXiv:1602.07360) y empaquetada por Qualcomm en su repositorio `qualcomm/SqueezeNet-1.1` como backbone pre-exportado y optimizado para dispositivos con chipset Qualcomm (Snapdragon y Dragonwing). El modelo clasifica imágenes del dataset ImageNet y puede usarse como extractor de características o backbone en arquitecturas más complejas.

Con solo 1,24 millones de parámetros y un tamaño de checkpoint de 4,73 MB en precisión float (1,30 MB en cuantización w8a8), SqueezeNet-1.1 está diseñado para inferencia en el borde con resolución de entrada de 224x224. Qualcomm distribuye artefactos ya compilados en formatos ONNX, QNN_DLC y TFLITE, listos para ejecutarse en la NPU de chipsets móviles y de computación en el borde, con tiempos de inferencia inferiores al milisegundo según las mediciones publicadas.

Su relevancia actual radica en que permite integrar clasificación de imágenes en dispositivos con recursos muy limitados (móviles, cámaras inteligentes, IoT industrial) sin necesidad de reentrenar ni exportar manualmente el modelo, aprovechando la aceleración por NPU de la plataforma Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo SqueezeNet (bloques fire con capas squeeze y expand) |
| Parametros totales | 1,24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX (float, w8a8), QNN_DLC (float, w8a8), TFLITE (float, w8a8) |

## Arquitectura y entrenamiento

SqueezeNet-1.1 es una CNN convolucional de la familia SqueezeNet, caracterizada por el uso de módulos *fire*: una capa *squeeze* de convolución 1x1 que reduce el número de canales, seguida de dos capas *expand* (1x1 y 3x3) cuyas salidas se concatenan. La versión 1.1 introduce cambios en el diseño de los bloques iniciales respecto a la 1.0 (downsampling con stride 2 en la primera capa convolucional y ajustes en el número de filtros), manteniendo el objetivo de reducir parámetros manteniendo precisión cercana a AlexNet.

El checkpoint incluido está entrenado sobre ImageNet (etiquetas estándar de 1000 clases). No se dispone en la información proporcionada de detalles sobre el número de tokens o épocas de entrenamiento, composición exacta del dataset, ni si se aplicaron técnicas de regularización específicas o ajuste fino posterior. La implementación de referencia procede de `torchvision.models.squeezenet`, y Qualcomm realiza la exportación y compilación a formatos de runtime propietarios (QNN_DLC) y estándar (ONNX, TFLITE) mediante su librería `ai-hub-models`.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a resolución 224x224.
- Extracción de características (backbone) para modelos de visión de mayor complejidad (detección, segmentación, clasificación fine-tuned).
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, QCS8450, QCS8550, QCS6490, entre otros).
- Inferencia en precisión float y cuantizada w8a8, con tamaños de checkpoint de 4,73 MB y 1,30 MB respectivamente.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: el modelo se ejecuta en la NPU con latencias por debajo de 1 ms (0,17-0,59 ms según chipset en las mediciones publicadas), lo que permite procesar fotogramas de cámara a 30 fps o más sin penalizar la batería.
- Etiquetado automático de fotos en aplicaciones de galería: con 4,73 MB en float o 1,30 MB en w8a8, cabe en el almacenamiento de la app y clasifica las imágenes localmente sin enviar datos a la nube, preservando la privacidad.
- Backbone para modelos de visión personalizados: al ser una CNN ligera y bien soportada en torchvision, se puede fine-tunear para tareas específicas (detección de defectos, clasificación de cultivos, control de calidad) y reexportar con la librería `ai-hub-models`.
- Sistemas de visión en IoT industrial: en chipsets Dragonwing (QCS8550, IQ-8275, IQ-9075), el modelo cabe en pocos MB de memoria (rango de pico de 0-5 MB en w8a8) y permite clasificación en cámaras de bajo consumo.
- Filtrado previo en pipelines de visión: usar SqueezeNet-1.1 como primera etapa para descartar imágenes irrelevantes antes de pasar a modelos más pesados, reduciendo el coste computacional total.
- Detección de contenido en el borde en dispositivos de seguridad: clasificación rápida de imágenes capturadas por cámaras IP con chipset Qualcomm, sin necesidad de conexión a un servidor central.
- Prototipado rápido de aplicaciones Android: los artefactos TFLITE y ONNX pre-exportados permiten integrar el modelo en una app Android en minutos, usando el SDK de Qualcomm AI Hub Workbench para compilar y perfilar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por chipset, de la que se muestran algunos valores representativos:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,174 | 1-27 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,176 | 0-26 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,188 | 2-2 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,278 | 0-35 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,554 | 1-43 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 0,213 | 0-28 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,268 | 0-38 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 0,426 | 0-41 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 0,368 | 0-5 | NPU |

La tabla completa está disponible en la model card y en la página de Qualcomm AI Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo cabe en menos de 50 MB de memoria (rango de pico observado de 0 a 43 MB según chipset y precisión).
- GPU recomendadas: no requiere GPU de escritorio; está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3/Elite, Snapdragon X Elite/X2 Elite, Dragonwing QCS8550, QCS8450, QCS6490, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en cualquier dispositivo con NPU Qualcomm, incluidos móviles de gama alta de los últimos años.
- Opciones de despliegue: ONNX Runtime (1.30.0), QNN_DLC con QAIRT 2.51, TFLITE con QAIRT 2.51. También se puede exportar con la librería `ai-hub-models` de Qualcomm para configuraciones personalizadas.
- Latencia y throughput estimados: entre 0,17 ms y 0,86 ms por inferencia en NPU según chipset y precisión (datos publicados en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SqueezeNet-1.1 (Qualcomm) | 1,24 M | 224x224 | BSD-3-Clause | ONNX, QNN_DLC, TFLITE, PyTorch | Optimizado para NPU Qualcomm |
| SqueezeNet-1.0 | ~1,24 M | 224x224 | BSD-3-Clause | PyTorch (torchvision) | Versión original, sin exportaciones optimizadas |
| MobileNetV2 | ~3,4 M | 224x224 | Apache 2.0 | PyTorch, TFLite, ONNX | Más parámetros, mayor precisión típica en ImageNet |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache 2.0 | PyTorch, TFLite, ONNX | Mayor precisión, más coste computacional |

No se dispone de datos comparativos de precisión en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet, hereda los sesgos de ese dataset (representación desigual de clases, sesgos geográficos y culturales en las etiquetas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no es un modelo de texto; las etiquetas de salida están en inglés y limitadas a las 1000 clases de ImageNet.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos de los artefactos pre-exportados de Qualcomm, que pueden tener condiciones adicionales de uso del SDK.
- Caveats para producción: los artefactos QNN_DLC y TFLITE están compilados para versiones específicas de QAIRT (2.51) y ONNX Runtime (1.30.0); versiones distintas pueden requerir reexportación. El rendimiento medido depende del chipset y de la carga concurrente del dispositivo. La precisión del modelo no está documentada en la model card, por lo que conviene validar en el caso de uso concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SqueezeNet-1.1
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/squeezenet1_1
- Repositorio ai-hub-models (SqueezeNet-1.1): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/squeezenet1_1
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/squeezenet.py
- Paper SqueezeNet (arXiv:1602.07360): https://arxiv.org/abs/1602.07360
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
