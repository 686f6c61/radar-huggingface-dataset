# qualcomm/EfficientNet-V2-s

## Resumen

EfficientNet-V2-s es un modelo de clasificación de imágenes y backbone de visión por computador, publicado en el repositorio de Hugging Face de Qualcomm. No es un modelo entrenado por Qualcomm, sino una exportación optimizada del EfficientNetV2-s original de Google Research (Tan y Le, 2021), tomada de la implementación de `torchvision` y empaquetada para su despliegue en dispositivos con aceleradores Qualcomm (Snapdragon, Dragonwing y plataformas QCS).

El modelo resuelve dos tareas: clasificación de imágenes del dataset ImageNet y extracción de características como backbone para modelos de visión más complejos. Su relevancia actual reside en que Qualcomm distribuye artefactos precompilados (ONNX, QNN_DLC y TFLite) con cuantización w8a16 y float, listos para ejecutarse en la NPU de chips móviles y de borde, con tiempos de inferencia por debajo de los 3 ms en los SoC más recientes.

Con 21,4 millones de parámetros, entrada de 384x384 píxeles y un tamaño de checkpoint de 81,7 MB en float (27,2 MB en w8a16), el modelo está pensado para inferencia en el dispositivo (on-device) con presupuesto de memoria muy reducido, no para despliegue en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-s (red convolucional con bloques Fused-MBConv y MBConv, escalado compuesto) |
| Parametros totales | 21,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |
| Resolucion de entrada | 384x384 |
| Tamano del checkpoint | 81,7 MB (float), 27,2 MB (w8a16) |
| Runtime objetivo | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo | NPU (Qualcomm Hexagon) |

## Arquitectura y entrenamiento

EfficientNetV2-s es una red neuronal convolucional que combina bloques Fused-MBConv en las primeras etapas y bloques MBConv con atención de canales (squeeze-and-excitation) en las profundas, con escalado compuesto de profundidad, anchura y resolución. La variante `s` es la más pequeña de la familia EfficientNetV2 y está diseñada para maximizar la eficiencia de entrenamiento e inferencia frente a EfficientNetV1.

El checkpoint incluido corresponde al preentrenamiento en ImageNet-1k publicado en `torchvision`. Qualcomm no ha realizado un reentrenamiento propio; su aportación es la exportación, compilación y perfilado del modelo mediante Qualcomm AI Hub Workbench para NPUs de sus plataformas. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens o imágenes vistas, la composición del dataset ni si hubo técnicas de regularización como progressive learning (aunque el paper original de EfficientNetV2 sí las describe).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet.
- Extracción de características como backbone para tareas de visión (detección, segmentación, clasificación fine-tuned).
- Inferencia en dispositivo (on-device) sobre NPU de chips Qualcomm, con latencias de milisegundos.
- Ejecución en tres runtimes distintos: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- Soporte de cuantización w8a16 para reducir el tamaño del modelo y acelerar la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificación de imágenes en tiempo real en smartphones: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite en torno a 2-3 ms por imagen a 384x384, lo que permite procesar vídeo a decenas de fotogramas por segundo sin cargar la CPU.
- Filtrado y moderación de contenido en el dispositivo: clasificación de imágenes subidas por el usuario antes de enviarlas a un servidor, reduciendo coste de red y mejorando la privacidad.
- Backbone para modelos de visión personalizados: se puede hacer fine-tuning del checkpoint de `torchvision` y reexportarlo con la librería `ai-hub-models` para tareas específicas (detección de defectos, clasificación médica, reconocimiento de productos).
- Aplicaciones de cámara inteligente en IoT y edge: con 27,2 MB en w8a16, cabe en dispositivos con memoria muy limitada como cámaras conectadas o sensores industriales con SoC Qualcomm.
- Preprocesado en pipelines de visión en vehículos o robótica: clasificación rápida de escenas o objetos como etapa previa a modelos más pesados.
- Prototipado y evaluación en Qualcomm AI Hub: el modelo sirve como referencia para medir el rendimiento de la NPU en distintos chipsets antes de decidir el despliegue de un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de latencia y memoria por chipset. A modo de referencia, los datos de rendimiento proporcionados son:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,976 | 0 - 84 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,247 | 2 - 201 | NPU |
| ONNX | float | Snapdragon X2 Elite | 2,951 | 2 - 2 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 11,218 | 0 - 196 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 1,985 | 1 - 167 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 Mobile | 6,798 | 1 - 218 | NPU |
| ONNX | w8a16 | Dragonwing QCS6490 | 16,826 | 1 - 6 | NPU |
| ONNX | w8a16 | Dragonwing IQ-8275 | 4,914 | 1 - 7 | NPU |

La cuantización w8a16 reduce el tiempo de inferencia entre un 10 % y un 40 % según el chipset, a costa de una posible pérdida de precisión no cuantificada en la documentación disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 81,7 MB en float y 27,2 MB en w8a16 para los pesos; la memoria pico medida varía entre 2 MB y 218 MB según el chipset y la precisión.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en GPU consumer: sí, cualquier GPU con más de 1 GB de VRAM puede ejecutar la versión PyTorch/ONNX en float, aunque no está optimizado para CUDA.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y PyTorch vía `torchvision`. La librería `ai-hub-models` permite reexportar con formas de entrada y pesos personalizados.
- Latencia y throughput: entre 1,98 ms y 16,8 ms por imagen según chipset y precisión; el throughput equivalente es de aproximadamente 60 a 500 imágenes por segundo en los SoC más rápidos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| EfficientNet-V2-s (Qualcomm) | 21,4 M | 384x384 | BSD-3-Clause | Optimizado para NPU Qualcomm |
| EfficientNetV2-s (torchvision) | 21,4 M | 384x384 | BSD-3-Clause | Checkpoint de referencia en PyTorch |
| MobileNetV3-Large | ~5,4 M | 224x224 | Apache-2.0 | Más ligero, menor precisión típica |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause | Referencia clásica, sin optimización para NPU |

No se dispone de datos de precisión comparada en la información proporcionada; la comparativa se limita a tamaño, licencia y orientación de despliegue.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en ImageNet-1k; su uso fuera de ese dominio requiere fine-tuning.
- No se han publicado métricas de precisión (top-1/top-5) en la documentación de Qualcomm; no se puede verificar la pérdida de precisión introducida por la cuantización w8a16.
- Los artefactos están optimizados para NPU Qualcomm; en GPU o CPU genéricas el rendimiento puede ser inferior al de la versión original de `torchvision`.
- La licencia BSD-3-Clause permite uso comercial, pero exige mantener el aviso de copyright y la cláusula de no endorsamiento.
- El tamaño del repositorio (5,9 GB) incluye múltiples artefactos exportados; no todo ese tamaño corresponde a un único checkpoint desplegable.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- La fecha de actualización del repositorio (2026-12-18) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia de los enlaces de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-V2-s
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_v2_s
- Repositorio ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/efficientnet_v2_s
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Paper EfficientNetV2 (arXiv:2104.00298): https://arxiv.org/abs/2104.00298
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
