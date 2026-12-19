# qualcomm/Yolo-X

## Resumen

Yolo-X (YOLOX) es un modelo de deteccion de objetos en tiempo real desarrollado originalmente por Megvii-BaseDetection y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con chips Snapdragon y plataformas Dragonwing. El repositorio `qualcomm/Yolo-X` contiene pesos preexportados y compilados para los runtimes ONNX, QNN_DLC y TFLite, listos para ejecutarse sobre la NPU de dispositivos Qualcomm.

El modelo resuelve la tarea de localizacion y clasificacion de objetos en imagenes con una resolucion de entrada de 640x640. La variante empaquetada corresponde a YOLOX-Small, con 8,98 millones de parametros y un tamano en coma flotante de 34,3 MB, que se reduce a 8,96 MB en cuantizacion w8a8. Su relevancia actual radica en que permite inferencia sub-10 ms en NPU de gama alta movil, lo que lo hace adecuado para aplicaciones de vision por computador en el borde con requisitos estrictos de latencia.

La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `object-detection`. El repositorio ocupa 5,3 GB e incluye multiples variantes de precision y runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de una etapa (YOLOX) |
| Parametros totales | 8,98 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y checkpoint PyTorch original) |

## Arquitectura y entrenamiento

YOLOX es un detector de objetos de una sola etapa basado en una red convolucional (CNN) con cabecera desacoplada (decoupled head) y asignacion dinamica de etiquetas (SimOTA). La variante empaquetada es YOLOX-Small, con 8,98 millones de parametros y entrada de 640x640 pixeles. El modelo predice cajas delimitadoras y clases directamente sobre la imagen de entrada.

La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO (no aplica en un modelo de vision). El repositorio de Qualcomm no describe innovaciones adicionales mas alla de la optimizacion para NPU y la exportacion a multiples runtimes. La implementacion de referencia procede del repositorio oficial de Megvii-BaseDetection.

## Capacidades

- Deteccion de objetos en imagenes con prediccion de cajas delimitadoras y clases.
- Inferencia en tiempo real con latencias de 5,46 ms a 21,6 ms segun chipset y precision (valores medidos en NPU).
- Ejecucion en NPU de dispositivos Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, entre otros).
- Exportacion a ONNX, QNN_DLC y TFLITE con precisiones float, w8a16, w8a8 y w8a8_mixed_int16.
- Soporte de configuracion personalizada mediante la libreria `qai-hub-models` (pesos ajustados, formas de entrada personalizadas, configuracion de dispositivo y runtime).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Deteccion de objetos en camaras de movil: integracion en aplicaciones Android mediante TFLite u ONNX Runtime con ejecucion en NPU, aprovechando latencias de 5-22 ms para procesamiento de video en tiempo real.
- Vigilancia y analitica de video en el borde: despliegue en dispositivos Dragonwing (IQ-8275, QCS8550, QCS8450) para contar personas u objetos en flujos de camara sin enviar video a la nube.
- Automocion y robotica embebida: deteccion de obstaculos o peatones en plataformas con Snapdragon X Elite o X2 Elite, donde la inferencia en NPU libera la CPU y reduce el consumo energetico.
- Control de calidad industrial: inspeccion visual en linea de produccion con modelos ajustados (fine-tuning) exportados mediante `qai-hub-models` con formas de entrada personalizadas.
- Realidad aumentada: seguimiento de objetos en tiempo real en gafas o visores con chipset Snapdragon, usando la variante w8a8 de 8,96 MB para minimizar el uso de memoria.
- Sistemas de conteo y aforo: procesamiento local en camaras IP con SoC Qualcomm para estimar ocupacion sin infraestructura de servidor.
- Prototipado rapido en Android: uso de los assets TFLITE preexportados para validar un pipeline de deteccion antes de optimizar con QNN_DLC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, mAP@0.5, etc.) en la informacion disponible. Si se proporcionan metricas de latencia y memoria por dispositivo:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 5,462 | 5 - 157 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 5,889 | 5 - 157 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 6,396 | 5 - 162 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 7,671 | 3 - 159 | NPU |
| ONNX | float | Snapdragon X2 Elite | 7,837 | 5 - 5 | NPU |
| ONNX | float | Snapdragon X Elite | 13,399 | 14 - 14 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 21,619 | 1 - 203 | NPU |
| ONNX | float | Dragonwing IQ-8275 | 15,181 | 5 - 9 | NPU |
| ONNX | float | Dragonwing QCS8550 (Proxy) | 13,326 | 0 - 18 | NPU |
| ONNX | float | Dragonwing IQ-9075 | 17,319 | 5 - 8 | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 13,399 | 14 - 14 | NPU |
| ONNX | float | Dragonwing Q-8750 | 7,671 | 3 - 159 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 10,762 | 6 - 209 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 8,815 | 2 - 201 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 11,197 | 2 - 2 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 14,371 | 3 - 3 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 Mobile | 15,151 | 3 - 233 | NPU |

