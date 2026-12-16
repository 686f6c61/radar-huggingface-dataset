# qualcomm/Yolo-X

## Resumen

Yolo-X es un modelo de deteccion de objetos en tiempo real basado en la arquitectura YOLOX (variante Small) que Qualcomm distribuye empaquetado y optimizado para sus propios aceleradores, en concreto la NPU de chipsets Snapdragon y Dragonwing. No es un modelo de lenguaje: es un detector de cajas delimitadoras y clases sobre imagenes de entrada de 640x640, con 8,98 millones de parametros y un peso en punto flotante de 34,3 MB, que baja a 8,96 MB en cuantizacion w8a8.

La relevancia practica del repositorio no esta en el algoritmo, que procede del proyecto open source YOLOX de Megvii, sino en el trabajo de compilacion, perfilado y cuantizacion que Qualcomm realiza con su herramienta AI Hub Workbench. El resultado son artefactos listos para desplegar (ONNX, QNN_DLC y TFLite) con latencias medidas en NPU que van de 5,5 ms a 21,6 ms segun el chipset, lo que lo hace util para vision por computador embebida en movil, automocion, IoT industrial y dispositivos de borde.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para desarrolladores que necesitan integrar deteccion de objetos en aplicaciones Android o en hardware con acelerador Qualcomm sin tener que reconstruir el pipeline de exportacion desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector de objetos de una etapa, backbone CSPNet con decodificacion anchor-free) |
| Parametros totales | 8,98 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite; el repositorio usa PyTorch como libreria de origen |
| Tamano en float | 34,3 MB |
| Tamano en w8a16 | 9,53 MB |
| Tamano en w8a8 | 8,96 MB |
| Resolucion de entrada | 640x640 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Yolo-X sigue la arquitectura YOLOX, un detector de una sola etapa que combina un backbone CSPNet con un cuello FPN y una cabeza de prediccion anchor-free con decoupled head, es decir, ramas separadas para clasificacion y regresion de cajas. La version empaquetada por Qualcomm corresponde al checkpoint YoloX Small, con 8,98 millones de parametros y entrada fija de 640x640 pixeles.

El entrenamiento original proviene del proyecto YOLOX de Megvii-BaseDetection, que emplea tecnicas como SimOTA para la asignacion dinamica de etiquetas y augmentacion Mosaic y MixUp. La informacion disponible no detalla el numero de tokens ni la composicion del dataset, ni si hubo etapas de ajuste adicionales por parte de Qualcomm; lo que si se documenta es el proceso posterior de compilacion y cuantizacion con Qualcomm AI Hub Workbench, que genera variantes en punto flotante y en precision reducida (w8a16, w8a8 y w8a8_mixed_int16) para ejecucion en NPU. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras y clases para los objetos presentes en la entrada de 640x640.
- Inferencia en tiempo real sobre NPU de Qualcomm: latencias medidas entre 5,5 ms y 21,6 ms en punto flotante segun el chipset.
- Ejecucion en movil y dispositivos de borde: artefactos preparados para Android y para chipsets Snapdragon y Dragonwing.
- Multiples runtimes y precisiones: ONNX (float, w8a16, w8a8, w8a8_mixed_int16), QNN_DLC y TFLite, lo que permite elegir el compromiso entre precision y tamano.
- Exportacion personalizada: la libreria Qualcomm AI Hub Models permite recompilar con pesos ajustados, formas de entrada propias y configuraciones de dispositivo.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Vision artificial en aplicaciones Android: integracion del artefacto TFLite u ONNX en una app movil para detectar objetos en la camara en tiempo real, aprovechando latencias de 5 a 10 ms en chipsets Snapdragon de gama alta.
- Vigilancia y analitica de video en el borde: procesamiento de flujos de camara en dispositivos con NPU Qualcomm sin enviar video a la nube, reduciendo ancho de banda y latencia.
- Robotica y drones: deteccion de obstaculos o de objetos de interes a bordo con presupuesto de potencia y memoria muy ajustado, gracias a los 8,96 MB del modelo en w8a8.
- Automocion y transporte: deteccion de peatones, vehiculos y senales en sistemas embebidos con chipset Dragonwing, donde las latencias de 13 a 17 ms permiten ciclos de inferencia compatibles con tiempo real.
- Control de calidad en fabrica: inspeccion visual de piezas en lineas de produccion con dispositivos IoT industrial equipados con QCS8550 o IQ-8275, usando la variante cuantizada para reducir huella de memoria.
- Retail y analitica de aforo: conteo y localizacion de personas u objetos en camaras de tienda o recinto, ejecutando el modelo localmente en un gateway con NPU.
- Prototipado rapido con exportacion a medida: uso de la libreria Qualcomm AI Hub Models para reentrenar o ajustar el checkpoint YoloX Small y recompilarlo con formas de entrada o precisiones distintas a las predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP u similares) en la informacion disponible. Si se documentan latencias de inferencia por chipset en punto flotante con runtime ONNX y unidad de computo NPU:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 5,462 | 5 - 157 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 5,889 | 5 - 157 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 6,396 | 5 - 162 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 7,671 | 3 - 159 |
| Snapdragon X2 Elite | ONNX | float | 7,837 | 5 - 5 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 9,082 | 2 - 177 |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 13,326 | 0 - 18 |
| Snapdragon X Elite | ONNX | float | 13,399 | 14 - 14 |
| Qualcomm Dragonwing IQ-X7181 | ONNX | float | 13,399 | 14 - 14 |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 15,181 | 5 - 9 |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 17,319 | 5 - 8 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 21,619 | 1 - 203 |
| Qualcomm QCS8450 | ONNX | float | 21,619 | 1 - 203 |

