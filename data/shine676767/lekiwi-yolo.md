# SHINE676767/lekiwi-yolo

## Resumen

LeKiwi YOLO es un modelo de deteccion de objetos basado en YOLOv8m, desarrollado por el usuario SHINE676767 y publicado en Hugging Face bajo licencia AGPL-3.0. Su proposito es detectar nueve clases de objetos sobre la mesa de trabajo del robot LeKiwi, un robot movil de bajo coste integrado en el ecosistema LeRobot, para tareas de navegacion y agarre. El modelo parte de pesos preentrenados en COCO y se ha ajustado sobre un conjunto de 693 imagenes capturadas desde las camaras frontal y de muneca del robot.

La relevancia del modelo es acotada pero concreta: cubre un nicho de robotica de manipulacion (deteccion de herramientas y contenedores en un escritorio) donde los detectores genericos suelen fallar por la similitud entre objetos y la perspectiva de la camara del robot. El modelo se distribuye en formato PyTorch (ultralytics) y ONNX con entrada fija de 1x3x960x960, lo que facilita su despliegue en pipelines de inferencia en tiempo real.

Se trata de un modelo pequeno (arquitectura YOLOv8m, aproximadamente 25,9 millones de parametros en su configuracion estandar) sin capacidades de lenguaje, razonamiento ni generacion de texto. Es exclusivamente un detector de objetos de una unica tarea y un unico entorno fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN, deteccion de objetos de una etapa) |
| Parametros totales | no disponible (YOLOv8m estandar ronda 25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye PyTorch y ONNX; admite cuantizacion ONNX/TensorRT no documentada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, ultralytics 8.4) y ONNX (opset 17, entrada 1x3x960x960) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m, detector de objetos de una etapa basado en una red neuronal convolucional con cabeza de deteccion anclada sin anclas (anchor-free). Se inicializa desde pesos preentrenados en COCO y se ajusta con `imgsz=960`, 150 epocas, batch de 32 y optimizador AdamW; el mejor punto de validacion se alcanzo en la epoca 103. El entrenamiento se ejecuto en una unica GPU A100 de 80 GB y duro aproximadamente 13 minutos.

El conjunto de entrenamiento consta de 693 imagenes procedentes de las camaras frontal y de muneca del robot, extraidas del dataset `jjjff/lekiwi-all` (Apache-2.0). Las anotaciones se generaron primero con preetiquetado automatico mediante OWLv2, se corrigieron manualmente y se revisaron en Roboflow. Una decision tecnica destacable es la desactivacion del aumento de color (`hsv_h=0`, `hsv_s=0`), porque varias clases se distinguen principalmente por color (marcadores rojo y azul, cajas azul y verde). No se documenta uso de RLHF ni DPO, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes RGB de camaras de robot, con 9 clases: `big_screwdriver`, `blue_box`, `blue_marker`, `green_box`, `red_marker`, `screw`, `small_screwdriver`, `tool_cutter` y `white_bin`.
- Salida de cajas delimitadoras con coordenadas en pixeles de la imagen original, clase y puntuacion de confianza.
- Inferencia en tiempo real: aproximadamente 2,7 ms por imagen en una A100.
- Exportacion a ONNX con entrada fija 960x960, ejecutable con ONNX Runtime o TensorRT.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales: ninguna mas alla de la deteccion; no hay vision multimodal, audio ni modo de razonamiento.

## Casos de uso

- Navegacion del robot hacia un objeto: usando la camara frontal, el modelo detecta la clase objetivo y el signo de la desviacion del centro de la caja respecto al centro de la imagen sirve como senal de giro (izquierda o derecha). Es adecuado porque la inferencia a 2,7 ms permite control reactivo en bucle cerrado.
- Estimacion gruesa de distancia: la altura relativa de la caja en la imagen se usa como condicion de parada al aproximarse al objeto. Valido para navegacion, no para calculo metrico sin calibracion de camara.
- Alineacion fina para agarre: al acercarse, se conmuta a la camara de muneca y se usa la deteccion para centrar el objeto antes de cerrar la pinza. El modelo se entreno con imagenes de ambas camaras, por lo que soporta esta transicion.
- Inventario y verificacion de escritorio: el detector puede comprobar la presencia o ausencia de las nueve clases sobre la mesa de trabajo en tareas de organizacion o auditoria de herramientas.
- Automatizacion de tareas de pick-and-place en entornos de investigacion: integrado en pipelines de LeRobot, permite disparar rutinas de agarre cuando se detecta una clase concreta por encima de un umbral de confianza.
- Filtrado y suavizado temporal en produccion: combinado con logica de voto por varias frames consecutivas o suavizado de cajas, reduce falsos positivos y temblor en la senal de control del robot.
- Prototipado rapido en robotica de bajo coste: al ser un modelo pequeno y exportable a ONNX, puede ejecutarse en hardware embebido modesto para demos de manipulacion.

