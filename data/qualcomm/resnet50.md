# qualcomm/ResNet50

## Resumen

ResNet50 es una red neuronal convolucional (CNN) de 50 capas publicada originalmente en el artículo "Deep Residual Learning for Image Recognition" (He et al., 2015) y reempaquetada por Qualcomm para su despliegue optimizado en dispositivos con chipsets Snapdragon, Dragonwing y QCS. Este repositorio de Hugging Face no contiene los pesos en formato de entrenamiento, sino artefactos preexportados (ONNX, QNN_DLC y TFLite) compilados con Qualcomm AI Hub Workbench, listos para ejecutarse en la NPU de hardware Qualcomm.

El modelo clasifica imágenes de ImageNet y también puede emplearse como backbone convolucional en tareas de visión por computador más complejas (detección, segmentación, recuperación de características). Su relevancia actual radica en que ofrece una referencia de despliegue edge con latencias inferiores a 1 ms por inferencia en precisión w8a8 sobre NPU de gama alta, con un tamaño de artefacto de 25,1 MB, lo que lo hace viable en móviles, portátiles y dispositivos IoT industriales.

Con 25,5 millones de parámetros, entrada fija de 224x224 píxeles y licencia BSD-3-Clause, es una opción de bajo coste computacional para pipelines de clasificación en el borde, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet50, 50 capas con conexiones skip) |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 (cuantización de 8 bits en pesos y activaciones) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pytorch como librería declarada) |
| Resolucion de entrada | 224x224 |
| Checkpoint | ImageNet |
| Tamano float | 97,4 MB |
| Tamano w8a8 | 25,1 MB |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

ResNet50 es una red convolucional residual formada por bloques bottleneck con conexiones de identidad que mitigan el problema de degradación en redes profundas. La implementación de referencia procede de `torchvision.models.resnet` y el checkpoint publicado corresponde a un entrenamiento estándar sobre ImageNet (1000 clases). No se documenta en la información disponible el número exacto de tokens o épocas, ni detalles de aumento de datos, regularización o esquemas de ajuste fino empleados en el checkpoint original.

La aportación de este repositorio no es arquitectónica sino de despliegue: Qualcomm reexporta el grafo a ONNX, QNN_DLC y TFLite, aplica compilación con QAIRT 2.51 y cuantización w8a8, y perfila el modelo en NPU de distintos chipsets. Se ofrecen dos vías: descargar artefactos preexportados o reexportar con la librería `ai-hub-models` usando pesos propios (por ejemplo, un checkpoint afinado), formas de entrada personalizadas o configuraciones de dispositivo y runtime distintas.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Extracción de características intermedias para usar como backbone en tareas de detección, segmentación o clasificación con cabezales personalizados.
- Inferencia en NPU de Qualcomm con latencias sub-milisegundo en precisión w8a8.
- Ejecución en múltiples runtimes: ONNX Runtime, QNN (QAIRT) y TFLite.
- Soporte de cuantización w8a8 para reducir el tamaño a 25,1 MB y acelerar la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No dispone de modo de razonamiento ni generación de texto.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: con 0,545 ms por inferencia en w8a8 sobre Snapdragon 8 Elite Gen 5, el modelo permite procesar vídeo a decenas de fotogramas por segundo sin descargar la NPU ni consumir batería de forma apreciable.
- Preprocesado en cámaras inteligentes y dispositivos IoT: clasificar escenas o eventos (presencia, tipo de objeto) localmente antes de decidir si se envía la imagen a la nube, reduciendo ancho de banda y preservando privacidad.
- Backbone para modelos de visión personalizados: congelar las capas convolucionales y entrenar un cabezal de clasificación o detección sobre un dominio concreto (por ejemplo, defectos industriales) y reexportar con `ai-hub-models`.
- Control de calidad en línea de producción: inspección visual de piezas en cadenas de montaje con hardware Dragonwing o QCS, donde la latencia de 0,9-2,6 ms permite descartar piezas defectuosas en tiempo real.
- Moderación de contenido en el borde: filtrar categorías de imagen antes de subirlas a un servicio, usando la salida de 1000 clases como señal aproximada.
- Sistemas de visión en robótica y drones: clasificación de escenas embarcada en SoC Qualcomm con presupuesto térmico y de memoria muy ajustado (25,1 MB en w8a8).
- Etiquetado automático de grandes corpus de imágenes: usar el modelo como clasificador rápido para preetiquetar datasets antes de una revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de latencia y memoria por chipset, de las que se muestra una selección:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,915 | 0-51 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,075 | 0-52 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,965 | 2-2 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,87 | 0-68 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 0,545 | 0-57 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,412 | 1-1 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 1,053 | 0-91 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 2,623 | 0-4 | NPU |
| Dragonwing Q-6690 | ONNX | w8a8 | 6,169 | 0-169 | NPU |

La cuantización w8a8 reduce aproximadamente a la mitad el tiempo de inferencia respecto a float en los chipsets de gama alta listados.

## Requisitos de hardware

- VRAM/RAM: 97,4 MB en float y 25,1 MB en w8a8 para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 169 MB según chipset y precisión.
- GPU recomendadas: no aplica en el sentido habitual; el objetivo son NPU integradas en Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8450, QCS8550 y Q-6690/Q-7790/Q-8750.
- Cabe en cualquier dispositivo con NPU Qualcomm compatible; también puede ejecutarse en CPU mediante ONNX Runtime o TFLite, aunque sin las latencias sub-milisegundo.
- Opciones de despliegue: ONNX Runtime 1.30.0, QNN (QAIRT 2.51), TFLite; exportación personalizada con la librería `ai-hub-models` v0.70.0.
- Latencia estimada: entre 0,412 ms y 6,169 ms por inferencia en NPU según chipset y precisión (ver tabla anterior).
- Throughput: no disponible de forma explícita; a partir de las latencias, en chipsets de gama alta se superan las 1.000 inferencias por segundo en w8a8.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50 (Qualcomm) | 25,5 M | 224x224 | BSD-3-Clause | CNN residual, artefactos para NPU Qualcomm | Hugging Face + AI Hub |
| ResNet50 (torchvision) | 25,5 M | 224x224 | BSD-3-Clause | CNN residual, pesos PyTorch | torchvision |
| MobileNetV3 | ~5,4 M (Large) | 224x224 | Apache-2.0 | CNN ligera para móvil | torchvision, TF |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache-2.0 | CNN con escalado compuesto | torchvision, TF |

No se dispone de datos de precisión comparada en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo puramente discriminativo y visual: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La precisión top-1/top-5 en ImageNet no está documentada en este repositorio; conviene validar el checkpoint en el dominio objetivo antes de producción.
- La cuantización w8a8 puede degradar ligeramente la precisión respecto a float; no se publican métricas de esa degradación.
- Los artefactos están optimizados para NPU Qualcomm; en otras plataformas el rendimiento será inferior y puede requerir reexportación.
- El repositorio ocupa 10,2 GB, aunque los artefactos individuales son pequeños (25-97 MB); hay que seleccionar solo el archivo necesario.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos del checkpoint ImageNet original y de torchvision.
- Sesgos: hereda los sesgos de ImageNet en cuanto a representación de clases y dominios; puede fallar en imágenes fuera de distribución.
- No apta para tareas de seguridad crítica sin validación adicional (por ejemplo, diagnóstico médico o conducción autónoma).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/ResNet50
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/resnet50
- Librería ai-hub-models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/resnet50
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/resnet.py
- Artículo original ResNet: https://arxiv.org/abs/1512.03385
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
