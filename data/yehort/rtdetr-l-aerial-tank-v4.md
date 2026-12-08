# yehort/rtdetr-l-aerial-tank-v4

## Resumen

RT-DETR-L Aerial Tank & Armored Vehicle Detector (v4) es un modelo de deteccion de objetos basado en la arquitectura RT-DETR-L de Ultralytics, con backbone ResNet y cabeza transformer, afinado por el autor yehort para detectar dos clases en imagenes aereas de dron: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado). El modelo parte de los pesos `rtdetr-l.pt` y se entrena sobre un dataset sintetico y real combinado de 5.620 imagenes.

La relevancia de este modelo reside en su papel como linea base transformer dentro de una familia comparativa de detectores aereos (YOLO, D-FINE, RF-DETR), evaluada sobre un benchmark bloqueado de 505 imagenes. No es un modelo de proposito general: es un detector especializado de dos clases, orientado a estaciones de control en tierra (GCS) con GPU de gama alta o A100, y publicado con licencia de todos los derechos reservados.

El modelo alcanza un mAP@50 de 0,9198 y un mAP@50-95 de 0,5571, con un recall especialmente alto en la clase BMP-1 (1,0), pero con una tasa de falsos positivos en negativos duros superior a la de otros modelos de la familia (7/137 a confianza 0,25).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (transformer detector con backbone ResNet) |
| Parametros totales | 32,81 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de deteccion, no generativo) |
| Tipos de cuantizacion | no disponible (exportacion ONNX disponible) |
| Idiomas soportados | no disponible (no aplica a deteccion de imagenes) |
| Licencia | all-rights-reserved |
| Formato de pesos | PyTorch (.pt) y ONNX |
| Clases | 0: tank, 1: armored_vehicle |
| Resolucion de entrada | 640 x 640 |
| Tamano del repo | 0,2 GB |
| Latencia A100 (batch=1) | 45,13 ms/imagen |

## Arquitectura y entrenamiento

RT-DETR-L es un detector end-to-end que combina un backbone convolucional ResNet con un codificador transformer y un decodificador de consultas (queries) que predice directamente las cajas sin necesidad de supresion de no maximos (NMS). El modelo se afino durante 80 epocas con `batch=24` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB, partiendo de los pesos oficiales `rtdetr-l.pt` de Ultralytics. Se uso un optimizador AdamW explicito con `lr0=0.0001` y warmup, en lugar de `optimizer=auto`, tras observar divergencia a perdidas NaN en una ejecucion anterior (v3) con la tasa de aprendizaje auto-seleccionada.

El dataset de entrenamiento (`dataset_v4`) suma 5.620 imagenes: 2.623 reales, 1.500 composites sinteticos 2D de parches rectangulares, 1.333 renders 3D con path tracing en Blender/Cycles y 164 imagenes externas con licencia CC-BY-NC-4.0 del dataset `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset`. La inclusion de renders 3D fotorrealistas es la innovacion principal respecto a versiones anteriores, orientada a mejorar la generalizacion en dominios aereos con variacion de iluminacion y angulo.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron para dos clases: carro de combate y vehiculo blindado.
- Localizacion end-to-end sin NMS, propia de la arquitectura RT-DETR.
- Buen recall en objetivos dificiles: 0,9758 en carros vistos desde UAV y 1,0 en BMP-1.
- Exportacion a ONNX para despliegue en runtimes no PyTorch.
- Integracion con la libreria Ultralytics para entrenamiento, validacion e inferencia.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales mas alla de la deteccion visual.

## Casos de uso

