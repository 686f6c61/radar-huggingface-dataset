# qualcomm/YOLOv10-Detection

## Resumen

YOLOv10-Detection es un paquete de exportación del modelo YOLOv10-N (variante nano de la familia YOLOv10 de Ultralytics) optimizado por Qualcomm para ejecutarse en la NPU de sus chipsets Snapdragon y Dragonwing. No se trata de un modelo nuevo entrenado por Qualcomm, sino de una compilación del checkpoint oficial de YOLOv10-N a formatos (ONNX y artefactos QNN/context binaries) que aprovechan el motor de inferencia neuronal de los SoC de la compañía. El modelo resuelve detección de objetos en tiempo real: predice cajas delimitadoras y clases sobre imágenes de 640x640 píxeles.

La relevancia actual radica en su rendimiento en dispositivos de borde: con solo 2,33 millones de parámetros y un tamaño de 8,95 MB en float, alcanza latencias de 2,5 a 3,3 ms por inferencia en las NPU de Snapdragon 8 Elite Gen 6 y 8 Elite Gen 5, y de 1,48 ms con cuantización w8a16 en el 8 Elite Extreme Gen 6. Esto lo hace adecuado para visión por computador embebida en móviles, cámaras inteligentes, robótica y sistemas de automoción.

El repositorio tiene un tamaño de 0,0 GB porque Qualcomm no distribuye los pesos pre-exportados por restricciones de licencia (AGPL-3.0 del código de Ultralytics); el usuario debe compilar y exportar el modelo con la librería `qai_hub_models`. Es, por tanto, una ficha de despliegue más que un checkpoint listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos (YOLOv10, Ultralytics), con atención y cabeza de detección sin NMS en la variante v10 |
| Parametros totales | 2,33 M (checkpoint YOLOv10-N) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | float (FP), w8a16, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX y artefactos compilados para QNN/NPU de Qualcomm; no se distribuyen pesos en el repo |

## Arquitectura y entrenamiento

YOLOv10 es una red neuronal convolucional de una sola etapa para detección de objetos. La innovación principal de la familia YOLOv10 (paper arXiv:2405.14458) es la eliminación de la supresión no máxima (NMS) en la inferencia mediante un entrenamiento consistente dual y una cabeza de detección *one-to-one* que produce predicciones directamente utilizables, reduciendo la latencia y simplificando el despliegue. La variante N (nano) es la más pequeña de la familia, con 2,33 M de parámetros y una entrada de 640x640.

Qualcomm no ha reentrenado el modelo: parte del checkpoint oficial de Ultralytics y lo compila con Qualcomm AI Hub Workbench para su ejecución en la NPU. Los datos de entrenamiento originales (composición del dataset, número de tokens o imágenes, uso de RLHF) no se detallan en la información proporcionada; corresponden al entrenamiento estándar de YOLOv10 sobre datasets de detección como COCO, pero este dato no está confirmado en la model card. La innovación técnica del paquete es la optimización para NPU: cuantización a w8a16 y w8a8_mixed_int16, y exportación a ONNX con ejecución en la unidad de cómputo neuronal.

## Capacidades

- Detección de objetos en imágenes: predice cajas delimitadoras y clases sobre entradas de 640x640 píxeles.
- Inferencia en tiempo real: latencias de milisegundos en NPU de Qualcomm.
- Ejecución en dispositivos de borde: móviles, portátiles Snapdragon X, plataformas Dragonwing (IoT, automoción, robótica).
- Cuantización configurable: float, w8a16 y w8a8_mixed_int16 para equilibrar precisión y memoria.
- Exportación con formas de entrada personalizadas y pesos ajustados (fine-tuning) mediante la librería `qai_hub_models`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo thinking; es exclusivamente un modelo de visión.

## Casos de uso

- Detección de objetos en aplicaciones móviles: integración en apps Android que necesitan identificar personas, vehículos o productos en la cámara en tiempo real, con latencias de 2-3 ms en Snapdragon 8 Elite que permiten procesar vídeo a 30 fps sin sobrecarga perceptible.
- Vigilancia y videovigilancia inteligente en el borde: cámaras IP con SoC Dragonwing que ejecutan detección local sin enviar vídeo a la nube, reduciendo ancho de banda y mejorando la privacidad.
- Robótica y drones: detección de obstáculos y objetos para navegación autónoma en plataformas con Snapdragon QCS8550 o IQ-9075, donde la latencia de 5-6 ms es crítica para el control en bucle cerrado.
- Automoción y ADAS: detección de peatones, vehículos y señales en sistemas empotrados con Dragonwing Q-8750, con cuantización w8a16 que reduce el consumo energético.
- Comercio minorista automatizado: reconocimiento de productos en estanterías o cestas mediante cámaras con NPU, usando el modelo fine-tuneado sobre un catálogo propio exportado con `qai_hub_models`.
- Industria y control de calidad: detección de defectos o piezas en cadenas de producción con cámaras industriales y SoC Dragonwing, donde la inferencia local elimina la dependencia de conectividad.
- Realidad aumentada: superposición de información sobre objetos detectados en la escena, aprovechando la baja latencia en Snapdragon X Elite para portátiles AR.

