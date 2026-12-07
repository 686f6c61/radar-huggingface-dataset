# yehort/yolov9c-aerial-tank-v2

## Resumen

yolov9c-aerial-tank-v2 es un detector de objetos basado en YOLOv9c, desarrollado por el usuario yehort, especializado en la identificacion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas por drones (UAV). El modelo se presenta como una "variante de diversidad arquitectonica" dentro de una familia mas amplia de detectores, cuyo objetivo es comparar el rendimiento del backbone GELAN de YOLOv9 frente a la familia YOLO11 sobre un mismo conjunto de datos aereo.

El modelo parte de los pesos preentrenados yolov9c.pt (25,32 M de parametros) y se afina durante 80 epocas con un batch de 32 e imagenes de 640x640 sobre un dataset propio de 2.623 imagenes de entrenamiento. Detecta dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado). Alcanza un mAP@50 de 0,8688 y un mAP@50-95 de 0,5114 sobre un conjunto de validacion bloqueado de 505 imagenes aereas.

Su relevancia radica en que forma parte de un leaderboard comparativo publico de 11 modelos evaluados sobre el mismo benchmark, lo que permite analizar el compromiso entre precision, latencia y arquitectura en tareas de deteccion aerea de objetivos militares. La licencia es "all rights reserved", lo que restringe severamente su uso comercial o de investigacion sin autorizacion expresa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (backbone GELAN / RepNCSP) |
| Parametros totales | 25,53 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato Ultralytics y ONNX; cuantizacion INT8/FP16 no documentada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | Ultralytics (.pt) y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv9c, que introduce el backbone GELAN (Generalized Efficient Layer Aggregation Network) y el modulo RepNCSP, disenados para mejorar la agregacion de caracteristicas y la eficiencia computacional frente a versiones anteriores de la familia YOLO. Parte de los pesos oficiales yolov9c.pt y se afina durante 80 epocas con batch de 32 e imagenes de 640x640 sobre un dataset propio (`dataset_v2`) de 2.623 imagenes de entrenamiento, usando una NVIDIA A100-SXM4-80GB.

