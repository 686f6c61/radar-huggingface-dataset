# qualcomm/YOLOv10-Detection

## Resumen

YOLOv10-Detection es un modelo de deteccion de objetos en tiempo real basado en la arquitectura YOLOv10 de Ultralytics, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con aceleracion NPU de la familia Snapdragon y Dragonwing. El checkpoint concreto es YOLOv10-N (variante nano), con 2,33 millones de parametros y una resolucion de entrada de 640x640, disenado para inferencia de baja latencia en movil, Android y plataformas edge.

La relevancia de esta ficha radica en que no se distribuye como un modelo generativo al uso, sino como un pipeline de vision por computador listo para compilar y perfilar con Qualcomm AI Hub Workbench. El repositorio no incluye pesos pre-exportados por restricciones de licencia (AGPL-3.0), de modo que el usuario debe compilar el modelo con la libreria `qai-hub-models` aportando sus propios pesos o configuraciones. Las cifras de rendimiento publicadas muestran tiempos de inferencia entre 1,48 ms y 22,66 ms segun chipset, precision y runtime, ejecutando siempre sobre NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de objetos de una sola etapa, sin NMS) |
| Parametros totales | 2,33 M (checkpoint YOLOv10-N) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (compilado para runtime Qualcomm); PyTorch como libreria base |
| Tamano del modelo | 8,95 MB (float), 3,04 MB (w8a16), 2,55 MB (w8a8) |
| Resolucion de entrada | 640x640 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

YOLOv10 es un detector de objetos de una sola etapa que elimina la necesidad de supresion no maxima (NMS) en postprocesado mediante un diseno de asignacion de etiquetas consistente dual y cabeceras de prediccion sin NMS. La variante empaquetada por Qualcomm corresponde al checkpoint YOLOv10-N, el mas pequeno de la familia, con 2,33 M de parametros y un peso en float de 8,95 MB. La entrada es una imagen RGB de 640x640 y la salida son cajas delimitadoras con clases, tal y como corresponde a la tarea `object-detection`.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento (composicion, numero de imagenes, clases COCO u otras), ni sobre si hubo tecnicas de aumento de datos, destilacion o ajuste fino adicional por parte de Qualcomm. Lo que si se documenta es el flujo de optimizacion: el modelo se compila, perfila y evalua mediante Qualcomm AI Hub Workbench, con soporte para exportar configuraciones personalizadas (pesos ajustados, formas de entrada y configuraciones de dispositivo/runtime). La cuantizacion disponible cubre float, w8a16 y w8a8 con precision mixta int16.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras y clases, a resolucion 640x640.
- Inferencia en tiempo real sobre NPU de Qualcomm, con latencias por debajo de 3 ms en los chipsets mas recientes.
- Ejecucion en dispositivos moviles Android y plataformas edge con Snapdragon y Dragonwing.
- Soporte de cuantizacion a 8 bits (w8a16 y w8a8_mixed_int16) para reducir huella de memoria y latencia.
- Exportacion personalizable: pesos propios, formas de entrada propias y configuraciones de runtime a medida.
- Perfilado y evaluacion integrados mediante Qualcomm AI Hub Workbench.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Deteccion de objetos en aplicaciones Android en tiempo real: el modelo se compila para NPU y se integra en una app movil para detectar objetos en el flujo de camara con latencias de 2 a 10 ms segun chipset, adecuado para escenarios donde el procesamiento debe ocurrir en el dispositivo sin enviar imagenes a la nube.
- Videovigilancia edge con Snapdragon: despliegue en camaras o gateways con Dragonwing QCS8550 o IQ-8275 para deteccion continua de personas y objetos, con consumo de memoria contenido (5 a 13 MB en los chipsets de la tabla).
- Automocion y robotica embebida: integracion en sistemas con Qualcomm QCS6490 o QCS8450 para percepcion visual de bajo coste computacional, aprovechando la variante w8a16 que reduce el modelo a 3,04 MB.
- Control de calidad en linea de produccion: uso de la variante float o w8a16 en dispositivos con Snapdragon X Elite o X2 Elite para inspeccion visual de piezas, con tiempos de 2,3 a 6,2 ms por imagen.
- Prototipado rapido con AI Hub Workbench: los desarrolladores pueden perfilar el modelo en dispositivos alojados en Qualcomm AI Hub antes de comprometerse con hardware, lo que acelera la seleccion de chipset y precision.
- Fine-tuning y despliegue de pesos propios: al no distribuirse pesos pre-exportados, el flujo natural es ajustar YOLOv10-N sobre un dataset propio y compilarlo con `qai-hub-models` para el dispositivo objetivo, manteniendo el control sobre los datos y la licencia.
- Deteccion en aplicaciones de realidad aumentada o asistencia visual: la baja latencia (1,48 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile con w8a16) permite superponer detecciones sobre el feed de camara sin retardo perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, recall, etc.) en la informacion disponible. Si se publican datos de rendimiento de inferencia por chipset, runtime y precision, resumidos a continuacion para los casos mas representativos:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 1,48 | 2 - 196 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | w8a16 | 2,64 | 2 - 188 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 2,202 | 2 - 85 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 2,531 | 5 - 182 | NPU |
| Snapdragon X2 Elite | w8a16 | 2,346 | 2 - 2 | NPU |
| Snapdragon X Elite | w8a16 | 5,492 | 2 - 2 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 6,327 | 3 - 106 | NPU |
| Dragonwing IQ-8275 | w8a16 | 4,423 | 5 - 11 | NPU |
| Dragonwing QCS8550 (Proxy) | w8a16 | 5,188 | 5 - 13 | NPU |
| Dragonwing QCS6490 | w8a16 | 19,784 | 5 - 10 | NPU |
| Dragonwing Q-6690 | w8a16 | 22,659 | 3 - 191 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8_mixed_int16 | 5,536 | 6 - 290 | NPU |
| Snapdragon X2 Elite | w8a8_mixed_int16 | 5,565 | 4 - 4 | NPU |
| Dragonwing IQ-8275 | w8a8_mixed_int16 | 10,273 | 6 - 12 | NPU |