## Benchmarks y rendimiento

Resultados de mAP50 por clase (valid: 143 imagenes; test: 70 imagenes, separadas por episodio):

| Clase | valid | test |
|---|---|---|
| big_screwdriver | 0.875 | 0.954 |
| blue_box | 0.969 | 1.000 |
| blue_marker | 0.797 | 0.961 |
| green_box | 0.994 | 1.000 |
| red_marker | 0.834 | 0.866 |
| screw | 0.834 | 0.874 |
| small_screwdriver | 0.783 | 0.935 |
| tool_cutter | 0.919 | 0.653 |
| white_bin | 0.949 | 0.950 |
| **Global** | **0.884** | **0.911** |

Dato adicional: mAP50-95 de la clase `screw` en torno a 0,41. No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (YOLOv8m, repo de 0,2 GB) cabe holgadamente en GPUs de consumo, tipicamente por debajo de 2 GB en FP16 a 960x960.
- GPU recomendadas: A100 (referencia medida por el autor, 2,7 ms/imagen); cualquier GPU moderna con suficiente VRAM sirve para tiempo real.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060/4060 en adelante; tambien es viable en CPU con ONNX Runtime, aunque con mayor latencia (no medida).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT.
- Latencia y throughput: aproximadamente 2,7 ms por imagen en A100 (unos 370 FPS teoricos en ese hardware); no se documentan cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeKiwi YOLO (este) | no disponible (YOLOv8m) | imagen 960x960 | mAP50 0,884 valid / 0,911 test | AGPL-3.0 | Hugging Face |
| YOLOv8m COCO (base) | ~25,9 M | imagen variable | mAP COCO estandar (no comparable a este dominio) | AGPL-3.0 | Ultralytics |
| Otros detectores especificos de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones publicadas con detectores alternativos entrenados para el mismo conjunto de clases y entorno.

## Limitaciones y advertencias

- La clase `screw` tiene cajas poco precisas (mAP50-95 en torno a 0,41): sirve para localizar y orientar, no para calcular puntos de agarre exactos.
- En la camara frontal los tornillos son muy pequenos (a menudo menos de 20x30 px) y pueden no detectarse; se recomienda confirmar con la camara de muneca al acercarse.
- Clases con pocas muestras en test (por ejemplo, 10 instancias de `tool_cutter`) presentan alta varianza en las metricas.
- El modelo solo se entreno con una mesa, fondo e iluminacion concretos; cambiar de escena exige revalidacion.
- No hay calibracion de camara en los datos originales: el tamano de la caja solo da una idea aproximada de la distancia, no metros.
- Clases no incluidas: tijeras, boligrafos finos y los tornillos de la propia pinza del robot.
- Licencia AGPL-3.0: el uso comercial en productos distribuidos puede obligar a liberar el codigo bajo la misma licencia; revisar implicaciones antes de integrar en produccion.
- Riesgo de falsos positivos y de parpadeo entre frames; conviene aplicar filtrado temporal.
- No es un modelo de lenguaje: no admite instrucciones en texto ni razonamiento; cualquier logica de decision debe implementarse externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SHINE676767/lekiwi-yolo
- Dataset de entrenamiento: https://huggingface.co/datasets/SHINE676767/lekiwi-yolo-dataset
- Dataset de origen de imagenes: https://huggingface.co/datasets/jjjff/lekiwi-all
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- LeRobot: https://github.com/huggingface/lerobot