El pipeline de aumentacion incluye mosaic, escalado en el rango 0,25-1,75x, rotacion de 45 grados, transformaciones de perspectiva y shear, jitter HSV fuerte, y augmentaciones de Albumentations como blur, grayscale y CLAHE. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa (no aplicables a deteccion de objetos). La innovacion principal del trabajo es metodologica: aplicar la misma receta de entrenamiento (`dataset_v2`) a YOLOv9 y a la familia YOLO11 para comparar convergencia y precision final entre arquitecturas.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` (indice 0) y `armored_vehicle` (indice 1).
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Robustez ante negativos dificiles: 0 falsos positivos sobre 137 imagenes aereas de VisDrone usadas como hard negatives con umbral de confianza 0,25.
- Buen recall en objetivos especificos: 0,9212 en tanques UAV y 0,9697 en BMP-1.
- Inferencia por imagen individual (batch=1) con latencia de 32,51 ms en A100.
- Exportacion a ONNX para despliegue en entornos no dependientes de Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision puro).

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar flujos de imagenes de UAV para identificar carros de combate y vehiculos blindados en tiempo casi real, aprovechando su recall de 0,92 en tanques aereos y su bajo indice de falsos positivos sobre negativos dificiles.
- Analisis de imagenes satelitales o de reconocimiento: integrable en pipelines de teledeteccion para inventariar vehiculos militares en areas de interes, con la ventaja de estar entrenado especificamente sobre vistas aereas.
- Monitorizacion de conflictos y verificacion de OSINT: util para organizaciones que analizan imagenes de conflicto y necesitan deteccion automatizada de blindados, aunque la licencia restringe el uso sin autorizacion.
- Benchmarking de arquitecturas de deteccion: sirve como referencia para investigadores que comparan YOLOv9 frente a YOLO11 en dominios aereos, dado que comparte dataset y receta con el resto de la familia.
- Despliegue en estaciones terrestres (GCS): con 25,53 M de parametros y latencia de 32,51 ms en A100, puede ejecutarse en servidores con GPU dedicada para procesamiento por lotes de imagenes capturadas.
- Filtrado previo en sistemas de alerta temprana: combinado con un clasificador posterior, puede actuar como primera etapa para descartar regiones sin vehiculos militares, reduciendo la carga de analisis humano.
- Investigacion en deteccion de objetivos pequenos: el modelo y su leaderboard asociado permiten estudiar el efecto de la resolucion (640 frente a 1280) y de la arquitectura en la deteccion de objetivos aereos de pequeno tamano.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes aereas (439 tanques, 202 vehiculos blindados, 137 negativos dificiles de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,5114 |
| mAP@50 | 0,8688 |
| Tank AP@50 | 0,8531 |
| Armored Vehicle AP@50 | 0,8844 |
| UAV Tank Recall@0.5 | 0,9212 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en hard negatives (conf=0,25) | 0/137 |
| Parametros | 25,53 M |
| Latencia en A100 (batch=1) | 32,51 ms/imagen |

Comparativa dentro del leaderboard de la familia (mismo benchmark):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 8,68 |
| yolo11n-v1 | 2,61 | 0,5341 | 0,8803 | 7,45 |
| yolov9c-v2 (este modelo) | 25,53 | 0,5114 | 0,8688 | 32,51 |
| yolo11s-p2-v2 | 9,58 | 0,5001 | 0,8698 | 18,98 |
| yolo11n-p2-v2 | 2,67 | 0,4965 | 0,8708 | 8,49 |
| yolo11m-v2-ep60 | 20,05 | 0,4568 | 0,8274 | 8,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 25,53 M de parametros en FP32 se estiman en torno a 100-150 MB de pesos, mas el coste de activaciones, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: NVIDIA A100 (referencia del autor, 32,51 ms/imagen), RTX 5090 y GPUs de estacion terrestre; el autor clasifica este modelo en el tier "Edge-Heavy-Alt-Arch (Orin NX / GCS)", lo que sugiere Jetson Orin NX como objetivo de despliegue en el borde.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: Ultralytics (formato nativo .pt), ONNX Runtime (exportacion ONNX incluida en los tags), y potencialmente TensorRT o OpenVINO a partir del ONNX (no documentado por el autor).
- Latencia y throughput: 32,51 ms/imagen con batch=1 en A100. El throughput agregado con batch mayor no esta documentado.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50 | Latencia A100 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| yolov9c-v2 (este modelo) | 25,53 | 0,8688 | 32,51 | all-rights-reserved | Hugging Face |
| yolo11s-v3 | 9,43 | 0,8731 | 17,35 | no disponible | Hugging Face (misma familia) |
| yolo11n-v1 | 2,61 | 0,8803 | 7,45 | no disponible | Hugging Face (misma familia) |
| rfdetr-large-v2 | 33,62 | 0,9493 | 16,43 | no disponible | Hugging Face (misma familia) |

Frente a yolo11s-v3, este modelo obtiene un mAP@50 ligeramente inferior (0,8688 frente a 0,8731) con casi el triple de parametros y practicamente el doble de latencia en A100. Frente a yolo11n-v1, la diferencia en mAP@50 es minima (0,8688 frente a 0,8803) pese a tener 10 veces mas parametros. rfdetr-large-v2 supera claramente a todos en precision con menor latencia, aunque con mas parametros. La principal ventaja de este modelo no es la eficiencia, sino servir como referencia de diversidad arquitectonica (YOLOv9 frente a YOLO11) sobre el mismo dataset.

## Limitaciones y advertencias

- Licencia "all rights reserved": no se permite uso comercial, redistribucion ni modificacion sin autorizacion expresa del autor (contacto: yehor.tereshchenko@outlook.com).
- El modelo esta entrenado exclusivamente sobre imagenes aereas de drones; su rendimiento en vistas terrestres, satelitales de alta altitud u otros dominios no esta validado.
- Solo detecta dos clases (`tank` y `armored_vehicle`); no distingue modelos concretos de vehiculo salvo por el recall reportado en BMP-1.
- Riesgo de alucinacion (falsos positivos) en escenarios distintos al benchmark: el 0/137 en hard negatives se obtuvo sobre imagenes de VisDrone, no sobre dominios arbitrarios.
- El dataset de entrenamiento es pequeno (2.623 imagenes) y de origen no documentado publicamente, lo que limita la reproducibilidad y puede introducir sesgos geograficos o de condiciones de iluminacion.
- El modelo tiene un mAP@50-95 moderado (0,5114) y una latencia relativamente alta (32,51 ms) para su tamano, lo que lo hace poco adecuado para inferencia en tiempo real estricto en el borde.
- No hay informacion sobre sesgos demograficos (no aplica) pero si sobre posibles sesgos de dominio (tipo de dron, altitud, sensor).
- Uso dual: la deteccion de vehiculos militares tiene implicaciones eticas y legales en contextos de conflicto armado; conviene revisar la normativa aplicable antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolov9c-aerial-tank-v2
- Repositorio Ultralytics (framework base): https://github.com/ultralytics/ultralytics
- Paper de YOLOv9: https://arxiv.org/abs/2402.13616
- Dataset VisDrone (usado para hard negatives): https://github.com/VisDrone/VisDrone-Dataset
- Albumentations (augmentaciones): https://github.com/albumentations-team/albumentations
- Contacto del autor: yehor.tereshchenko@outlook.com
