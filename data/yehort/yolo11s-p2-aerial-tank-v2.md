# yehort/yolo11s-p2-aerial-tank-v2

## Resumen

yolo11s-p2-aerial-tank-v2 es un detector de objetos basado en YOLO11s, desarrollado por el usuario yehort, especializado en la deteccion de tanques y vehiculos blindados en imagenes aereas captadas por UAV o dron. Se trata de una variante personalizada de la arquitectura YOLO11s que incorpora una cabeza de deteccion P2 (stride 4) para mejorar la sensibilidad a objetos pequenos y lejanos, un escenario tipico en vigilancia aerea de alta altitud. El modelo esta disenado explicitamente para desplegarse en hardware de borde como la Jetson Orin Nano de 8 GB.

El modelo resuelve el problema de la deteccion de vehiculos militares a distancia, donde los objetos ocupan pocos pixeles y las cabezas de deteccion estandar (P3-P5) pierden recall. Con 9,58 M de parametros y 28,7 GFLOPs, mantiene un coste computacional contenido mientras genera 34.000 predicciones de rejilla por fotograma de 640x640, frente a las 8.400 de un YOLO11 estandar. Se distribuye tambien en formato ONNX FP32 con salida estatica `[B, 6, 34000]`.

Es relevante ahora por su enfoque en eficiencia en el borde y por publicar una tabla comparativa completa de su familia de modelos sobre un conjunto de validacion bloqueado de 505 imagenes, lo que facilita la evaluacion comparativa. La licencia es restrictiva (todos los derechos reservados), lo que limita su uso comercial sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s con cabeza de deteccion P2/4 adicional (anchor-free) |
| Parametros totales | 9,58 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TensorRT); otras no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | ONNX FP32; pesos Ultralytics (entrenamiento); TensorRT engine generado por el usuario |
| Resolucion de entrada | 640x640 |
| GFLOPs | 28,7 |
| Salida ONNX | `[B, 6, 34000]` |
| Clases | 2 (`tank`, `armored_vehicle`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11s de Ultralytics y anade una cabeza de deteccion P2 con stride 4 sobre el backbone, de modo que la red muestrea caracteristicas a mayor resolucion espacial. Esto eleva el numero de predicciones por fotograma de 640x640 a 34.000 (frente a 8.400 de un P3-P5 estandar), mejorando la deteccion de objetivos pequenos y distantes. El backbone se inicializa con pesos preentrenados de `yolo11s.pt` y se entrena durante 80 epocas con `batch=32` e `imgsz=640`.

El conjunto de entrenamiento de la version v2 contiene 2.623 imagenes e incluye la version v1, el dataset `llama-farm/military-labeled-yolo` (con clases `tank`, `apc` y negativos duros de coches y camiones civiles), 492 negativos duros aereos adicionales de VisDrone y 350 composiciones sinteticas de 1280x800 con zoom-out de larga distancia (escala de objetivo entre 0,24x y 0,45x). La validacion se realiza sobre un conjunto bloqueado de 505 imagenes con 439 cajas de `tank` y 202 de `armored_vehicle`, incluyendo 32 imagenes BMP-1 y 32 del dataset Simuletic UAV, mas 137 negativos duros aereos de VisDrone. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).
- Deteccion de objetivos pequenos y distantes gracias a la cabeza P2 de stride 4.
- Discriminacion frente a negativos duros: solo 1 falso positivo de 137 en imagenes aereas civiles o vacias a `conf=0.25`, y 0 a `conf=0.50`.
- Inferencia en hardware de borde (Jetson Orin Nano 8 GB) mediante exportacion a TensorRT FP16.
- Exportacion a ONNX FP32 con forma de salida estatica.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision multimodal ni audio: es un detector de objetos puro.

## Casos de uso

- Vigilancia aerea con dron: el modelo detecta tanques y vehiculos blindados en tiempo real desde una plataforma UAV equipada con Jetson Orin Nano, aprovechando su latencia contenida y su recall del 0,9152 sobre objetivos aereos del dataset Simuletic.
- Analisis de imagenes satelitales o de reconocimiento: procesamiento por lotes de capturas de alta altitud para inventariar vehiculos blindados, donde la cabeza P2 mejora la deteccion de objetivos que ocupan pocos pixeles.
- Monitorizacion de zonas de conflicto: integracion en pipelines de analisis OSINT que ingieren imagenes aereas y generan alertas sobre presencia de vehiculos militares, con umbral de confianza ajustable para controlar falsos positivos.
- Sistemas de alerta temprana en el borde: despliegue en Jetson Orin Nano 8 GB para inferencia local sin conexion, reduciendo la dependencia de enlaces de comunicacion en entornos remotos.
- Evaluacion comparativa de detectores: uso del conjunto de validacion bloqueado de 505 imagenes y de la tabla de la familia de modelos para comparar variantes YOLO11 en tareas de deteccion aerea de objetos pequenos.
- Investigacion en deteccion de objetos pequenos: referencia para estudiar el efecto de anadir cabezas P2 en terminos de recall frente a coste computacional (18,98 ms/imagen en A100 frente a 8,68 ms del yolo11s-v1 sin P2).
- Preprocesado para anotacion asistida: generacion de propuestas de cajas sobre grandes volumenes de imagenes aereas para acelerar el etiquetado humano de nuevos datasets.

