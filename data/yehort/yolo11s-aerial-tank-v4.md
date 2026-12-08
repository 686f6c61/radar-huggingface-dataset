# yehort/yolo11s-aerial-tank-v4

## Resumen

YOLO11s Aerial Tank & Armored Vehicle Detector v4 es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante small (9,43 M de parametros), desarrollado por el usuario yehort y publicado en Hugging Face. Su proposito es detectar vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas captadas desde UAV o drones, una tarea de vision por computador con aplicaciones en vigilancia, analisis de imagenes satelitales y monitorizacion de escenarios.

La version v4 es un experimento de ablacion controlado frente a yolo11s-aerial-tank-v3-synth. La unica diferencia entre ambas es la composicion del dataset de entrenamiento: v4 incorpora 1.333 renders 3D path-traced genuinos y 164 imagenes de un dataset externo (Simuletic), ademas de las 4.123 imagenes reales y sinteticas 2D de v3, sumando 5.620 imagenes totales. El objetivo es medir el efecto de anadir datos sinteticos 3D realistas al pipeline de entrenamiento.

El modelo se distribuye con pesos en formato Ultralytics (compatible con exportacion a ONNX) y esta disenado para despliegue en dispositivos de borde como Jetson Orin Nano, aunque tambien se ha evaluado en GPU A100. La licencia es all-rights-reserved, lo que restringe severamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector one-stage anchor-free |
| Parametros totales | 9,43 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportacion ONNX disponible; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | Ultralytics .pt, ONNX |
| Resolucion de entrada | 640x640 |
| Clases | 0: tank, 1: armored_vehicle |
| Dataset de entrenamiento | dataset_v4 (5.620 imagenes) |
| Epocas de entrenamiento | 100 |
| Batch size | 24 |
| Hardware de entrenamiento | NVIDIA A100-SXM4-80GB |
| Latencia (A100, batch=1) | 27,07 ms/imagen |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante small, un detector one-stage de la familia Ultralytics que combina un backbone con bloques C3k2 y un cuello PAN-FPN con cabecera de deteccion anchor-free. Se parte de los pesos preentrenados `yolo11s.pt` y se realiza fine-tuning durante 100 epocas con batch de 24 e imagenes de 640x640 sobre una A100-SXM4-80GB.

El dataset v4 es una extension del dataset v3 (4.123 imagenes reales y sinteticas 2D compuestas) a la que se anaden 1.333 renders 3D path-traced del dataset `yehort/synthetic-3d-rendered-aerial-tank-v1` y 164 imagenes del dataset externo `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset` (muestra gratuita bajo CC BY-NC 4.0). El diseno experimental aísla el efecto de los datos sinteticos 3D frente a v3, que usa la misma arquitectura y tamano pero sin renders 3D. No se documenta el uso de tecnicas de aumento adicionales, destilacion ni optimizaciones de decodificacion especulativa.

## Capacidades

- Deteccion de dos clases en imagenes aereas: carros de combate (`tank`) y vehiculos blindados (`armored_vehicle`).
- Deteccion en imagenes captadas desde UAV y drones, con robustez frente a angulos cenitales y oblicuos.
- Discriminacion frente a negativos duros: 0 falsos positivos sobre 137 imagenes aereas de VisDrone con `conf=0.25`.
- Alta sensibilidad en recall: 0,9515 para carros en escenarios UAV y 0,9697 para BMP-1.
- Exportacion a ONNX para despliegue en runtime no-PyTorch.
- Inferencia en dispositivos de borde (Jetson Orin Nano) gracias a su bajo numero de parametros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar el flujo de video de un UAV en tiempo real para detectar carros y blindados en el terreno, aprovechando su latencia de 27 ms en A100 y su diseno para Jetson Orin Nano.
- Analisis de imagenes satelitales: integracion en pipelines de teledeteccion para inventariar vehiculos militares en zonas de conflicto, con la ventaja de los 0 falsos positivos sobre negativos duros de VisDrone.
- Monitorizacion de fronteras y control de armamento: deteccion automatica de concentraciones de vehiculos blindados en imagenes aereas para alertas tempranas.
- Evaluacion de danos post-conflicto: identificacion de vehiculos destruidos o abandonados en imagenes de dron para analisis humanitario.
- Investigacion en vision por computador: el modelo sirve como baseline de ablacion para estudiar el impacto de datos sinteticos 3D en deteccion aerea, dado que comparte arquitectura con v3 y solo cambia el dataset.
- Despliegue en sistemas embebidos de bajo consumo: al tener 9,43 M de parametros y exportacion ONNX, puede ejecutarse en Jetson Orin Nano u Orin NX en escenarios de vigilancia autonoma.
- Verificacion de cumplimiento de tratados: deteccion de vehiculos militares en imagenes de verificacion aerea, siempre que la licencia lo permita (actualmente restringida).

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion fijo de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,5731 |
| mAP@50 | 0,8958 |
| Tank AP@50 | 0,8898 |
| Armored Vehicle AP@50 | 0,9019 |
| UAV Tank Recall@0.5 | 0,9515 |
| BMP-1 Recall@0.5 | 0,9697 |
| Hard-Negative FP (conf=0.25) | 0/137 |
| Latencia A100 (batch=1) | 27,07 ms/imagen |

