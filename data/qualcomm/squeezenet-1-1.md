# qualcomm/SqueezeNet-1.1

## Resumen

SqueezeNet-1.1 es una red neuronal convolucional ligera para clasificación de imágenes, originalmente propuesta en el artículo arXiv:1602.07360 y reexportada por Qualcomm como parte de su catálogo Qualcomm AI Hub Models. El modelo clasifica imágenes del conjunto ImageNet y también puede emplearse como backbone en arquitecturas más complejas. Esta versión concreta no es un entrenamiento nuevo, sino una exportación optimizada para dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing, QCS).

La relevancia de esta ficha radica en su orientación a despliegue en el borde: con 1,24 millones de parámetros, un tamaño de 4,73 MB en float y 1,30 MB en cuantización w8a8, y una resolución de entrada de 224x224, SqueezeNet-1.1 está pensada para inferencia de latencia sub-milisegundo en NPU. Qualcomm distribuye artefactos preexportados en ONNX, QNN_DLC y TFLITE, tanto en precisión float como w8a8, lo que simplifica la integración en aplicaciones móviles y de IoT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (SqueezeNet-1.1, basada en torchvision) |
| Parametros totales | 1,24 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

SqueezeNet-1.1 es una CNN diseñada para reducir el número de parámetros manteniendo una precisión cercana a modelos más pesados. Su bloque básico es el "fire module", que combina una convolución 1x1 de compresión (squeeze) con convoluciones 1x1 y 3x3 expandidas (expand). La variante 1.1, respecto a la 1.0, reduce el tamaño de los mapas de activación en la primera capa y usa pooling con stride 2 en etapas tempranas, lo que mejora la precisión con un coste computacional similar. La implementación de referencia procede de `torchvision.models.squeezenet`.

El checkpoint incluido corresponde a pesos entrenados en ImageNet. La model card no detalla el número de tokens o épocas, la composición exacta del dataset ni si hubo técnicas de ajuste fino adicionales; esa información debe considerarse no disponible. La innovación relevante de esta exportación es la optimización para NPU de Qualcomm: los artefactos se compilan con Qualcomm AI Hub Workbench y QAIRT 2.51, y se ofrecen en precisión float y w8a8 para maximizar el rendimiento en hardware Snapdragon y Dragonwing.

## Capacidades

- Clasificación de imágenes de ImageNet en 224x224.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Ejecución en NPU de Qualcomm con latencias sub-milisegundo.
- Cuantización w8a8 para reducir huella de memoria (1,30 MB frente a 4,73 MB en float).
- Exportación a ONNX, QNN_DLC y TFLITE.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en tiempo real en móvil: con latencias de 0,17 a 0,59 ms en NPU según chipset, el modelo puede procesar fotogramas de cámara a tasas muy altas para etiquetado o filtrado previo.
- Preprocesado en pipelines de visión en el borde: usar SqueezeNet-1.1 como extractor de características rápido antes de un modelo más pesado, aprovechando su tamaño de 1,30 MB en w8a8.
- Detección de contenido en aplicaciones Android: integrado mediante TFLITE u ONNX Runtime, permite clasificar imágenes localmente sin enviar datos a la nube.
- Fine-tuning como backbone para dominios específicos: al ser una CNN ligera con licencia BSD-3-Clause, es adecuada para reentrenar sobre datasets propios en tareas de clasificación con recursos limitados.
- Clasificación en dispositivos IoT con Qualcomm Dragonwing: los artefactos QNN_DLC permiten desplegar directamente sobre QCS6490, QCS8550, IQ-8275, IQ-9075, entre otros.
- Prototipado rápido en investigación: su reducido tamaño y disponibilidad en torchvision facilitan experimentos de comparación de arquitecturas o validación de técnicas de cuantización.
- Filtrado previo en sistemas de videovigilancia: descartar fotogramas sin objetos relevantes antes de invocar modelos más costosos.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet) para esta exportación. Sí incluye una tabla de rendimiento en hardware Qualcomm. Extracto representativo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,174 | 1 - 27 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,176 | 0 - 26 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,188 | 2 - 2 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,213 | 0 - 28 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,554 | 1 - 43 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 0,426 | 0 - 41 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 0,86 | 0 - 4 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 0,368 | 0 - 5 | NPU |

No se han publicado resultados de benchmarks de precisión (por ejemplo, top-1 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en todos los casos; el modelo pesa 4,73 MB en float y 1,30 MB en w8a8, con memoria pico reportada de hasta 43 MB en el peor caso (Snapdragon 8 Gen 1).
- GPU recomendadas: no aplica en el sentido tradicional; el objetivo son NPU de Qualcomm (Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS6490, QCS8450, QCS8550, entre otros).
- Cabe en cualquier hardware consumer: al ser un modelo de ~1,2 M de parámetros, puede ejecutarse en CPU, GPU o NPU de móvil, Raspberry Pi o incluso microcontroladores con suficiente memoria.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51, TFLite, QNN_DLC; también es posible exportarlo con la librería `qai-hub-models` de Qualcomm o usar la implementación de torchvision.
- Latencia y throughput: entre 0,174 ms y 0,86 ms por inferencia en NPU según chipset y precisión (ver tabla de benchmarks). En CPU el rendimiento será sensiblemente inferior, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Despliegue en NPU Qualcomm | Notas |
|---|---|---|---|---|---|
| SqueezeNet-1.1 (esta ficha) | 1,24 M | 224x224 | BSD-3-Clause | Sí (ONNX, QNN_DLC, TFLITE) | Optimizado por Qualcomm AI Hub |
| MobileNetV2 | ~3,4 M | 224x224 | Apache 2.0 | Disponible en AI Hub Models | Mayor precisión típica, más parámetros |
| MobileNetV3-Small | ~2,5 M | 224x224 | Apache 2.0 | Disponible en AI Hub Models | Mejor eficiencia que SqueezeNet en muchas tareas |
| ShuffleNetV2 | ~2,3 M | 224x224 | BSD-3-Clause | Posible vía exportación | Alternativa ligera con buen compromiso precisión/latencia |

Los datos de precisión comparada no están disponibles en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad de artefactos.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes; no tiene capacidades de texto, razonamiento ni agentes.
- No se publican métricas de precisión en la model card, por lo que no se puede garantizar el rendimiento top-1/top-5 sin evaluarlo localmente.
- La cuantización w8a8 puede degradar ligeramente la precisión respecto a float; conviene validar en el dominio de aplicación.
- Los artefactos están optimizados para NPU de Qualcomm; fuera de ese hardware el rendimiento puede ser inferior y no se garantiza la misma latencia.
- La licencia BSD-3-Clause permite uso comercial con atribución; revisar los términos de los pesos originales de torchvision y del dataset ImageNet.
- Al ser un modelo de visión, los sesgos heredados de ImageNet (clases desequilibradas, etiquetas culturalmente sesgadas) pueden afectar a aplicaciones sensibles.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SqueezeNet-1.1
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/squeezenet1_1
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/squeezenet1_1
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/squeezenet.py
- Artículo original SqueezeNet: https://arxiv.org/abs/1602.07360
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web corporativa de Qualcomm: https://www.qualcomm.com/
