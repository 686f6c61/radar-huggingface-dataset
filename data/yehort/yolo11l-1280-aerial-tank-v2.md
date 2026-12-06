# yehort/yolo11l-1280-aerial-tank-v2

## Resumen

YOLO11l-1280 Aerial Tank & Armored Vehicle Detector (v2, ep40) es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante "large", publicado por el usuario yehort en Hugging Face. Esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas por UAV o drones, a una resolucion nativa de 1280x1280 pixeles. El modelo parte de los pesos preentrenados `yolo11l.pt` de Ultralytics y se ha ajustado sobre un dataset compuesto por imagenes del UAV-Aerial-View-Battle-Tank-Detection-Dataset de Simuletic y del VisDrone estandarizado.

El modelo resuelve el problema de la deteccion de objetivos pequenos y distantes en flujos de video de un Ground Control Station (GCS). La resolucion de 1280x1280 proporciona cuatro veces mas area de pixeles que la entrada estandar de 640x640, lo que mejora la capacidad de detectar vehiculos a larga distancia. El checkpoint publicado corresponde a la epoca 40 de 80, por lo que el propio autor lo describe como un modelo a medio converger.

Es relevante ahora porque los tags del repositorio apuntan a despliegue en hardware NVIDIA Jetson y a exportacion ONNX con TensorRT, lo que lo situa en el nicho de vision por computador embarcada para drones. No obstante, sus metricas publicadas son notablemente inferiores a las de otros modelos de la misma familia del autor entrenados a 640 pixeles, y la licencia es de todos los derechos reservados, lo que limita su uso comercial sin permiso explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante large), detector de objetos de una etapa |
| Parametros totales | 25,31 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX estatico); FP16 via TensorRT segun instrucciones del autor |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | ONNX estatico FP32 `[1, 3, 1280, 1280]` -> `[[1, 6, 33600]]`; pesos base Ultralytics `.pt` |
| Resolucion de entrada | 1280x1280 |
| GFLOPs | 350,2 |
| Clases | 2 (`tank`, `armored_vehicle`) |
| Opset ONNX | 17 (simplify=True) |
| Tamano ONNX | 97,3 MB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante large, un detector de objetos de una etapa con backbone y neck convolucionales y una cabeza de deteccion anclada. Se parte de los pesos `yolo11l.pt` preentrenados por Ultralytics y se realiza un ajuste fino sobre un dataset propio denominado `dataset_v2`, a resolucion nativa de 1280x1280 y con un tamano de lote de 12. El entrenamiento se detuvo en la epoca 40 de 80 por parada temprana al finalizar el proceso, segun indica el autor.

El dataset de entrenamiento combina imagenes del UAV-Aerial-View-Battle-Tank-Detection-Dataset de Simuletic y del VisDrone estandarizado de huseyincavus, e incluye imagenes aereas de tanques y vehiculos blindados junto con negativos duros (imagenes aereas civiles o vacias de VisDrone). El conjunto de validacion bloqueado consta de 505 imagenes con 439 cajas de `tank` y 202 de `armored_vehicle`, incluyendo 32 imagenes BMP-1 y 32 imagenes aereas de tanques de Simuletic, mas 137 imagenes de VisDrone como negativos duros. No se documenta el numero total de tokens ni de imagenes de entrenamiento, ni si se aplicaron tecnicas de aumento de datos mas alla de las estandar de Ultralytics. La exportacion se realizo a ONNX estatico FP32 con opset 17 y simplificacion activada.

## Capacidades

- Deteccion de objetos en imagenes aereas a resolucion nativa de 1280x1280, con dos clases: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).
- Deteccion de objetivos pequenos y distantes gracias al area de pixeles cuadruplicada respecto a 640x640.
- Salida ONNX estatica con forma fija `[[1, 6, 33600]]`, adecuada para pipelines de inferencia embarcada.
- Compatibilidad con exportacion a TensorRT FP16 para hardware NVIDIA, segun las instrucciones del autor.
- Orientado a flujos de video de Ground Control Station (GCS) de UAV.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales mas alla de la deteccion visual.
- No se documentan capacidades de segmentacion, pose ni clasificacion; es exclusivamente un detector de cajas.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar fotogramas de video de un UAV a 1280x1280 para localizar carros de combate y vehiculos blindados a distancia, aprovechando la resolucion nativa para objetivos pequenos.
- Estacion de control en tierra (GCS) con GPU de portatil: el autor lo disena explicitamente para una RTX 5090 Laptop de 24 GB, por lo que encaja en un puesto de mando movil que recibe el flujo de video del dron y ejecuta la inferencia en local.
- Despliegue embarcado en NVIDIA Jetson: aunque el modelo esta pensado para GCS, los tags incluyen `jetson` y el formato ONNX permite exportarlo a TensorRT para plataformas Orin, siempre que se acepte la latencia y el consumo de VRAM.
- Analisis forense o post-mision de imagenes aereas: el modelo puede ejecutarse por lotes sobre capturas de UAV para etiquetar vehiculos militares en un conjunto de imagenes y generar informes de presencia.
- Filtrado de negativos duros en datasets: dado que el autor reporta 0 falsos positivos a confianza 0,50 sobre 137 imagenes de VisDrone, el modelo puede usarse como prefiltro para descartar imagenes aereas sin vehiculos militares antes de un etiquetado manual.
- Prototipado de sistemas de alerta temprana: integrado en un pipeline que reciba frames de un dron y dispare alertas cuando la confianza de deteccion supere un umbral, aunque con las reservas de precision del checkpoint actual.
- Investigacion en deteccion de objetivos pequenos: sirve como punto de partida (pesos `best.pt`) para reanudar el entrenamiento durante 40 epocas adicionales y estudiar el efecto de la resolucion 1280 frente a 640 en deteccion aerea.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de validacion bloqueado de 505 imagenes:

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,0926 |
| mAP@50 | 0,3115 |
| Precision | 0,3482 |
| Recall | 0,3754 |
| Tank AP@50 | 0,3184 |
| Armored Vehicle AP@50 | 0,3046 |
| Simuletic UAV Tank Recall@0.5 | 0,5030 |
| BMP-1 Recall@0.5 | 0,1515 |
| Falsos positivos en negativos duros (conf=0,25) | 5/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Latencia en A100 (batch=1) | 13,90 ms/imagen |

