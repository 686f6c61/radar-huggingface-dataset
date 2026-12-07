# yehort/yolo11x-p2-aerial-tank-v2

## Resumen

YOLO11x-P2 Aerial Tank & Armored Vehicle Detector v2 es un modelo de deteccion de objetos basado en la arquitectura YOLO11x con una cabeza de deteccion adicional P2 (stride 4), disenado especificamente para la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas captadas por drones. Lo desarrolla el autor independiente yehort y esta pensado para ejecutarse en una estacion de control terrestre (GCS) equipada con una GPU RTX 5090 Laptop de 24 GB, realizando barridos de alta sensibilidad sobre fotogramas D455 de 1280x800 divididos en mosaicos de 640x640.

El modelo aborda un problema concreto: la deteccion de objetivos pequenos y lejanos en imagenes aereas, donde las cabezas de deteccion convencionales (P3 en adelante, stride 8) pierden resolucion espacial. La inclusion de la cabeza P2/4 permite mayor sensibilidad a objetos de pocos pixeles. Con 57,79 millones de parametros, es un detector pesado orientado a maxima exhaustividad (recall) mas que a eficiencia en el borde.

La version v2 amplia el conjunto de entrenamiento con negativos duros aereos de VisDrone y composiciones sinteticas de zoom-out, y se distribuye principalmente en formato ONNX estatico para su conversion a TensorRT FP16. La licencia es "all rights reserved", lo que restringe severamente su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x con cabeza de deteccion P2 (stride 4) adicional, anchor-free |
| Parametros totales | 57,79 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TensorRT) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | all-rights-reserved (otros) |
| Formato de pesos | ONNX (opset 17, simplify, estatico); conversiones a TensorRT engine |
| Resolucion de entrada | 640x640 (mosaicos) |
| Clases | 2: `tank`, `armored_vehicle` |
| Predicciones por mosaico | 34.000 anclas libres |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

Se trata de un detector de una sola etapa de la familia YOLO11 (Ultralytics), con backbone y neck de YOLO11x y una cabeza de deteccion adicional a nivel P2 (stride 4) para preservar resolucion espacial sobre objetivos pequenos. Se inicializo desde los pesos preentrenados `yolo11x.pt` (se transfirieron 723 de 1253 elementos) y se entreno durante 80 epocas con `batch=16` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB. El modelo produce 34.000 predicciones anchor-free por mosaico, lo que maximiza la sensibilidad a objetivos pequenos, lejanos o camuflados.

El conjunto de datos v2 contiene 2.623 imagenes de entrenamiento y 505 de validacion bloqueada, y combina el dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection, VisDrone estandarizado, `llama-farm/military-labeled-yolo` (con negativos duros civiles), 492 negativos duros aereos de VisDrone y 350 composiciones sinteticas de zoom-out a 1280x800. Las aumentaciones incluyen jitter HSV agnostico al color, mosaic, escalado 0,25-1,75x, rotacion de 45 grados, perspectiva/shear y transformaciones de Albumentations (blur, escala de grises, CLAHE). No se menciona RLHF ni DPO (no aplica en deteccion).

## Capacidades

- Deteccion de objetos en dos clases: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).
- Deteccion de objetivos pequenos y lejanos en imagenes aereas gracias a la cabeza P2/4.
- Salida anchor-free con 34.000 predicciones por mosaico para maxima exhaustividad.
- Funciona como proponente de etapa 1 (high-recall proposer) dentro de un pipeline de dos etapas.
- Inferencia por lotes: ONNX estatico con lotes de 6 y de 1 para barridos de 6 u 8 mosaicos.
- Despliegue optimizado para TensorRT FP16 en RTX 5090 Laptop.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision).

## Casos de uso

