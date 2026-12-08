# yehort/yolo11x-aerial-tank-v5

## Resumen

yolo11x-aerial-tank-v5 es un detector de objetos basado en la arquitectura YOLO11 en su variante extra-large (x), publicado por el usuario yehort en Hugging Face. El modelo esta especializado en la deteccion de vehiculos militares (concretamente las clases `tank` y `armored_vehicle`) en imagenes aereas capturadas desde UAV o dron, y esta pensado para su despliegue en un puesto de control en tierra (GCS) equipado con una RTX 5090 Laptop, donde prima la precision de deteccion sobre la latencia de inferencia.

El modelo parte de los pesos preentrenados oficiales `yolo11x.pt` (56,88 millones de parametros) y se afina sobre un dataset hibrido que combina imagenes aereas reales con renders sinteticos 3D generados en Blender/Cycles y refinados mediante difusion. El objetivo declarado es mejorar la deteccion de blindados en condiciones de vision oblicua y angulos poco frecuentes, un escenario tipico de la vigilancia con dron donde los datasets aereos convencionales rinden peor.

Se trata de un modelo de nicho, con licencia all-rights-reserved, cero descargas y cero likes en el momento de redactar esta ficha, y con un rendimiento (mAP@50-95 de 0,6516) que queda por debajo de alternativas transformer de la misma familia como rfdetr-large-v2 o dfine-large-v2 en el benchmark interno del autor. Su interes es, por tanto, documental y de referencia para quienes trabajen en deteccion aerea de vehiculos militares con la familia Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante x, CNN de deteccion en una etapa) |
| Parametros totales | 56,88 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (repo con pesos ONNX; se infiere soporte de FP16/INT8 via exportacion Ultralytics, no confirmado en la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (tag declarado); pesos Ultralytics `.pt` no confirmados en el repo |
| Tamano del repositorio | 0,3 GB |
| Clases detectadas | `0: tank`, `1: armored_vehicle` |
| Resolucion de entrada | 640 px (imgsz) |
| Dataset de entrenamiento | yehort/oblique-realistic-3d-rendered-aerial-tank-v1 (hibrido real + sintetico 3D + difusion) |
| Imagenes de entrenamiento | 8.320 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante `x`, una red neuronal convolucional de deteccion en una sola etapa con cabeza de prediccion densa, entrenada mediante la libreria Ultralytics. Se parte de los pesos preentrenados `yolo11x.pt` (56,88 M de parametros) y se realiza un fine-tuning sobre el dataset `v5`, compuesto por 8.320 imagenes de entrenamiento que mezclan datos aereos reales con datos sinteticos generados mediante dos vias: renders 3D path-traced en Blender/Cycles (con modelos PBR reales de tanques, arboles realistas y una camara oblicua de dron sesgada hacia angulos frontales y laterales poco profundos) y un refinamiento hibrido 3D + difusion. Este sesgo hacia angulos oblicuos es la innovacion principal del trabajo, ya que busca cubrir el regimen de vision tipico de un dron en vuelo rasante que los datasets aereos cenitales no representan bien.

El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB durante 100 epocas, con dos interrupciones y reanudaciones mediante `model.train(resume=True)`; el ultimo tramo supuso 76 epocas adicionales y 6,05 horas de computo. Las augmentaciones aplicadas incluyen mosaic, escalado de 0,25x a 1,75x, rotacion de 45 grados, perspectiva y shear, jitter HSV fuerte y transformaciones de Albumentations (blur, escala de grises, CLAHE), con una receta identica a la del resto de la familia de modelos del autor para permitir comparaciones justas. No se documenta uso de RLHF ni DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes aereas en dos clases: `tank` y `armored_vehicle`.
- Deteccion robusta en angulos de vision oblicuos y poco profundos, gracias al sesgo de la camara sintetica del dataset.
- Inferencia en formato ONNX, exportable a otros runtimes compatibles con Ultralytics.
- Discriminacion de negativos duros: solo 1 falso positivo sobre 137 imagenes aereas de VisDrone sin vehiculos militares a confianza 0,25.
- Buen recall en subclases especificas: 0,9576 en tanques de UAV y 0,9394 en BMP-1.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion.

## Casos de uso

- Vigilancia con dron en tiempo real desde un GCS: el modelo se integra en el pipeline de video de un dron y detecta tanques y blindados en cada fotograma; su latencia de 34,64 ms/imagen en A100 lo hace viable para procesamiento casi en directo en un puesto de control con GPU dedicada.
- Analisis forense de imagenes satelitales o aereas post-mision: se puede ejecutar en lote sobre capturas historicas para inventariar vehiculos militares en una zona, aprovechando el alto recall en BMP-1 (0,9394) para no perder blindados de ese tipo.
- Filtrado de falsos positivos en sistemas de alerta temprana: gracias a su baja tasa de falsos positivos sobre negativos duros (1/137), puede usarse como segunda etapa de verificacion en un pipeline donde un detector mas rapido propone candidatos y este modelo confirma.
- Entrenamiento de modelos mas ligeros por destilacion: al ser la variante `x` de mayor precision de la familia YOLO11 del autor, sirve como profesor para destilar conocimiento hacia variantes `s`, `m` o `n` desplegables en Jetson Orin Nano.
- Investigacion en deteccion aerea con datos sinteticos: el modelo y su dataset asociado permiten estudiar el impacto del renderizado 3D path-traced y del refinamiento por difusion en la precision de deteccion sobre datos reales.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: la model card lo situa explicitamente en una RTX 5090 Laptop, por lo que encaja en escenarios de campo donde no hay acceso a GPU de centro de datos pero si a hardware consumer potente.
- Benchmarking interno de arquitecturas de deteccion: sirve como referencia YOLO11x dentro del leaderboard del autor para comparar contra rfdetr, dfine y rtdetr en la misma tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de validacion aereo bloqueado de 505 imagenes (439 tanques, 202 blindados, 32 BMP-1, 32 imagenes sinteticas de UAV y 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,6516 |
| mAP@50 | 0,9243 |
| Tank AP@50 | 0,9179 |
| Armored Vehicle AP@50 | 0,9306 |
| UAV Tank Recall@0,5 | 0,9576 |
| BMP-1 Recall@0,5 | 0,9394 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Latencia en A100 (batch=1) | 34,64 ms/imagen |

En el leaderboard completo de la familia, yolo11x-v5 ocupa la posicion 8 de 22, por detras de rfdetr-large-v2 (mAP@50-95 0,7868), dfine-large-v2 (0,7548), dfine-xlarge-v2 (0,7374), rtdetrv2-r50-v2 (0,7370), dfine-medium-v2 (0,7146), dfine-small-v2 (0,7100) y yolo26m-v5 (0,6671), y por delante de yolo11l-v5 (0,6285) y yolo11s-v6 (0,6152). Cabe senalar que varios de esos modelos usan el dataset `v2`, no el `v5`, por lo que la comparacion no es estrictamente equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 56,88 M de parametros en FP32 se puede estimar en torno a 0,25-0,5 GB de pesos, y en FP16 aproximadamente la mitad, mas el consumo de activaciones segun el tamano de lote.
- GPU de referencia del autor: NVIDIA A100-SXM4-80GB para entrenamiento; RTX 5090 Laptop como objetivo de despliegue en el GCS.
- Cabe en GPU consumer: si, en tarjetas de gama media-alta con suficiente VRAM para el lote y la resolucion de entrada (640 px); la model card no especifica minimos.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, TensorRT), y por herencia de Ultralytics, exportacion a otros formatos como TensorRT, OpenVINO o TFLite, aunque no se confirman en el repo.
- Latencia: 34,64 ms/imagen en A100 con batch=1 (aproximadamente 29 imagenes por segundo).
- Throughput: no disponible para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Imgsz | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| yolo11x-aerial-tank-v5 | 56,88 | 640 | 0,6516 | 0,9243 | all-rights-reserved | Hugging Face (0 descargas) |
| rfdetr-large-v2 | 33,62 | 728 | 0,7868 | 0,9493 | no disponible | mismo autor |
| dfine-large-v2 | 31,08 | 640 | 0,7548 | 0,9467 | no disponible | mismo autor |
| yolo26m-v5 | 21,78 | 640 | 0,6671 | 0,9358 | no disponible | mismo autor |
| yolo11l-v5 | 25,31 | 640 | 0,6285 | 0,9273 | no disponible | mismo autor |

Los modelos de la comparativa pertenecen a la misma familia del autor y se evaluan sobre el mismo benchmark bloqueado, aunque rfdetr-large-v2, dfine-large-v2 y dfine-xlarge-v2 se entrenaron con el dataset `v2` y no con el `v5`, lo que limita la equivalencia. En terminos de precision bruta, rfdetr-large-v2 supera a yolo11x-v5 en mAP@50-95 con un 40 % menos de parametros y menos de la mitad de latencia en A100 (16,43 ms frente a 34,64 ms).

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial, redistribucion ni modificacion sin autorizacion expresa del autor; contactar con yehor.tereshchenko@outlook.com.
- Modelo de nicho con cero descargas y cero likes: no hay validacion independiente de los resultados publicados.
- El benchmark es interno y propietario (505 imagenes del propio autor), no un estandar publico como COCO o VisDrone completo; los numeros no son directamente comparables con la literatura.
- Solo detecta dos clases (`tank` y `armored_vehicle`); no cubre otros vehiculos militares, infanteria, artilleria ni objetivos civiles.
- Dependencia fuerte de datos sinteticos: aunque el autor reporta buen rendimiento en datos reales, el sesgo del renderizado 3D puede no generalizar a condiciones de iluminacion, clima o sensores distintos a los del dataset.
- Riesgo de alucinacion (falsos positivos) en escenarios visualmente similares a blindados; aunque la tasa en negativos duros es baja (1/137), no se han publicado estudios de robustez ante oclusiones, camuflaje o danos en el vehiculo.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de VLM.
- No se documentan sesgos demograficos (no aplica), pero si un sesgo geografico y de dominio: el dataset esta centrado en vehiculos tipo tanque y BMP-1, probablemente de un conflicto concreto.
- Formato de pesos limitado a ONNX en el repo: no se confirma la disponibilidad de pesos `.pt` de Ultralytics, lo que puede complicar el reentrenamiento o el ajuste fino.
- Fecha de creacion en 2026 y actualizacion inmediata: no hay historial de mantenimiento ni issues resueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11x-aerial-tank-v5
- Dataset asociado: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Documentacion Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Contacto del autor: yehor.tereshchenko@outlook.com
