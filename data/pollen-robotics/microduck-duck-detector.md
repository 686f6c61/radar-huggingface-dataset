# pollen-robotics/microduck-duck-detector

## Resumen

Microduck duck detector es un modelo de deteccion de objetos de una sola clase desarrollado por Pollen Robotics para su robot educativo Microduck. Su unica tarea es localizar otros Microducks dentro de la imagen de la camara del propio robot, un problema de percepcion necesario para comportamientos sociales y de seguimiento entre unidades. Se basa en la arquitectura YOLO11n de Ultralytics, reentrenada sobre un dataset propio de sesiones de grabacion reales.

El modelo es deliberadamente pequeno y esta optimizado para ejecucion en el hardware embebido del robot: se distribuye en tres formatos (checkpoint PyTorch, ONNX de formas estaticas y RKNN INT8 para la NPU del chip RK3566). La entrada es de 320x320 píxeles con letterboxing y la salida son 2100 cajas candidatas, una por ancla y celda de la rejilla de deteccion.

Su relevancia es acotada pero clara: ejemplifica el flujo completo de un modelo de vision para robotica de bajo coste, desde el dataset etiquetado hasta la cuantizacion INT8 para NPU, con versionado por tags git y actualizacion remota del robot (`robotctl duck-detector update`). No es un modelo de proposito general ni compite con detectores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de una etapa |
| Parametros totales | no disponible (derivado de yolo11n.pt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 (RKNN para NPU RK3566) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (Ultralytics), `.onnx` (opset 12, formas estaticas), `.rknn` (INT8) |
| Entrada | 320x320, letterbox |
| Salida | 2100 cajas candidatas, 1 clase (`duck`) |
| Tamano del repo | 0,1 GB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de una etapa con backbone convolucional, cuello de agregacion multi-escala y cabeza de prediccion densa anclada a la rejilla. La entrada se normaliza a 320x320 mediante letterboxing, lo que fija las formas del grafo y permite exportar a ONNX con formas estaticas (opset 12) y posteriormente compilar a RKNN para la NPU del RK3566.

El entrenamiento se realizo con el repositorio `pollen-robotics/duck_detector` sobre el dataset `pollen-robotics/microduck-duck-detector-dataset`, compuesto por sesiones de grabacion reales (oficina, espacios abiertos, condiciones de lluvia, distintas variantes de carcasa graphite y cream). La validacion se hizo reteniendo sesiones completas, no fotogramas sueltos, lo que reduce la fuga de informacion entre train y val. La cuantizacion INT8 del modelo RKNN se calibro contra fotogramas reales; la model card advierte que la salida INT8 lleva su propia escala, por lo que el umbral de confianza debe fijarse sobre el modelo RKNN y no heredarse del modelo float.

## Capacidades

- Deteccion de objetos de una unica clase: localiza instancias de la clase `duck` (otros Microducks) en la imagen de la camara.
- Salida de cajas delimitadoras con puntuacion de confianza; requiere umbral calibrado por formato (float frente a INT8).
- Inferencia en tiempo real sobre hardware embebido gracias al modelo INT8 para NPU RK3566.
- Ejecucion en CPU/GPU mediante el checkpoint `.pt` y en runtimes ONNX mediante `duck_detect.onnx`.
- Integracion con el stack del robot mediante el comando `duck-detect` del repositorio `pollen-robotics/microduck`.
- Actualizacion remota versionada: cada run es un tag git y el robot instala el tag mas reciente con forma de version.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente vision.

## Casos de uso

- Seguimiento entre robots: el Microduck usa las cajas detectadas para orientarse y aproximarse a otro Microduck, habilitando comportamientos de grupo y juego cooperativo.
- Evitacion de colisiones sociales: con la posicion y el tamano aparente de la caja se estima la proximidad de otro robot y se ajusta la trayectoria para no chocar.
- Demostraciones educativas de vision artificial: el modelo sirve como ejemplo completo de dataset, entrenamiento, exportacion y despliegue en NPU para cursos de robotica.
- Deteccion en condiciones de iluminacion variable: el dataset incluye sesiones en oficina, espacios abiertos y dias de lluvia, lo que aporta robustez a cambios de luz y fondo.
- Base para ampliar clases: al ser un YOLO11n estandar, se puede reentrenar anadiendo clases nuevas (personas, obstaculos, marcadores) manteniendo el pipeline de exportacion.
- Pruebas de regresion en CI: el repo versiona cada run como tag git y publica metricas, lo que permite comparar automaticamente nuevas versiones antes de desplegarlas en flota.
- Prototipado rapido en robotica de bajo coste: el par ONNX/RKNN permite validar en escritorio y desplegar en el robot sin reescribir el codigo de inferencia.

## Benchmarks y rendimiento

Metricas publicadas en la model card para el run `duck-v2` (validacion con sesiones completas retenidas):

| Metrica | Valor |
|---|---|
| mAP50 | 0,8035 |
| mAP50-95 | 0,4934 |
| Precision | 0,794 |
| Recall | 0,7082 |
| Imagen de entrada | 320 |
| Modelo base | yolo11n.pt |

No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del checkpoint (repo de 0,1 GB con tres formatos) la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para el checkpoint `.pt`; tambien funciona en CPU para inferencia por lotes pequenos.
- Consumer GPU: si, en practicamente cualquier tarjeta moderna (GTX 1050 en adelante) e incluso en CPU para baja frecuencia de fotogramas.
- Despliegue en robot: NPU del RK3566 mediante `duck_detect.rknn` (INT8), que es el destino principal del modelo.
- Runtimes: Ultralytics (`.pt`), ONNX Runtime (`.onnx`, opset 12, formas estaticas), runtime RKNN (`.rknn`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Destino |
|---|---|---|---|---|---|
| microduck-duck-detector (YOLO11n) | no disponible (nano) | 320x320 | 1 | Apache 2.0 | NPU RK3566 / embebido |
| YOLO11n COCO (Ultralytics) | no disponible (nano) | configurable | 80 | AGPL-3.0 / comercial | GPU, CPU, edge |
| YOLOv8n COCO (Ultralytics) | no disponible (nano) | configurable | 80 | AGPL-3.0 / comercial | GPU, CPU, edge |

La comparacion relevante es con el YOLO11n generico de COCO: mismo backbone y misma escala, pero el modelo de Pollen Robotics esta especializado en una sola clase y calibrado para un sensor y una NPU concretos. Frente a los modelos genericos, gana en especificidad y en coste de despliegue, y pierde en generalidad. No se dispone de datos de otros detectores especificos para robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola clase: no detecta personas, obstaculos ni objetos distintos de `duck`; usarlo fuera de ese dominio produce resultados sin sentido.
- Dominio visual restringido: entrenado con sesiones concretas de oficina y espacios abiertos; el rendimiento puede degradarse con camaras, opticas o entornos muy distintos.
- Umbral de confianza dependiente del formato: la salida INT8 del RKNN lleva su propia escala, por lo que un umbral valido para el modelo float no es trasladable directamente.
- Recall moderado (0,7082): aproximadamente un 29 % de los objetos no se detectan con el umbral evaluado, lo que exige logica de filtrado temporal en el robot.
- Riesgo de falsos positivos en fondos con formas o colores similares a la carcasa del Microduck; no hay datos publicados sobre este extremo.
- Sin capacidades de texto, razonamiento ni tool calling; no es adecuado para tareas de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base YOLO11n de Ultralytics tiene su propia licencia (AGPL-3.0 o comercial) que conviene verificar antes de redistribuir derivados.
- Formas estaticas en ONNX: no admite entradas de resolucion distinta sin reexportar.
- Sin informacion publicada sobre sesgos demograficos (no aplica) ni sobre latencia en hardware distinto del RK3566.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pollen-robotics/microduck-duck-detector
- Dataset: https://huggingface.co/datasets/pollen-robotics/microduck-duck-detector-dataset
- Repositorio de entrenamiento: https://github.com/pollen-robotics/duck_detector
- Repositorio del robot: https://github.com/pollen-robotics/microduck
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
