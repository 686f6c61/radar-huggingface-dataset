# qualcomm/EfficientNet-Lite4

## Resumen

EfficientNet-Lite4 es un modelo de clasificación de imágenes basado en la arquitectura EfficientNet, en su variante "Lite" optimizada para dispositivos con recursos limitados. Qualcomm publica en este repositorio una versión del modelo pre-exportada y compilada específicamente para acelerar la inferencia en las NPU de sus chips (Snapdragon, Dragonwing y plataformas QCS), mediante el ecosistema Qualcomm AI Hub Workbench y el runtime QAIRT.

El modelo clasifica imágenes del dataset ImageNet con una resolución de entrada de 300x300 píxeles y cuenta con 13,01 millones de parámetros (51,9 MB en precisión float). También puede utilizarse como backbone para construir modelos más complejos orientados a casos de uso específicos, como detección o segmentación.

Su relevancia actual radica en que ofrece artefactos listos para desplegar (ONNX, QNN_DLC y TFLITE, en precisión float y cuantización w8a8) con métricas de latencia medidas en hardware real, lo que facilita la integración en aplicaciones móviles, de automoción o de borde sin necesidad de realizar el proceso de compilación y perfilado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite (red neuronal convolucional) |
| Parametros totales | 13,01 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 300x300 píxeles) |
| Tipos de cuantizacion | float y w8a8 (cuantización de 8 bits para pesos y activaciones) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

EfficientNet-Lite4 es una red neuronal convolucional de la familia EfficientNet, en la variante Lite desarrollada por Google que elimina operaciones no soportadas de forma eficiente en hardware móvil (como SE blocks y activaciones swish) y sustituye la convolución estándar por convoluciones depthwise separables. La implementación de referencia utilizada por Qualcomm es la de RangiLyu (EfficientNet-Lite en GitHub).

El checkpoint publicado está entrenado sobre ImageNet y se distribuye ya exportado y compilado para los runtimes de Qualcomm. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento, técnicas de regularización, ni si se aplicó ajuste fino adicional por parte de Qualcomm. El modelo se ofrece como backbone reutilizable, de modo que el usuario puede sustituir los pesos por checkpoints ajustados a su dominio mediante la librería Qualcomm AI Hub Models.

## Capacidades

- Clasificación de imágenes de ImageNet a resolución 300x300.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Inferencia acelerada en NPU de chips Qualcomm (Snapdragon, Dragonwing, QCS) con latencias inferiores a 1 ms en los chips más recientes.
- Soporte de cuantización w8a8 para reducir el consumo de memoria y mejorar la latencia.
- Exportación con configuraciones personalizadas (pesos, formas de entrada, dispositivo y runtime objetivo) mediante la librería Python de Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Elite con una latencia de 1,125 ms en float y 0,599 ms en w8a8, lo que permite clasificar fotogramas de cámara en tiempo real sin penalizar la batería.
- Backbone para modelos de visión personalizados: al ser un backbone reutilizable, se puede conectar una cabeza de clasificación o detección adaptada a un dominio concreto (por ejemplo, control de calidad industrial) y reexportar el modelo con la librería de Qualcomm AI Hub Models.
- Procesamiento en el borde (edge computing) en dispositivos Dragonwing o QCS: con latencias de 2,6 a 5,5 ms en plataformas como QCS8550 o QCS6490, el modelo es adecuado para tareas de inspección visual en cámaras industriales o de vigilancia.
- Clasificación offline en dispositivos sin conectividad: al caber en menos de 125 MB de memoria pico incluso en cuantización w8a8, puede desplegarse en equipos con recursos restringidos y sin acceso a la nube.
- Prototipado rápido con artefactos pre-exportados: los paquetes ONNX, QNN_DLC y TFLITE listos para descargar permiten validar un pipeline de clasificación en un dispositivo Qualcomm sin necesidad de compilar el modelo desde cero.
- Integración en pipelines de visión con requisitos de latencia estricta: la combinación de resolución 300x300, 13 M de parámetros y aceleración NPU lo hace apto para aplicaciones de realidad aumentada o asistencia visual donde el presupuesto de latencia por fotograma es de pocos milisegundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de latencia y memoria pico medidas en hardware Qualcomm:

| Runtime | Precision | Chipset | Latencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,984 | 1 - 59 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 1,125 | 0 - 61 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 1,162 | 1 - 59 | NPU |
| ONNX | float | Snapdragon X2 Elite | 1,416 | 1 - 1 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 1,918 | 0 - 108 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 5,316 | 1 - 106 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,599 | 0 - 76 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 0,712 | 0 - 80 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 0,612 | 0 - 0 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 1,232 | 14 - 14 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 3 Mobile | 0,874 | 0 - 117 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 Mobile | 1,759 | 0 - 124 | NPU |
| ONNX | w8a8 | Qualcomm Dragonwing QCS6490 | 5,504 | 0 - 5 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 52 MB en float (tamaño del checkpoint) y menos de la mitad en w8a8; la memoria pico medida en dispositivo oscila entre 0 y 124 MB según el chipset y la precisión.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está optimizado para NPU de chips Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en GPU de consumo: no hay datos de despliegue en GPU de consumo en la información proporcionada; por tamaño (13 M de parámetros) cabría en cualquier GPU moderna, pero no se han publicado métricas para ese escenario.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0), QAIRT 2.51, QNN_DLC, TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput estimados: latencias de 0,599 a 5,504 ms por inferencia según chipset y precisión (ver tabla de benchmarks); no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EfficientNet-Lite4 (Qualcomm) | 13,01 M | 300x300 | Apache 2.0 | Hugging Face + Qualcomm AI Hub | Artefactos ONNX/QNN_DLC/TFLITE y métricas en NPU Qualcomm |
| EfficientNet-Lite4 (referencia RangiLyu) | 13,01 M | 300x300 | No disponible en la información | GitHub | Implementación de referencia sin artefactos precompilados |
| EfficientNet-Lite0/1/2/3 | No disponible | No disponible | No disponible | No disponible | Variantes de la misma familia; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, MobileNetV3) en términos de precisión o latencia.

## Limitaciones y advertencias

- El modelo está entrenado para clasificación de ImageNet; su precisión en dominios distintos puede degradarse sin ajuste fino.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que no es posible evaluar su rendimiento predictivo frente a otras alternativas solo con estos datos.
- Las métricas de latencia y memoria corresponden exclusivamente a hardware Qualcomm; el rendimiento en GPU, CPU u otras NPU no está caracterizado.
- La cuantización w8a8 puede introducir una pérdida de precisión no cuantificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los runtimes y SDK de Qualcomm (QAIRT, QNN) que se utilizan para ejecutar los artefactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada o reciente; conviene validar la reproducibilidad de los artefactos antes de usarlos en producción.
- No dispone de capacidades lingüísticas ni multimodales más allá de la clasificación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-Lite4
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_lite4
- Repositorio Qualcomm AI Hub Models (EfficientNet-Lite4): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/efficientnet_lite4
- Implementación de referencia EfficientNet-Lite: https://github.com/RangiLyu/EfficientNet-Lite
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper EfficientNet (arXiv:1905.11946): https://arxiv.org/abs/1905.11946
- Web de Qualcomm: https://www.qualcomm.com/