No se dispone de datos de benchmarks de precision ni de comparativas con otros detectores en la informacion proporcionada.

## Requisitos de hardware

- VRAM/ memoria del modelo: 34,3 MB en float, 9,53 MB en w8a16 y 8,96 MB en w8a8. La memoria pico durante la inferencia oscila entre 2 MB y 233 MB segun chipset y precision.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU de Qualcomm. Puede ejecutarse en CPU/GPU generica mediante ONNX Runtime o TFLite, pero las metricas publicadas corresponden a NPU.
- Cabe en dispositivos moviles y de borde con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Opciones de despliegue: ONNX Runtime (>= 1.28.0 / 1.30.0), QAIRT 2.51 con QNN_DLC, TFLite, y la libreria `qai-hub-models` v0.70.0 para exportacion personalizada. Tambien es posible usar el checkpoint PyTorch original de Megvii.
- Latencia estimada: 5,46 ms (mejor caso, float, Snapdragon 8 Elite Extreme Gen 6) hasta 21,6 ms (float, Snapdragon 8 Gen 1). En w8a16 la latencia es ligeramente superior en algunos chipsets (8,8-15,2 ms) pero con menor huella de memoria.
- Throughput: no disponible de forma explicita; a partir de las latencias, el modelo puede superar las 100 FPS en chipsets de gama alta en float.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision en la informacion proporcionada para comparar con alternativas como YOLOv8, YOLOv11 o RT-DETR. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yolo-X (YOLOX-Small, Qualcomm) | 8,98 M | 640x640 | Apache 2.0 | ONNX, QNN_DLC, TFLITE |
| YOLOX-Small (Megvii original) | 8,98 M | 640x640 | Apache 2.0 | PyTorch |
| YOLOv8-S (Ultralytics) | no disponible en esta ficha | 640x640 | AGPL-3.0 / comercial | PyTorch, ONNX |
| RT-DETR (variante pequena) | no disponible en esta ficha | 640x640 | Apache 2.0 | PyTorch |

Las cifras de precision (mAP) de los modelos alternativos no se han verificado en la informacion disponible y no se incluyen para no inventar datos.

## Limitaciones y advertencias

- Modelo de vision sin capacidades linguisticas ni de generacion de texto; no soporta tool calling, agentes ni razonamiento multi-paso.
- No se han publicado metricas de precision (mAP) en la informacion disponible, por lo que el rendimiento en deteccion no puede validarse a partir de esta ficha.
- Las metricas de latencia y memoria corresponden exclusivamente a NPU de Qualcomm; el rendimiento en CPU o GPU generica no esta documentado.
- La cuantizacion w8a16 y w8a8 puede degradar la precision respecto a float; no se proporcionan datos de la perdida de mAP asociada.
- El modelo esta entrenado para las clases del dataset COCO (no se detalla en la informacion disponible); el rendimiento en dominios especificos requiere fine-tuning.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en objetos pequenos u ocluidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base YOLOX de Megvii debe verificarse por separado en su repositorio original.
- El repositorio ocupa 5,3 GB debido a la multiplicidad de assets; no todos los runtimes estan disponibles para todos los chipsets.
- La fecha de actualizacion del repositorio (2026-12-18) es posterior a la fecha actual; conviene verificar la integridad de los assets descargados.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-X
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/yolox
- Repositorio `qai-hub-models` (YOLOX): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolox
- Repositorio `qai-hub-models` (general): https://github.com/qualcomm/ai-hub-models
- Implementacion original YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX/
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolox/web-assets/model_demo.png
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