## Benchmarks y rendimiento

Evaluado sobre el conjunto de validacion bloqueado de 505 imagenes (439 cajas de `tank`, 202 de `armored_vehicle`, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5001 |
| mAP@50 | 0,8698 |
| Precision | 0,8808 |
| Recall | 0,7850 |
| Tank AP@50 | 0,8693 |
| Armored Vehicle AP@50 | 0,8703 |
| Simuletic UAV Tank Recall@0.5 | 0,9152 |
| BMP-1 Recall@0.5 | 0,9091 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Latencia en A100 (batch=1) | 18,98 ms/imagen |

Comparativa dentro de la familia del autor sobre el mismo conjunto de validacion:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Recall UAV@0.5 | FP negativos duros (c=0,25) | A100 ms/img |
|---|---:|---:|---:|---:|---:|---:|
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 0,9333 | 0/137 | 8,68 |
| yolo11n-v1 | 2,61 | 0,5341 | 0,8803 | 0,9091 | 0/137 | 7,45 |
| yolo11s-p2-v2 (este modelo) | 9,58 | 0,5001 | 0,8698 | 0,9152 | 1/137 | 18,98 |
| yolo11n-p2-v2 | 2,67 | 0,4965 | 0,8708 | 0,9152 | 1/137 | 8,49 |
| yolo11m-v2-ep60 | 20,05 | 0,4568 | 0,8274 | 0,8848 | 2/137 | 8,90 |
| yolo11l-1280-v2-ep40 | 25,31 | 0,0926 | 0,3115 | 0,5030 | 5/137 | 13,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta pensado para Jetson Orin Nano de 8 GB, lo que sugiere un consumo contenido (el repo ocupa 0,1 GB en FP32).
- GPU recomendadas: Jetson Orin Nano 8 GB (objetivo declarado), A100 para evaluacion (18,98 ms/imagen a batch=1), Jetson Orin NX para variantes mas pesadas de la familia.
- Cabe en GPU de consumo: si, dado su tamano (9,58 M de parametros); no se especifican modelos concretos de escritorio.
- Opciones de despliegue: Ultralytics (formato nativo), ONNX Runtime (FP32), TensorRT con FP16 mediante `trtexec`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a deteccion de objetos).
- Latencia y throughput: 18,98 ms/imagen en A100 a batch=1 con entrada 640x640. No se publica throughput en Jetson Orin Nano ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50 | Recall UAV@0.5 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| yolo11s-p2-aerial-tank-v2 | 9,58 | 0,8698 | 0,9152 | Todos los derechos reservados | Hugging Face (repo yehort) |
| yolo11s-v1 (misma familia) | 9,43 | 0,9025 | 0,9333 | Todos los derechos reservados | Hugging Face (repo yehort) |
| yolo11n-p2-v2 (misma familia) | 2,67 | 0,8708 | 0,9152 | Todos los derechos reservados | Hugging Face (repo yehort) |
| YOLO11s estandar (Ultralytics) | ~9,4 | no disponible en esta fuente | no disponible | AGPL-3.0 / comercial | Ultralytics |

Dentro de la propia familia, el yolo11s-v1 obtiene mejor mAP y recall que este modelo P2, aunque sin la mejora especifica para objetos pequenos. El yolo11n-p2-v2 ofrece mAP@50 y recall UAV practicamente identicos con un tercio de los parametros y menos de la mitad de latencia en A100.

## Limitaciones y advertencias

- Licencia all-rights-reserved: prohibida la copia, redistribucion o uso sin permiso explicito del autor; no apta para uso comercial sin autorizacion.
- Solo detecta dos clases (`tank` y `armored_vehicle`); no cubre otros tipos de objetivo.
- Entrenado sobre datasets especificos (Simuletic, VisDrone, llama-farm); puede degradarse ante condiciones de iluminacion, clima, sensores o geografias no representadas.
- Riesgo de falsos positivos y negativos en escenas con objetos similares; el modelo declara 1 falso positivo de 137 negativos duros a conf=0,25, pero no se documenta el comportamiento en dominios fuera de distribucion.
- Rendimiento inferior al yolo11s-v1 de la misma familia en mAP@50-95 (0,5001 frente a 0,5496) y en recall UAV (0,9152 frente a 0,9333), pese a su mayor coste computacional (18,98 frente a 8,68 ms/imagen en A100).
- No se publican datos de sesgo, robustez ni evaluacion en entornos operativos reales.
- El uso en contextos de vigilancia o defensa plantea consideraciones eticas y legales que el autor no aborda en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11s-p2-aerial-tank-v2
- Dataset Simuletic UAV Aerial View Battle Tank Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Dataset llama-farm military-labeled-yolo: no disponible (referenciado en la model card sin enlace)
- Ultralytics YOLO11: no disponible (referenciado en la model card sin enlace)
- Contacto del autor: yehor.tereshchenko@outlook.com
