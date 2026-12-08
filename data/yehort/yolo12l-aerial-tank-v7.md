# yehort/yolo12l-aerial-tank-v7

## Resumen

yolo12l-aerial-tank-v7 es un modelo de deteccion de objetos basado en la arquitectura YOLOv12 en su variante `l` (large), desarrollado por el usuario yehort y publicado en Hugging Face. Esta especializado en la deteccion de vehiculos militares —concretamente dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado)— en imagenes aereas capturadas desde UAV o drones. El modelo se distribuye con la libreria Ultralytics y pesos en formato PyTorch (`.pt`) y ONNX.

El modelo representa la septima iteracion (v7) de una linea de trabajo centrada en mejorar la generalizacion mediante la incorporacion de datos reales. Segun la model card, el conjunto de entrenamiento combina imagenes sinteticas y fotografias reales auditadas manualmente, lo que lo convierte en la version con mayor proporcion de datos reales de toda la familia v1-v7. Con 26,39 millones de parametros, se posiciona como un detector de gama media-alta orientado a estaciones terrestres de control (GCS) con GPUs de clase A100 o RTX 5090.

La relevancia de este modelo radica en su nicho altamente especifico: la deteccion aerea de vehiculos militares, una tarea con aplicaciones en analisis de imagenes satelitales, vigilancia con drones y evaluacion de escenarios. Su licencia "all-rights-reserved" y su tematica militar lo convierten en un caso de estudio interesante sobre los limites del uso comercial y etico de modelos open source publicados en plataformas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12 (variante `l`, large), detector de una etapa basado en CNN/transformer hibrido segun la familia Ultralytics |
| Parametros totales | 26,39 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` y ONNX; cuantizacion INT8/FP16 posible via exportacion Ultralytics, no documentada en la model card) |
| Idiomas soportados | No aplica (modelo de vision; etiquetas de clase en ingles: `tank`, `armored_vehicle`) |
| Licencia | All Rights Reserved (licencia `other`, nombre `all-rights-reserved`) |
| Formato de pesos | PyTorch (`.pt`) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `yolo12l.pt` (26,39 M de parametros) y se afina sobre el `dataset_v7`, compuesto por 10.838 imagenes de entrenamiento. Este dataset combina la mezcla sintetica/real del `dataset_v6` con 448 fotografias reales de tanques procedentes de una extraccion Mendeley, que fueron auditadas visualmente y sobremuestreadas 3x hasta 1.344 copias. La auditoria de las 3.000 imagenes originales de Mendeley revelo aproximadamente un 85% de contaminacion (deriva de etiquetas, CGI de videojuegos, modelos a escala), por lo que solo se conservaron fotografias verificadas como reales, documentadas en el dataset `yehort/real-tank-images-mendeley-filtered-v1`.

El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB durante 100 epocas. Las aumentaciones aplicadas incluyen mosaic, escalado de 0,25x a 1,75x, rotacion de 45 grados, perspectiva y cizalladura, jitter HSV fuerte, y transformaciones de Albumentations (blur, escala de grises, CLAHE). La receta de aumentacion es identica en toda la familia de modelos para permitir comparaciones justas. La innovacion principal respecto a versiones anteriores (v1-v6) es la incorporacion de datos reales sobremuestreados, que segun el autor mejora materialmente la generalizacion a este tamano de modelo.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` (indice 0) y `armored_vehicle` (indice 1).
- Deteccion especifica de BMP-1 (vehiculo blindado de origen sovietico) con una recall@0.5 de 0,9394 en el benchmark de validacion.
- Deteccion de tanques en imagenes aereas de UAV con recall@0.5 de 0,9697.
- Robustez frente a negativos duros (hard negatives) de tipo aereo: solo 3 falsos positivos de 137 imagenes VisDrone a confianza 0,25.
- Inferencia en formato ONNX, lo que facilita el despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision por computador).
- No dispone de modo thinking, vision generativa, audio ni capacidades multimodales mas alla de la deteccion de objetos.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar flujos de video o imagenes capturadas por UAV para detectar y localizar carros de combate y vehiculos blindados en tiempo real, aprovechando su recall@0.5 de 0,9697 en tanques aereos y su baja tasa de falsos positivos en escenas aereas complejas.
- Analisis de imagenes satelitales: integrado en pipelines de teledeteccion para inventariar vehiculos militares en imagenes de alta resolucion, con la ventaja de estar entrenado especificamente en perspectiva aerea y oblicua.
- Monitorizacion de conflictos y verificacion de OSINT: organizaciones de verificacion pueden usar el modelo para asistir en la identificacion de concentraciones de vehiculos blindados en imagenes publicas, siempre que la licencia lo permita (requiere contacto con el autor).
- Evaluacion de escenarios y simulacion militar: el modelo puede emplearse en entornos de entrenamiento sintetico para etiquetar automaticamente datos generados por simuladores 3D, gracias a su entrenamiento con imagenes renderizadas oblicuas.
- Investigacion en deteccion de objetos aereos: sirve como baseline para comparar arquitecturas YOLO frente a transformers (DETR, RT-DETR, D-FINE) en tareas de deteccion aerea de vehiculos militares, con metricas publicadas en la model card.
- Control de fronteras y seguridad perimetral: en aplicaciones de vigilancia con drones, el modelo puede alertar sobre la presencia de vehiculos blindados en zonas restringidas, aunque su licencia restrictiva limita el uso comercial directo.
- Despliegue en estaciones de control terrestre (GCS): con 26,39 M de parametros y 36,28 ms/imagen en A100, es adecuado para estaciones con GPUs de clase RTX 5090 o A100 que requieran procesamiento por lotes de imagenes aereas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de validacion aereo bloqueado de 505 imagenes (439 tanques, 202 vehiculos blindados, 32 BMP-1, 32 imagenes aereas de tanque Simuletic UAV y 137 negativos duros VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,6664 |
| mAP@50 | 0,9354 |
| Tank AP@50 | 0,9297 |
| Armored Vehicle AP@50 | 0,9410 |
| UAV Tank Recall@0.5 | 0,9697 |
| BMP-1 Recall@0.5 | 0,9394 |
| Hard-Negative FP (conf=0,25) | 3/137 |
| Parametros | 26,39 M |
| Latencia A100 (batch=1) | 36,28 ms/imagen |

En la clasificacion completa de la familia (21 modelos), `yolo12l-v7` ocupa la posicion 8 con un mAP@50-95 de 0,6664, superando a `yolo11x-v5` (0,6516), `yolo12l-v5` (0,6335) y `yolo11l-v5` (0,6285), pero por debajo de los modelos basados en transformers como `rfdetr-large-v2` (0,7868), `dfine-large-v2` (0,7548) y `dfine-xlarge-v2` (0,7374).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,39 M de parametros, la inferencia en FP32 requiere aproximadamente 100-150 MB de VRAM para los pesos, mas el espacio para activaciones y batches (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en el entrenamiento y benchmark, 36,28 ms/imagen), RTX 5090 (tier GCS-YOLO segun la model card), y GPUs de gama alta para estaciones de control terrestre.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 3090 y similares con al menos 8 GB de VRAM, aunque no se han publicado latencias para estas GPUs.
- Opciones de despliegue: Ultralytics (nativo, `.pt`), ONNX Runtime (pesos ONNX incluidos), y potencialmente TensorRT o OpenVINO mediante exportacion desde Ultralytics (no documentado).
- Latencia y throughput: 36,28 ms/imagen en A100 con batch=1. No se han publicado datos de throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Licencia | Latencia A100 (ms/img) |
|---|---:|---:|---:|---|---:|
| `yolo12l-v7` (este modelo) | 26,39 | 0,6664 | 0,9354 | All Rights Reserved | 36,28 |
| `yolo26m-v5` | 21,78 | 0,6671 | 0,9358 | No disponible | 25,85 |
| `yolo11x-v5` | 56,88 | 0,6516 | 0,9243 | No disponible | 34,64 |
| `dfine-large-v2` | 31,08 | 0,7548 | 0,9467 | No disponible | 58,22 |
| `rfdetr-large-v2` | 33,62 | 0,7868 | 0,9493 | No disponible | 16,43 |

El modelo se situa en la zona media de la tabla: supera a otros YOLO de la misma familia pero queda por debajo de los transformers especializados (D-FINE, RF-DETR) en precision, aunque con una latencia competitiva frente a D-FINE.

## Limitaciones y advertencias

- Licencia "all-rights-reserved": el uso comercial, la redistribucion y la modificacion estan restringidos; es necesario contactar con el autor (`yehor.tereshchenko@outlook.com`) para cualquier uso mas alla de la evaluacion.
- Sesgo de dominio: el modelo esta entrenado exclusivamente en imagenes aereas y oblicuas de vehiculos militares; su rendimiento en perspectiva a nivel de suelo, en otros tipos de vehiculos o en escenas civiles no esta documentado y probablemente sea deficiente.
- Riesgo de falsos positivos en escenas aereas con objetos similares (otros vehiculos grandes, estructuras); aunque el benchmark reporta solo 3 falsos positivos de 137 negativos duros, no se han evaluado otros dominios.
- Contaminacion del dataset original: el autor documenta que aproximadamente el 85% de las imagenes de la extraccion Mendeley inicial eran invalidas, lo que sugiere que la calidad de los datos reales es un factor critico y limitante.
- Solo dos clases: no detecta otros tipos de vehiculos militares (artilleria, vehiculos de transporte, infanteria) ni distingue subtipos mas alla de la recall especifica para BMP-1 reportada.
- Sin datos de rendimiento en GPUs de consumo: la latencia solo esta publicada para A100, lo que limita la planificacion de despliegues en hardware mas asequible.
- Tematica sensible: la aplicacion militar del modelo puede estar sujeta a regulaciones de exportacion y control de armas en distintas jurisdicciones; el usuario debe verificar el cumplimiento normativo antes de cualquier uso.
- No se han publicado resultados de benchmarks en la informacion disponible sobre sesgos demograficos o geograficos, al no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo12l-aerial-tank-v7
- Dataset de imagenes reales filtradas: https://huggingface.co/datasets/yehort/real-tank-images-mendeley-filtered-v1
- Dataset de imagenes aereas renderizadas 3D oblicuas: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Repositorio Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Documentacion YOLOv12 (Ultralytics): https://docs.ultralytics.com/models/yolo12/
- Contacto del autor: yehor.tereshchenko@outlook.com