En precision w8a16 con runtime ONNX se documentan, entre otros, 8,815 ms en Snapdragon 8 Elite For Galaxy Mobile, 10,762 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile, 11,197 ms en Snapdragon X2 Elite y 14,371 ms en Snapdragon X Elite. La tabla completa de resultados por precision y chipset esta en la pagina de Qualcomm AI Hub.

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: el modelo esta compilado para la NPU de chipsets Snapdragon y Dragonwing; no se documenta ejecucion en GPU de escritorio.
- Memoria: el peso ocupa 34,3 MB en float, 9,53 MB en w8a16 y 8,96 MB en w8a8; la memoria pico medida durante la inferencia oscila entre 0 y 209 MB segun chipset y precision.
- Chipsets soportados: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550 y QCS8450.
- GPU de escritorio (A100, H100, RTX 4090): no disponible; no hay datos de despliegue en GPU convencional en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (1.28.0 y 1.30.0), Qualcomm AI Runtime (QAIRT 2.51) con QNN_DLC, y TFLite; la exportacion personalizada se realiza con la libreria Qualcomm AI Hub Models.
- Latencia: entre 5,5 ms y 21,6 ms en float y entre 8,8 ms y 14,4 ms en w8a16 para los chipsets documentados; no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Yolo-X (Qualcomm) | 8,98 M | 640x640 | Apache 2.0 | Deteccion de objetos optimizada para NPU Qualcomm |
| YOLOX Small (Megvii) | 8,94 M | 640x640 | Apache 2.0 | Deteccion de objetos generica, checkpoint original |
| YOLOv8n (Ultralytics) | 3,2 M | 640x640 | AGPL-3.0 | Deteccion de objetos de proposito general |
| YOLOv11n (Ultralytics) | 2,6 M | 640x640 | AGPL-3.0 | Deteccion de objetos de proposito general |

La diferencia principal frente a los checkpoints genericos no esta en el numero de parametros, sino en el empaquetado: Yolo-X incluye artefactos precompilados y perfilados para NPU Qualcomm, mientras que los modelos de Ultralytics usan licencia AGPL-3.0, mas restrictiva para uso comercial cerrado. No se dispone de datos de precision (mAP) para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se publican metricas de precision (mAP, recall) en la informacion disponible, por lo que no es posible evaluar la calidad de deteccion frente a otros modelos sin medirla.
- El modelo esta optimizado y perfilado exclusivamente para chipsets Qualcomm; su rendimiento fuera de esa familia de NPU no esta documentado.
- La resolucion de entrada esta fijada en 640x640 en los artefactos preexportados; otros tamanos requieren recompilar con la libreria Qualcomm AI Hub Models.
- El proceso de cuantizacion a w8a8 y w8a16 puede degradar la precision de deteccion respecto a float; no se aportan datos de esa degradacion.
- Al ser un detector de clases cerradas, no reconoce categorias fuera del conjunto de entrenamiento del checkpoint YoloX Small original.
- Riesgo de sesgo heredado del dataset de entrenamiento original de YOLOX, no documentado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto YOLOX original y de los datasets empleados en el entrenamiento.
- Requiere Android o un entorno con los runtimes soportados (ONNX Runtime, QAIRT, TFLite); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Yolo-X
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/yolox
- Libreria Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/yolox
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Proyecto YOLOX original (Megvii-BaseDetection): https://github.com/Megvii-BaseDetection/YOLOX/
- Web de Qualcomm: https://www.qualcomm.com/
- Informacion corporativa de Qualcomm: https://www.qualcomm.com/company
