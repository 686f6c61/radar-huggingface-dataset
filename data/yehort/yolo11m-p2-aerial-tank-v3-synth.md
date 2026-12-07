# yehort/yolo11m-p2-aerial-tank-v3-synth

## Resumen

YOLO11m-P2 Aerial Tank & Armored Vehicle Detector (v3) es un modelo de deteccion de objetos desarrollado por el usuario yehort, especializado en la identificacion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas captadas por drones o UAV. El modelo parte de la arquitectura YOLO11m de Ultralytics e incorpora una cabeza P2 de stride 4, pensada para mejorar la deteccion de objetos pequenos en vistas aereas de alta resolucion. Cuenta con 20,55 millones de parametros y se distribuye en formato ONNX para su despliegue en entornos de inferencia.

El modelo esta disenado para ejecutarse en hardware de borde como el Jetson Orin NX o en estaciones de control en tierra equipadas con RTX 5090 Laptop. Se entrena sobre un dataset que combina imagenes reales (dataset_v2) con 1.500 composiciones sinteticas de parches con bounding boxes, publicadas como `yehort/synthetic-aerial-tank-compositing-v1`. Detecta dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado).

La relevancia de este modelo radica en su especializacion: frente a detectores genericos, incorpora un conjunto de validacion bloqueado de 505 imagenes aereas con negativos duros de VisDrone, y reporta metricas especificas para UAV y BMP-1. Su licencia es "all rights reserved", lo que restringe el uso comercial sin autorizacion expresa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m con cabeza P2 de stride 4 (custom `yolo11m-p2.yaml`) |
| Parametros totales | 20,55 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (libreria ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura YOLO11m (variante mediana de la familia YOLO11 de Ultralytics) con una cabeza de deteccion P2 a stride 4, que anade una salida de alta resolucion para objetos pequenos. Se inicializa desde los pesos preentrenados `yolo11m.pt` y se afina durante 80 epocas con `batch=24` e `imgsz=640` sobre el dataset v3, compuesto por 4.123 imagenes de entrenamiento: el dataset real v2 mas 1.500 composiciones sinteticas de parches con bounding boxes. El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB.

Las augmentaciones aplicadas incluyen mosaic, escalado entre 0,25x y 1,75x, rotacion de 45 grados, perspectiva y shear, jitter HSV fuerte, y tecnicas de Albumentations como blur, grayscale y CLAHE. La receta de augmentacion es comun a toda la familia de modelos del autor. La combinacion de un backbone mas grande (m frente a s/n) y el dataset real+sintetico v3 constituye la doble mejora ortogonal sobre la familia P2 anterior.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` y `armored_vehicle`.
- Deteccion de objetos pequenos gracias a la cabeza P2 de stride 4, adecuada para vistas de dron a distancia.
- Inferencia en formato ONNX, compatible con despliegue en hardware de borde.
- Robustez frente a negativos duros: 1 falso positivo de 137 en el conjunto de validacion con `conf=0.25`.
- Capacidad de deteccion de vehiculos blindados especificos (BMP-1) con recall@0.5 de 0,9394.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision por computador).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar flujos de imagenes de UAV en tiempo real para detectar carros de combate y vehiculos blindados, aprovechando su latencia de 13,06 ms/imagen en A100 y su cabeza P2 para objetos pequenos.
- Estaciones de control en tierra (GCS): integrado en una RTX 5090 Laptop, permite visualizar detecciones sobre el feed de video del dron con fines de reconocimiento.
- Analisis posterior de misiones: procesamiento por lotes de imagenes aereas capturadas para inventariar vehiculos militares en una zona, con alta recall en BMP-1 (0,9394).
- Sistemas de alerta temprana en borde: desplegado en Jetson Orin NX, puede ejecutar inferencia local sin conexion a la nube, reduciendo latencia y dependencia de red.
- Investigacion en deteccion de objetos pequenos: la combinacion de cabeza P2 y dataset sintetico sirve como referencia para estudiar el impacto de datos sinteticos en tareas aereas.
- Entrenamiento y validacion de pipelines de vision militar: el conjunto de validacion bloqueado y las metricas de negativos duros permiten comparar variantes de modelos de la misma familia.
- Monitorizacion de zonas de conflicto con fines humanitarios: deteccion de concentraciones de vehiculos blindados para evaluacion de riesgos, siempre que la licencia lo permita mediante autorizacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes de UAV Simuletic, mas 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5305 |
| mAP@50 | 0,8759 |
| Tank AP@50 | 0,8807 |
| Armored Vehicle AP@50 | 0,8711 |
| UAV Tank Recall@0.5 | 0,9455 |
| BMP-1 Recall@0.5 | 0,9394 |
| Hard-Negative FP (conf=0.25) | 1/137 |
| Parametros | 20,55 M |
| Latencia A100 (batch=1) | 13,06 ms/imagen |

En la tabla comparativa de la familia publicada por el autor, este modelo ocupa la posicion 6 de 14, con el mejor AP@50 para vehiculo blindado (0,9455) de toda la familia hasta la fecha, aunque con un mAP@50-95 inferior al de `rfdetr-large-v2` (0,7868) y al de `yolo26n-v3` (0,5981).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,55 M de parametros en ONNX, la huella en memoria es reducida (del orden de cientos de MB en FP32/FP16), aunque el autor no publica cifras exactas.
- GPU recomendadas por el autor: NVIDIA Jetson Orin NX (borde) y RTX 5090 Laptop (estacion de control en tierra).
- Cabe en GPU de consumo: si, por el tamano del modelo; el autor cita explicitamente la RTX 5090 Laptop.
- Opciones de despliegue: ONNX Runtime y la libreria Ultralytics; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia: 13,06 ms/imagen en A100 con batch=1. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| `yolo11m-p2-v3` (este) | 20,55 | 0,5305 | 0,8759 | all-rights-reserved | ONNX |
| `yolo11s-v3` | 9,43 | 0,5511 | 0,8731 | no disponible | no disponible |
| `yolo11n-v1` | 2,61 | 0,5341 | 0,8803 | no disponible | no disponible |
| `yolov10m-v2` | 16,49 | 0,5199 | 0,8702 | no disponible | no disponible |
| `rfdetr-large-v2` | 33,62 | 0,7868 | 0,9493 | no disponible | no disponible |

El modelo se situa en la zona media de la familia: supera a `yolov10m-v2` en mAP@50-95 y mAP@50, pero queda por debajo de variantes mas ligeras como `yolo11s-v3` y `yolo11n-v1` en mAP@50-95, y muy lejos de `rfdetr-large-v2`. Su ventaja relativa es la mejor recall en BMP-1 (0,9394) y UAV (0,9455) dentro del grupo de modelos de borde.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset se centra en vehiculos militares (tank, armored_vehicle) y puede no generalizar a otros tipos de vehiculos o entornos no representados en el entrenamiento.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos en imagenes aereas con objetos visualmente similares; el autor reporta 1 falso positivo de 137 negativos duros con `conf=0.25`.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no hay soporte multilingue ni de texto.
- Restricciones de licencia: licencia "all-rights-reserved"; el uso comercial requiere autorizacion expresa del autor (yehor.tereshchenko@outlook.com).
- Caveat para produccion: el modelo se distribuye en ONNX y depende de la libreria Ultralytics; la cuantizacion no esta documentada, por lo que el rendimiento en precision reducida debe validarse antes de desplegar.
- El conjunto de validacion es bloqueado y especifico del autor; los resultados pueden no ser directamente comparables con benchmarks publicos estandar.
- Uso dual: la deteccion de vehiculos militares tiene aplicaciones sensibles; debe evaluarse el cumplimiento normativo y etico antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11m-p2-aerial-tank-v3-synth
- Dataset sintetico: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Repositorio Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
