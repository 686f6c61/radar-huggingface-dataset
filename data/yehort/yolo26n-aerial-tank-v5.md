# yehort/yolo26n-aerial-tank-v5

## Resumen

YOLO26n Aerial Tank & Armored Vehicle Detector v5 es un modelo de deteccion de objetos de la familia YOLO26-nano, publicado por el usuario yehort en Hugging Face. Se trata de un detector ultraligero de 2,53 millones de parametros especializado en la identificacion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas captadas por drones o UAV. El modelo parte de los pesos base `yolo26n.pt` de Ultralytics y se ha ajustado fino durante 100 epocas con `imgsz=640` sobre un dataset sintetico y mixto de 8.320 imagenes.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de deteccion aerea de dos clases concretas (`tank` y `armored_vehicle`) con metricas publicadas sobre un conjunto de validacion bloqueado de 505 imagenes. Por otro, incorpora una divulgacion honesta por parte del autor: el modelo no se beneficia del salto de dataset_v3 a dataset_v5 y rinde ligeramente peor (0,5859 frente a 0,5981 de mAP@50-95), lo que sugiere saturacion de capacidad a esta escala. Esta transparencia convierte al modelo en un objeto de estudio interesante sobre escalado de datos en arquitecturas nano.

El modelo se distribuye bajo licencia "all-rights-reserved" y esta pensado para el nivel edge de Jetson Orin Nano. No se especifican idiomas ni formato de pesos mas alla de la libreria Ultralytics y la mencion a ONNX en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-nano (Ultralytics, "NextGen attention-centric") |
| Parametros totales | 2,53 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (etiqueta ONNX; el resto no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | all-rights-reserved (license: other) |
| Formato de pesos | Ultralytics (.pt implicito por la libreria) y ONNX (segun etiquetas) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en la arquitectura YOLO26-nano de Ultralytics, descrita en la model card como "NextGen attention-centric architecture". Cuenta con 2,53 millones de parametros y se entrena a resolucion de 640 pixeles. La salida son dos clases: `0: tank` y `1: armored_vehicle`, definidas en `labels.json`.

El ajuste fino se realizo durante 100 epocas con `batch=32` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB, partiendo de los pesos `yolo26n.pt`. El dataset de entrenamiento, `dataset_v5`, suma 8.320 imagenes: 5.620 de dataset_v4 (imagenes reales, sinteticas 2D, renderizadas 3D y Simuletic), 1.800 imagenes hibridas 3D+diffusion (`yehort/hybrid-3d-diffusion-aerial-tank-v1`) y 900 renders 3D con path tracing de mayor realismo (`yehort/realistic-3d-rendered-aerial-tank-v1`). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes aereas en dos clases: carro de combate (`tank`) y vehiculo blindado (`armored_vehicle`).
- Inferencia en tiempo real en hardware edge (objetivo declarado: Jetson Orin Nano).
- Exportacion a ONNX para despliegue en runtimes de inferencia.
- Robustez frente a negativos duros: 0 falsos positivos sobre 137 imagenes aereas de VisDrone con `conf=0.50`, y 4/137 con `conf=0.25`.
- Buen recall en imagenes aereas de UAV: 0,9394 en tanques y 0,9091 en BMP-1 a `conf=0.5`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un detector puro.

## Casos de uso

- Vigilancia aerea con drones: el modelo se ejecutaria a bordo de un UAV o en una estacion en tierra para detectar carros y blindados en tiempo real a 640 px, aprovechando su bajo coste computacional (26,60 ms/imagen en A100, apto para Jetson Orin Nano).
- Analisis posterior de misiones: procesado por lotes de capturas aereas para inventariar vehiculos militares en un area, con la ventaja de que el modelo mantiene 0 falsos positivos sobre negativos duros a `conf=0.5`.
- Monitorizacion de zonas de conflicto para investigacion y periodismo: conteo y localizacion de vehiculos blindados en imagenes satelitales o de dron de acceso publico, con las cautelas legales y eticas correspondientes.
- Entrenamiento y evaluacion de pipelines de deteccion: al ser un modelo nano con metricas publicadas y comparativas dentro de una familia, sirve como baseline ligero en experimentos de escalado de datos y destilacion.
- Sistemas de alerta temprana en edge: integracion en dispositivos de bajo consumo (Jetson Orin Nano) para disparar alertas cuando se detecta un carro o blindado en el campo de vision de un dron.
- Investigacion sobre sintesis de datos: el modelo y su familia documentan el impacto (o la ausencia de impacto) de datos sinteticos 3D y de difusion en detectores de pequena escala, util para estudiar saturacion de capacidad.
- Prototipado rapido en ONNX Runtime: al exportarse a ONNX, puede integrarse en aplicaciones de escritorio o web para demos de deteccion aerea sin depender de PyTorch.

## Benchmarks y rendimiento

Evaluado sobre un conjunto de validacion bloqueado de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes Simuletic UAV, mas 137 negativos duros de VisDrone).

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5859 |
| mAP@50 | 0,9066 |
| Tank AP@50 | 0,9043 |
| Armored Vehicle AP@50 | 0,9089 |
| UAV Tank Recall@0.5 | 0,9394 |
| BMP-1 Recall@0.5 | 0,9091 |
| Falsos positivos en negativos duros (conf=0,25) | 4/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Parametros | 2,53 M |
| Latencia en A100 (batch=1) | 26,60 ms/imagen |