Todos los datos de la tabla corresponden al runtime ONNX sobre NPU, segun la model card del autor.

## Requisitos de hardware

- VRAM/memoria: el modelo en float ocupa 8,95 MB de pesos; en w8a16, 3,04 MB; en w8a8, 2,55 MB. La memoria pico medida en dispositivo oscila entre 2 MB y 290 MB segun chipset y precision, por lo que cabe holgadamente en cualquier dispositivo movil o edge moderno.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, QCS6490, Q-6690, Q-7790, Q-8750, IQ-9075, IQ-X7181). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en el sentido de que el modelo es minusculo (menos de 9 MB en float) y podria ejecutarse en cualquier GPU consumer via ONNX Runtime o PyTorch, aunque la optimizacion oficial es para NPU Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Workbench y la libreria `qai-hub-models` (version v0.70.0 referenciada) para compilacion y exportacion; runtime ONNX en dispositivo; el repositorio original de Ultralytics para inferencia en PyTorch.
- Latencia y throughput: latencias de 1,48 ms a 22,66 ms por inferencia segun chipset y precision (ver tabla de benchmarks). El throughput no se publica de forma explicita, pero a 1,48 ms por imagen corresponde un maximo teorico de unas 675 imagenes por segundo en el chipset mas rapido con w8a16.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10-Detection (Qualcomm) | 2,33 M (YOLOv10-N) | 640x640 | AGPL-3.0 | Deteccion en tiempo real optimizada para NPU Qualcomm | Pesos no distribuidos; compilacion via qai-hub-models |
| YOLOv10 (Ultralytics, original) | 2,3 M (N) a 25,3 M (X) | 640x640 | AGPL-3.0 | Deteccion en tiempo real sin NMS | Pesos disponibles en GitHub y Hugging Face |
| YOLOv8 (Ultralytics) | 3,2 M (n) a 68,2 M (x) | 640x640 | AGPL-3.0 | Deteccion en tiempo real con NMS | Pesos disponibles |
| YOLO11 (Ultralytics) | 2,6 M (n) a 56,9 M (x) | 640x640 | AGPL-3.0 | Deteccion en tiempo real | Pesos disponibles |

La comparativa se limita a la familia YOLO de Ultralytics, ya que no se proporcionan datos de otros detectores (RT-DETR, DETR, etc.) en la informacion disponible. La diferencia clave de esta ficha frente a las variantes originales es el empaquetado y perfilado especifico para NPU Qualcomm, no una mejora en precision.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red puede requerir liberar el codigo fuente. Es un caveat critico para produccion comercial.
- No se distribuyen pesos pre-exportados por restricciones de licencia; el usuario debe compilar el modelo con sus propios pesos o configuraciones, lo que anade un paso de build al flujo de despliegue.
- No se han publicado metricas de precision (mAP, recall) en la informacion disponible; no es posible evaluar la calidad de deteccion sin ejecutar evaluaciones propias.
- Al ser un modelo de vision, no tiene capacidades de texto, razonamiento, codigo ni multilingues; no debe confundirse con un modelo de lenguaje.
- El checkpoint concreto es la variante nano (YOLOv10-N), la de menor capacidad de la familia; para escenas con objetos pequenos o densos puede requerir variantes mayores.
- El rendimiento depende fuertemente del chipset y la precision; los tiempos de la tabla corresponden a runtimes ONNX sobre NPU y no son extrapolables a CPU o GPU generica.
- No se documentan sesgos conocidos ni riesgos de alucinacion (no aplica a un detector), pero si los sesgos propios del dataset de entrenamiento de YOLOv10, que no se detalla en la informacion disponible.
- La memoria pico en algunos chipsets alcanza 290 MB (w8a8_mixed_int16 en Snapdragon 8 Elite Gen 5 For Galaxy Mobile), lo que debe tenerse en cuenta en dispositivos con memoria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOv10-Detection
- Repositorio Qualcomm AI Hub Models (YOLOv10-Detection): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolov10_det
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original YOLOv10 en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/detect
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo visual del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolov10_det/web-assets/model_demo.png
