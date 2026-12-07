# yehort/yolo11x-aerial-tank-v3-synth

## Resumen

El modelo `yolo11x-aerial-tank-v3-synth` es un detector de objetos de la familia YOLO11 en su variante "extra large" (x), desarrollado por el usuario yehort y publicado en Hugging Face. Está especializado en la detección de vehículos militares —concretamente carros de combate (clase `tank`) y vehículos blindados (clase `armored_vehicle`)— en imágenes aéreas capturadas desde UAV o dron. Resuelve un problema de nicho: la detección automática de objetivos militares en escenarios de teledetección aérea, con aplicación en sistemas de control en tierra (GCS).

Técnicamente se trata de un fine-tuning de los pesos base `yolo11x.pt` (56,88 M de parámetros), entrenado durante 80 épocas con `batch=20` e `imgsz=640` sobre un dataset mixto de 4.123 imágenes reales y sintéticas. La arquitectura es un transformer convolucional YOLO11 con cabeza "plain" (sin el módulo P2 de stride 4), orientado a despliegue en estaciones de control en tierra con GPU dedicada.

Su relevancia actual es limitada y el propio autor lo reconoce: pese a ser la variante más grande de YOLO11 en esta familia, rinde por debajo de modelos mucho más pequeños del mismo conjunto (por ejemplo, `yolo26n-v3` con 2,53 M de parámetros alcanza 0,598 de mAP@50-95 frente a los 0,467 de este modelo). El autor lo presenta explícitamente como un "resultado negativo" y no como una opción recomendada para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11x (CNN, cabeza "plain", stride 8) |
| Parámetros totales | 56,88 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (pesos ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | all-rights-reserved (otros) |
| Formato de pesos | ONNX (librería ultralytics) |
| Tamaño del repositorio | 0,6 GB |
| Resolución de entrada | 640 px (imgsz=640) |
| Clases | `0: tank`, `1: armored_vehicle` |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `yolo11x.pt` de Ultralytics, la variante más grande de la familia YOLO11 con backbone convolucional y cabeza de detección estándar (sin el módulo P2 de stride 4 que sí emplea la variante `yolo11x-p2-aerial-tank-v2`). Se realizó un fine-tuning de 80 épocas con `batch=20` e `imgsz=640` sobre una NVIDIA A100-SXM4-80GB. El objetivo declarado del autor era aislar la arquitectura de cabeza "plain" a resolución estándar (stride 8) para compararla con la variante P2 sobre el mismo dataset `v3`.

El dataset de entrenamiento (`dataset_v3`) combina 4.123 imágenes reales y sintéticas. Las fuentes reales incluyen `MLDavies/russian-military-vehicles-annotated`, `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset`, `shreyas231219/military-artillery-and-tanks` y `llama-farm/military-labeled-yolo`, más negativos duros de `huseyincavus/visdrone-det-standardized`. A ello se añaden 1.500 composites sintéticos de parches con bounding boxes del dataset `yehort/synthetic-aerial-tank-compositing-v1`. Las aumentaciones aplicadas fueron mosaic, escala 0,25-1,75x, rotación de 45 grados, perspectiva/shear, jitter HSV fuerte y transformaciones de Albumentations (blur, escala de grises, CLAHE), con una receta idéntica en toda la familia para permitir comparaciones justas.

El autor señala explícitamente que el batch se redujo a 20 por limitaciones de memoria, lo que podría haber afectado al rendimiento, y que los resultados sugieren rendimientos decrecientes o negativos al escalar únicamente el backbone sin ajustar hiperparámetros de forma equivalente. No se documenta el uso de RLHF, DPO ni técnicas de razonamiento; es un detector supervisado convencional.

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: `tank` (carro de combate) y `armored_vehicle` (vehículo blindado).
- Detección sobre imágenes de UAV/dron en resolución 640 px.
- Salida de bounding boxes con puntuaciones de confianza (formato estándar YOLO/ONNX).
- Inferencia en lote (batch) y en tiempo real sobre GPU.
- Robustez parcial frente a negativos duros aéreos (6 falsos positivos sobre 137 imágenes de VisDrone con `conf=0.25`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking", visión multimodal, audio ni generación de texto.

## Casos de uso

- **Vigilancia aérea con dron en tiempo real:** el modelo puede procesarse sobre el flujo de vídeo de un UAV para detectar carros y blindados en el terreno, con una latencia de 16,16 ms/imagen en A100 (batch=1), adecuada para aplicaciones de monitorización continua.
- **Estación de control en tierra (GCS) con GPU dedicada:** el autor lo ubica explícitamente como variante "GCS-Heavy" para RTX 5090 Laptop, por lo que encaja en puestos de mando con GPU de gama alta que reciben telemetría de imagen del dron.
- **Análisis forense de imágenes satelitales o de dron ya capturadas:** procesamiento por lotes de conjuntos de imágenes para inventariar vehículos militares en zonas de interés, aprovechando la clase doble (tank/armored_vehicle).
- **Generación de datasets etiquetados asistida:** uso del detector como pre-etiquetador para acelerar el etiquetado manual de nuevas imágenes aéreas, filtrando después por confianza.
- **Prototipado de pipelines de teledetección militar:** como bloque de detección en un sistema mayor (seguimiento multi-objeto, conteo, alertas) en entornos de investigación o simulación.
- **Evaluación comparativa de arquitecturas:** dado que el autor lo publica como resultado negativo, sirve como referencia para estudiar el efecto del escalado del backbone en tareas de detección aérea especializada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación aéreo bloqueado de 505 imágenes (439 `tank`, 202 `armored_vehicle`, 32 BMP-1, 32 imágenes Simuletic y 137 negativos duros de VisDrone):

| Métrica | Valor |
|---|---|
| mAP@50-95 | 0,4667 |
| mAP@50 | 0,8529 |
| Tank AP@50 | 0,8503 |
| Armored Vehicle AP@50 | 0,8555 |
| UAV Tank Recall@0.5 | 0,9273 |
| BMP-1 Recall@0.5 | 0,8788 |
| Falsos positivos en negativos duros (conf=0,25) | 6/137 |
| Parámetros | 56,88 M |
| Latencia en A100 (batch=1) | 16,16 ms/imagen |

Comparación con modelos de la misma familia en el mismo benchmark:

| Modelo | Params (M) | mAP@50-95 | mAP@50 | FP neg. duros | A100 ms/img |
|---|---:|---:|---:|---:|---:|
| `rfdetr-large-v2` | 33,62 | 0,7868 | 0,9493 | 0/137 | 16,43 |
| `dfine-medium-v2` | 19,44 | 0,7146 | 0,9170 | 1/137 | 42,24 |
| `yolo26n-v3` | 2,53 | 0,5981 | 0,9163 | 2/137 | 30,24 |
| `yolo11s-v3` | 9,43 | 0,5511 | 0,8731 | 3/137 | 17,35 |
| `yolo11l-v3` | 25,31 | 0,5392 | 0,8667 | 1/137 | 15,91 |
| **`yolo11x-v3` (este)** | **56,88** | **0,4667** | **0,8529** | **6/137** | **16,16** |
| `yolo11x-p2-v2` | 57,79 | 0,3659 | 0,7358 | 1/137 | 16,93 |

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita; para un modelo YOLO11x en ONNX a 640 px se estima en el rango de 2-4 GB en FP32 y menos en FP16, aunque el autor no lo documenta.
- **GPU de referencia:** el autor lo evalúa en NVIDIA A100-SXM4-80GB (entrenamiento) y lo ubica como "GCS-Heavy" para RTX 5090 Laptop (despliegue).
- **¿Cabe en GPU de consumo?** Sí, en tarjetas con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no se aportan cifras oficiales.
- **Opciones de despliegue:** el formato publicado es ONNX, por lo que es compatible con ONNX Runtime, TensorRT y el propio ecosistema Ultralytics. No se documenta soporte de llama.cpp, Ollama ni TGI (no aplican a un detector).
- **Latencia y throughput:** 16,16 ms/imagen en A100 con batch=1. No se publica throughput agregado ni latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50-95 | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|
| `yolo11x-aerial-tank-v3-synth` | 56,88 | 0,4667 | all-rights-reserved | ONNX | Hugging Face |
| `yolo26n-v3` | 2,53 | 0,5981 | no disponible | no disponible | Hugging Face (familia yehort) |
| `yolo11s-v3` | 9,43 | 0,5511 | no disponible | no disponible | Hugging Face (familia yehort) |
| `rfdetr-large-v2` | 33,62 | 0,7868 | no disponible | no disponible | Hugging Face (familia yehort) |
| `dfine-medium-v2` | 19,44 | 0,7146 | no disponible | no disponible | Hugging Face (familia yehort) |

El modelo es superado en mAP@50-95 por todas las alternativas comparadas, incluidas las de menor tamaño de su propia familia. Su única ventaja relativa es la latencia en A100 (16,16 ms), similar a `yolo11l-v3` (15,91 ms) pero con peor precisión.

## Limitaciones y advertencias

- **Rendimiento inferior al esperado:** con 56,88 M de parámetros, obtiene un mAP@50-95 de 0,4667, por debajo de modelos de 2,53 M de parámetros de la misma familia. El autor lo califica de resultado negativo y no lo recomienda para despliegue.
- **Sesgos del dataset:** entrenado sobre fuentes específicas de vehículos militares rusos y escenarios de conflicto; puede generalizar mal a otros ejércitos, terrenos o condiciones de iluminación no representadas.
- **Dependencia de datos sintéticos:** 1.500 de las 4.123 imágenes de entrenamiento son composites sintéticos, lo que puede introducir artefactos y una brecha de dominio respecto a imágenes reales.
- **Falsos positivos:** 6 de 137 negativos duros generan falsos positivos con `conf=0,25`, la peor tasa de la familia comparada.
- **Licencia restrictiva:** "all-rights-reserved"; el uso comercial requiere contacto explícito con el autor (`yehor.tereshchenko@outlook.com`).
- **Alcance limitado:** solo dos clases y solo imágenes aéreas a 640 px; no es un detector de propósito general.
- **Riesgo de alucinación:** en el sentido de detecciones falsas sobre objetos que no son vehículos militares (especialmente en entornos urbanos o con vehículos civiles).
- **Sin datos de cuantización ni de despliegue en edge:** no se documenta comportamiento en Jetson ni en formatos distintos de ONNX.
- **Fecha de creación futura (2026-12-07):** metadato a verificar; puede tratarse de un error de la plataforma o de un repositorio programado.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11x-aerial-tank-v3-synth
- Dataset sintético: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset real (MLDavies): https://huggingface.co/datasets/MLDavies/russian-military-vehicles-annotated
- Dataset real (Simuletic): https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset real (shreyas231219): https://huggingface.co/datasets/shreyas231219/military-artillery-and-tanks
- Dataset real (llama-farm): https://huggingface.co/datasets/llama-farm/military-labeled-yolo
- Negativos duros (huseyincavus): https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Contacto del autor: yehor.tereshchenko@outlook.com
