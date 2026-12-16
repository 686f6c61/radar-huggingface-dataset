# qualcomm/MobileNet-v2

## Resumen

MobileNet-v2 es una red neuronal convolucional ligera para clasificación de imágenes y extracción de características, publicada en el repositorio de Hugging Face de Qualcomm. El modelo original procede del trabajo de Sandler et al. (arXiv:1801.04381) y esta implementación se basa en el port de PyTorch de tonylins. Qualcomm redistribuye checkpoints pre-exportados y optimizados para ejecutarse en sus dispositivos (Snapdragon y Dragonwing) mediante el runtime QAIRT y el ecosistema Qualcomm AI Hub.

Con 3,49 millones de parámetros y una entrada de 224x224 píxeles, el modelo ocupa 13,3 MB en precisión float y 4,39 MB en cuantización w8a16. Su relevancia actual radica en que permite clasificación de imágenes en tiempo real en el borde (edge), con tiempos de inferencia inferiores a 1 ms en NPU de chipsets Snapdragon de gama alta, lo que lo convierte en una opción práctica para aplicaciones móviles y embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (bloques residuales invertidos con expansión lineal) |
| Parametros totales | 3,49 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | float, w8a16, w8a16_mixed_int16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional diseñada para eficiencia computacional en dispositivos con recursos limitados. Su bloque principal es el "inverted residual" con expansión lineal: proyecta la entrada a una dimensión mayor con convoluciones 1x1, aplica una convolución depthwise 3x3 y proyecta de nuevo a una dimensión menor con otra convolución 1x1, sin función de activación en la proyección final para evitar pérdida de información en espacios de baja dimensión. Esta estructura reduce el número de operaciones y el consumo de memoria frente a arquitecturas más pesadas.

El checkpoint incluido corresponde a un modelo entrenado sobre ImageNet para clasificación de 1000 clases. No se detalla en la información disponible el número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión). Qualcomm no documenta un proceso de entrenamiento propio: redistribuye el modelo base y añade artefactos compilados y perfilados para sus NPU.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet.
- Extracción de características como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Inferencia en tiempo real en dispositivos móviles y embebidos con NPU Qualcomm.
- Ejecución en múltiples runtimes: ONNX Runtime, QNN_DLC (Qualcomm Neural Network) y TFLite.
- Soporte de cuantización a 8 bits (w8a8, w8a16) para reducir huella de memoria y latencia.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo puede ejecutarse en la NPU de un Snapdragon con latencias por debajo de 1 ms, lo que permite etiquetar fotos o frames de cámara en tiempo real sin enviar datos a la nube.
- Backbone para detección de objetos en el borde: al ser un extractor de características ligero (3,49 M de parámetros), se puede conectar a cabezales de detección o segmentación en pipelines de visión embebida.
- Filtrado y moderación de contenido en dispositivo: clasificación rápida de imágenes para detectar categorías no deseadas antes de subirlas a un servidor, reduciendo coste de ancho de banda y mejorando la privacidad.
- Automatización industrial con visión: inspección de piezas o clasificación de defectos en cámaras industriales conectadas a SoCs Qualcomm (QCS8450, Dragonwing IQ-8275), donde la inferencia sub-milisegundo permite procesar líneas de producción a alta cadencia.
- Preprocesado en sistemas de vigilancia o domótica: etiquetado de frames para activar eventos (presencia, tipo de objeto) en dispositivos con recursos limitados de memoria (4,39 MB en w8a16).
- Prototipado y validación de modelos de visión: uso como baseline rápido en experimentos de clasificación antes de escalar a arquitecturas mayores, gracias a su licencia Apache-2.0 y a los artefactos pre-exportados listos para desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia por dispositivo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,254 | 1 - 34 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,284 | 0 - 35 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,311 | 1 - 35 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,31 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 0,337 | 0 - 37 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,337 | 0 - 37 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,42 | 0 - 55 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 0,63 | 1 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 0,639 | 7 - 7 | NPU |
| Dragonwing IQ-X7181 | ONNX | float | 0,639 | 7 - 7 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 0,777 | 0 - 5 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 0,79 | 0 - 4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,844 | 1 - 62 | NPU |
| QCS8450 | ONNX | float | 0,844 | 1 - 62 | NPU |

La model card original incluye además filas para precisión w8a que aparecen truncadas en la información disponible, por lo que no se reproducen.

## Requisitos de hardware

- VRAM/RAM estimada: 13,3 MB en float y 4,39 MB en w8a16 para los pesos; la memoria pico medida en dispositivo oscila entre 2 y 62 MB según el chipset.
- GPU recomendadas: no es un modelo pensado para GPU de servidor; su despliegue objetivo son NPU integradas en Snapdragon 8 Gen 1/3/Elite, Snapdragon X Elite/X2 Elite y Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8450 y QCS8550.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) por su tamaño reducido, aunque no es el escenario para el que está optimizado.
- Opciones de despliegue: ONNX Runtime, Qualcomm QAIRT (QNN_DLC), TFLite; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: entre 0,254 ms y 0,844 ms por inferencia en NPU según chipset (precisión float, runtime ONNX); no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileNet-v2 (Qualcomm) | 3,49 M | 224x224 px | Apache-2.0 | Hugging Face + AI Hub |
| MobileNet-v1 | ~4,2 M | 224x224 px | Apache-2.0 | Amplia (TF, PyTorch) |
| EfficientNet-B0 | ~5,3 M | 224x224 px | Apache-2.0 | Amplia |
| ResNet-50 | ~25,6 M | 224x224 px | Apache-2.0 | Amplia |

No se dispone de datos de precisión comparada en la información proporcionada, por lo que la comparativa se limita a parámetros, entrada y licencia. MobileNet-v2 ofrece un equilibrio entre tamaño reducido y soporte nativo para NPU Qualcomm que no está documentado en las alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni tiene capacidades multilingües.
- Riesgo de sesgo heredado del dataset ImageNet (clases sesgadas hacia categorías occidentales y objetos cotidianos).
- Precisión de clasificación no documentada en la información disponible; no se debe asumir un rendimiento concreto sin validación propia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base proviene de terceros (tonylins) y del paper original; conviene revisar atribuciones.
- Los artefactos QNN_DLC y las métricas de rendimiento están ligados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.28.0 / 1.30.0); cambios de versión pueden alterar el comportamiento.
- El repositorio ocupa 1,6 GB por incluir múltiples exportaciones y runtimes; para despliegue en producción conviene descargar solo el artefacto necesario.
- No se documenta el proceso de entrenamiento ni el dataset exacto más allá de "ImageNet", lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileNet-v2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobilenet_v2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/mobilenet_v2
- Implementación PyTorch de referencia: https://github.com/tonylins/pytorch-mobilenet-v2/tree/master
- Paper MobileNetV2: https://arxiv.org/abs/1801.04381
- Web de Qualcomm: https://www.qualcomm.com/