- Vigilancia aerea con drones: el modelo procesa fotogramas D455 de 1280x800 divididos en 6 u 8 mosaicos de 640x640 para localizar carros y blindados a distancia en tiempo de vuelo, aprovechando la cabeza P2 para objetivos de pocos pixeles.
- Estacion de control terrestre (GCS): integrado en la RTX 5090 Laptop del puesto de mando como proponente de alta exhaustividad que filtra candidatos para una segunda etapa mas precisa (por ejemplo, un detector tipo DINOv2).
- Analisis forense de imagenes satelitales o de dron: revision de capturas historicas para inventariar vehiculos militares, priorizando recall sobre precision.
- Monitorizacion de zonas de conflicto: deteccion de concentraciones de blindados en imagenes aereas de reconocimiento para alerta temprana.
- Generacion de candidatos para anotacion humana: el modelo actua como preanotador en pipelines de etiquetado, reduciendo el coste manual en datasets militares.
- Investigacion en deteccion de objetivos pequenos: sirve como referencia de arquitectura P2/4 y de estrategia de negativos duros para experimentos academicos.
- Evaluacion comparativa de detectores aereos: su benchmark bloqueado de 505 imagenes permite contrastar variantes YOLO y RF-DETR bajo las mismas condiciones.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion bloqueado de 505 imagenes (439 `tank`, 202 `armored_vehicle`, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,3659 |
| mAP@50 | 0,7358 |
| Tank AP@50 | 0,7397 |
| Armored Vehicle AP@50 | 0,7319 |
| Simuletic UAV Tank Recall@0.5 | 0,8848 |
| BMP-1 Recall@0.5 | 0,8788 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Latencia A100 (batch=1) | 16,93 ms/imagen |

Comparativa dentro de la familia del autor (mismo benchmark bloqueado):

| Modelo | Parametros (M) | Imgsz | mAP@50-95 | mAP@50 | Recall UAV@0.5 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 728 | 0,7868 | 0,9493 | 0,9636 | 16,43 |
| yolo11s-v1 | 9,43 | 640 | 0,5496 | 0,9025 | 0,9333 | 8,68 |
| yolo11n-v1 | 2,61 | 640 | 0,5341 | 0,8803 | 0,9091 | 7,45 |
| yolo11s-p2-v2 | 9,58 | 640 | 0,5001 | 0,8698 | 0,9152 | 18,98 |
| yolo11n-p2-v2 | 2,67 | 640 | 0,4965 | 0,8708 | 0,9152 | 8,49 |
| yolo11m-v2-ep60 | 20,05 | 640 | 0,4568 | 0,8274 | 0,8848 | 8,90 |
| yolo11x-p2-v2 (este) | 57,79 | 640 | 0,3659 | 0,7358 | 0,8848 | 16,93 |
| yolo11l-1280-v2-ep40 | 25,31 | 1280 | 0,0926 | 0,3115 | 0,5030 | 13,90 |

## Requisitos de hardware

- VRAM estimada: el modelo ONNX FP32 con lote de 6 a 640x640 requiere aproximadamente 2-3 GB; la conversion a TensorRT FP16 con lote 6 y workspace de 4096 MiB necesita en torno a 4-6 GB de VRAM.
- GPU objetivo: RTX 5090 Laptop (24 GB) como estacion de control terrestre; tambien validado en A100-SXM4-80GB para entrenamiento y benchmark.
- Cabe en GPUs de consumo de gama alta (RTX 4090, RTX 5090); en GPUs de 8-12 GB puede ejecutarse con lote 1 en FP16.
- Opciones de despliegue: TensorRT (recomendado, FP16), ONNX Runtime, Ultralytics (PyTorch). El autor proporciona comandos `trtexec` para generar los engines de lote 6 y lote 1.
- Latencia: 16,93 ms/imagen en A100 (batch=1); con TensorRT FP16 en RTX 5090 Laptop se espera una latencia similar o inferior, aunque no se publican cifras concretas para esa GPU.
- Throughput: con lote 6 y barridos de 6 u 8 mosaicos, el modelo esta disenado para procesar fotogramas D455 de 1280x800 en tiempo casi real en la GCS.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50-95 | mAP@50 | Licencia | Enfoque |
|---|---:|---:|---:|---:|---|---|
| yolo11x-p2-v2 (este) | 57,79 M | 640 | 0,3659 | 0,7358 | all-rights-reserved | Proponente alta exhaustividad en GCS |
| rfdetr-large-v2 | 33,62 M | 728 | 0,7868 | 0,9493 | no disponible | Detector DINOv2 de mayor precision |
| yolo11s-v1 | 9,43 M | 640 | 0,5496 | 0,9025 | no disponible | Detector ligero para borde (Jetson Orin Nano) |
| yolo11n-p2-v2 | 2,67 M | 640 | 0,4965 | 0,8708 | no disponible | Detector P2 ultraligero para borde |

## Limitaciones y advertencias

- Licencia "all rights reserved": prohibida la copia, redistribucion o uso sin permiso explicito del autor; no apta para uso comercial sin autorizacion.
- Rendimiento modesto en mAP@50-95 (0,3659), inferior a variantes mas ligeras como yolo11s-v1 o yolo11n-v1; su valor esta en el recall, no en la precision global.
- Solo detecta dos clases (`tank`, `armored_vehicle`); no cubre infanteria, vehiculos civiles ni otras categorias.
- Entrenado sobre un dataset relativamente pequeno (2.623 imagenes) con fuerte peso de datos sinteticos y de un unico dominio (Ucrania/VisDrone); riesgo de sobreajuste a condiciones de iluminacion, camuflaje y sensores concretos.
- Disenado como proponente de etapa 1; su salida requiere filtrado o una segunda etapa para reducir falsos positivos en produccion.
- Posibles sesgos derivados de la composicion del dataset y de las condiciones de captura (D455, altitud, hora del dia).
- No se publican metricas de rendimiento en RTX 5090 Laptop ni datos de calibracion en otros dominios geograficos.
- Riesgo de alucinacion en el sentido de detecciones espurias en escenas con texturas similares (aunque el benchmark reporta solo 1 falso positivo en 137 negativos duros a conf=0,25).
- El uso en contextos militares puede estar sujeto a regulaciones nacionales e internacionales sobre exportacion y empleo de sistemas de vigilancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11x-p2-aerial-tank-v2
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Dataset military-labeled-yolo: https://huggingface.co/llama-farm/military-labeled-yolo
- Repositorio Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
