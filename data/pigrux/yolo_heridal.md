# Pigrux/yolo_heridal

## Resumen

YOLO11n ajustado con HERIDAL es un detector de objetos de una sola clase (persona) especializado en imagenes aereas capturadas con dron en entornos naturales. Lo desarrolla Pigrux como proyecto final de la asignatura Aplicaciones y Servicios en la Nube de la Maestria en Sistemas Computacionales del ITESO, y parte de `yolo11n.pt` de Ultralytics preentrenado en COCO, sobre el que se aplica un ajuste fino supervisado con el dataset HERIDAL (imagenes de busqueda y rescate en terreno mediterraneo). El modelo resuelve un problema concreto: localizar personas en fotografias de dron de alta resolucion donde los individuos ocupan pocos pixeles y los detectores genericos fallan estrepitosamente (el YOLO11n sin ajuste cae a AP@0.5 = 0.104 en este dominio).

La relevancia practica del modelo esta en su pipeline de inferencia: no se aplica sobre la foto completa, sino sobre mosaicos de 3 x 3 con 15 % de solape, lo que preserva la escala de las personas y permite alcanzar AP@0.5 = 0.803 en el conjunto de prueba de HERIDAL, muy por encima de alternativas comerciales como Amazon Rekognition (0.505). Se distribuye en dos formatos: pesos PyTorch de Ultralytics (`best.pt`) y un ONNX con entrada fija de 1536 x 1536 pensado para ejecucion en AWS Lambda sobre CPU arm64.

Se trata de un modelo pequeno (variante nano de YOLO11, aproximadamente 2,6 M de parametros en la version base) y ligero, disenado para despliegue serverless de bajo coste mas que para competicion de benchmarks generales. Su alcance es deliberadamente estrecho: una unica clase, un unico dominio visual y una licencia AGPL-3.0 heredada de Ultralytics que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora YOLO11n (Ultralytics), single-stage, anchor-free |
| Parametros totales | no disponible (YOLO11n base: ~2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportable a ONNX; cuantizacion no documentada) |
| Idiomas soportados | no aplica (deteccion visual, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) y `person.onnx` (ONNX, entrada 1536 x 1536) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n de Ultralytics, una red convolucional single-stage con cabeza de deteccion sin anclas (anchor-free) y asignacion dinamica de etiquetas. Se parte de los pesos preentrenados en COCO y se realiza ajuste fino supervisado con Ultralytics 8.4.226 sobre el dataset HERIDAL en su version PASCAL VOC de Pyrro (Zenodo). El conjunto se divide en 1.391 imagenes de entrenamiento, 155 de validacion y 101 de prueba (estas ultimas no tocadas durante el desarrollo). Cada imagen se fragmenta en 3 x 3 mosaicos con 15 % de solape antes de entrar a la red, de modo que el modelo ve a las personas al mismo tamano relativo que tendran en produccion.

La configuracion de entrenamiento usa `imgsz=1536`, 100 epocas con `patience=20` (no se activo), batch automatico de 14, optimizador auto (AdamW con LR maxima aproximada de 0.002), 3 epocas de calentamiento, `flipud=0.5`, AMP y semilla fija 0. El entrenamiento se completo en 63 minutos en una RTX 5090 de 24 GB, con la mejor epoca en la 84. No se documenta uso de RLHF ni de tecnicas de alineacion, algo esperable en un detector visual. La innovacion tecnica relevante no esta en la arquitectura sino en el pipeline: division en mosaicos, inferencia por mosaico a 1536 px, NMS intra-mosaico con IoU 0.45 y union inter-mosaico tipo SAHI (se fusionan cajas cuando la interseccion cubre al menos la mitad de la menor).

## Capacidades

- Deteccion de personas en imagenes aereas RGB capturadas con dron en paisajes naturales (una unica clase: `persona`).
- Inferencia sobre mosaicos de alta resolucion (hasta 1536 x 1536 por recorte) con agregacion de cajas entre mosaicos.
- Exportacion a ONNX con entrada fija `[1, 3, 1536, 1536]` en float32 normalizado [0, 1] y letterbox con relleno gris 114.
- Salida tensorial `[1, 5, 48384]` con centro x, centro y, ancho, alto y puntuacion de persona por prediccion.
- NMS no incluido en el grafo ONNX: debe aplicarse externamente (IoU 0.45 intra-mosaico y fusion SAHI entre mosaicos).
- Ejecucion en CPU arm64 (AWS Lambda con 3.008 MB de memoria) sin dependencia de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion de objetos.

## Casos de uso

