# yehort/yolo11s-aerial-tank-v3-synth

## Resumen

YOLO11s Aerial Tank & Armored Vehicle Detector (v3) es un modelo de deteccion de objetos de la familia YOLO11, desarrollado por el usuario yehort y publicado en Hugging Face. Se trata de un fine-tuning de `yolo11s.pt` (9,43 M de parametros) especializado en la deteccion de dos clases concretas: carros de combate (`tank`) y vehiculos blindados (`armored_vehicle`) en imagenes aereas y oblicuas capturadas desde UAV. El modelo esta pensado como detector principal embarcado en un dron autonomo de busqueda y aproximacion que corre sobre una Jetson Orin Nano de 8 GB con camara RGB Intel RealSense D455.

La relevancia de esta version (v3) radica en que combina datos reales con aumentacion sintetica: parte de `dataset_v2` (2.623 imagenes reales procedentes de varios datasets publicos) y le anade 1.500 composiciones sinteticas de parches con bounding boxes, publicadas por separado como `yehort/synthetic-aerial-tank-compositing-v1`. El autor presenta una comparacion controlada frente a la version entrenada solo con datos reales (`yolo11s-v1`), en la que la v3 obtiene un mAP@50-95 de 0,5511 frente a 0,5496, confirmando que la aumentacion sintetica aporta una mejora medible aunque marginal.

El modelo se distribuye en formato ONNX y pesos Ultralytics, con una licencia restrictiva de "todos los derechos reservados", lo que limita su uso a quien obtenga permiso explicito del autor. No se trata de un modelo de proposito general, sino de un detector vertical altamente especializado en un dominio concreto (reconocimiento aereo de vehiculos militares) y optimizado para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9,43 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; cuantizacion INT8/FP16 no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | ONNX y pesos Ultralytics (`.pt`) |
| Resolucion de entrada | 640x640 |
| Clases | 2 (`0: tank`, `1: armored_vehicle`) |
| Tamano del repositorio | 0,1 GB |
| Hardware objetivo | Jetson Orin Nano 8 GB + Intel RealSense D455 RGB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `yolo11s.pt`, el miembro "small" de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos de una etapa basada en una red troncal convolucional con cuello de agregacion de caracteristicas y cabezas de prediccion ancladas. Se entreno durante 80 epocas con `batch=32` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB. El conjunto de entrenamiento `dataset_v3` contiene 4.123 imagenes: 2.623 imagenes reales de `dataset_v2` (procedentes de `MLDavies/russian-military-vehicles-annotated`, `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset`, `shreyas231219/military-artillery-and-tanks`, `llama-farm/military-labeled-yolo` y `huseyincavus/visdrone-det-standardized` como negativos duros aereos) mas 1.500 composiciones sinteticas de parches con bounding boxes.

Las aumentaciones aplicadas fueron mosaic, escala 0,25-1,75x, rotacion de 45 grados, perspectiva y shear, jitter HSV fuerte, y blur/grayscale/CLAHE de Albumentations. El autor indica que se uso la misma receta que en `yolo11s-v1` para aislar la variable del dataset. Como innovacion destacable, el autor documenta el metodo de composicion sintetica en el dataset separado, incluyendo un intento descartado con recortes `rembg` y la razon de su descarte. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes aereas y oblicuas de dos clases: `tank` y `armored_vehicle`.
- Inferencia en el borde sobre Jetson Orin Nano 8 GB, disenada para operacion embarcada en UAV.
- Robustez frente a negativos duros aereos (solo 3 falsos positivos sobre 137 imagenes de VisDrone con `conf=0.25`).
- Deteccion especifica de BMP-1 con una recall@0.5 de 0,9697.
- Buen rendimiento en imagenes de simulador UAV (recall@0.5 de 0,9091 en el conjunto Simuletic).
- Exportacion a ONNX para despliegue en runtime no Ultralytics.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Deteccion embarcada en drones de reconocimiento: el modelo corre en una Jetson Orin Nano 8 GB a bordo de un UAV y detecta carros y blindados en tiempo real sobre el flujo RGB de una camara RealSense D455, con una latencia de 17,35 ms/imagen en A100 (el autor no reporta latencia en Orin Nano).
- Busqueda y aproximacion autonoma: tal como describe el autor, el detector es el componente primario de un dron autonomo de "search-and-approach", de modo que la salida del modelo alimenta la logica de navegacion hacia el objetivo.
- Analisis post-mision de imagenes aereas: procesado por lotes de capturas de UAV para inventariar vehiculos militares en una zona, aprovechando el mAP@50 de 0,8731 sobre el conjunto de validacion bloqueado.
- Monitorizacion de zonas de conflicto con fines periodisticos o de investigacion (OSINT): el modelo permite etiquetar automaticamente vehiculos blindados en imagenes aereas publicas, aunque la licencia restrictiva limita su redistribucion.
- Evaluacion de tecnicas de aumentacion sintetica: el modelo y su dataset asociado sirven como caso de estudio controlado para medir si la composicion de parches sinteticos mejora la deteccion real, con una comparacion directa frente a `yolo11s-v1`.
- Integracion en pipelines de vision con ONNX Runtime o TensorRT: al distribuirse en ONNX, puede desplegarse en entornos de inferencia acelerada por GPU o en el propio ecosistema Ultralytics, aunque no se documentan recetas de exportacion a TensorRT.
- Deteccion de blindados especificos (BMP-1) en imagenes de simulador o de campo: la recall@0.5 de 0,9697 en BMP-1 lo hace util para tareas de identificacion de un subtipo concreto dentro del conjunto de validacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes Simuletic, y 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5511 |
| mAP@50 | 0,8731 |
| Tank AP@50 | 0,8649 |
| Armored Vehicle AP@50 | 0,8812 |
| Simuletic UAV Tank Recall@0.5 | 0,9091 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0.25) | 3/137 |
| Parametros | 9,43 M |
| Resolucion de entrada | 640x640 |
| Latencia en A100 (batch=1) | 17,35 ms/imagen |

