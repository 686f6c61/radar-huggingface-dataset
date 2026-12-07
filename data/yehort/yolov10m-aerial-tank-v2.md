# yehort/yolov10m-aerial-tank-v2

## Resumen

YOLOv10m Aerial Tank & Armored Vehicle Detector (v2) es un modelo de deteccion de objetos basado en YOLOv10m, desarrollado por el usuario yehort, especializado en la identificacion de vehiculos militares (tanques y vehiculos blindados) en imagenes aereas capturadas por drones. El modelo parte de los pesos preentrenados de `yolov10m.pt` y se ha afinado durante 80 epocas sobre un dataset propio de 2.623 imagenes de entrenamiento, con un tamaño de entrada de 640x640.

La relevancia de este modelo radica en su proposito comparativo: forma parte de una familia de experimentos de diversidad arquitectonica que evalua el diseno NMS-free (sin supresion de no maximos) de la cabeza one-to-one de YOLOv10 frente a las familias YOLO11 y YOLOv9 sobre el mismo conjunto de datos aereos. Con 16,49 millones de parametros, ocupa una posicion intermedia en la tabla de clasificacion de su propia familia, con un mAP@50-95 de 0,5199 y un mAP@50 de 0,8702 sobre un conjunto de validacion bloqueado de 505 imagenes.

