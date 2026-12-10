# qualcomm/Yolo-v3

## Resumen

Yolo-v3 (identificado en Hugging Face como `qualcomm/Yolo-v3`) es una exportación optimizada del detector de objetos YOLOv3, concretamente el checkpoint YoloV3 Tiny, preparada por Qualcomm para ejecutarse sobre la NPU de sus chipsets Snapdragon y Dragonwing. No es un modelo entrenado por Qualcomm, sino una conversión del modelo original de la familia YOLO (paper arXiv:1804.02767, implementación de Ultralytics) a formatos compilables para el runtime de Qualcomm (ONNX y QNN_DLC), de modo que la inferencia se acelere en hardware móvil y embebido.

El modelo resuelve detección de objetos en tiempo real: dada una imagen de 416x416 píxeles, devuelve cajas delimitadoras y clases de objetos. Con 11,5 millones de parámetros y un tamaño de 43,9 MB en float (16,9 MB en cuantización w8a16), está pensado para escenarios con restricciones severas de cómputo y energía, como visión embebida en teléfonos, cámaras inteligentes o dispositivos IoT.

Su relevancia actual radica en que demuestra latencias de inferencia del orden de 1 a 4 ms por imagen en las NPU de gama alta de Qualcomm (Snapdragon 8 Elite, X Elite, Dragonwing), lo que lo hace útil como componente de detección en pipelines de visión de bajo consumo. La licencia AGPL-3.0 y las restricciones de distribución de Qualcomm condicionan su uso en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv3 Tiny (detector de objetos de una etapa, red convolucional) |
| Parametros totales | 11,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 416x416 píxeles) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX y QNN_DLC (compilado para NPU Qualcomm); no se distribuyen pesos preexportados |
| Resolucion de entrada | 416x416 (416p) |
| Tamano del modelo | 43,9 MB (float), 16,9 MB (w8a16) |
| Pipeline | object-detection |
| Unidad de computo | NPU Qualcomm |

## Arquitectura y entrenamiento

YOLOv3 Tiny es un detector de objetos de una sola etapa basado en una red convolucional ligera con dos salidas de predicción a distintas escalas. El modelo original YOLOv3 se describe en el paper arXiv:1804.02767; la implementación de referencia que usa Qualcomm es la de Ultralytics (rama v8). La variante Tiny reduce drásticamente el número de capas y canales frente al YOLOv3 completo, lo que explica sus 11,5 M de parámetros.

Qualcomm no entrena el modelo ni publica detalles sobre el dataset de entrenamiento original (COCO u otro), el número de tokens (no aplica) ni procesos de alineación como RLHF o DPO (no aplica a un detector). La aportación de este repositorio es la compilación y perfilado del modelo para el Qualcomm AI Hub Workbench: exportación a ONNX y a QNN_DLC, cuantización w8a16 y medición de latencia y memoria pico en distintos chipsets. Por restricciones de licencia, Qualcomm no distribuye los artefactos preexportados; el usuario debe compilarlos con la librería `ai-hub-models`.

## Capacidades

- Detección de objetos en imágenes: predice cajas delimitadoras y clases sobre entradas de 416x416 píxeles.
- Inferencia en tiempo real sobre NPU de Qualcomm, con latencias de milisegundos.
- Ejecución en dispositivos móviles y embebidos (smartphones, portátiles Snapdragon, plataformas Dragonwing/IoT).
- Dos precisiones soportadas: float y w8a16, con distinto equilibrio entre velocidad y memoria.
- Dos runtimes: ONNX y QNN_DLC, ambos ejecutados en NPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, visión generativa ni audio.
- No tiene capacidades multilingües (no procesa lenguaje).

## Casos de uso

