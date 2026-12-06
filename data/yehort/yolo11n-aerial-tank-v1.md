# yehort/yolo11n-aerial-tank-v1

## Resumen

YOLO11n Aerial Tank & Armored Vehicle Detector v1 es un modelo de deteccion de objetos basado en la arquitectura YOLO11n de Ultralytics, ajustado por el autor yehort para detectar vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas y oblicuas capturadas desde UAV. El modelo esta disenado especificamente para ejecutarse en tiempo real sobre hardware de borde, concretamente una Jetson Orin Nano de 8 GB en modo de 15 W, combinada con una camara Intel RealSense D455 RGB. Resuelve el problema de la deteccion ligera de objetivos militares en escenarios de vuelo, donde el peso computacional y la latencia son criticos.

Con solo 2,61 millones de parametros y 6,4 GFLOPs a 640x640, el modelo se posiciona como la variante "Edge-Fast" dentro de una familia de seis modelos del mismo autor, ocupando el segundo puesto del ranking interno con un mAP@50 de 0,8803 y un mAP@50-95 de 0,5341 sobre un conjunto de validacion bloqueado de 505 imagenes. Su principal baza es la relacion entre precision y coste computacional: logra resultados cercanos a YOLO11s (9,43 M de parametros) con 3,6 veces menos parametros y una latencia de 7,45 ms/imagen en una A100.

El modelo se distribuye con pesos en formato ONNX (10,2 MB) optimizados para TensorRT FP16, e incluye dos variantes de tileado (`b1` y `b6`) pensadas para inferencia sobre imagenes de dron de alta resolucion. La licencia es "all rights reserved", lo que restringe cualquier uso, copia o redistribucion sin permiso explicito del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,61 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (TensorRT), ONNX; no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | all-rights-reserved (otros) |
| Formato de pesos | ONNX (`yolo11n-tank-b1.onnx`, `yolo11n-tank-b6.onnx`), 10,2 MB cada uno; pesos PyTorch base no publicados en el repo |
| Resolucion de entrada | 640x640 |
| GFLOPs | 6,4 @ 640x640 |
| Clases | 2 (`tank`, `armored_vehicle`) |
| Libreria | ultralytics |
| Tamano del repo | 0,0 GB (vacio o sin pesos subidos en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados `yolo11n.pt` de Ultralytics y se ajusta fino durante 100 epocas con batch de 64, optimizador AdamW y `imgsz=640` sobre una NVIDIA A100-SXM4-80GB. La arquitectura es un detector de una etapa tipo YOLO con backbone CSP y cabecera de deteccion anclada, sin innovaciones estructurales respecto al YOLO11n original; la aportacion del autor esta en el ajuste fino y el pipeline de datos.

El conjunto de entrenamiento v1 consta de 1.337 imagenes de entrenamiento y 505 de validacion, compuesto por imagenes aereas y oblicuas de vehiculos militares combinadas con imagenes de VisDrone usadas como hard negatives (aereas civiles o vacias). Se aplican aumentaciones agresivas: mosaic completo, escalado 0,25-1,75x, rotacion de 45 grados, perspectiva y shear, jitter HSV fuerte, y transformaciones de Albumentations (blur, escala de grises, CLAHE). El objetivo declarado es lograr invariancia al color y al punto de vista. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas y oblicuas con dos clases: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).
- Inferencia en tiempo real sobre hardware de borde (Jetson Orin Nano 8 GB, modo 15 W), con soporte de TensorRT FP16.
- Dos modos de tileado para imagenes de alta resolucion: `b1` (una sola pasada) y `b6` (seis tiles), este ultimo con Recall@0.5 de 0,897 en el conjunto UAV.
- Robustez a variaciones de color y punto de vista gracias a las aumentaciones de entrenamiento.
- Baja tasa de falsos positivos en imagenes aereas civiles o vacias: 0 de 137 a confianza 0,25 y 0,50.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un detector visual.
- No se documentan capacidades multimodales, de audio ni de video mas alla del procesamiento fotograma a fotograma.

## Casos de uso