## Benchmarks y rendimiento

Los datos disponibles son de latencia de inferencia por dispositivo (no de precisión mAP, que no se publica en la model card). Se muestran los valores representativos:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | w8a16 | 1,48 | 2 - 196 |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a16 | 2,202 | 2 - 85 |
| Snapdragon 8 Elite Gen 6 | w8a16 | 2,64 | 2 - 188 |
| Snapdragon 8 Elite Gen 6 | float | 2,531 | 5 - 182 |
| Snapdragon 8 Elite Gen 5 For Galaxy | float | 2,903 | 0 - 183 |
| Snapdragon X Elite | float | 6,228 | 5 - 5 |
| Snapdragon 8 Gen 3 | float | 3,829 | 5 - 220 |
| Snapdragon 8 Gen 1 | float | 10,247 | 5 - 210 |
| Dragonwing QCS6490 | w8a16 | 19,784 | 5 - 10 |
| Dragonwing Q-6690 | w8a16 | 22,659 | 3 - 191 |

No se han publicado resultados de benchmarks de precisión (mAP, COCO) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU integrada. El tamaño del modelo es de 8,95 MB en float, 3,04 MB en w8a16 y 2,55 MB en w8a8, por lo que la memoria necesaria es mínima (rangos de 0 a 290 MB de pico según dispositivo y precisión).
- GPU recomendadas: no es un modelo orientado a GPU de escritorio; su destino son las NPU de Qualcomm. Puede ejecutarse en CPU/GPU genérica vía ONNX Runtime, pero sin las optimizaciones de Qualcomm.
- Cabe en cualquier dispositivo Qualcomm moderno: Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite, y plataformas Dragonwing (QCS6490, QCS8550, IQ-8275, IQ-9075, Q-6690, Q-7790, Q-8750, IQ-X7181).
- Opciones de despliegue: Qualcomm AI Hub Workbench, librería `qai_hub_models`, ONNX Runtime, y el runtime QNN de Qualcomm. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: latencias de 1,48 a 22,66 ms según chipset y precisión; en los chipsets tope de gama se superan holgadamente los 300 fps teóricos en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| YOLOv10-Detection (este) | 2,33 M (N) | 640x640 | AGPL-3.0 | Detección en NPU Qualcomm |
| YOLOv8-N (Ultralytics) | ~3,2 M | 640x640 | AGPL-3.0 | Detección general, ecosistema amplio |
| YOLOv9-T | ~2,0 M | 640x640 | GPL-3.0 | Detección con programación auxiliar |
| RT-DETR (variante pequeña) | ~20 M | 640x640 | Apache-2.0 | Detección transformer en tiempo real |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de latencia de esta ficha son específicos de la NPU de Qualcomm y no son directamente comparables con benchmarks en GPU.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere cumplir con las obligaciones de la AGPL (publicar el código fuente modificado y el que interactúe por red), lo que puede ser incompatible con productos cerrados.
- No se distribuyen pesos pre-exportados: el repositorio está vacío (0,0 GB) y el usuario debe compilar y exportar el modelo por su cuenta con `qai_hub_models`, lo que añade fricción y requiere cuenta en Qualcomm AI Hub.
- Modelo de visión sin capacidades de lenguaje: no soporta texto, tool calling ni agentes; no debe evaluarse como un LLM.
- Precisión no documentada: no se publican métricas mAP en la model card, por lo que no se puede garantizar el rendimiento de detección sin evaluarlo en el dataset objetivo.
- Sesgos: al ser un detector entrenado sobre datasets genéricos (presumiblemente COCO, no confirmado), puede heredar sesgos de clase y de representación de los datos originales; no se detallan en la información disponible.
- Riesgo de falsos positivos/negativos en dominios no representados: requiere fine-tuning para aplicaciones específicas (productos, defectos industriales, etc.).
- Dependencia de hardware Qualcomm: las ventajas de latencia solo se materializan en NPU Snapdragon/Dragonwing; en otros hardware el rendimiento será el de un YOLOv10-N estándar.
- Idiomas: no aplica, pero conviene señalar que no procesa texto ni etiquetas multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOv10-Detection
- Repositorio de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolov10_det
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de YOLOv10 en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/detect
- Paper YOLOv10: https://arxiv.org/abs/2405.14458
