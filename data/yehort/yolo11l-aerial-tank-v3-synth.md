# yehort/yolo11l-aerial-tank-v3-synth

## Resumen

YOLO11l Aerial Tank & Armored Vehicle Detector (v3) es un modelo de detección de objetos basado en la arquitectura YOLO11 en su variante de tamaño "large", desarrollado por el usuario yehort. Está especializado en la detección de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas desde UAV o drones. El modelo se distribuye a través de Hugging Face con la librería Ultralytics y formato ONNX, y está pensado para su despliegue en sistemas de control en tierra (GCS) y en dispositivos embebidos como la Jetson Orin NX.

El modelo cubre un hueco en la familia YOLO11 al ofrecer la variante "l" (25,31 millones de parámetros) a la resolución estándar de 640 píxeles, ya que los intentos previos de esta variante se habían realizado a 1280 píxeles con resultados muy pobres (0,0926 mAP@50-95). Se ha entrenado sobre un conjunto de datos híbrido de imágenes reales y sintéticas (4.123 imágenes de entrenamiento) y se ha evaluado sobre un conjunto de validación fijo de 505 imágenes aéreas.

La relevancia del modelo radica en su equilibrio entre precisión y coste computacional para tareas de vigilancia aérea: alcanza un mAP@50 de 0,8667 y un mAP@50-95 de 0,5392 con una latencia de 15,91 ms por imagen en una A100, lo que lo sitúa como una opción viable para despliegue en el borde (edge) en plataformas con recursos limitados. La licencia es "all-rights-reserved", lo que restringe su uso comercial sin autorización expresa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante large, detector de una etapa) |
| Parametros totales | 25,31 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; se desconoce si hay versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo de detección visual) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (librería Ultralytics); no se confirma disponibilidad de safetensors o GGUF |
| Resolución de entrada | 640 px (imgsz=640) |
| Clases | 0: tank, 1: armored_vehicle |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante "l", un detector de objetos de una etapa con backbone y cuello de características optimizados para velocidad y precisión. Se parte de los pesos preentrenados `yolo11l.pt` (25,3 M de parámetros) y se realiza un fine-tuning de 80 épocas con un tamaño de lote de 24 y resolución de 640 píxeles sobre una NVIDIA A100-SXM4-80GB. El conjunto de entrenamiento (`dataset_v3`) combina 4.123 imágenes reales y sintéticas: datos aéreos reales procedentes de varios datasets públicos (MLDavies/russian-military-vehicles-annotated, Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset, shreyas231219/military-artillery-and-tanks, llama-farm/military-labeled-yolo, huseyincavus/visdrone-det-standardized para negativos duros) más 1.500 composites sintéticos de parches con cajas delimitadoras del dataset `yehort/synthetic-aerial-tank-compositing-v1`.

Las aumentaciones aplicadas incluyen mosaico, escalado de 0,25 a 1,75x, rotación de 45 grados, perspectiva y cizalladura, jitter HSV fuerte, y transformaciones de Albumentations (desenfoque, escala de grises, CLAHE). La receta de aumentación es idéntica en toda la familia de modelos para permitir comparaciones justas. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, al tratarse de un modelo de visión. La innovación principal es la incorporación de datos sintéticos mediante composición de parches para mejorar la robustez en detección de objetivos pequeños y la inclusión de negativos duros aéreos para reducir falsos positivos.

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: carro de combate (tank) y vehículo blindado (armored_vehicle).
- Detección a resolución estándar de 640 píxeles, adecuada para despliegue en tiempo real.
- Capacidad de detección de objetivos pequeños gracias al entrenamiento con composites sintéticos y aumentaciones agresivas.
- Robustez frente a negativos duros: solo 1 falso positivo de 137 imágenes de fondo aéreo con confianza 0,25.
- Buen rendimiento en recall para UAV: 0,9455 para tank y 0,9394 para BMP-1 a umbral 0,5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión adicional ni audio.

## Casos de uso