- Vigilancia aerea en tiempo real desde UAV: el modelo se integra en la Jetson Orin Nano a bordo del dron y procesa el flujo de la RealSense D455 a mas de 30 FPS en modo 15 W, permitiendo deteccion continua de vehiculos militares durante el vuelo.
- Reconocimiento tactico en misiones de ISR (inteligencia, vigilancia y reconocimiento): con 0 falsos positivos sobre 137 imagenes aereas civiles, reduce la carga de revision manual en zonas con presencia de vehiculos civiles.
- Analisis post-mision de imagenes de dron de alta resolucion: el modo `b6` divide la imagen en seis tiles y logra un Recall@0.5 de 0,897, adecuado para revisar capturas de gran formato en una estacion de tierra.
- Monitorizacion de fronteras o perimetros: la deteccion de blindados y carros permite generar alertas automaticas sobre imagenes aereas periodicamente capturadas.
- Integracion en pipelines de vision embebida con TensorRT: los ONNX de 10,2 MB se compilan a motores FP16 con `trtexec` y se despliegan en produccion con latencia de milisegundos.
- Prototipado rapido en investigacion de deteccion aerea militar: sirve como baseline ligero para comparar con variantes mayores de la misma familia (yolo11s, yolo11m, yolo11l) sobre el mismo benchmark bloqueado.
- Clasificacion y triaje de grandes volumenes de imagenes aereas en estaciones de tierra: el bajo coste computacional permite procesar lotes en CPU/GPU de gama media.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes (439 cajas `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes aereas de tanque de Simuletic, mas 137 imagenes aereas civiles/vacias de VisDrone como hard negatives):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,5341 |
| mAP@50 | 0,8803 |
| Precision | 0,9025 |
| Recall | 0,7962 |
| Tank AP@50 | 0,8824 |
| Armored Vehicle AP@50 | 0,8781 |
| Simuletic UAV Tank Recall@0.5 | 0,9091 |
| BMP-1 Recall@0.5 | 0,8788 |
| Hard-Negative FP (conf=0,25) | 0/137 |
| Hard-Negative FP (conf=0,50) | 0/137 |
| Parametros | 2,61 M |
| Resolucion de entrada | 640x640 |
| Latencia A100 (batch=1) | 7,45 ms/imagen |
| ONNX `b6` UAV Recall@0.5 | 0,897 |

Comparativa dentro de la familia del mismo autor (mismo benchmark bloqueado):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | UAV Recall@0.5 | HardNeg FP (c=0,25) | A100 ms/img |
|---|---:|---:|---:|---:|---:|---:|
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 0,9333 | 0/137 | 8,68 |
| yolo11n-v1 (este) | 2,61 | 0,5341 | 0,8803 | 0,9091 | 0/137 | 7,45 |
| yolo11s-p2-v2 | 9,58 | 0,5001 | 0,8698 | 0,9152 | 1/137 | 18,98 |
| yolo11n-p2-v2 | 2,67 | 0,4965 | 0,8708 | 0,9152 | 1/137 | 8,49 |
| yolo11m-v2-ep60 | 20,05 | 0,4568 | 0,8274 | 0,8848 | 2/137 | 8,90 |
| yolo11l-1280-v2-ep40 | 25,31 | 0,0926 | 0,3115 | 0,5030 | 5/137 | 13,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ONNX ocupa 10,2 MB; en FP16 con TensorRT el uso de memoria es inferior a 1 GB incluyendo buffers de inferencia. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA Jetson Orin Nano 8 GB (objetivo principal, modo 15 W), Jetson Orin NX, RTX 4090, A100 (usada para el benchmark). Cualquier GPU con soporte TensorRT o CUDA puede ejecutarlo.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4060, RTX 4090 y practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: TensorRT FP16 (via `trtexec`, documentado en la model card), ONNX Runtime, Ultralytics (Python), y por extension cualquier runtime compatible con ONNX como OpenVINO o TFLite tras conversion.
- Latencia y throughput: 7,45 ms/imagen en A100 batch=1 (unos 134 img/s). En Jetson Orin Nano en modo 15 W el autor afirma que permite mas de 30 FPS con los ONNX `b1` y `b6`, aunque no se publican mediciones detalladas de latencia en ese hardware.

## Comparativa con modelos similares

| Modelo | Params | mAP@50 | Contexto/entrada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| yolo11n-aerial-tank-v1 (este) | 2,61 M | 0,8803 | 640x640 | all-rights-reserved | ONNX en HF |
| yolo11s-v1 (mismo autor) | 9,43 M | 0,9025 | 640x640 | all-rights-reserved | HF (familia) |
| yolo11n-p2-v2 (mismo autor) | 2,67 M | 0,8708 | 640x640 | all-rights-reserved | HF (familia) |
| YOLO11n base (Ultralytics) | 2,6 M | no disponible en este dominio | 640x640 | AGPL-3.0 / comercial | Publico |

La comparacion mas directa es con el YOLO11n original de Ultralytics, del que hereda arquitectura y numero de parametros, pero que no esta ajustado al dominio aereo militar. Frente a las variantes mayores de la misma familia, este modelo sacrifica entre 2 y 5 puntos de mAP@50 a cambio de 3,6 veces menos parametros y menor latencia, lo que lo hace preferible en despliegues con restricciones de potencia. No se dispone de datos de benchmarks de terceros comparables en este dominio especifico.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en modelos concretos de vehiculos (T-55 a T-80, BMP, BTR, MT-LB) y en escenarios aereos/oblicuos; vehiculos de otros paises o disenos no representados pueden degradar la deteccion.
- Riesgo de alucinacion: como todo detector, puede generar falsos positivos en texturas o estructuras que se parezcan a un blindado, aunque el benchmark reporta 0/137 en hard negatives aereos.
- Limitaciones de contexto o idioma: no aplica componente linguistico; el modelo solo procesa imagenes a 640x640 (o mosaicos `b6`), y no maneja video nativo ni secuencias temporales.
- Restricciones de licencia: "all rights reserved"; se prohibe explicitamente la copia, redistribucion o uso sin permiso del autor. No es apto para uso comercial sin autorizacion escrita.
- Caveat para produccion: el repositorio figura con 0,0 GB en el momento de la consulta y 0 descargas, por lo que conviene verificar que los ONNX esten efectivamente disponibles antes de integrarlo. Ademas, el uso militar de sistemas de deteccion puede estar sujeto a regulacion de exportacion y a normativa local; el autor no documenta evaluacion de sesgos ni auditoria externa.
- El benchmark es interno y no ha sido replicado por terceros; los resultados deben tomarse como referencia del autor.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11n-aerial-tank-v1
- Dataset Simuletic UAV Aerial View Battle Tank Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Contacto del autor: yehor.tereshchenko@outlook.com