El modelo se distribuye en formato ONNX y con licencia all-rights-reserved, lo que restringe su uso comercial sin autorizacion expresa del autor. Su enfoque en deteccion aerea de vehiculos militares lo situa en un nicho especifico de vision por computador aplicada a plataformas UAV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10m (cabeza one-to-one NMS-free) |
| Parametros totales | 16,49 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (libreria ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv10m, un detector de objetos de la familia YOLO que se distingue por eliminar la necesidad de supresion de no maximos (NMS) en la inferencia mediante una cabeza de prediccion one-to-one. Esta caracteristica reduce la latencia en produccion al evitar el postprocesado NMS. El modelo se inicializa desde los pesos preentrenados `yolov10m.pt` y se afina durante 80 epocas con un tamaño de lote de 32 y una resolucion de entrada de 640x640 sobre un dataset de 2.623 imagenes de entrenamiento (`dataset_v2`), empleando una NVIDIA A100-SXM4-80GB.

Las augmentaciones aplicadas incluyen mosaic, escalado en el rango 0,25-1,75x, rotacion de 45 grados, perspectiva y cizalladura, jitter HSV fuerte, y transformaciones de Albumentations como desenfoque, escala de grises y CLAHE. Esta receta de augmentacion es identica a la utilizada en el resto de la familia de comparacion arquitectonica, lo que permite una comparacion controlada entre arquitecturas. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` (tanque) y `armored_vehicle` (vehiculo blindado).
- Inferencia sin NMS (NMS-free) gracias a la cabeza one-to-one de YOLOv10, lo que simplifica el pipeline de postprocesado.
- Deteccion robusta en escenarios aereos de dron, con recall@0,5 de 0,9212 para tanques UAV y 0,9091 para BMP-1.
- Baja tasa de falsos positivos en imagenes negativas dificiles: 1 falso positivo sobre 137 imagenes de hard-negatives de VisDrone a confianza 0,25.
- Exportacion a ONNX para despliegue en entornos de produccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar flujos de imagenes capturadas por UAV para detectar y localizar tanques y vehiculos blindados en tiempo real, aprovechando su inferencia NMS-free para reducir latencia en el borde.
- Analisis de imagenes satelitales o de reconocimiento: integrado en pipelines de procesamiento por lotes para identificar vehiculos militares en grandes volumenes de imagenes aereas, con un mAP@50 de 0,8702 que ofrece un equilibrio razonable entre precision y velocidad.
- Monitorizacion de zonas de conflicto: despliegue en plataformas de analisis OSINT que necesiten clasificar automaticamente vehiculos blindados en imagenes aereas de acceso publico.
- Evaluacion comparativa de arquitecturas: util como referencia en estudios de investigacion que comparen el diseno NMS-free de YOLOv10 frente a YOLO11 o YOLOv9 en tareas de deteccion aerea, gracias a que comparte receta de entrenamiento con la familia de modelos del autor.
- Sistemas de alerta temprana en el borde: al tener 16,49 M de parametros y latencia de 20,63 ms/imagen en A100, puede desplegarse en GPUs de gama media para tareas de triage rapido en escenarios con requisitos de tiempo real moderados.
- Filtrado de falsos positivos en datasets: su bajo indice de falsos positivos en hard-negatives (1/137) lo hace util para preetiquetar o limpiar conjuntos de datos aereos antes de un etiquetado manual.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes (439 tanques, 202 vehiculos blindados, incluyendo 32 BMP-1 y 32 imagenes de tanques aereos Simuletic UAV, y 137 imagenes hard-negative de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5199 |
| mAP@50 | 0,8702 |
| Tank AP@50 | 0,8635 |
| Armored Vehicle AP@50 | 0,8769 |
| UAV Tank Recall@0,5 | 0,9212 |
| BMP-1 Recall@0,5 | 0,9091 |
| Hard-Negative FP (conf=0,25) | 1/137 |
| Parametros | 16,49 M |
| Latencia A100 (batch=1) | 20,63 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 16,49 M de parametros en FP32 se estiman aproximadamente 66 MB de pesos, mas activaciones y buffers, tipicamente por debajo de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (medida de referencia del autor, 20,63 ms/imagen). Por el tamaño del modelo, es probable que quepa en GPUs consumer como RTX 4090, RTX 3090 o RTX 4070, aunque no se han publicado mediciones en estas.
- Cabe en GPU consumer: si, por el reducido numero de parametros (16,49 M), aunque no se proporcionan cifras de latencia para estas GPU.
- Opciones de despliegue: ONNX Runtime (formato publicado), y por la libreria ultralytics, potencialmente exportable a TensorRT, OpenVINO u otros backends compatibles con Ultralytics; no se confirma en la informacion disponible.
- Latencia y throughput estimados: 20,63 ms/imagen en A100 con batch=1 (unos 48,5 imagenes por segundo en esa configuracion).

## Comparativa con modelos similares

Comparacion con los modelos de la misma familia de experimentos del autor, evaluados sobre el mismo benchmark bloqueado de 505 imagenes:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | HardNeg FP | Latencia A100 (ms/img) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 0/137 | 16,43 | no disponible |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 2/137 | 30,24 | no disponible |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 3/137 | 17,35 | no disponible |
| **yolov10m-v2 (este modelo)** | **16,49** | **0,5199** | **0,8702** | **1/137** | **20,63** | **all-rights-reserved** |
| yolo9c-v2 | 25,53 | 0,5114 | 0,8688 | 0/137 | 32,51 | no disponible |
| yolo11s-p2-v2 | 9,58 | 0,5001 | 0,8698 | 1/137 | 18,98 | no disponible |

El modelo se situa en la posicion 6 de 13 en la clasificacion de su familia, con un rendimiento cercano al de yolo9c-v2 (25,53 M de parametros) pero con menos parametros y menor latencia, y por detras de los modelos YOLO11 de menor tamaño como yolo11s-v3. Destaca por su bajo numero de falsos positivos en hard-negatives.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite el uso comercial sin autorizacion expresa del autor; es necesario contactar con yehor.tereshchenko@outlook.com.
- El modelo esta entrenado exclusivamente para dos clases (`tank` y `armored_vehicle`); no detecta otras categorias de objetos.
- El dataset de entrenamiento es reducido (2.623 imagenes), lo que puede limitar la generalizacion a condiciones de iluminacion, altitud, sensor o geografia distintas a las del conjunto de entrenamiento.
- Riesgo de falsos positivos en imagenes aereas con objetos visualmente similares a vehiculos blindados; aunque la tasa en hard-negatives es baja (1/137), no es nula.
- No se han publicado datos sobre sesgos demograficos o geograficos del dataset; la composicion del dataset no esta detallada mas alla del numero de imagenes.
- El uso del modelo en aplicaciones militares o de vigilancia plantea consideraciones eticas y legales que el usuario debe evaluar segun la jurisdiccion aplicable.
- No se dispone de informacion sobre cuantizacion ni sobre rendimiento en GPUs consumer, lo que limita la planificacion de despliegues en el borde sin pruebas adicionales.
- El modelo se publica en formato ONNX; no se confirma la disponibilidad de pesos en otros formatos (safetensors, GGUF, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolov10m-aerial-tank-v2
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Paper YOLOv10: https://arxiv.org/abs/2405.14458
- Contacto del autor: yehor.tereshchenko@outlook.com