Comparado con `yolo26n-v3` (misma arquitectura, dataset_v3), este v5 obtiene 0,5859 frente a 0,5981 de mAP@50-95, es decir, un rendimiento ligeramente inferior pese a duplicar las imagenes de entrenamiento. El autor lo atribuye a saturacion de capacidad del modelo nano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (2,53 M de parametros) el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer.
- GPU objetivo declarada: NVIDIA Jetson Orin Nano (nivel edge).
- GPU de referencia para benchmarks: NVIDIA A100-SXM4-80GB (26,60 ms/imagen, batch=1).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 4090, RTX 3060, etc.), aunque no se publican cifras especificas.
- Opciones de despliegue: Ultralytics (libreria nativa), ONNX Runtime (exportacion ONNX), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: 26,60 ms/imagen en A100 con batch=1; no se publican cifras para otras GPUs ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Licencia | Nivel |
|---|---:|---:|---:|---|---|
| `yolo26n-v5` (este) | 2,53 | 0,5859 | 0,9066 | all-rights-reserved | Edge (Orin Nano) |
| `yolo26n-v3` | 2,53 | 0,5981 | 0,9163 | no disponible | Edge (Orin Nano) |
| `yolo26m-v5` | 21,78 | 0,6671 | 0,9358 | no disponible | Edge-Heavy (Orin NX) |
| `yolo11m-p2-v5` | 20,55 | 0,6033 | 0,9046 | no disponible | Edge-Heavy-P2 |
| `dfine-small-v2` | 10,21 | 0,7100 | 0,9200 | no disponible | GCS-Transformer |
| `rfdetr-large-v2` | 33,62 | 0,7868 | 0,9493 | no disponible | GCS-DINOv2 |

La comparativa se limita a la propia familia del autor, ya que no se aportan datos de licencia ni disponibilidad de los modelos alternativos. A igualdad de parametros, `yolo26n-v3` supera a este v5; a mayor escala, `yolo26m-v5` y los transformadores (D-FINE, RF-DETR) obtienen mAP@50-95 notablemente superiores a costa de mas parametros y mayor latencia.

## Limitaciones y advertencias

- Rendimiento inferior a la version anterior v3 con el mismo tamano: el propio autor recomienda `yolo26n-aerial-tank-v3-synth` si se prioriza precision en el nivel edge.
- Capacidad saturada a 2,53 M de parametros: el aumento de diversidad sintetica no mejora, e incluso degrada ligeramente, las metricas.
- Dominio muy restringido: solo dos clases (`tank`, `armored_vehicle`) y solo imagenes aereas; no es un detector generalista.
- Riesgo de sesgo de dominio: entrenado mayoritariamente con datos sinteticos (2D, 3D, difusion, Simuletic); el comportamiento en imagenes reales fuera de la distribucion de validacion no esta documentado.
- Licencia "all-rights-reserved": no se permite uso comercial sin autorizacion expresa; contactar con `yehor.tereshchenko@outlook.com`.
- Uso dual: la deteccion de vehiculos militares en imagenes aereas tiene aplicaciones sensibles; conviene revisar la legislacion aplicable y las politicas eticas antes de cualquier despliegue.
- Sin informacion sobre cuantizacion, idiomas ni formatos adicionales mas alla de Ultralytics y ONNX.
- Falsos positivos no nulos a `conf=0.25` (4/137); para produccion conviene operar con umbrales mas altos o posprocesado adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo26n-aerial-tank-v5
- Dataset hibrido 3D+diffusion: https://huggingface.co/datasets/yehort/hybrid-3d-diffusion-aerial-tank-v1
- Dataset de renders 3D realistas: https://huggingface.co/datasets/yehort/realistic-3d-rendered-aerial-tank-v1
- Dataset de composicion sintetica aerea: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset de renders 3D sinteticos: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