Comparativa dentro de la familia del autor (mismo benchmark):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 46,61 |
| dfine-medium-v2 | 19,44 | 0,7146 | 0,9170 | 42,24 |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | 39,00 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |
| yolo26m-v3 | 21,78 | 0,5894 | 0,9200 | 14,60 |
| yolo11s-v4 (este modelo) | 9,43 | 0,5731 | 0,8958 | 27,07 |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 8,68 |

La version v4 mejora a v3 en mAP@50-95 (+0,022) y mAP@50 (+0,023), confirmando el beneficio de anadir renders 3D, aunque queda por debajo de detectores transformer como dfine-small-v2 (mAP@50-95 0,7100) y rfdetr-large-v2 (0,7868).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 9,43 M de parametros; en FP16 aproximadamente 0,5 GB. La resolucion de entrada 640x640 domina el consumo de memoria de activaciones.
- GPU recomendadas: NVIDIA A100 (27,07 ms/imagen medida), RTX 5090, RTX 4090. Para despliegue en borde: Jetson Orin Nano y Orin NX (segmentos objetivo del autor).
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, etc.).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (exportacion desde Ultralytics), posible conversion a otros runtimes via ONNX.
- Latencia y throughput: 27,07 ms/imagen en A100 batch=1; en Jetson Orin Nano no se reporta latencia especifica, aunque el modelo esta disenado para ese segmento. El throughput en A100 se estima en torno a 37 imagenes/s en batch=1.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50-95 | mAP@50 | Licencia | Despliegue |
|---|---:|---:|---:|---|---|
| yolo11s-v4 (este) | 9,43 | 0,5731 | 0,8958 | all-rights-reserved | Ultralytics, ONNX |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | all-rights-reserved | Ultralytics, ONNX |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | no disponible | RT-DETR/D-FINE |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | no disponible | Ultralytics |

Frente a dfine-small-v2 (tamano comparable, 10,21 M), el modelo de este repositorio queda 0,137 por debajo en mAP@50-95, aunque dfine-small-v2 tiene una latencia mayor (39,00 ms frente a 27,07 ms en A100). Frente a yolo26n-v3, con solo 2,53 M de parametros, la diferencia en mAP@50-95 es de 0,025 a favor de yolo26n-v3, lo que sugiere que la familia YOLO26 puede ofrecer mejor relacion precision/tamano en este benchmark concreto.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial, redistribucion ni modificacion sin autorizacion expresa del autor. Contacto indicado: yehor.tereshchenko@outlook.com.
- Solo detecta dos clases (`tank` y `armored_vehicle`); no es un detector generalista.
- Entrenado principalmente con datos sinteticos (2D compuestos y 3D path-traced) mas una muestra limitada de datos reales; el dominio real puede degradar el rendimiento fuera de la distribucion de validacion.
- El benchmark de validacion es propio del autor y no ha sido verificado de forma independiente; los resultados pueden no generalizar a otros conjuntos.
- Riesgo de falsos negativos en condiciones de oclusion, camuflaje, mala iluminacion o resolucion muy baja, no cuantificado en la model card.
- El uso en aplicaciones militares o de vigilancia plantea consideraciones eticas y legales que el autor no aborda.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a condiciones meteorologicas o estacionales.
- La fecha de creacion del repositorio (2026-12-07) y el hecho de tener 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11s-aerial-tank-v4
- Dataset sintetico 3D: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Dataset sintetico 2D compuesto: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset externo Simuletic: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
