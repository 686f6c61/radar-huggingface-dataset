# yehort/yolo11s-aerial-tank-v1

## Resumen

YOLO11s Aerial Tank & Armored Vehicle Detector (v1) es un modelo de detección de objetos basado en la arquitectura YOLO11 en su variante "s" (small), desarrollado por el usuario yehort y publicado en Hugging Face. Está especializado en la detección de vehículos militares —carros de combate y vehículos blindados— en imágenes aéreas capturadas desde drones (UAV), con vistas que van de nadir a oblicuas. El modelo se presenta como el detector principal a bordo de un dron autónomo de búsqueda y aproximación equipado con una NVIDIA Jetson Orin Nano de 8 GB y una cámara RGB-D Intel RealSense D455.

El modelo parte de los pesos preentrenados `yolo11s.pt` (9,43 M de parámetros, 21,4 GFLOPs a 640x640) y se afina durante 100 épocas sobre un conjunto de datos propio de 1.337 imágenes de entrenamiento y 505 de validación, construido a partir de la fusión y deduplicación de varios datasets públicos de vehículos militares y de imágenes aéreas de VisDrone. Detecta dos clases: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).

Su relevancia radica en el enfoque de despliegue en el borde (edge computing): se distribuye con modelos ONNX estáticos en FP32 optimizados para inferencia por teselas (6 teselas para la cámara D455 y modo monofotograma) y con instrucciones para compilar a TensorRT FP16 sobre Jetson. La licencia es "all rights reserved", lo que restringe severamente su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9,43 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TensorRT); no se documentan INT8 ni GGUF |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | ONNX (opset 17, simplify=True, dynamic=False); pesos base Ultralytics `.pt` no distribuidos explícitamente |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 en variante small, una red convolucional de una etapa con cuello PAN-FPN y cabecera de detección anclada, que computa 21,4 GFLOPs a resolución de 640x640. Se inicializa desde los pesos oficiales `yolo11s.pt` y se afina durante 100 épocas con batch de 32, optimizador AdamW e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB.

El conjunto de entrenamiento (v1, 1.337 imágenes de train y 505 de validación) se construye fusionando, limpiando y deduplicando (MD5 y ahash perceptual) cuatro fuentes: `MLDavies/russian-military-vehicles-annotated`, `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset`, `shreyas231219/military-artillery-and-tanks` y el split `val` de `huseyincavus/visdrone-det-standardized` (548 imágenes aéreas civiles o de fondo con etiquetas vacías usadas como negativos duros). Las augmentaciones buscan invariancia a color y punto de vista: `mosaic=1.0`, `mixup=0.15`, `copy_paste=0.10`, `scale=0.75` (rango 0,25x-1,75x), `degrees=45.0`, `perspective=0.0008`, `shear=10.0`, `fliplr=0.5`, `flipud=0.2`, jitter HSV fuerte (`hsv_h=0.25`, `hsv_s=0.7`, `hsv_v=0.5`) y transformaciones de Albumentations (MotionBlur, GaussianBlur, ToGray, RandomBrightnessContrast, CLAHE). No se documenta RLHF, DPO ni ninguna etapa de alineación, algo esperable en un detector de objetos.

## Capacidades

- Detección de objetos en dos clases: `tank` y `armored_vehicle`, con etiquetas definidas en `labels.json`.
- Detección en imágenes aéreas de dron, con vistas de nadir a oblicuas y robustez frente a variaciones de color, escala y rotación.
- Inferencia por teselas: modelos ONNX estáticos con forma `[6, 3, 640, 640]` para pipeline de 6 teselas y `[1, 3, 640, 640]` para fotograma único.
- Despliegue en el borde sobre NVIDIA Jetson Orin Nano 8 GB, con compilación a TensorRT FP16.
- Alta especificidad: cero falsos positivos sobre 137 imágenes aéreas civiles o vacías (coches, camiones, carreteras, árboles, campos) tanto a `conf=0.25` como a `conf=0.50`.
- No soporta tool calling, agentes, razonamiento multi-paso, procesamiento de lenguaje ni modalidades de audio o vídeo más allá del fotograma a fotograma.

## Casos de uso

- Vigilancia aérea autónoma con dron: el modelo actúa como detector principal a bordo de un UAV de búsqueda y aproximación con Jetson Orin Nano, procesando la señal de la cámara RealSense D455 en tiempo real mediante el pipeline de 6 teselas.
- Reconocimiento de vehículos militares en imágenes de satélite o dron: clasifica carros de combate y blindados en escenarios de análisis de inteligencia, con AP@50 de 0,8894 y 0,9155 por clase respectivamente.
- Monitorización de áreas de conflicto: permite inventariar presencia de blindados en imágenes aéreas de forma automatizada, reduciendo la carga de revisión manual sobre grandes volúmenes de capturas.
- Filtrado de falsos positivos en pipelines de vigilancia: su comportamiento de cero falsos positivos sobre 137 imágenes civiles lo hace adecuado como primera etapa de cribado antes de revisión humana.
- Integración en sistemas de percepción embebidos: los modelos ONNX estáticos y las instrucciones de compilación a TensorRT FP16 permiten desplegarlo en hardware de bajo consumo (Jetson Orin Nano) con latencias de milisegundos.
- Investigación en detección de objetos aéreos: sirve como referencia o baseline para experimentos de detección de vehículos militares en vistas UAV, con un benchmark bloqueado de 505 imágenes y métricas reproducibles.
- Análisis forense o verificación de daños: la detección de blindados en imágenes aéreas post-conflicto puede apoyar tareas de evaluación de daños, siempre que la licencia lo permita.