Comparativa dentro de la familia del mismo autor sobre el mismo benchmark:

| Modelo | Imgsz | Parametros (M) | mAP@50-95 | mAP@50 | Recall UAV@0.5 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|---:|---:|
| yolo11s-v1 | 640 | 9,43 | 0,5496 | 0,9025 | 0,9333 | 8,68 |
| yolo11n-v1 | 640 | 2,61 | 0,5341 | 0,8803 | 0,9091 | 7,45 |
| yolo11s-p2-v2 | 640 | 9,58 | 0,5001 | 0,8698 | 0,9152 | 18,98 |
| yolo11n-p2-v2 | 640 | 2,67 | 0,4965 | 0,8708 | 0,9152 | 8,49 |
| yolo11m-v2-ep60 | 640 | 20,05 | 0,4568 | 0,8274 | 0,8848 | 8,90 |
| yolo11l-1280-v2-ep40 | 1280 | 25,31 | 0,0926 | 0,3115 | 0,5030 | 13,90 |

El propio autor advierte que el resultado refleja un checkpoint a medio converger (epoca 40 de 80) y recomienda reanudar el entrenamiento antes de un despliegue en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 con ONNX: en torno a 2-4 GB para el modelo y los tensores intermedios a 1280x1280, aunque no se publica una cifra exacta.
- VRAM estimada en TensorRT FP16: aproximadamente la mitad del peso FP32 (unos 50 MB de pesos) mas activaciones; no disponible la cifra exacta.
- GPU objetivo segun el autor: NVIDIA RTX 5090 Laptop con 24 GB para el GCS.
- GPU recomendadas para entrenamiento o evaluacion: A100 (latencia medida de 13,90 ms/imagen a batch=1); cualquier GPU con al menos 8-12 GB para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, 4060, 4070, 4080, 4090) para inferencia; el entrenamiento a 1280x1280 con batch 12 requiere mas memoria.
- Opciones de despliegue: ONNX Runtime, TensorRT (con `trtexec` segun el comando del autor), y en general el ecosistema Ultralytics (`.pt` con PyTorch); no se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: 13,90 ms/imagen en A100 a batch=1 (aproximadamente 72 imagenes por segundo en esa GPU); no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| yolo11l-1280-v2-ep40 (este modelo) | 25,31 | 1280 | 0,3115 | all-rights-reserved | Hugging Face, ONNX + `.pt` |
| yolo11m-v2-ep60 | 20,05 | 640 | 0,8274 | no disponible en la informacion | Misma familia del autor |
| yolo11s-v1 | 9,43 | 640 | 0,9025 | no disponible en la informacion | Misma familia del autor |
| YOLO11l base (Ultralytics) | 25,3 | 640 | no disponible en la informacion | AGPL-3.0 / licencia comercial Ultralytics | Repositorio oficial Ultralytics |

Dentro de la propia familia del autor, los modelos a 640 pixeles superan ampliamente a este checkpoint a 1280, aunque el autor atribuye la diferencia a la falta de convergencia del modelo a 1280. No se dispone de comparaciones con detectores aereos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta a medio converger (epoca 40 de 80): el autor recomienda reanudar el entrenamiento durante 40 epocas adicionales antes de usarlo en produccion.
- Rendimiento bajo en el benchmark: mAP@50 de 0,3115 y mAP@50-95 de 0,0926, muy por debajo de los otros modelos de la familia a 640 pixeles.
- Recall bajo en clases concretas: BMP-1 Recall@0.5 de solo 0,1515, lo que implica que se pierden la mayoria de los BMP-1 en la validacion.
- Precision y recall globales moderados (0,3482 y 0,3754), con riesgo de falsos positivos y negativos en escenarios reales.
- Licencia all-rights-reserved: prohibida la copia, redistribucion o uso sin permiso explicito del autor; no apto para uso comercial sin autorizacion.
- Dominio muy especifico (vehiculos militares en imagenes aereas); no se espera buen rendimiento en imagenes terrestres, otras categorias de vehiculos o condiciones de iluminacion no representadas en el dataset.
- No se documentan sesgos demograficos ni linguisticos por no ser un modelo linguistico, pero si posibles sesgos de dominio derivados de la composicion del dataset (Simuletic y VisDrone).
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de detecciones espurias en imagenes con fondos similares a vehiculos (el autor reporta 5 falsos positivos a conf=0,25 sobre 137 negativos duros).
- No se especifican los terminos exactos de la licencia mas alla de "todos los derechos reservados"; conviene contactar con el autor antes de cualquier uso.
- Modelo de fecha futura en los metadatos (creado 2026-12-06), lo que sugiere que los datos de publicacion pueden no ser fiables o que el repositorio se ha subido con metadatos incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11l-1280-aerial-tank-v2
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection-Dataset: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado de huseyincavus: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Repositorio oficial de Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Contacto del autor: yehor.tereshchenko@outlook.com
