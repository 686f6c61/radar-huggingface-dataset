# yehort/rtdetrv2-r50-aerial-tank-v2

## Resumen

RT-DETRv2-R50 Aerial Tank & Armored Vehicle Detector (v2) es un modelo de deteccion de objetos basado en la arquitectura RT-DETRv2 con backbone ResNet-50, desarrollado por el usuario yehort y publicado en Hugging Face. El modelo parte de los pesos oficiales `PekingU/rtdetr_v2_r50vd` (implementacion en `transformers` del RT-DETRv2 de la Universidad de Pekin y Baidu) y se ha reentrenado especificamente para detectar dos clases sobre imagenes aereas de dron: `tank` y `armored_vehicle`.

El problema que aborda es la deteccion automatica de vehiculos militares en imagenes capturadas por UAV, un caso de uso con caracteristicas propias: objetos pequenos, vistas cenitales, fondos heterogeneos y presencia de falsos positivos en escenarios con alta densidad de objetos civiles. El modelo se presenta como una comparativa dentro de una familia de detectores evaluados sobre un benchmark fijo de 505 imagenes, con el objetivo de medir el rendimiento de la arquitectura RT-DETRv2 original frente a las reimplementaciones de Ultralytics y a modelos D-FINE.

Con 42,73 millones de parametros y un rendimiento de 0,7370 mAP@50-95 en el conjunto de validacion bloqueado, el modelo se posiciona como la segunda mejor opcion de la familia evaluada, por detras de `rfdetr-large-v2` (0,7868) y por delante de `dfine-medium-v2` (0,7146). Su relevancia actual reside en que valida la linea de investigacion original de RT-DETR frente a las alternativas de Ultralytics en un dominio especializado y con un protocolo de evaluacion comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer detector end-to-end) con backbone ResNet-50 |
| Parametros totales | 42,73 M (42.859.154 segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de deteccion, no generativo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo incluye pesos ONNX y safetensors |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 0,3 GB |
| Resolucion de entrada | 640 px (imgsz) |
| Clases | `0: tank`, `1: armored_vehicle` |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RT-DETRv2, un detector transformer end-to-end que elimina la necesidad de componentes post-procesado como NMS. El backbone es un ResNet-50 (variante vd) y la cabeza de deteccion se ha reinicializado para dos clases. El entrenamiento se realizo partiendo de los pesos `PekingU/rtdetr_v2_r50vd` usando el `Trainer` de Hugging Face `transformers` durante 30 epocas, con batch de 8, learning rate de 2e-5, scheduler coseno, optimizador AdamW, `max_grad_norm=0.1` y precision fp32, sobre una GPU NVIDIA A100-SXM4-80GB.

El dataset de entrenamiento, `dataset_v2_coco`, es una conversion a formato COCO del `dataset_v2` original y contiene 2.623 imagenes de entrenamiento. La evaluacion se realiza sobre un conjunto de validacion bloqueado de 505 imagenes que incluye 439 instancias de `tank`, 202 de `armored_vehicle` (con 32 imagenes BMP-1 y 32 imagenes de dron Simuletic) y 137 imagenes aereas de VisDrone usadas como negativos duros. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que no es un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron para las clases `tank` y `armored_vehicle`.
- Deteccion end-to-end sin NMS, propia de la arquitectura RT-DETR.
- Robustez frente a negativos duros: solo 2 falsos positivos de 137 imagenes de VisDrone a umbral de confianza 0,25.
- Alto recall en la clase `tank` sobre imagenes de UAV (0,9212 a IoU 0,5) y recall perfecto (1,0000) en la subclase BMP-1.
- Capacidad de inferencia en formato ONNX ademas de `transformers`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo thinking.

## Casos de uso

- Vigilancia aerea automatizada: el modelo puede procesar flujos de imagenes capturadas por UAV para localizar vehiculos blindados en tiempo cuasi-real, aprovechando su latencia de 46,61 ms/imagen en A100 y su capacidad de deteccion end-to-end sin NMS.
- Analisis post-mision de imagenes de dron: dado su mAP@50 de 0,9359, resulta adecuado para el etiquetado y revision offline de grandes volumenes de capturas aereas en tareas de inteligencia o evaluacion.
- Filtrado de falsos positivos en escenarios civiles densos: con solo 2 falsos positivos sobre 137 imagenes de VisDrone a confianza 0,25, puede integrarse como segunda etapa de verificacion en pipelines que ya disparen alertas con modelos mas rapidos.
- Benchmarking de arquitecturas de deteccion: sirve como referencia reproducible de RT-DETRv2 frente a Ultralytics RT-DETR y D-FINE en el mismo conjunto de validacion bloqueado, util para equipos que evaluen que familia de detectores adoptar.
- Despliegue en estaciones de tierra (GCS): con 42,73 M de parametros y pesos ONNX, puede ejecutarse en GPUs de estacion de trabajo (RTX 5090, A100) para procesamiento batch de imagenes de reconocimiento.
- Investigacion en deteccion de objetos pequenos: la combinacion de backbone ResNet-50 con RT-DETRv2 y un dataset especifico de vistas cenitales lo hace util como punto de partida para fine-tuning en dominios aereos similares.
- Integracion en pipelines de transformers: al cargarse con la libreria `transformers`, se puede incorporar en flujos existentes de Hugging Face `Trainer` y `pipeline("object-detection")`.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes:

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,7370 |
| mAP@50 | 0,9359 |
| Tank AP@50 | 0,9234 |
| Armored Vehicle AP@50 | 0,9484 |
| UAV Tank Recall@0.5 | 0,9212 |
| BMP-1 Recall@0.5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 2/137 |
| Parametros | 42,73 M |
| Latencia en A100 (batch=1) | 46,61 ms/imagen |

Comparativa dentro de la familia evaluada por el autor:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| rtdetrv2-r50-v2 (este modelo) | 42,73 | 0,7370 | 0,9359 | 46,61 |
| dfine-medium-v2 | 19,44 | 0,7146 | 0,9170 | 42,24 |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | 39,00 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 42,73 M de parametros en fp32 los pesos ocupan aproximadamente 171 MB, por lo que el grueso del consumo vendra de las activaciones a 640 px.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (medida oficial de latencia, 46,61 ms/imagen). Tambien se menciona RTX 5090 en la familia de modelos evaluados.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no se han publicado mediciones especificas para esas tarjetas.
- Opciones de despliegue: `transformers` (pipeline `object-detection`), ONNX Runtime (el repo incluye pesos ONNX), y potencialmente TensorRT u otras herramientas de inferencia ONNX.
- Latencia y throughput: 46,61 ms/imagen en A100 con batch=1. No se han publicado cifras de throughput agregado ni latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/entrada | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| rtdetrv2-r50-v2 (este) | 42,73 | 640 px | 0,7370 | all-rights-reserved | Hugging Face |
| rfdetr-large-v2 | 33,62 | 728 px | 0,7868 | no disponible | no disponible |
| dfine-medium-v2 | 19,44 | 640 px | 0,7146 | no disponible | no disponible |
| rtdetr-l-v3 (Ultralytics) | 32,81 | 640 px | 0,4784 | no disponible | no disponible |

Frente a `rfdetr-large-v2`, este modelo ofrece menor precision global (0,7370 frente a 0,7868) y mayor latencia (46,61 frente a 16,43 ms), pero una AP@50 en vehiculo blindado ligeramente superior (0,9484 frente a 0,9459). Frente a `dfine-medium-v2`, gana en mAP@50-95 con mas del doble de parametros y una latencia similar. Frente a `rtdetr-l-v3` de Ultralytics, la diferencia es notable (0,7370 frente a 0,4784), lo que el autor atribuye a la distinta implementacion y linaje del modelo.

## Limitaciones y advertencias

- Licencia `all-rights-reserved`: no se permite uso comercial sin autorizacion expresa del autor; contactar con `yehor.tereshchenko@outlook.com`.
- El modelo esta entrenado exclusivamente para dos clases (`tank` y `armored_vehicle`); no detecta otras categorias y su uso fuera de ese dominio requiere reentrenamiento.
- El dataset de entrenamiento es reducido (2.623 imagenes) y especifico de vistas aereas, lo que puede limitar la generalizacion a otras condiciones de iluminacion, sensores o altitudes no representadas.
- Riesgo de sesgo por composicion del dataset: la presencia de imagenes BMP-1 y Simuletic puede sobrerrepresentar ciertos tipos de vehiculo.
- Riesgo de alucinacion en sentido amplio: como todo detector, puede producir falsos positivos en escenarios con objetos visualmente similares (vehiculos civiles, estructuras) pese al bajo recuento en negativos duros del benchmark.
- Sin datos publicados sobre rendimiento en GPUs de consumo ni en plataformas edge, por lo que la idoneidad para despliegue embarcado en dron no esta validada.
- La fecha de creacion del repositorio (2026-12-07) y el hecho de no tener descargas ni likes indican que el modelo es muy reciente y carece de validacion independiente por parte de la comunidad.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/rtdetrv2-r50-aerial-tank-v2
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Implementacion de referencia RT-DETRv2 en `transformers`: no disponible en la informacion proporcionada
- Paper de RT-DETRv2: no disponible en la informacion proporcionada
- Repositorio de Ultralytics RT-DETR (mencionado como comparativa): no disponible en la informacion proporcionada
- Dataset VisDrone (usado como negativos duros): no disponible en la informacion proporcionada
- Contacto del autor: yehor.tereshchenko@outlook.com
