# qualcomm/MobileNet-v3-Small

## Resumen

MobileNet-v3-Small es un modelo de clasificacion de imagenes basado en la arquitectura MobileNetV3-Small, publicado por Qualcomm en su repositorio de Hugging Face. El modelo original proviene de la implementacion de `torchvision` y esta entrenado sobre el conjunto de datos ImageNet. Qualcomm distribuye en este repositorio artefactos pre-exportados y optimizados para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing mediante el runtime QNN de Qualcomm AI Hub.

Con 2,54 millones de parametros y un tamano en precision float de 9,71 MB, el modelo esta disenado para inferencia de muy baja latencia en el borde (edge). Las mediciones publicadas por Qualcomm muestran tiempos de inferencia inferiores a 1 ms en NPU para todos los chipsets listados, lo que lo hace adecuado para tareas de vision en tiempo real en movil, automocion y dispositivos IoT.

El modelo puede utilizarse directamente como clasificador de ImageNet o como backbone convolucional para modelos mas complejos. Su licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (red neuronal convolucional) |
| Parametros totales | 2,54 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | float, w8a16_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

MobileNetV3-Small es una red neuronal convolucional disenada para eficiencia computacional en dispositivos moviles. La arquitectura emplea bloques con convoluciones separables en profundidad, mecanismos de atencion squeeze-and-excitation y funciones de activacion h-swish. El modelo fue originalmente propuesto en el articulo "Searching for MobileNetV3" (arXiv:1905.02244) y esta implementado en `torchvision.models.mobilenetv3`.

El checkpoint distribuido por Qualcomm corresponde al entrenamiento sobre ImageNet. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales. Qualcomm no entrena el modelo desde cero: toma la implementacion de referencia de `torchvision` y genera artefactos optimizados para sus runtimes (QNN, ONNX Runtime, TFLite) mediante su herramienta Qualcomm AI Hub Workbench.

## Capacidades

- Clasificacion de imagenes de 224x224 sobre las 1000 clases de ImageNet.
- Uso como backbone convolucional para modelos de vision mas complejos (deteccion, segmentacion, clasificacion fine-tuned).
- Inferencia en tiempo real con latencias inferiores a 1 ms en NPU de chipsets Qualcomm.
- Ejecucion en dispositivos moviles, automocion y IoT con runtime QNN, ONNX Runtime o TFLite.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni capacidades de vision generativa.

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: el modelo procesa una imagen de 224x224 en menos de 1 ms en NPU de Snapdragon 8 Gen 3, lo que permite clasificar fotogramas de camara a 30 fps o mas sin impactar la bateria.
- Preprocesado en pipelines de vision en el borde: como backbone ligero para tareas de deteccion o segmentacion en dispositivos IoT, donde el presupuesto de computo es minimo (9,71 MB en float).
- Filtrado y organizacion automatica de fotos en galerias locales: clasificacion de imagenes en el dispositivo sin enviar datos a la nube, con inferencia sub-milisegundo.
- Control de calidad visual en lineas de produccion: clasificacion de piezas o productos en camaras industriales con chipsets Dragonwing IQ-8275 o QCS8550.
- Clasificacion de escenas en sistemas de automocion: identificacion de tipos de escena o condiciones de entorno en vehiculos equipados con Snapdragon Ride o Dragonwing.
- Prototipado rapido de modelos de vision: punto de partida ligero para fine-tuning en tareas especificas con datasets pequenos, gracias a su reducido numero de parametros (2,54 M) y licencia permisiva.
- Aplicaciones de accesibilidad en movil: reconocimiento de objetos o escenas para asistencia visual en tiempo real en dispositivos Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5 en ImageNet) en la informacion disponible. Los unicos datos de rendimiento proporcionados son tiempos de inferencia y memoria pico en NPU para distintos chipsets Qualcomm:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,229 | 1 - 34 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,25 | 0 - 33 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,24 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 0,537 | 5 - 5 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,364 | 0 - 49 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,797 | 1 - 57 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 0,621 | 0 - 4 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 0,542 | 1 - 3 | NPU |
| QCS8450 | ONNX | float | 0,797 | 1 - 57 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 0,671 | 1 - 4 | NPU |
| Dragonwing IQ-X7181 | ONNX | float | 0,537 | 5 - 5 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,286 | 0 - 33 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,287 | 1 - 35 | NPU |

Para la precision `w8a16_mixed_int16`, los tiempos son similares (por ejemplo, 0,235 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile y 0,228 ms en Snapdragon X2 Elite).

## Requisitos de hardware

- VRAM estimada para inferencia: 9,71 MB en float (pesos) mas activaciones; la memoria pico medida en NPU oscila entre 0 y 57 MB segun el chipset.
- GPU recomendadas: no aplica para GPU de escritorio; el modelo esta optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cabe en cualquier dispositivo movil o embebido con NPU Qualcomm; tambien puede ejecutarse en CPU mediante ONNX Runtime o TFLite, aunque no se proporcionan metricas de latencia en CPU.
- Opciones de despliegue: Qualcomm AI Hub Models (Python), Qualcomm AI Hub Workbench, ONNX Runtime (1.28.0 / 1.30.0), QAIRT 2.51, TFLite.
- Latencia: inferior a 1 ms en NPU en todos los chipsets medidos (rango 0,229 - 0,797 ms en float). No se proporciona throughput explicito, pero a 0,25 ms por inferencia el limite teorico es de aproximadamente 4000 imagenes por segundo en un solo NPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de precision para comparar directamente con alternativas como MobileNetV3-Large, EfficientNet-Lite o MobileNetV2. La siguiente tabla compara solo caracteristicas estructurales conocidas:

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileNet-v3-Small (Qualcomm) | 2,54 M | 224x224 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| MobileNetV3-Small (torchvision) | 2,54 M | 224x224 | BSD-3-Clause | torchvision |
| MobileNetV3-Large (torchvision) | 5,48 M | 224x224 | BSD-3-Clause | torchvision |
| EfficientNet-Lite | no disponible en la informacion | 224x224 | Apache 2.0 | TensorFlow Hub |

No se han proporcionado resultados de precision (top-1/top-5) para ninguno de estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, audio ni secuencias; no dispone de contexto linguistico ni capacidades de generacion.
- Entrenado sobre ImageNet (1000 clases): su rendimiento fuera de ese dominio requiere fine-tuning.
- Riesgo de alucinacion en clasificacion: como cualquier clasificador, puede asignar clases incorrectas con alta confianza en imagenes fuera de distribucion; no se proporcionan metricas de calibracion.
- Sesgos conocidos: no se documentan en la informacion proporcionada; hereda los sesgos del dataset ImageNet.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificacion y redistribucion con atribucion y sin endoso; no hay restricciones adicionales documentadas.
- Los artefactos pre-exportados estan optimizados para chipsets Qualcomm; el rendimiento en otras plataformas (CPU x86, GPU NVIDIA) no esta documentado en la informacion disponible.
- La cuantizacion `w8a16_mixed_int16` puede introducir perdida de precision no cuantificada en la informacion proporcionada.
- El modelo card no incluye detalles sobre el proceso de exportacion ni sobre posibles diferencias de precision entre los formatos ONNX, QNN_DLC y TFLITE.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileNet-v3-Small
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobilenet_v3_small
- Repositorio GitHub Qualcomm AI Hub Models (MobileNet-v3-Small): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/mobilenet_v3_small
- Implementacion de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/mobilenetv3.py
- Articulo original MobileNetV3 (arXiv): https://arxiv.org/abs/1905.02244
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
