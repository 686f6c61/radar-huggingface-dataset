# yehort/yolo11s-aerial-tank-v6

## Resumen

yolo11s-aerial-tank-v6 es un detector de objetos YOLO11s (variante "small" de Ultralytics) afinado por el autor yehort para la deteccion de vehiculos militares en imagenes aereas y oblicuas captadas por UAV o dron. El modelo resuelve un problema de nicho: la deteccion fiable de carros de combate y vehiculos blindados desde perspectivas de dron, con clases objetivo `tank` y `armored_vehicle`, pensado para despliegue en el borde (edge) sobre NVIDIA Jetson Orin Nano.

La version v6 es la primera entrenada sobre el dataset v6, que incorpora 1.050 renders 3D fotorrealistas (Blender/Cycles con materiales PBR y camara oblicua) y 124 imagenes pseudo-etiquetadas generadas por difusion pura, sumandose a las 8.320 imagenes reales y sinteticas del dataset v5. El modelo parte de los pesos `yolo11s.pt` (9,43 M parametros) y se afina durante 100 epocas con `imgsz=640`.

Con 9,43 M de parametros, el modelo logra un mAP@50-95 de 0,6152 y un mAP@50 de 0,9171 sobre un conjunto de validacion aereo bloqueado de 505 imagenes, lo que lo situa como el mejor resultado de la familia de modelos "s" a lo largo de todo el linaje v1-v6. La licencia es "all rights reserved", lo que restringe severamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9,43 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible de forma explicita; export ONNX disponible (soporta FP16/INT8 via ONNX Runtime) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (repo 0,1 GB); pesos base Ultralytics `.pt` implicados en el entrenamiento |

## Arquitectura y entrenamiento

El modelo es un YOLO11s de Ultralytics, un detector de objetos de una sola etapa basado en una red troncal convolucional con conexiones tipo CSP y un cuello de agregacion de caracteristicas multi-escala, con cabeza de deteccion anclada. Se parte de los pesos preentrenados `yolo11s.pt` (9,43 M de parametros) y se afina durante 100 epocas con `batch=32` e `imgsz=640` sobre el dataset v6 (9.494 imagenes de entrenamiento) en una NVIDIA A100-SXM4-80GB.

El dataset v6 combina el dataset v5 (8.320 imagenes reales y sinteticas) con 1.050 renders oblicuos 3D fotorrealistas (path-tracing en Blender/Cycles, modelos PBR reales de carros como el T-55, arboles reales y camara de dron oblicua con sesgo hacia angulos frontales/laterales poco profundos) y 124 imagenes pseudo-etiquetadas generadas por difusion pura. Las aumentaciones incluyen mosaic, escala 0,25-1,75x, rotacion de 45 grados, perspectiva/shear, jitter HSV fuerte y transformaciones de Albumentations (blur, grayscale, CLAHE), con una receta identica a lo largo de toda la familia de modelos para permitir comparaciones justas.

## Capacidades