- Vigilancia aerea con dron: el modelo procesa fotogramas a 640x640 y localiza carros y blindados en tiempo casi real sobre una A100 (45 ms/imagen), adecuado para misiones de reconocimiento con estacion en tierra.
- Analisis forense de imagenes satelitales o de UAV ya capturadas: se puede ejecutar en lote sobre un directorio de imagenes para inventariar vehiculos militares en una zona.
- Linea base de investigacion: sirve como referencia transformer en comparativas de detectores aereos frente a familias YOLO y D-FINE sobre el mismo benchmark bloqueado.
- Etiquetado asistido: con un umbral de confianza alto (0,50) reduce los falsos positivos a 1/137 y puede pre-anotar imagenes para revision humana.
- Integracion en pipelines ONNX: al exportarse a ONNX, se puede desplegar en servicios de inferencia con TensorRT u ONNX Runtime en entornos GCS.
- Deteccion de objetivos de alto recall: cuando prima no perder ningun BMP-1 (recall 1,0), este modelo es preferible a alternativas con menor sensibilidad, aceptando un mayor numero de falsos positivos.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion bloqueado de 505 imagenes (439 `tank`, 202 `armored_vehicle`, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5571 |
| mAP@50 | 0,9198 |
| Tank AP@50 | 0,9409 |
| Armored Vehicle AP@50 | 0,8986 |
| UAV Tank Recall@0.5 | 0,9758 |
| BMP-1 Recall@0.5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 7/137 |
| Falsos positivos en negativos duros (conf=0,50) | 1/137 |
| Latencia A100 (batch=1) | 45,13 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,81 M de parametros en FP32 el peso ronda los 130 MB, por lo que la VRAM necesaria es modesta (del orden de 1-2 GB con activaciones a 640x640).
- GPU recomendadas segun el autor: RTX 5090 Laptop o A100 para el tier GCS; la latencia medida es de 45,13 ms/imagen en A100.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2-4 GB de VRAM deberia poder ejecutar la inferencia a 640x640.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT y otros runtimes compatibles con ONNX.
- Throughput estimado: aproximadamente 22 imagenes por segundo en A100 a batch=1 (1/0,04513 s).

## Comparativa con modelos similares

Comparativa con alternativas de la misma familia sobre el mismo benchmark bloqueado:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Recall BMP-1 | FP negativos (c=0,25) | Latencia A100 (ms) |
|---|---:|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 1,0000 | 0/137 | 16,43 |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 1,0000 | 0/137 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 1,0000 | 2/137 | 46,61 |
| yolo26m-v5 | 21,78 | 0,6671 | 0,9358 | 0,9697 | 4/137 | 25,85 |
| rtdetr-l-v4 (este modelo) | 32,81 | 0,5571 | 0,9198 | 1,0000 | 7/137 | 45,13 |
| yolo11s-v4 | 9,43 | 0,5731 | 0,8958 | 0,9697 | 0/137 | 27,07 |

Este modelo queda en la posicion 11 de 18 en la tabla completa de la familia, con un mAP@50 competitivo pero un mAP@50-95 inferior al de los detectores D-FINE y RF-DETR, y una tasa de falsos positivos superior a la mayoria.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial sin autorizacion expresa del autor; contactar en yehor.tereshchenko@outlook.com.
- Tasa elevada de falsos positivos en negativos duros aerea (7/137 a conf=0,25), superior a la de las familias YOLO y D-FINE; se recomienda desplegar con umbral de confianza de 0,50 o superior.
- Solo detecta dos clases; no es un detector de proposito general ni reconoce otras categorias de vehiculos u objetos.
- El autor advierte que la arquitectura RT-DETR-L parece mas propensa a activaciones falsas en negativos duros de VisDrone que YOLO o D-FINE a precision comparable.
- El modelo se entrena en parte con datos sinteticos (composites 2D y renders 3D); puede degradarse en dominios reales no representados en el dataset.
- Parte de los datos de entrenamiento incluye imagenes con licencia CC-BY-NC-4.0, lo que puede afectar a la redistribucion del modelo.
- No hay informacion sobre sesgos geograficos, condiciones meteorologicas o tipos de terreno fuera de los cubiertos por el dataset.
- Sin datos de benchmarks en otros conjuntos distintos del bloqueado por el autor; la comparabilidad externa no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/rtdetr-l-aerial-tank-v4
- Dataset de composites sinteticos 2D: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset de renders 3D: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Dataset externo CC-BY-NC-4.0: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Repositorio Ultralytics RT-DETR: https://github.com/ultralytics/ultralytics
- Paper RT-DETR: https://arxiv.org/abs/2304.08069
