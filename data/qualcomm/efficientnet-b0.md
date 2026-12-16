# qualcomm/EfficientNet-B0

## Resumen

EfficientNet-B0 es un modelo de clasificación de imágenes basado en la arquitectura EfficientNet, publicado originalmente en 2019 y aquí redistribuido por Qualcomm en su repositorio de Hugging Face como artefacto optimizado para dispositivos con chips Snapdragon y Dragonwing. El modelo clasifica imágenes según el conjunto de datos ImageNet y también puede emplearse como backbone en arquitecturas más complejas de visión por computador.

Con 5,27 millones de parámetros y una resolución de entrada de 224x224 píxeles, el modelo ocupa 20,1 MB en precisión float y 6,99 MB en cuantización w8a16. Qualcomm proporciona versiones pre-exportadas en formatos ONNX, QNN_DLC y TFLITE, compiladas y perfiladas mediante Qualcomm AI Hub Workbench, lo que permite ejecutar la inferencia en la NPU de los citados chipsets con latencias inferiores a 3 ms.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un clasificador de imágenes ligero y muy optimizado para inferencia en el borde (edge). Es útil para desarrolladores que necesitan desplegar visión por computador en dispositivos móviles, IoT o plataformas embebidas con aceleración NPU de Qualcomm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (red convolucional con escalado compuesto) |
| Parámetros totales | 5,27 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | float, w8a16_mixed_int16 |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (también checkpoint PyTorch en torchvision) |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red neuronal convolucional que emplea el método de escalado compuesto de EfficientNet, que equilibra profundidad, anchura y resolución de la red mediante un coeficiente compuesto. La arquitectura se basa en bloques MBConv (Mobile Inverted Bottleneck Convolution) con conexiones residuales y mecanismos de atención squeeze-and-excitation. El modelo fue entrenado originalmente sobre el conjunto de datos ImageNet y la versión aquí publicada utiliza el checkpoint de ImageNet.

Qualcomm no ha entrenado el modelo desde cero ni documenta en la model card el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de imágenes). La contribución de Qualcomm consiste en la exportación, compilación y perfilado del modelo para su ejecución en la NPU de sus chipsets mediante Qualcomm AI Hub Workbench, con configuraciones de precisión float y w8a16_mixed_int16.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet.
- Uso como backbone en modelos de visión por computador más complejos (detección, segmentación, etc.).
- Inferencia acelerada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecución en formatos ONNX, QNN_DLC y TFLITE.
- Soporte de cuantización w8a16_mixed_int16 para reducir el tamaño del modelo y el consumo de memoria.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos móviles: con latencias de 0,5 a 2,7 ms en NPU según el chipset, el modelo permite clasificar fotogramas de cámara sin afectar la experiencia de usuario.
- Clasificación de productos en aplicaciones de comercio electrónico: el modelo puede etiquetar imágenes de productos en el dispositivo antes de subirlas a la nube, reduciendo el ancho de banda y la latencia.
- Filtrado y moderación de contenido visual en el borde: al ejecutarse localmente en la NPU, permite descartar o marcar imágenes antes de enviarlas a un servidor.
- Backbone para modelos de detección o segmentación personalizados: los desarrolladores pueden partir del checkpoint de ImageNet y ajustarlo con datos propios para tareas específicas.
- Clasificación de imágenes en IoT industrial: con 6,99 MB en w8a16, cabe en dispositivos con memoria limitada y permite inspección visual de piezas en la línea de producción.
- Prototipado rápido de pipelines de visión: al estar disponible en torchvision y en formatos ONNX/TFLITE, facilita la validación de ideas antes de invertir en modelos más grandes.
- Aplicaciones de realidad aumentada: la baja latencia en NPU permite clasificar el entorno y activar superposiciones de forma reactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como top-1 o top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia (tiempo de inferencia y memoria pico) por chipset y precisión. Algunos valores representativos:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,493 | 1 - 43 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,544 | 0 - 43 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,603 | 1 - 43 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,654 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,697 | 0 - 42 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,901 | 0 - 69 | NPU |
| Snapdragon X Elite | ONNX | float | 1,309 | 13 - 13 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,749 | 1 - 84 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16_mixed_int16 | 0,569 | 0 - 65 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16_mixed_int16 | 0,612 | 1 - 1 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16_mixed_int16 | 0,953 | 0 - 82 | NPU |
| Snapdragon X Elite | ONNX | w8a16_mixed_int16 | 1,495 | 6 - 6 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,1 MB en float y 6,99 MB en w8a16, más el overhead de memoria del runtime (hasta 84 MB de memoria pico observada en algunos chipsets).
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para NPU de chipsets Qualcomm Snapdragon y Dragonwing (8 Elite, X Elite, X2 Elite, 8 Gen 3, 8 Gen 1, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en cualquier GPU de consumo e incluso en CPU, dado su reducido tamaño (5,27 M de parámetros).
- Opciones de despliegue: ONNX Runtime (versiones 1.28.0 y 1.30.0), QAIRT 2.51, TFLite, y exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput estimados: entre 0,493 ms y 2,749 ms por inferencia en NPU según chipset y precisión, lo que equivale a más de 360 inferencias por segundo en los chipsets más rápidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientNet-B0 (Qualcomm) | 5,27 M | 224x224 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| EfficientNet-B1 | no disponible en la información | no disponible | BSD-3-Clause (torchvision) | torchvision |
| MobileNetV3-Small | no disponible en la información | no disponible | BSD-3-Clause (torchvision) | torchvision |
| ResNet-18 | no disponible en la información | no disponible | BSD-3-Clause (torchvision) | torchvision |

No se dispone en la información proporcionada de datos de precisión ni de rendimiento de los modelos comparables, por lo que la comparación se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador de imágenes de propósito general entrenado en ImageNet; no genera texto ni mantiene conversaciones.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede evaluar su exactitud frente a alternativas.
- El modelo está optimizado específicamente para chipsets Qualcomm; en otras plataformas se ejecutaría mediante ONNX o TFLite sin las ventajas de la NPU.
- Riesgo de sesgos heredados del conjunto ImageNet (clases desequilibradas, sesgos de representación).
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones de los artefactos derivados de Qualcomm AI Hub.
- El repositorio ocupa 2,2 GB, aunque el modelo en sí es de 20,1 MB; el tamaño se debe a los múltiples artefactos exportados.
- No se documenta en la model card el proceso de entrenamiento ni la composición del dataset, lo que limita la reproducibilidad.
- La model card no especifica idiomas ni capacidades multilingües porque no aplican a un clasificador visual.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-B0
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_b0
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/efficientnet_b0
- Implementación en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Paper EfficientNet (arXiv:1905.11946): https://arxiv.org/abs/1905.11946
- Web de Qualcomm: https://www.qualcomm.com/
- Wikipedia Qualcomm: https://en.wikipedia.org/wiki/Qualcomm
