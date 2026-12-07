# yehort/yolo26n-aerial-tank-v3-synth

## Resumen

YOLO26n Aerial Tank & Armored Vehicle Detector (v3) es un modelo de detección de objetos de la familia YOLO26 de Ultralytics, afinado por el desarrollador independiente yehort para la detección de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas por drones. El modelo parte de los pesos `yolo26n.pt` (2,53 M de parámetros) y se entrena sobre un conjunto de datos mixto de 4.123 imágenes reales y sintéticas, con dos clases de salida: `tank` y `armored_vehicle`.

El objetivo declarado del autor es evaluar si la arquitectura YOLO26, la más reciente de Ultralytics, puede igualar o superar a modelos YOLO11 de mayor tamaño con una fracción de los parámetros, en un escenario de despliegue en el borde sobre una Jetson Orin Nano de 8 GB con cámara Intel RealSense D455. El modelo reporta un mAP@50-95 de 0,5981 sobre un conjunto de validación aéreo fijo de 505 imágenes, lo que lo sitúa como la segunda mejor entrada de su familia de modelos y la mejor en relación eficiencia/rendimiento para hardware de borde.

La relevancia actual del modelo es doble: por un lado, prueba la viabilidad de arquitecturas de atención de nueva generación en tareas de detección aérea con pocos parámetros; por otro, su licencia all-rights-reserved y su temática militar restringen seriamente su uso comercial y su despliegue en producción sin autorización expresa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics, arquitectura centrada en atención, generación 2025/2026) |
| Parametros totales | 2,53 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación a ONNX mencionada en tags) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (según tags); pesos Ultralytics nativos no confirmados en la información disponible |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura YOLO26n de Ultralytics, descrita por el autor como una arquitectura de nueva generación centrada en atención, con 2,53 M de parámetros. Se trata de un detector de una sola etapa para imágenes RGB, entrenado para dos clases (`tank` y `armored_vehicle`). El ajuste fino se realizó durante 80 épocas con `batch=48` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB.

El conjunto de datos `dataset_v3` combina 4.123 imágenes de entrenamiento reales y sintéticas: datos aéreos reales de varios repositorios (MLDavies/russian-military-vehicles-annotated, Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset, shreyas231219/military-artillery-and-tanks, llama-farm/military-labeled-yolo) más negativos duros de VisDrone, y 1.500 composiciones sintéticas de parches con cajas delimitadoras del dataset `yehort/synthetic-aerial-tank-compositing-v1`. Las aumentaciones incluyen mosaic, escalado 0,25-1,75x, rotación de 45 grados, perspectiva/cizalladura, jitter HSV fuerte y transformaciones de Albumentations (blur, escala de grises, CLAHE), aplicadas de forma idéntica en toda la familia de modelos para permitir comparaciones justas. No se menciona RLHF ni DPO (no aplica a un detector).

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: carro de combate (`tank`) y vehículo blindado (`armored_vehicle`).
- Detección sobre imágenes RGB de drones y UAV, incluyendo vistas aéreas de tipo VisDrone.
- Robustez frente a negativos duros: solo 2 falsos positivos de 137 imágenes de negativos duros de VisDrone a confianza 0,25.
- Buen rendimiento de recall en subclases específicas: BMP-1 recall@0,5 de 0,9697 y recall en tanques UAV de 0,9273.
- Exportación a ONNX para despliegue en entornos de inferencia ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector visual, no un modelo de lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección sobre imagen.

## Casos de uso

- Vigilancia aérea con drones de borde: el modelo cabe en una Jetson Orin Nano de 8 GB y procesa imágenes a 640 px, lo que permite detectar carros y blindados en tiempo real a bordo de un UAV sin depender de conexión a la nube.
- Análisis posterior de misiones (post-flight analytics): procesar lotes de imágenes capturadas por el dron para inventariar vehículos militares y generar informes de situación, aprovechando el recall alto en BMP-1 y tanques.
- Monitorización de zonas de conflicto para organizaciones de verificación: detección automática de vehículos blindados en imágenes aéreas de fuentes abiertas, con revisión humana posterior dada la licencia restrictiva.
- Investigación en eficiencia de arquitecturas: servir como referencia de que una arquitectura YOLO26n de 2,53 M de parámetros puede superar a YOLO11s de 9,43 M en mAP@50-95 (0,5981 frente a 0,5511) en este dominio concreto.
- Prototipado de sistemas de alerta temprana en el borde: integrar el modelo exportado a ONNX en pipelines de inferencia sobre cámaras RGB de drones (por ejemplo, RealSense D455) para generar alertas cuando se detecte un blindado en el campo de visión.
- Evaluación comparativa de detectores en dominios aéreos: usar el banco de validación fijo de 505 imágenes y la receta de aumentaciones idéntica para comparar futuras variantes de YOLO, RF-DETR u otras arquitecturas en la misma tarea.
- Filtrado de falsos positivos en datasets de vigilancia: emplear el modelo como pre-filtro para descartar imágenes sin vehículos militares antes de un etiquetado manual, gracias a su bajo número de falsos positivos en negativos duros.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de validación aéreo fijo de 505 imágenes (439 `tank`, 202 `armored_vehicle`, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5981 |
| mAP@50 | 0,9163 |
| Tank AP@50 | 0,9003 |
| Armored Vehicle AP@50 | 0,9323 |
| UAV Tank Recall@0,5 | 0,9273 |
| BMP-1 Recall@0,5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0,25) | 2/137 |
| Parametros | 2,53 M |
| Latencia en A100 (batch=1) | 30,24 ms/imagen |

