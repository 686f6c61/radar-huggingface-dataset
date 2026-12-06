# yehort/yolo11n-p2-aerial-tank-v2

## Resumen

YOLO11n-P2 Aerial Tank & Armored Vehicle Detector v2 es un modelo de deteccion de objetos derivado de YOLO11n, desarrollado por el usuario yehort, especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas por drones o UAV. El modelo parte de los pesos del backbone de yolo11n.pt y anade una cabeza de deteccion P2 (stride 4) orientada a objetos de pequeno tamano, lo que mejora la recall en objetivos lejanos o de reducidas dimensiones en escenas aereas.

Con 2,67 millones de parametros y una resolucion de entrada de 640x640, el modelo esta disenado para inferencia en el borde, concretamente en una Jetson Orin Nano de 8 GB. Se distribuye principalmente en formato ONNX (10,5 MB) y se recomienda su despliegue mediante TensorRT en FP16. La version v2 incorpora mejoras respecto a la v1 en recall de objetivos UAV y BMP-1, manteniendo una latencia de 8,49 ms por imagen en una A100.

El modelo es relevante para pipelines de vision por computador en entornos con recursos limitados donde se requiere deteccion rapida de objetivos militares en imagenes aereas, aunque su licencia "all-rights-reserved" restringe severamente su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n con cabeza P2 (stride 4), configuracion `yolo11n-p2.yaml` |
| Parametros totales | 2,67 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (TensorRT); otros no disponibles |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | all-rights-reserved (otros derechos reservados) |
| Formato de pesos | ONNX (10,5 MB); pesos Ultralytics `.pt` no confirmados en el repo |
| Resolucion de entrada | 640x640 |
| Clases | 2 (`tank`, `armored_vehicle`) |
| Framework | Ultralytics |
| Hardware objetivo | Jetson Orin Nano 8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura YOLO11n modificada con una capa de deteccion adicional P2 (stride 4), pensada para mejorar la deteccion de objetos pequenos caracteristicos de imagenes aereas de gran altitud. Se inicializo desde los pesos del backbone de `yolo11n.pt` y se entreno durante 80 epocas con `batch=64` e `imgsz=640` sobre un dataset v2 de 2.623 imagenes de entrenamiento, que incluye 350 composiciones de zoom-out de larga distancia.