Comparativa dentro de la familia del autor (mismo benchmark bloqueado):

| Modelo | mAP@50-95 | mAP@50 | Recall UAV@0.5 | FP neg. duros | ms/img A100 |
|---|---:|---:|---:|---:|---:|
| `rfdetr-large-v2` | 0,7868 | 0,9493 | 0,9636 | 0/137 | 16,43 |
| `yolo11s-v3` (este modelo) | 0,5511 | 0,8731 | 0,9091 | 3/137 | 17,35 |
| `yolo11s-v1` | 0,5496 | 0,9025 | 0,9333 | 0/137 | 8,68 |
| `yolo11n-v1` | 0,5341 | 0,8803 | 0,9091 | 0/137 | 7,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (9,43 M de parametros) y la resolucion 640x640, cabe holgadamente en GPUs de consumo con 4-6 GB.
- GPU recomendadas: el autor reporta latencia en A100-SXM4-80GB (17,35 ms/imagen). El hardware objetivo declarado es Jetson Orin Nano 8 GB, aunque no se publica latencia en esa plataforma.
- Cabe en GPU de consumo: si, por tamano; no se documentan medidas en RTX 4090 ni en otras consumer GPU.
- Opciones de despliegue: Ultralytics (libreria nativa), ONNX Runtime (se distribuye en ONNX); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 17,35 ms/imagen en A100 con batch=1; no se reporta throughput agregado ni latencia en Jetson.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `yolo11s-v3` (este modelo) | 9,43 M | 0,5511 | 0,8731 | all-rights-reserved | Hugging Face |
| `yolo11s-v1` (mismo autor) | 9,43 M | 0,5496 | 0,9025 | all-rights-reserved | Hugging Face |
| `yolo11n-v1` (mismo autor) | 2,61 M | 0,5341 | 0,8803 | all-rights-reserved | Hugging Face |
| `rfdetr-large-v2` (mismo autor) | 33,62 M | 0,7868 | 0,9493 | all-rights-reserved | Hugging Face |

No se dispone de comparacion con detectores genericos de terceros (YOLOv8, YOLO11 oficial, DETR) sobre este benchmark concreto, por lo que la comparativa se limita a la familia publicada por el mismo autor.

## Limitaciones y advertencias

- Licencia "todos los derechos reservados": prohibida la copia, redistribucion o uso sin permiso explicito del autor; esto incluye el uso comercial y la integracion en productos.
- Modelo de dominio muy estrecho: solo detecta dos clases (`tank` y `armored_vehicle`); no es un detector de proposito general.
- Sesgos de dataset: entrenado sobre fuentes centradas en vehiculos militares rusos y de simulador, por lo que puede generalizar mal a otros paises, modelos de vehiculo o condiciones de iluminacion no representadas.
- Riesgo de alucinacion/falsos positivos: 3 falsos positivos sobre 137 negativos duros con `conf=0.25`; en escenarios operativos con muchos objetos civiles la tasa podria ser mayor.
- La mejora frente a `yolo11s-v1` es marginal en mAP@50-95 (0,5511 vs 0,5496) y de hecho empeora en mAP@50 (0,8731 vs 0,9025) y en recall UAV (0,9091 vs 0,9333), por lo que la aumentacion sintetica no mejora todas las metricas.
- Latencia en A100 reportada como 17,35 ms/imagen, mas del doble que `yolo11s-v1` (8,68 ms/imagen) en el mismo hardware, lo que puede afectar al rendimiento en tiempo real sobre Jetson Orin Nano.
- No se documentan resultados de cuantizacion, latencia en el hardware objetivo (Jetson Orin Nano) ni recetas de exportacion a TensorRT.
- Uso dual: el modelo esta disenado para reconocimiento militar; su uso en contextos de vigilancia o conflicto plantea consideraciones eticas y legales que el autor no aborda.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11s-aerial-tank-v3-synth
- Dataset sintetico asociado: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset base real: `MLDavies/russian-military-vehicles-annotated` (Hugging Face)
- Dataset Simuletic: `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset` (Hugging Face)
- Dataset de artilleria y tanques: `shreyas231219/military-artillery-and-tanks` (Hugging Face)
- Dataset etiquetado militar: `llama-farm/military-labeled-yolo` (Hugging Face)
- Negativos duros VisDrone: `huseyincavus/visdrone-det-standardized` (Hugging Face)
- Contacto del autor: yehor.tereshchenko@outlook.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
