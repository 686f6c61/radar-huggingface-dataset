# yehort/yolo11m-p2-aerial-tank-v5

## Resumen

YOLO11m-P2 Aerial Tank & Armored Vehicle Detector v5 es un modelo de deteccion de objetos basado en la arquitectura YOLO11-medium de Ultralytics, con una cabeza de deteccion P2 adicional de alta resolucion anadida especificamente para detectar vehiculos pequenos y lejanos en imagenes aereas capturadas desde drones. Lo desarrolla el autor independiente yehort y esta especializado en dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado).

El modelo resuelve el problema de la deteccion de objetivos de muy pequeno tamano en perspectiva aerea de UAV, donde las cabezas de deteccion convencionales (P3-P5) pierden resolucion espacial sobre objetos de pocos pixeles. La incorporacion de una cabeza P2 de cuatro escalas permite conservar detalle a alta resolucion, a costa de un incremento moderado de latencia frente a la cabeza estandar.

La version v5 se entrena sobre el dataset mas rico de la familia (8.320 imagenes que combinan datos reales, sinteticos 2D, renders 3D, refinado por difusion hibrida y renders 3D realistas con path tracing). Con 20,55 M de parametros y 15,19 ms/imagen en A100, alcanza 0,6033 mAP@50-95 y 0,9046 mAP@50 en un conjunto de validacion aereo bloqueado de 505 imagenes, con solo 1/137 falsos positivos en negativos duros a confianza 0,25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-medium con cabeza P2 adicional (4 escalas de deteccion) |
| Parametros totales | 20,55 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (repo incluye ONNX) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (otros) |
| Formato de pesos | ONNX (tag declarado); pesos nativos Ultralytics no confirmados en la informacion |

## Arquitectura y entrenamiento

El modelo parte de la configuracion `yolo11m-p2.yaml` de Ultralytics, un detector YOLO11-medium al que se anade una cabeza de deteccion P2 de alta resolucion, resultando en una salida de cuatro escalas verificada mediante el resumen del modelo. Esta cabeza extra esta disenada para objetivos de pocos pixeles, tipicos de la deteccion de vehiculos a distancia desde altitud de dron. El modelo se ajusto fino durante 100 epocas con `batch=20` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB.

El entrenamiento usa `dataset_v5`, que fusiona `dataset_v4` (5.620 imagenes reales, sinteticas 2D, renders 3D y Simuletic) con 1.800 imagenes de refinado hibrido 3D + difusion (`yehort/hybrid-3d-diffusion-aerial-tank-v1`) y 900 renders 3D con path tracing y mejoras de realismo (iluminacion HDRI, texturas PBR de suelo y carretera, camuflaje procedural y arboles dispersos) del dataset `yehort/realistic-3d-rendered-aerial-tank-v1`, sumando 8.320 imagenes de entrenamiento. No se documenta uso de RLHF ni DPO (no aplica a deteccion).

## Capacidades