- Busqueda y rescate en entornos naturales: el modelo se integra en un pipeline serverless (S3 -> SQS -> Lambda -> DynamoDB -> SNS) donde cada fotografia subida por un dron se trocea en 9 mosaicos, se infiere en ONNX sobre CPU y las detecciones se persisten y notifican por correo al equipo de rescate, acelerando el triaje humano de cientos de imagenes.
- Triaje automatico de barridos fotograficos: dado un vuelo completo de un dron sobre una zona de busqueda, el modelo prioriza las fotografias con detecciones de alta confianza para que el operador las revise primero, reduciendo el tiempo medio de localizacion.
- Monitorizacion de aforo en espacios naturales: sobre imagenes aereas de playas, senderos o areas recreativas se pueden contar personas por recorte y agregar los resultados para estimar densidad, siempre con revision humana dado el riesgo de falsos positivos en rocas y sombras.
- Apoyo a equipos de proteccion civil y emergencias: integrado como capa de preprocesado en plataformas de gestion de incidentes, marca automaticamente candidatos en las imagenes recibidas antes de que un analista las abra.
- Investigacion en vision aerea aplicada a salvamento: sirve como baseline reproducible (pesos, dataset, configuracion y metrica documentados) para comparar nuevas tecnicas de deteccion de personas en imagenes de dron.
- Docencia y proyectos academicos de cloud: el modelo es un ejemplo completo de despliegue serverless con inferencia ONNX en Lambda, util para asignaturas de arquitecturas cloud y MLOps por su bajo coste y su trazabilidad de metricas.
- Vigilancia de zonas restringidas o peligrosas: deteccion de presencia humana en areas de acceso prohibido (canteras, laderas con riesgo de desprendimiento) a partir de vuelos periodicos, con alerta cuando el numero de detecciones supera un umbral.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba de HERIDAL (101 fotos, 337 personas), medidos por foto completa con 3 x 3 mosaicos y la union de cajas de produccion. Criterio Pascal VOC (IoU >= 0.5).

| Confianza minima | Recall | Precision | F1 |
|---|---|---|---|
| 0.25 | 0.834 | 0.846 | 0.840 |
| 0.50 | 0.792 | 0.908 | 0.846 |
| 0.70 | 0.727 | 0.935 | 0.818 |

AP@0.5 global en prueba: 0.803.

Comparativa en las mismas 101 fotos, 3 x 3 mosaicos y confianza minima 0.25:

| Detector | AP@0.5 | Recall | Precision |
|---|---|---|---|
| Este modelo | 0.803 | 0.834 | 0.846 |
| Amazon Rekognition (DetectLabels) | 0.505 | 0.570 | 0.736 |
| YOLO11n de COCO sin ajuste | 0.104 | 0.119 | 0.755 |

Validacion de Ultralytics por mosaico (no comparable directamente con la tabla de prueba): mAP50 = 0.950, mAP50-95 = 0.658, precision 0.897, recall 0.929.

Latencia: aproximadamente 11 segundos por fotografia de 4000 x 3000 (9 mosaicos) en AWS Lambda arm64 con 3.008 MB de memoria y solo CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de YOLO11n y la entrada de 1536 x 1536, el uso es bajo (del orden de pocos GB en FP32 en GPU).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una RTX 5090 de 24 GB, pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Despliegue en CPU: validado en AWS Lambda arm64 con 3.008 MB de memoria y ~11 s por foto de 4000 x 3000.
- Opciones de despliegue: Ultralytics (PyTorch) para `best.pt`, onnxruntime para `person.onnx`; exportable a otros formatos via Ultralytics (TensorRT, OpenVINO, CoreML, etc.), aunque no se documentan en la model card.
- Latencia y throughput: ~11 s por fotografia completa (9 mosaicos) en Lambda CPU; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en HERIDAL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pigrux/yolo_heridal | YOLO11n (~2,6 M) | 1536 x 1536 por mosaico | AP@0.5 = 0.803 | AGPL-3.0 | Hugging Face |
| YOLO11n (COCO, sin ajuste) | ~2,6 M | 1536 x 1536 por mosaico | AP@0.5 = 0.104 | AGPL-3.0 | Ultralytics |
| Amazon Rekognition (DetectLabels) | no disponible | imagen completa gestionada | AP@0.5 = 0.505 | propietaria (servicio) | AWS |

No se dispone de datos de otros detectores de personas en imagenes aereas (por ejemplo, variantes de YOLOv8 ajustadas a HERIDAL) en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion restringida a HERIDAL: paisajes mediterraneos, luz diurna, RGB y alturas de vuelo de aproximadamente 40 a 65 m. En otros terrenos, condiciones de iluminacion, camaras o altitudes el rendimiento puede degradarse de forma significativa.
- Falsos positivos documentados con rocas, sombras y objetos diversos, especialmente a confianzas bajas; conviene operar con umbrales de 0.5 o superiores si se prioriza precision (0.908 a costa de recall 0.792).
- Personas situadas en el borde entre dos mosaicos pueden generar dos cajas duplicadas; la fusion SAHI mitiga pero no elimina el problema.
- No es un sustituto de la revision humana en una mision de busqueda real: el autor lo presenta explicitamente como herramienta de apoyo al triaje.
- Licencia AGPL-3.0 heredada de Ultralytics: cualquier uso en red o distribucion del software derivado obliga a liberar el codigo bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- El dataset HERIDAL usado para el entrenamiento se distribuye en Zenodo con CC BY 3.0, lo que anade obligacion de atribucion si se redistribuye el modelo o se publican resultados derivados.
- Una unica clase (`persona`): no detecta vehiculos, animales ni otros objetos de interes en rescate.
- Sin NMS embebido en el ONNX: un integrador que cargue el modelo sin aplicar NMS obtendra salidas crudas inutilizables; es un paso obligatorio del pipeline.
- Sin datos publicados sobre sesgos demograficos, robustez frente a oclusiones severas o comportamiento nocturno/infrarrojo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pigrux/yolo_heridal
- Repositorio de Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Paper de HERIDAL (Božić-Štulić et al., IJCV 2019): https://doi.org/10.1007/s11263-019-01177-1
- Dataset HERIDAL en formato keras-retinanet PASCAL VOC (Pyrro, Zenodo 2021): https://doi.org/10.5281/zenodo.5662350