- Vigilancia aérea con drones: el modelo se integra en la carga útil de un UAV para detectar carros de combate y vehículos blindados en tiempo real, aprovechando su latencia de 15,91 ms en A100 y su viabilidad en Jetson Orin NX para procesamiento a bordo.
- Estación de control en tierra (GCS): se despliega en el puesto de mando para analizar flujos de vídeo o imágenes capturadas por múltiples UAV, con la ventaja de un mAP@50 de 0,8667 que permite una discriminación fiable entre las dos clases.
- Monitorización de zonas de conflicto: procesamiento por lotes de imágenes satelitales o aéreas para identificar concentraciones de vehículos militares, usando el alto recall (0,9455 para tank) para minimizar detecciones perdidas.
- Análisis forense posterior a misiones: revisión de grabaciones aéreas para inventariar vehículos blindados en un área, con la ventaja de un bajo índice de falsos positivos (1/137) que reduce el trabajo de verificación manual.
- Integración en sistemas de alerta temprana: el modelo se ejecuta en un bucle de inferencia sobre vídeo en directo desde un dron, activando alertas cuando se detecta un vehículo blindado, gracias a su equilibrio entre precisión y velocidad.
- Entrenamiento y validación de modelos: sirve como referencia en la familia YOLO11 para experimentos de detección aérea, ya que cubre el hueco de la variante "l" a 640 px y proporciona una receta de aumentación reproducible.
- Despliegue en dispositivos de borde: al estar disponible en ONNX y con 25,31 M de parámetros, puede ejecutarse en plataformas como Jetson Orin NX o Nano para tareas de detección en el campo, sin necesidad de conectividad a la nube.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación fijo de 505 imágenes aéreas (439 tank, 202 armored_vehicle, 137 negativos duros):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,5392 |
| mAP@50 | 0,8667 |
| Tank AP@50 | 0,8587 |
| Armored Vehicle AP@50 | 0,8747 |
| UAV Tank Recall@0,5 | 0,9455 |
| BMP-1 Recall@0,5 | 0,9394 |
| Falsos positivos en negativos duros (conf=0,25) | 1/137 |
| Latencia en A100 (batch=1) | 15,91 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 25,31 M de parámetros en FP32 se estiman alrededor de 100 MB de pesos, más memoria para activaciones y entrada (640x640). En la práctica, cabe en GPUs con 4 GB o más.
- GPU recomendadas: NVIDIA A100 (medido: 15,91 ms/imagen), RTX 5090, y para despliegue en el borde, Jetson Orin NX (mencionada como plataforma objetivo) y Jetson Orin Nano.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- Opciones de despliegue: Ultralytics (librería nativa), ONNX Runtime, TensorRT (para Jetson), y potencialmente OpenVINO. No se mencionan vLLM, llama.cpp ni Ollama por ser un modelo de visión.
- Latencia y throughput: 15,91 ms/imagen en A100 con batch=1. No se proporcionan datos de throughput para otras plataformas.

## Comparativa con modelos similares

Comparación con otros modelos de la misma familia y tarea, según la tabla de líderes proporcionada por el autor:

| Modelo | Params (M) | Imgsz | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo11l-v3 (este modelo) | 25,31 | 640 | 0,5392 | 0,8667 | all-rights-reserved | Hugging Face (ONNX) |
| yolo11s-v3 | 9,43 | 640 | 0,5511 | 0,8731 | no disponible | misma familia |
| yolo11m-p2-v3 | 20,55 | 640 | 0,5305 | 0,8759 | no disponible | misma familia |
| yolo26m-v3 | 21,78 | 640 | 0,5894 | 0,9200 | no disponible | misma familia |
| rfdetr-large-v2 | 33,62 | 728 | 0,7868 | 0,9493 | no disponible | misma familia |

El modelo se sitúa en la parte media-baja de la tabla en cuanto a mAP@50-95, superado por variantes más pequeñas como yolo11s-v3 y por arquitecturas transformer como rfdetr-large-v2. Sin embargo, ofrece un mejor recall en UAV tank (0,9455) que yolo11s-v3 (0,9091) y un bajo índice de falsos positivos. La licencia restrictiva limita su comparación directa con alternativas de código abierto.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con datos de conflictos específicos (vehículos rusos y de otros orígenes) y puede tener un rendimiento desigual en función del tipo de vehículo, camuflaje, condiciones de iluminación o resolución de la imagen.
- Riesgo de alucinación: como todo detector, puede generar falsos positivos en escenarios con objetos visualmente similares (por ejemplo, vehículos civiles con formas parecidas) o en imágenes con oclusión parcial.
- Limitaciones de contexto o idioma: no aplica, es un modelo de visión; sin embargo, su rendimiento está acotado a la resolución de 640 px y a las dos clases definidas.
- Restricciones de licencia: la licencia "all-rights-reserved" impide el uso comercial sin autorización expresa del autor; es necesario contactar con yehor.tereshchenko@outlook.com para cualquier uso más allá del personal o de investigación.
- Caveats para producción: el modelo se distribuye únicamente en ONNX (no se confirman otros formatos), lo que puede requerir conversión para algunos pipelines. La latencia medida en A100 no se extrapola directamente a otras GPU; se recomienda validar en el hardware objetivo. El conjunto de validación es fijo y limitado (505 imágenes), por lo que el rendimiento en dominios muy distintos puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11l-aerial-tank-v3-synth
- Dataset sintético: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset real (MLDavies): https://huggingface.co/datasets/MLDavies/russian-military-vehicles-annotated
- Dataset real (Simuletic): https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset real (shreyas231219): https://huggingface.co/datasets/shreyas231219/military-artillery-and-tanks
- Dataset real (llama-farm): https://huggingface.co/datasets/llama-farm/military-labeled-yolo
- Dataset de negativos duros (huseyincavus): https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