Comparativa dentro de la familia de modelos del autor (mismo benchmark):

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| yolo26n-v3 (este modelo) | 2,53 | 0,5981 | 0,9163 | 30,24 |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |
| yolo11s-v1 | 9,43 | 0,5496 | 0,9025 | 8,68 |
| yolo11n-v1 | 2,61 | 0,5341 | 0,8803 | 7,45 |
| yolov9c-v2 | 25,53 | 0,5114 | 0,8688 | 32,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,53 M de parámetros y entrada de 640 px, la huella de memoria es muy reducida y cabe holgadamente en GPUs de consumo.
- GPU objetivo declarada: NVIDIA Jetson Orin Nano de 8 GB (despliegue en el borde con cámara Intel RealSense D455 RGB).
- GPU de entrenamiento y referencia de latencia: NVIDIA A100-SXM4-80GB, con 30,24 ms/imagen a batch=1.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; el autor no especifica modelos concretos de consumo más allá de la Jetson Orin Nano.
- Opciones de despliegue: exportación a ONNX (según tags) e integración con la librería Ultralytics; no se confirman otros runtimes (TensorRT, OpenVINO, llama.cpp no aplica).
- Latencia y throughput: 30,24 ms/imagen en A100 a batch=1; no se reportan cifras de throughput ni latencia en Jetson Orin Nano.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/entrada | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| yolo26n-v3 (este modelo) | 2,53 | imgsz 640 | 0,5981 | all-rights-reserved | Hugging Face (repo del autor) |
| yolo11s-v3 | 9,43 | imgsz 640 | 0,5511 | no disponible | Hugging Face (familia del autor) |
| yolo11n-v1 | 2,61 | imgsz 640 | 0,5341 | no disponible | Hugging Face (familia del autor) |
| rfdetr-large-v2 | 33,62 | imgsz 728 | 0,7868 | no disponible | Hugging Face (familia del autor) |

Los tres modelos comparables pertenecen a la misma familia del autor y comparten benchmark y receta de aumentaciones, lo que hace la comparación directa. Frente a `yolo11s-v3` (9,43 M), este modelo logra +0,047 de mAP@50-95 con menos de un tercio de los parámetros; frente a `rfdetr-large-v2` (33,62 M) queda 0,189 por debajo, pero con 13 veces menos parámetros.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial, redistribución ni despliegue en producción sin autorización expresa del autor; contactar en yehor.tereshchenko@outlook.com.
- Temática militar: el modelo detecta vehículos militares; su uso puede estar sujeto a regulaciones de exportación, control de armas y normativas locales sobre vigilancia, además de implicaciones éticas.
- Dominio restringido: entrenado exclusivamente para imágenes aéreas de drones con dos clases; no se espera buen rendimiento en vistas terrestres, otras categorías de vehículos o condiciones de iluminación muy distintas a las del dataset.
- Riesgo de alucinación/falsos positivos: aunque reporta solo 2 falsos positivos en 137 negativos duros, el conjunto de validación es pequeño y específico; en escenarios reales con fondos variados el número puede crecer.
- Sesgo de datos: el dataset combina fuentes reales de conflictos concretos y composiciones sintéticas; puede sobrerrepresentar ciertos modelos de vehículos (por ejemplo, BMP-1) y generalizar peor a otros.
- Contexto de imagen limitado a 640 px: objetos pequeños o muy lejanos pueden no detectarse; no se reportan resultados a resoluciones mayores.
- Sin datos de benchmarks externos ni evaluación independiente: todas las métricas provienen del propio autor y del mismo benchmark fijo, por lo que no hay validación cruzada por terceros.
- Sin información sobre cuantización ni latencia en Jetson Orin Nano: el despliegue en el borde requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo26n-aerial-tank-v3-synth
- Dataset sintético: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset real: https://huggingface.co/datasets/MLDavies/russian-military-vehicles-annotated
- Dataset real: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset real: https://huggingface.co/datasets/shreyas231219/military-artillery-and-tanks
- Dataset real: https://huggingface.co/datasets/llama-farm/military-labeled-yolo
- Negativos duros: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