- Detección de objetos en aplicaciones Android: integrar el modelo compilado con QNN en una app móvil para localizar personas, vehículos o animales en la cámara en tiempo real, aprovechando latencias de 1 a 4 ms en Snapdragon 8 Elite.
- Visión embebida en IoT industrial: usar plataformas Dragonwing (QCS8550, IQ-8275) para inspección visual en línea de producción, donde el bajo consumo de la NPU permite ejecución continua.
- Preprocesado en pipelines de videovigilancia: filtrar fotogramas con detecciones antes de enviarlos a un modelo mayor en la nube, reduciendo ancho de banda y coste.
- Robótica y drones: detección de obstáculos o seguimiento de objetos a bordo con presupuesto energético limitado, gracias al tamaño de 16,9 MB en w8a16.
- Automoción y cámaras inteligentes: detección de peatones o señales en dispositivos de borde con chipset Qualcomm, sin depender de conectividad.
- Prototipado y benchmarking de hardware: usar el modelo como carga de referencia para medir el rendimiento de la NPU en distintos chipsets con el AI Hub Workbench antes de desplegar modelos propios.
- Análisis de imágenes en portátiles Snapdragon X Elite: detección local en aplicaciones de escritorio con aceleración NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, etc.) en la información disponible. Sí se publican latencias de inferencia y memoria pico por chipset. Extracto representativo:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | w8a16 | 0,88 | 2 - 168 |
| Snapdragon 8 Elite Gen 6 | ONNX | w8a16 | 1,057 | 2 - 162 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 1,396 | 2 - 63 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a16 | 1,859 | 1 - 60 |
| Snapdragon X Elite | ONNX | w8a16 | 3,795 | 5 - 5 |
| Snapdragon 8 Gen 3 | ONNX | w8a16 | 2,527 | 0 - 90 |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 4,394 | 1 - 93 |
| Dragonwing QCS6490 | ONNX | w8a16 | 13,19 | 2 - 10 |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 1,663 | 5 - 150 |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 2,584 | 0 - 141 |
| Snapdragon X Elite | ONNX | float | 4,064 | 20 - 20 |
| Snapdragon 8 Gen 1 | ONNX | float | 9,755 | 5 - 188 |

En QNN_DLC las latencias son similares (por ejemplo, 1,706 ms en Snapdragon 8 Elite Gen 5 For Galaxy en float y 3,767 ms en X Elite). La cuantización w8a16 reduce la latencia entre un 20 y un 50 % según el chipset y disminuye la memoria pico de forma notable.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Yolo-v3 (este, Tiny) | 11,5 M | 416x416 | AGPL-3.0 | Deteccion optimizada para NPU Qualcomm |
| YOLOv8n (Ultralytics) | ~3,2 M | 640x640 | AGPL-3.0 | Detector ligero de referencia, sin optimizacion especifica de hardware |
| YOLOv5n (Ultralytics) | ~1,9 M | 640x640 | AGPL-3.0 | Detector ligero previo, ampliamente desplegado en edge |
| SSD MobileNetV2 | ~3,5 M | 300x300 | Apache-2.0 | Detector clasico para movil, sin aceleracion NPU Qualcomm especifica |

No se dispone de datos de precisión (mAP) en la informacion proporcionada para comparar rendimiento de deteccion entre estos modelos.

## Limitaciones y advertencias

- La variante Tiny de YOLOv3 tiene menor precisión que el YOLOv3 completo y que detectores más modernos; puede fallar en objetos pequeños, ocluidos o poco representados.
- Sesgos del dataset de entrenamiento original (probablemente COCO): clases limitadas y desequilibrio hacia categorías frecuentes; no disponible confirmación en la información.
- Riesgo de falsos positivos y negativos en condiciones de iluminación adversa, baja resolución o dominios distintos al de entrenamiento.
- Licencia AGPL-3.0: el uso comercial en productos distribuidos exige cumplir obligaciones de código abierto, lo que puede ser incompatible con productos propietarios.
- Qualcomm no distribuye los artefactos preexportados por restricciones de licencia; es necesario compilarlos con la librería `ai-hub-models` y aceptar sus condiciones.
- El modelo está optimizado exclusivamente para hardware Qualcomm; en GPU/CPU de otros fabricantes no se aprovecha la aceleración NPU.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- La fecha de actualización del repositorio (2026) y el bajo número de descargas (13) sugieren un uso limitado; conviene validar el rendimiento en el chipset objetivo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-v3
- Repositorio AI Hub Models (Yolo-v3): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolov3
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia Ultralytics YOLOv3: https://github.com/ultralytics/yolov3/tree/v8
- Paper YOLOv3: https://arxiv.org/abs/1804.02767
- Qualcomm (empresa): https://www.qualcomm.com/
