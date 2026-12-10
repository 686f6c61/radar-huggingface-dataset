# qualcomm/PSPNet

## Resumen

PSPNet (Pyramid Scene Parsing Network) es una red neuronal convolucional para segmentación semántica de imágenes, publicada originalmente en 2017, que se caracteriza por un módulo de *pyramid pooling* que agrega contexto global a múltiples escalas. Esta ficha describe la variante distribuida por Qualcomm en su repositorio oficial de Hugging Face, que no es un modelo nuevo sino un paquete de artefactos pre-exportados (ONNX, QNN_DLC y TFLITE) a partir del checkpoint `pspnet101_ade20k.pth`, optimizados para ejecutarse en la NPU de dispositivos con chipset Snapdragon y Dragonwing.

El modelo resuelve el problema de la segmentación semántica densa: asignar una etiqueta de clase a cada píxel de una imagen de entrada. La versión empaquetada por Qualcomm emplea un backbone ResNet-101 y está entrenada sobre el conjunto de datos ADE20K, con una resolución de entrada fija de 473x473 píxeles. El paquete incluye compilación para el runtime QAIRT 2.51 y métricas de latencia por dispositivo, lo que lo hace relevante para desarrolladores que despliegan visión por computador en el borde (edge) sin necesidad de recompilar.