El pipeline de aumento de datos incluye mosaic, escalado de 0,25 a 1,75x, rotacion de 45 grados, perspectiva y cizalladura, jitter HSV fuerte, desenfoque, escala de grises y CLAHE, con el objetivo de hacer el modelo agnostico al color y robusto a distintos puntos de vista. Los datos de entrenamiento combinan el dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection y el huseyincavus/visdrone-det-standardized, con clases `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC). No se menciona uso de RLHF ni DPO, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` y `armored_vehicle`.
- Deteccion mejorada de objetos pequenos gracias a la cabeza P2 (stride 4).
- Robustez a variaciones de color, escala, rotacion y punto de vista gracias al pipeline de aumentos.
- Inferencia rapida en el borde: 8,49 ms por imagen en A100 (batch=1) y validado en pipeline ONNX de 6 tiles con batch=6.
- Capacidad de discriminacion de negativos duros: 1 falso positivo de 137 imagenes a confianza 0,25 y 0 de 137 a confianza 0,50.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni vision generativa; es exclusivamente un detector.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar fotogramas de UAV en tiempo real para localizar carros de combate y vehiculos blindados, aprovechando su baja latencia y su capacidad de deteccion de objetos pequenos en imagenes de gran altitud.
- Despliegue en el borde en Jetson Orin Nano 8 GB: su reducido tamano (2,67 M de parametros, ONNX de 10,5 MB) permite ejecutarlo en hardware embebido con consumo energetico limitado, ideal para plataformas no tripuladas.
- Analisis post-mision de imagenes aereas: procesamiento por lotes de capturas de UAV para inventariar vehiculos militares en una zona, usando el pipeline de 6 tiles con batch=6.
- Sistemas de alerta temprana en estaciones de tierra: integracion del modelo en el pipeline de una estacion de control en tierra para detectar presencia de blindados en imagenes recibidas de drones.
- Investigacion en deteccion de objetos pequenos: el modelo sirve como linea base reproducible para experimentos con cabeza P2 y aumentos agresivos en datasets aereos.
- Filtrado y anotacion asistida de datasets: el detector puede pre-anotar imagenes aereas con cajas de `tank` y `armored_vehicle`, reduciendo el trabajo manual en la construccion de nuevos datasets.
- Evaluacion comparativa de arquitecturas YOLO en el borde: util como referencia ligera para comparar latencia y precision frente a variantes mayores (yolo11s, yolo11m) en el mismo benchmark bloqueado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes (439 cajas `tank`, 202 cajas `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes Simuletic UAV, mas 137 imagenes VisDrone como negativos duros):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,4965 |
| mAP@50 | 0,8708 |
| Precision | 0,8986 |
| Recall | 0,7817 |
| Tank AP@50 | 0,8636 |
| Armored Vehicle AP@50 | 0,8781 |
| Simuletic UAV Tank Recall@0.5 | 0,9152 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Recall UAV@0.5 en pipeline ONNX 6 tiles (batch=6) | 0,897 |
| Latencia A100 (batch=1) | 8,49 ms/imagen |

Comparativa dentro de la familia del mismo autor (mismo benchmark):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | UAV Recall@0.5 | BMP-1 Recall@0.5 | A100 ms/img |
|---|---:|---:|---:|---:|---:|---:|
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 0,9333 | 0,9697 | 8,68 |
| yolo11n-v1 | 2,61 | 0,5341 | 0,8803 | 0,9091 | 0,8788 | 7,45 |
| yolo11s-p2-v2 | 9,58 | 0,5001 | 0,8698 | 0,9152 | 0,9091 | 18,98 |
| yolo11n-p2-v2 (este) | 2,67 | 0,4965 | 0,8708 | 0,9152 | 0,9697 | 8,49 |
| yolo11m-v2-ep60 | 20,05 | 0,4568 | 0,8274 | 0,8848 | 0,8788 | 8,90 |
| yolo11l-1280-v2-ep40 | 25,31 | 0,0926 | 0,3115 | 0,5030 | 0,1515 | 13,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo ONNX de 10,5 MB; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Jetson Orin Nano 8 GB (hardware objetivo), A100 para validacion (8,49 ms/imagen), RTX 5090 Laptop mencionada para la variante GCS.
- Cabe en GPU consumer: si, en cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; tambien en CPU para inferencia no critica.
- Opciones de despliegue: TensorRT FP16 (recomendado, con `trtexec`), ONNX Runtime, Ultralytics (formato `.pt` si se dispone de el), y potencialmente llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput: 8,49 ms/imagen en A100 (batch=1); pipeline de 6 tiles con batch=6 validado en ONNX.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50 | UAV Recall@0.5 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| yolo11n-p2-v2 (este) | 2,67 | 0,8708 | 0,9152 | all-rights-reserved | Hugging Face |
| yolo11n-v1 (mismo autor) | 2,61 | 0,8803 | 0,9091 | all-rights-reserved | Hugging Face |
| yolo11s-v1 (mismo autor) | 9,43 | 0,9025 | 0,9333 | all-rights-reserved | Hugging Face |
| YOLO11n estandar (Ultralytics) | 2,6 | no disponible en este benchmark | no disponible | AGPL-3.0 / comercial | Ultralytics |

La comparativa se limita a variantes del mismo autor y al YOLO11n base de Ultralytics, ya que no se dispone de resultados de otros detectores aereos de vehiculos militares en el mismo benchmark bloqueado.

## Limitaciones y advertencias

- Licencia "all-rights-reserved": prohibida la copia, redistribucion o uso sin permiso explicito del autor; no apta para uso comercial sin autorizacion.
- El modelo solo detecta dos clases (`tank` y `armored_vehicle`); no cubre otros tipos de objetivos.
- Rendimiento dependiente del dominio: entrenado sobre datasets aereos especificos (Simuletic y VisDrone), puede degradarse en escenarios con condiciones de iluminacion, sensores o altitudes no representadas.
- Riesgo de falsos positivos en escenas con objetos similares a blindados (1/137 en negativos duros a conf=0,25).
- No es un modelo de lenguaje: no soporta razonamiento multi-paso, tool calling ni capacidades multilingues.
- El uso en contextos militares u operativos reales plantea consideraciones eticas y legales que el autor no aborda en la model card.
- El repositorio no contiene pesos `.pt` confirmados; la disponibilidad de artefactos puede ser limitada (tamano del repo 0,0 GB).
- Sin datos publicados sobre sesgos demograficos o geograficos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11n-p2-aerial-tank-v2
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