- Deteccion de objetos en dos clases: `tank` (indice 0) y `armored_vehicle` (indice 1).
- Deteccion de objetivos pequenos y lejanos en perspectiva aerea de UAV gracias a la cabeza P2.
- Deteccion multiclase con cajas delimitadoras en imagenes aereas de alta resolucion.
- Robustez frente a negativos duros aereos (escenas de VisDrone sin vehiculos militares): 1/137 falsos positivos a conf=0,25 y 0/137 a conf=0,50.
- Capacidad de ejecucion en formato ONNX para despliegue en entornos de inferencia estandar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision puro).

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta carros y blindados a distancia gracias a la cabeza P2, adecuado para plataformas UAV que operan a altitud y necesitan identificar vehiculos de pocos pixeles en el plano imagen.
- Analisis de imagenes satelitales o de reconocimiento: procesamiento por lotes de capturas aereas para inventariar vehiculos blindados en una zona, apoyandose en el bajo ratio de falsos positivos en escenas negativas.
- Monitorizacion de trafico militar en tiempo casi real: integrado en un pipeline de inferencia sobre flujos de video de dron, con 15,19 ms/imagen en A100 permite procesar aproximadamente 65 imagenes por segundo en lote unitario.
- Evaluacion de danos y reconocimiento de objetivos: clasificacion y localizacion de blindados en imagenes post-mision para analisis posterior.
- Despliegue en estaciones terrestres (GCS): el modelo de 20,55 M de parametros cabe en GPUs de estacion de trabajo y se puede exportar a ONNX para servir en infraestructura con GPU dedicada.
- Investigacion en deteccion de objetos pequenos: util como baseline especializado en clases militares aereas para comparar arquitecturas (YOLO, DETR, RT-DETR) en el mismo benchmark bloqueado de 505 imagenes.
- Filtrado y curacion de datasets aereos: uso del detector para preetiquetar imagenes de dron y acelerar el etiquetado humano de carros y blindados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion aereo bloqueado de 505 imagenes (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes Simuletic UAV, mas 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,6033 |
| mAP@50 | 0,9046 |
| Tank AP@50 | 0,9015 |
| Armored Vehicle AP@50 | 0,9077 |
| UAV Tank Recall@0,5 | 0,9636 |
| BMP-1 Recall@0,5 | 0,9394 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Parametros | 20,55 M |
| Latencia A100 (batch=1) | 15,19 ms/imagen |

Comparativa dentro de la familia del autor (mismo benchmark):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-large-v2 | 31,08 | 0,7548 | 0,9467 | 58,22 |
| yolo26m-v5 | 21,78 | 0,6671 | 0,9358 | 25,85 |
| yolo11m-p2-v5 (este modelo) | 20,55 | 0,6033 | 0,9046 | 15,19 |
| yolo11m-p2-v3 | 20,55 | 0,5305 | 0,8759 | 13,06 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 20,55 M de parametros en FP32 el peso ronda los 82 MB, por lo que la VRAM necesaria es minima (tipicamente por debajo de 1 GB con batch pequeno).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (referencia de la latencia reportada de 15,19 ms/imagen). Cualquier GPU moderna con suficiente memoria para el lote de inferencia es valida.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 3090 y gamas medias, dado el reducido numero de parametros; no se aportan latencias medidas en estas GPU en la informacion disponible.
- Opciones de despliegue: exportacion a ONNX (formato incluido en el repo); el ecosistema Ultralytics permite ejecucion con el runtime nativo, TensorRT y ONNX Runtime. No se confirma soporte explicito de vLLM, llama.cpp, Ollama ni TGI (no aplicables a deteccion de vision).
- Latencia y throughput: 15,19 ms/imagen en A100 con batch=1 (aproximadamente 65 imagenes por segundo en ese escenario). No se proporcionan datos de throughput con lotes mayores ni en otras GPU.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| yolo11m-p2-aerial-tank-v5 | 20,55 | 0,6033 | 0,9046 | 15,19 | all-rights-reserved | Hugging Face |
| yolo26m-v5 | 21,78 | 0,6671 | 0,9358 | 25,85 | no disponible | Hugging Face (misma familia) |
| yolo11m-p2-v3 | 20,55 | 0,5305 | 0,8759 | 13,06 | no disponible | Hugging Face (misma familia) |
| yolo11s-v4 | 9,43 | 0,5731 | 0,8958 | 27,07 | no disponible | Hugging Face (misma familia) |
| dfine-medium-v2 | 19,44 | 0,7146 | 0,9170 | 42,24 | no disponible | Hugging Face (misma familia) |

El modelo ofrece la menor latencia de la comparativa (15,19 ms/imagen) con una precision intermedia; `yolo26m-v5` supera en mAP@50-95 pero con mayor latencia, y `dfine-medium-v2` con parametros similares obtiene mejor mAP a costa de casi triplicar la latencia.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial ni redistribucion sin autorizacion expresa del autor; contactar con yehor.tereshchenko@outlook.com.
- El modelo esta especializado exclusivamente en dos clases (`tank` y `armored_vehicle`); no detecta otras categorias.
- Entrenado en gran parte con datos sinteticos (renders 3D, difusion hibrida); el rendimiento puede degradarse en dominios reales no representados (iluminacion, sensores, condiciones atmosfericas no cubiertas).
- Riesgo de falsos positivos en escenas aereas con objetos de forma similar a vehiculos blindados, aunque el benchmark reporta 1/137 en negativos duros.
- No se documentan sesgos especificos ni evaluaciones fuera del conjunto de validacion bloqueado del autor.
- Contexto de aplicacion sensible (deteccion de vehiculos militares); verificar el cumplimiento normativo y etico del uso previsto.
- No se dispone de informacion sobre cuantizaciones soportadas ni sobre latencias en GPU de consumo, lo que limita la planificacion de despliegue en edge sin pruebas propias.
- No se aportan datos de rendimiento en idiomas ni capacidades multimodales (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11m-p2-aerial-tank-v5
- Dataset hibrido 3D + difusion: https://huggingface.co/datasets/yehort/hybrid-3d-diffusion-aerial-tank-v1
- Dataset de renders 3D realistas: https://huggingface.co/datasets/yehort/realistic-3d-rendered-aerial-tank-v1
- Dataset sintetico de composicion aerea: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset de renders 3D sinteticos: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