La relevancia actual de este repositorio es práctica más que algorítmica: ofrece una ruta reproducible para llevar un modelo clásico de segmentación a la NPU Hexagon de Qualcomm, con latencias medidas entre 329 ms y 1370 ms según el chipset y el runtime. El tamaño del repositorio (1,5 GB) se debe a los múltiples artefactos de exportación incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con backbone ResNet-101 y módulo Pyramid Pooling (PSPNet) |
| Parámetros totales | 65,7 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Resolución de entrada | 1x3x473x473 |
| Tipos de cuantización | float (los artefactos publicados son float; la librería permite exportar con configuraciones personalizadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (checkpoint original `pspnet101_ade20k.pth`) |
| Tamaño del modelo (float) | 251 MB |
| Dataset de entrenamiento | ADE20K (según nombre del checkpoint) |
| Librería | PyTorch (exportación vía Qualcomm AI Hub Models) |

## Arquitectura y entrenamiento

PSPNet es una red convolucional totalmente (fully convolutional) que combina un extractor de características con un módulo de *pyramid pooling*. El backbone es una ResNet-101 (de ahí el nombre del checkpoint `pspnet101_ade20k.pth`), y sobre las características finales se aplica un *pyramid pooling module* con pooling global a varias escalas (típicamente 1x1, 2x2, 3x3 y 6x6) que se concatenan y se fusionan con las características originales antes de la cabeza de clasificación por píxel. Este diseño captura tanto detalles locales como contexto global, lo que mejora la coherencia de las máscaras en escenas complejas.

El checkpoint está entrenado sobre ADE20K, un dataset de escenas con anotación densa por píxel de 150 clases. No se dispone en la información proporcionada de detalles sobre el número de tokens (no aplica), la composición exacta del dataset, ni si hubo técnicas de *fine-tuning* adicionales como RLHF o DPO (no aplica a un modelo de segmentación). La innovación técnica relevante en este paquete no es arquitectónica sino de despliegue: la compilación a QNN_DLC para la NPU Hexagon de Qualcomm, con artefactos listos para QAIRT 2.51, ONNX Runtime 1.30.0 y TFLite.

## Capacidades

- Segmentación semántica densa de imágenes: asigna una clase a cada píxel de la entrada de 473x473.
- Reconocimiento de 150 clases de escena (ADE20K), incluyendo objetos, regiones y elementos de fondo.
- Captura de contexto global mediante *pyramid pooling* multi-escala.
- Ejecución optimizada en NPU de chipsets Snapdragon y Dragonwing.
- Exportación a ONNX, QNN_DLC y TFLITE.
- Personalización mediante la librería Qualcomm AI Hub Models: pesos propios, formas de entrada propias y configuración de dispositivo/runtime.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No soporta visión generativa ni *thinking mode*; es exclusivamente un modelo discriminativo de segmentación.

## Casos de uso

- Segmentación de escenas en aplicaciones móviles: el modelo puede procesar una imagen de cámara a 473x473 y devolver una máscara por píxel en la NPU, con latencias de 329 a 667 ms según el chipset (Snapdragon 8 Elite Extreme Gen 6 frente a 8 Elite Gen 6), adecuado para funciones de edición fotográfica o realidad aumentada en tiempo casi real.
- Asistencia a la conducción y automoción: el chipset SA8295P (automoción) ejecuta el modelo en 961 ms con QNN_DLC, lo que permite integrarlo en pipelines de percepción de bajo consumo para clasificación de regiones de la vía.
- Robótica y drones con Dragonwing: los chipsets IQ-8275, IQ-9075, IQ-X7181 y Q-8750 ofrecen latencias de 752 a 961 ms con QNN_DLC, útiles para navegación basada en segmentación en dispositivos embebidos.
- Preprocesado en pipelines de visión por computador: generar máscaras semánticas para tareas posteriores (detección, *tracking*, *inpainting*) en el propio dispositivo, evitando enviar imágenes a la nube.
- Segmentación de fondo para videollamadas o captura: la máscara de 150 clases permite separar persona y fondo en tiempo real en dispositivos Snapdragon de gama alta.
- Análisis de imágenes industriales o de inspección: con la opción de exportar pesos personalizados vía la librería de Qualcomm AI Hub Models, se puede hacer *fine-tuning* sobre dominios específicos y desplegar en NPU.
- Prototipado rápido en el borde: al incluir artefactos ONNX universales, se puede validar el modelo en un PC con ONNX Runtime antes de compilar para un dispositivo Qualcomm concreto.

## Benchmarks y rendimiento

Los datos disponibles son métricas de latencia y memoria por dispositivo, no métricas de calidad de segmentación (mIoU, etc.), que no se han publicado en la información proporcionada. Se muestran los resultados representativos:

| Runtime | Chipset | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 328,984 | 0 - 1181 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy | float | 347,158 | 0 - 1142 | NPU |
| QNN_DLC | Snapdragon X2 Elite | float | 345,18 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | float | 560,311 | 0 - 1124 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 372,308 | 275 - 1525 | NPU |
| ONNX | Snapdragon X2 Elite | float | 549,737 | 528 - 528 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | float | 571,265 | 134 - 1778 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | float | 1266,165 | 116 - 769 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | float | 1370,189 | 0 - 618 | NPU |
| QNN_DLC | Qualcomm SA8295P | float | 961,365 | 0 - 477 | NPU |
| QNN_DLC | Dragonwing IQ-8275 | float | 846,528 | 0 - 131 | NPU |
| QNN_DLC | Dragonwing QCS8550 (Proxy) | float | 751,281 | 0 - 2 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | float | 554,411 | 128 - 1821 | NPU |

No se han publicado resultados de benchmarks de calidad (mIoU sobre ADE20K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo pesa 251 MB en float y se ejecuta en NPU. La memoria pico reportada oscila entre 0 y 3020 MB según chipset y runtime.
- GPU recomendadas: no aplica; el objetivo son NPU de Qualcomm. Para validación en PC se puede usar ONNX Runtime sobre CPU o GPU convencional, pero no se aportan métricas.
- ¿Cabe en GPU de consumo? Sí, con 251 MB en float cualquier GPU de consumo moderna puede ejecutarlo vía ONNX Runtime, aunque el rendimiento no está medido en la información disponible.
- Opciones de despliegue: QAIRT 2.51 (QNN_DLC), ONNX Runtime 1.30.0, TFLite; exportación personalizada mediante la librería `qai_hub_models` de Qualcomm.
- Latencia: entre 329 ms (QNN_DLC, Snapdragon 8 Elite Extreme Gen 6) y 1370 ms (QNN_DLC, Snapdragon 8 Gen 1) para la resolución 473x473.
- Throughput: no disponible (no se publican imágenes por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSPNet (este) | 65,7 M | 473x473 | imagen RGB | MIT | Hugging Face (Qualcomm) |
| DeepLabV3+ | no disponible en la información | no disponible | imagen RGB | no disponible | no disponible |
| SegFormer | no disponible en la información | no disponible | imagen RGB | no disponible | no disponible |
| U-Net | no disponible en la información | no disponible | imagen RGB | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (mIoU, latencia) para estos modelos en la información proporcionada; la comparativa se limita a la existencia de alternativas clásicas de segmentación semántica.

## Limitaciones y advertencias

- Modelo de segmentación, no de lenguaje: no genera texto, no razona y no soporta instrucciones.
- Resolución de entrada fija de 473x473; imágenes de otra resolución requieren redimensionado, lo que puede degradar la precisión en objetos pequeños.
- Entrenado sobre ADE20K (150 clases de escena); el rendimiento en dominios distintos (médico, satelital, industrial) no está garantizado sin *fine-tuning*.
- No se han publicado métricas de calidad (mIoU) en la información disponible, por lo que no se puede evaluar su precisión objetiva frente a alternativas.
- Riesgo de sesgo heredado del dataset ADE20K: las clases y su distribución reflejan escenas cotidianas, con posible infrarrepresentación de ciertos contextos geográficos o culturales.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los artefactos de Qualcomm y del checkpoint original de PSPNet (publicado por sus autores originales).
- Los artefactos QNN_DLC y TFLITE están atados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0); cambios de versión pueden requerir recompilación.
- El repositorio ocupa 1,5 GB por incluir múltiples exportaciones; no es un único archivo de pesos.
- No se proporcionan garantías de soporte ni mantenimiento por parte de Qualcomm más allá de lo indicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PSPNet
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/pspnet
- Repositorio GitHub de Qualcomm AI Hub Models (PSPNet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/pspnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.68.0/pspnet-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.68.0/pspnet-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.68.0/pspnet-tflite-float.zip
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