## Benchmarks y rendimiento

Evaluado sobre el conjunto de validación bloqueado de 505 imágenes (439 cajas de `tank`, 202 de `armored_vehicle`, incluyendo 32 de BMP-1 y 32 de Simuletic UAV, más 137 imágenes de VisDrone como negativos duros):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5496 |
| mAP@50 | 0,9025 |
| Precision | 0,8723 |
| Recall | 0,8582 |
| Tank AP@50 | 0,8894 |
| Armored Vehicle AP@50 | 0,9155 |
| Simuletic UAV Tank Recall@0.5 | 0,9333 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0,25) | 0/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Parametros | 9,43 M |
| Resolucion de entrada | 640x640 |
| Latencia en A100 (batch=1) | 8,68 ms/imagen |
| UAV Recall@0.5 con pipeline ONNX de 6 teselas | 0,9333 |

El autor publica además una tabla comparativa de su familia de modelos, en la que este modelo ocupa el puesto 1:

| Rank | Modelo | mAP@50-95 | mAP@50 | UAV Recall@0.5 | BMP-1 Recall@0.5 | FP negativos duros | A100 ms/img |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | yolo11s-v1 | 0,5496 | 0,9025 | 0,9333 | 0,9697 | 0/137 | 8,68 |
| 2 | yolo11n-v1 | 0,5341 | 0,8803 | 0,9091 | 0,8788 | 0/137 | 7,45 |
| 3 | yolo11s-p2-v2 | 0,5001 | 0,8698 | 0,9152 | 0,9091 | 1/137 | 18,98 |
| 4 | yolo11n-p2-v2 | 0,4965 | 0,8708 | 0,9152 | 0,9697 | 1/137 | 8,49 |
| 5 | yolo11m-v2-ep60 | 0,4568 | 0,8274 | 0,8848 | 0,8788 | 2/137 | 8,90 |
| 6 | yolo11l-1280-v2-ep40 | 0,0926 | 0,3115 | 0,5030 | 0,1515 | 5/137 | 13,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,43 M de parámetros y entrada 640x640, el modelo es muy ligero (el repo completo ocupa 0,1 GB), por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA A100-SXM4-80GB para el benchmark de referencia (8,68 ms/imagen); NVIDIA Jetson Orin Nano 8 GB como hardware objetivo de despliegue; cualquier GPU consumer moderna (RTX 4090, RTX 3090, etc.) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, incluidas GPUs de gama media y el propio Jetson Orin Nano.
- Opciones de despliegue: ONNX Runtime, TensorRT (compilación FP16 documentada con `trtexec`), y por herencia de Ultralytics, exportación a otros formatos (aunque solo se distribuyen ONNX). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 8,68 ms/imagen en A100 batch=1; el pipeline de 6 teselas en ONNX (`b6`) se ejecuta con batch=6; no se publican cifras de latencia en Jetson Orin Nano.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| yolo11s-v1 (este modelo) | 9,43 M | 640x640 | 0,9025 | all-rights-reserved | Hugging Face |
| yolo11n-v1 (misma familia) | 2,61 M | 640x640 | 0,8803 | all-rights-reserved | Hugging Face |
| yolo11s-p2-v2 (misma familia) | 9,58 M | 640x640 | 0,8698 | all-rights-reserved | Hugging Face |
| YOLO11s base (Ultralytics) | ~9,4 M | 640x640 | no comparable (clases COCO) | AGPL-3.0 / comercial | Ultralytics |

La comparación con alternativas externas a la familia no está disponible en la información proporcionada; los únicos modelos con los que se puede comparar de forma directa son las otras variantes publicadas por el mismo autor, todas con la misma licencia restrictiva.

## Limitaciones y advertencias

- Licencia "all rights reserved": se prohíbe explícitamente la copia, redistribución o uso sin permiso expreso del autor, lo que impide su uso comercial o en producción sin negociación previa.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`) y está entrenado exclusivamente con imágenes aéreas de dron; su rendimiento en otras perspectivas, sensores o dominios no está validado.
- Conjunto de validación pequeño (505 imágenes) y sesgado a fuentes concretas (Simuletic, VisDrone, MLDavies), lo que limita la generalización a escenarios no representados.
- Riesgo de alucinación y falsos positivos en escenarios no cubiertos: aunque el benchmark reporta 0/137 falsos positivos en negativos duros, estos negativos provienen de un conjunto concreto y no garantizan el mismo comportamiento en otros entornos.
- Sin datos sobre sesgos demográficos o geográficos, al no tratarse de un modelo de lenguaje.
- No se documentan limitaciones de idioma (no aplica) ni de contexto (no aplica).
- El modelo está diseñado para uso militar; su aplicación puede estar sujeta a regulaciones de exportación y a consideraciones éticas y legales según la jurisdicción.
- No se distribuyen los pesos `.pt` base ni se detalla el proceso exacto de exportación a ONNX, lo que dificulta la reproducibilidad completa.
- Las cifras de latencia en Jetson Orin Nano no se publican; solo se documenta la latencia en A100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11s-aerial-tank-v1
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Dataset russian-military-vehicles-annotated: https://huggingface.co/datasets/MLDavies/russian-military-vehicles-annotated
- Dataset military-artillery-and-tanks: https://huggingface.co/datasets/shreyas231219/military-artillery-and-tanks
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
