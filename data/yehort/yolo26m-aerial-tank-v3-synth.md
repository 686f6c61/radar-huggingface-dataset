# yehort/yolo26m-aerial-tank-v3-synth

## Resumen

YOLO26m Aerial Tank & Armored Vehicle Detector (v3) es un modelo de detección de objetos desarrollado por el usuario yehort, especializado en la identificación de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas desde UAV o dron. Se trata de la variante de tamano medio de la familia YOLO26 de Ultralytics, afinada sobre un conjunto de datos que combina imágenes aéreas reales con composites sintéticos, y esta pensada para su despliegue en plataformas de borde como Jetson Orin NX o en estaciones de control en tierra con GPU de portatil (RTX 5090 Laptop).

El modelo resuelve un problema muy concreto: la detección fiable de blindados en entornos aéreos con alta variabilidad de escala, rotación y oclusion, un escenario donde los detectores genéricos sufren falsos positivos sobre negativos duros (vehículos civiles, edificios, sombras). Con 21,78 M de parámetros, dos clases de salida (`tank` y `armored_vehicle`) y un rendimiento de 0,5894 mAP@50-95 sobre un conjunto de validación bloqueado de 505 imágenes, se posiciona como una alternativa de borde con equilibrio entre precisión y coste computacional.

Es relevante ahora porque forma parte de una comparativa abierta de 16 modelos de detección aérea evaluados bajo el mismo protocolo, lo que permite contextualizar su rendimiento frente a alternativas transformer (RF-DETR, D-FINE) y variantes YOLO previas. La licencia es "all rights reserved", lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics, arquitectura "attention-centric" de nueva generación, tamano medio) |
| Parametros totales | 21,78 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (repo incluye pesos ONNX; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (repo de 0,2 GB); pesos base `yolo26m.pt` de Ultralytics |
| Resolucion de entrada | 640 px (imgsz=640) |
| Clases | `0: tank`, `1: armored_vehicle` |
| Dataset de entrenamiento | `yehort/synthetic-aerial-tank-compositing-v1` + datos reales (4.123 imágenes) |
| Epocas | 80 (batch=24) |
| Hardware de entrenamiento | NVIDIA A100-SXM4-80GB |

## Arquitectura y entrenamiento

El modelo parte de los pesos `yolo26m.pt` de Ultralytics, la variante de tamano medio de la familia YOLO26, descrita por el autor como una arquitectura "attention-centric" de nueva generación. Se trata de un detector de una sola etapa (single-stage) afinado durante 80 epocas con batch de 24 e imgsz de 640 sobre el dataset v3, que combina 4.123 imágenes reales y sintéticas. El entrenamiento se realizo sobre una NVIDIA A100-SXM4-80GB.

El conjunto de datos v3 integra fuentes reales de imágenes aéreas (`MLDavies/russian-military-vehicles-annotated`, `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset`, `shreyas231219/military-artillery-and-tanks`, `llama-farm/military-labeled-yolo`) junto con negativos duros de VisDrone (`huseyincavus/visdrone-det-standardized`) y 1.500 composites sintéticos de parches con bounding boxes (`yehort/synthetic-aerial-tank-compositing-v1`). Las augmentaciones aplicadas incluyen mosaic, escalado 0,25-1,75x, rotación de 45 grados, perspectiva/shear, jitter HSV fuerte y transformaciones de Albumentations (blur, grayscale, CLAHE), con una receta idéntica en toda la familia para permitir comparaciones justas. No se documenta el uso de RLHF/DPO (no aplica a detección de objetos) ni innovaciones como decodificación especulativa.

## Capacidades

- Detección de objetos en imágenes aéreas para dos clases: `tank` (carro de combate) y `armored_vehicle` (vehículo blindado, incluyendo BMP-1).
- Localización robusta ante rotaciones arbitrarias, cambios de escala (0,25-1,75x) y condiciones de iluminación variables, gracias a las augmentaciones de entrenamiento.
- Discriminación de negativos duros: 0 falsos positivos sobre 137 imágenes aéreas de VisDrone a confianza 0,25.
- Inferencia en tiempo real en hardware de borde (Jetson Orin NX) y en GPU de portatil (RTX 5090 Laptop).
- Exportación a ONNX para despliegue en pipelines heterogéneos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector puro de visión por computador.

## Casos de uso

- Vigilancia aérea con dron: el modelo puede procesar el flujo de vídeo de un UAV en tiempo real (14,60 ms/imagen en A100, adecuado para Jetson Orin NX) para detectar y geolocalizar carros de combate y blindados en el terreno.
- Estación de control en tierra (GCS): integrado en una RTX 5090 Laptop, permite al operador recibir alertas de presencia de blindados con alta recall (0,9273 en tanques UAV, 0,9697 en BMP-1) manteniendo una tasa de falsos positivos nula sobre negativos duros.
- Análisis post-misión de imágenes satelitales o aéreas: el modelo puede ejecutarse sobre lotes de imágenes de reconocimiento para inventariar vehículos militares en un área, gracias a su mAP@50 de 0,9200.
- Monitorización de zonas de conflicto con fines humanitarios: detección de concentraciones de blindados para alerta temprana de desplazamientos de tropas, usando la clase `armored_vehicle` con AP@50 de 0,9308.
- Integración en sistemas de visión embarcados: al exportarse a ONNX y tener 21,78 M de parámetros, puede desplegarse en Jetson Orin NX con latencias compatibles con operación en tiempo real.
- Filtrado de imágenes para datasets: usar el modelo como pre-etiquetador para generar bounding boxes iniciales sobre nuevas imágenes aéreas, reduciendo el coste de anotación manual.
- Evaluación comparativa de detectores: sirve como referencia de borde en la familia YOLO26 para investigaciones sobre detección aérea, al estar evaluado bajo el mismo protocolo que 15 modelos alternativos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación bloqueado de 505 imágenes (439 tanques, 202 blindados, 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,5894 |
| mAP@50 | 0,9200 |
| Tank AP@50 | 0,9091 |
| Armored Vehicle AP@50 | 0,9308 |
| UAV Tank Recall@0.5 | 0,9273 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0,25) | 0/137 |
| Parametros | 21,78 M |
| Latencia A100 (batch=1) | 14,60 ms/imagen |

Comparativa dentro de la familia (mismo benchmark):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | 39,00 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |
| **yolo26m-v3 (este modelo)** | **21,78** | **0,5894** | **0,9200** | **14,60** |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |
| yolov10m-v2 | 16,49 | 0,5199 | 0,8702 | 20,63 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,78 M de parámetros y entrada 640x640, la huella en FP32 ronda los 90-100 MB de pesos, más activaciones, por lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (entrenamiento y benchmark, 14,60 ms/imagen), RTX 5090 Laptop (GCS), Jetson Orin NX (borde).
- Cabe en GPU consumer: sí, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el modelo en FP16/ONNX.
- Opciones de despliegue: Ultralytics (librería nativa), ONNX Runtime (pesos ONNX incluidos), TensorRT para Jetson Orin NX, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: 14,60 ms/imagen en A100 (batch=1), equivalente a unas 68 imágenes por segundo en esa GPU. No se documentan latencias en Jetson Orin NX ni en RTX 5090 Laptop.

## Comparativa con modelos similares

| Modelo | Arquitectura | Params (M) | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| yolo26m-v3 (este) | YOLO26 medium | 21,78 | 0,5894 | 0,9200 | all-rights-reserved | Hugging Face |
| yolo26n-v3 | YOLO26 nano | 2,53 | 0,5981 | 0,9163 | no disponible | Hugging Face |
| dfine-small-v2 | D-FINE transformer | 10,21 | 0,7100 | 0,9200 | no disponible | Hugging Face |
| rfdetr-large-v2 | RF-DETR (DINOv2) | 33,62 | 0,7868 | 0,9493 | no disponible | Hugging Face |
| yolov10m-v2 | YOLOv10 medium | 16,49 | 0,5199 | 0,8702 | no disponible | Hugging Face |

El modelo transformer D-FINE-small-v2 obtiene mejor mAP@50-95 (0,7100) con la mitad de parámetros, pero con una latencia 2,7 veces mayor en A100 (39,00 ms frente a 14,60 ms). RF-DETR-large-v2 lidera en precisión pero triplica el coste computacional. La variante nano yolo26n-v3 iguala en mAP@50-95 con una décima parte de parámetros, lo que sugiere que el salto de tamano no aporta ganancia clara en este dataset.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset combina fuentes reales de conflictos específicos (vehículos rusos anotados, artillería, blindados BMP-1), por lo que el modelo puede estar sesgado hacia tipos y camuflajes concretos y generalizar peor a otros ejércitos o vehículos.
- Riesgo de alucinación: como todo detector, puede producir falsos positivos en escenas con objetos visualmente similares (camiones, maquinaria agrícola, contenedores); el benchmark reporta 0/137 en negativos duros de VisDrone, pero esto no garantiza comportamiento equivalente en otros dominios.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada es 640 px, lo que limita la detección de objetos muy pequeños en imágenes de muy alta resolución sin tiling previo.
- Restricciones de licencia: licencia "all rights reserved"; el uso comercial requiere contacto explícito con el autor (`yehor.tereshchenko@outlook.com`), lo que impide su adopción directa en productos sin negociación.
- Caveat para producción: el modelo se ha validado sobre un conjunto bloqueado de 505 imágenes; no hay evidencia de robustez frente a condiciones meteorológicas adversas, visión nocturna o sensores distintos del RGB aéreo.
- El modelo no es de propósito general: solo detecta dos clases y no debe usarse fuera del ámbito de vehículos militares aéreos.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo26m-aerial-tank-v3-synth
- Dataset sintético: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset real (vehículos militares rusos): https://huggingface.co/datasets/MLDavies/russian-military-vehicles-annotated
- Dataset UAV aéreo: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset artillería y tanques: https://huggingface.co/datasets/shreyas231219/military-artillery-and-tanks
- Dataset militar etiquetado YOLO: https://huggingface.co/datasets/llama-farm/military-labeled-yolo
- Negativos duros VisDrone: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