- Deteccion de objetos en imagenes aereas y oblicuas de dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado).
- Deteccion robusta en angulos de vision oblicuos y frontales/laterales poco profundos, gracias a los renders 3D con camara sesgada.
- Elevada sensibilidad (recall) sobre objetivos dificiles: 0,9576 de recall@0,5 en carros vistos por UAV y 0,9697 en BMP-1.
- Baja tasa de falsos positivos sobre negativos duros aereos (1/137 a `conf=0.25`).
- Inferencia de una sola etapa, adecuada para tiempo real en dispositivos de borde.
- Exportacion a ONNX para despliegue en runtime no-PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Vigilancia aerea con dron en tiempo real: el modelo se ejecuta sobre Jetson Orin Nano para detectar carros y blindados en el flujo de video de una camara oblicua o cenital, con latencia de decenas de milisegundos por imagen en A100 y capacidad de procesar frames a bordo.
- Analisis de imagenes satelitales o de UAV post-mision: procesamiento por lotes de capturas para inventariar vehiculos blindados en una zona, aprovechando el mAP@50 de 0,9171 sobre el benchmark bloqueado.
- Sistemas de alerta temprana en el borde: integracion en plataformas embarcadas con restricciones de potencia y memoria, donde los 9,43 M de parametros y la exportacion ONNX permiten despliegue eficiente.
- Investigacion en vision por computador militar: modelo de referencia para comparar tecnicas de datos sinteticos (renders 3D y difusion) frente a datos reales en tareas de deteccion aerea.
- Anotacion asistida y pseudo-etiquetado: el modelo puede pre-etiquetar grandes volumenes de imagenes aereas para acelerar la creacion de datasets, dado su alto recall sobre carros y BMP-1.
- Monitorizacion de infraestructuras y control de fronteras: deteccion de vehiculos blindados en zonas restringidas mediante drones de vigilancia, con el bajo indice de falsos positivos como ventaja operativa.
- Evaluacion comparativa de familias de detectores: sirve como baseline "s-size" en estudios que comparan YOLO, RT-DETR y D-FINE sobre el mismo benchmark aereo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion aereo bloqueado de 505 imagenes (439 `tank`, 202 `armored_vehicle` incluyendo 32 BMP-1 y 32 imagenes de carro aereo de UAV Simuletic, y 137 negativos duros aereos de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,6152 |
| mAP@50 | 0,9171 |
| Tank AP@50 | 0,9121 |
| Armored Vehicle AP@50 | 0,9220 |
| UAV Tank Recall@0,5 | 0,9576 |
| BMP-1 Recall@0,5 | 0,9697 |
| Hard-Negative FP (conf=0,25) | 1/137 |
| Parametros | 9,43 M |
| Latencia A100 (batch=1) | 35,30 ms/img |

Comparativa dentro de la familia (mismo benchmark bloqueado):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-large-v2 | 31,08 | 0,7548 | 0,9467 | 58,22 |
| yolo26m-v5 | 21,78 | 0,6671 | 0,9358 | 25,85 |
| yolo11l-v5 | 25,31 | 0,6285 | 0,9273 | 48,61 |
| yolo11s-v6 (este modelo) | 9,43 | 0,6152 | 0,9171 | 35,30 |
| yolo11s-v4 | 9,43 | 0,5731 | 0,8958 | 27,07 |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,43 M de parametros, la inferencia en FP32 requiere del orden de decenas de MB de pesos, y en FP16 o INT8 aun menos. El modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (entrenamiento y benchmark), NVIDIA Jetson Orin Nano (objetivo de despliegue en el borde), Jetson Orin NX, y cualquier RTX consumer (RTX 3060, 4090, etc.) para inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas las integradas de portatiles y las placas Jetson.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (formato ONNX incluido), TensorRT para Jetson, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: 35,30 ms/imagen en A100 con batch=1 segun el autor; en Jetson Orin Nano la latencia sera mayor y no se ha publicado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Params (M) | mAP@50-95 | mAP@50 | Licencia | Enfoque |
|---|---:|---:|---:|---|---|
| yolo11s-aerial-tank-v6 | 9,43 | 0,6152 | 0,9171 | all-rights-reserved | Edge, YOLO11s |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | no disponible | Transformer, GCS |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | no disponible | Edge rapido, next-gen |
| yolo11s-v4 | 9,43 | 0,5731 | 0,8958 | no disponible | Edge, version previa |

El modelo se posiciona como el mejor "s-size" de la familia YOLO11 sobre este benchmark, superando a dfine-small-v2 en mAP@50 (0,9171 frente a 0,9200, ligeramente por debajo) pero con menos parametros (9,43 M frente a 10,21 M). Frente a dfine-small-v2, el modelo de este repo tiene menor mAP@50-95 (0,6152 frente a 0,7100), aunque con un coste computacional menor. La comparacion con modelos de la misma categoria fuera de este benchmark no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "all rights reserved": no se permite uso comercial sin autorizacion expresa del autor; contactar con yehor.tereshchenko@outlook.com.
- El modelo esta entrenado exclusivamente para dos clases (`tank` y `armored_vehicle`); no detecta otras categorias.
- El benchmark se limita a 505 imagenes de validacion; el rendimiento en dominios muy distintos (sensores, altitudes, condiciones meteorologicas) no esta caracterizado.
- Riesgo de alucinacion y falsos positivos en escenas con objetos confundibles; el autor reporta 1/137 falsos positivos sobre negativos duros, pero en produccion puede aumentar.
- Dependencia de datos sinteticos (renders 3D y difusion) en el entrenamiento, lo que puede introducir sesgos de dominio respecto a imagenes reales de campo.
- No es un modelo de lenguaje: no soporta contexto textual, tool calling ni razonamiento multi-paso.
- El repo es de 0,1 GB y no incluye informacion sobre cuantizaciones oficiales; el despliegue en INT8 requerira calibracion propia.
- No se han publicado resultados de benchmarks fuera del conjunto de validacion del autor; la generalizacion a otros teatros o sensores es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11s-aerial-tank-v6
- Dataset de renders 3D oblicuos: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Dataset de difusion generativa pura: https://huggingface.co/datasets/yehort/pure-generative-diffusion-aerial-tank-v1
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
