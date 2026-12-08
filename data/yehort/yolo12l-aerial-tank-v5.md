# yehort/yolo12l-aerial-tank-v5

## Resumen

yolo12l-aerial-tank-v5 es un modelo de deteccion de objetos de la familia YOLOv12, en su variante de tamano `l` (large), publicado por el usuario yehort en Hugging Face. Esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas desde UAV o drones, con un enfoque en angulos oblicuos y vistas en perspectiva. Se distribuye como un fine-tuning de los pesos base `yolo12l.pt` sobre un dataset propio denominado `dataset_v5`, que combina datos aereos reales con renders 3D sinteticos y refinamiento hibrido 3D+diffusion.

El modelo resuelve una tarea de vision por computador muy concreta: localizar y clasificar dos clases (`tank` y `armored_vehicle`) en escenarios de reconocimiento aereo. Su relevancia radica en que demuestra el comportamiento de la arquitectura YOLOv12, centrada en atencion, aplicada a un dominio con condiciones de vision dificiles (angulos oblicuos, oclusion, vegetacion) y con un benchmark bloqueado de 505 imagenes que permite comparar de forma reproducible con otros detectores de la misma familia.

Tecnicamente se trata de un detector de una sola etapa con 26,39 millones de parametros, entrenado a 640 px de resolucion de entrada, con una latencia de 37,49 ms/imagen en una A100 (batch=1). El repositorio ocupa 0,2 GB e incluye pesos en formato Ultralytics, con exportacion a ONNX disponible segun las etiquetas del modelo. La licencia es "all-rights-reserved", lo que restringe severamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12 (detector de una etapa, centrado en atencion), variante `l` |
| Parametros totales | 26,39 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor no especifica cuantizaciones publicadas; se infiere soporte de exportacion ONNX por las etiquetas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | all-rights-reserved (license: other) |
| Formato de pesos | Ultralytics (`.pt`), ONNX (segun etiquetas del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `yolo12l.pt` (26,39 M de parametros) y se afina sobre el dataset `dataset_v5`, compuesto por 8.320 imagenes de entrenamiento. La arquitectura YOLOv12 es un detector de una sola etapa que incorpora mecanismos de atencion en lugar de los bloques puramente convolucionales de generaciones anteriores, lo que el autor evalua explicitamente en esta linea de datasets. La resolucion de entrenamiento es de 640 px y el objetivo son dos clases: `tank` (indice 0) y `armored_vehicle` (indice 1).

El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB durante 100 epocas, aunque se interrumpio dos veces y se reanudo desde checkpoint mediante `model.train(resume=True)`; la ultima tanda supuso 84 epocas adicionales y 7,12 horas. El dataset combina datos aereos reales con el conjunto sintetico `yehort/oblique-realistic-3d-rendered-aerial-tank-v1`, generado con renders path-traced de Blender/Cycles usando modelos PBR reales de vehiculos, arboles reales y una camara de dron oblicua con sesgo hacia angulos frontales y laterales poco profundos, ademas de refinamiento hibrido 3D+diffusion. Las aumentaciones incluyen mosaic, escalado 0,25-1,75x, rotacion de 45 grados, perspectiva/shear, jitter HSV fuerte y transformaciones de Albumentations (blur, grayscale, CLAHE), con la misma receta que el resto de la familia para permitir comparaciones justas.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` y `armored_vehicle`.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Robustez ante angulos de vision oblicuos y vistas en perspectiva tipicas de UAV.
- Funcionamiento sobre imagenes de dron de alta resolucion reescaladas a 640 px.
- Exportacion a ONNX para despliegue en entornos no Ultralytics.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo linguistico).
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo de razonamiento.
- Inferencia por lotes (batch) segun el runtime de Ultralytics.

## Casos de uso

- Reconocimiento aereo de vehiculos blindados: el modelo detecta carros y blindados en imagenes de dron, adecuado para tareas de inventario y monitorizacion de areas extensas con un unico pase a 640 px.
- Analisis posterior a misiones de UAV: procesado por lotes de fotogramas capturados por drones para generar informes de presencia de vehiculos, aprovechando la latencia de 37,49 ms/imagen en A100.
- Vigilancia de perimetro en instalaciones: despliegue sobre imagenes aereas periodicas para detectar entrada de vehiculos blindados en zonas restringidas, con umbral de confianza ajustable.
- Anotacion asistida de datasets: uso del modelo como preetiquetador para acelerar el etiquetado manual de nuevas imagenes aereas de vehiculos militares.
- Investigacion en deteccion aerea: banco de pruebas reproducible para comparar la arquitectura YOLOv12 frente a D-FINE, RT-DETR o RF-DETR en el mismo benchmark bloqueado de 505 imagenes.
- Despliegue en estaciones de tierra (GCS): el autor lo orienta explicitamente a entornos con RTX 5090 o A100, por lo que encaja en puestos de mando con GPU dedicada que reciben flujos de imagen de drones.
- Filtrado de falsos positivos en pipelines de vision: combinado con un segundo detector, puede usarse para triage rapido de candidatos antes de una verificacion mas costosa.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes de tanque aereo Simuletic UAV, mas 137 imagenes de hard-negatives de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,6335 |
| mAP@50 | 0,9228 |
| Tank AP@50 | 0,9192 |
| Armored Vehicle AP@50 | 0,9263 |
| UAV Tank Recall@0.5 | 0,9515 |
| BMP-1 Recall@0.5 | 0,9697 |
| Hard-Negative FP (conf=0,25) | 3/137 |
| Parametros | 26,39 M |
| Latencia A100 (batch=1) | 37,49 ms/imagen |

Comparativa dentro de la familia publicada por el autor (mismo benchmark bloqueado):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | HardNeg FP | A100 ms/img |
|---|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 0/137 | 16,43 |
| dfine-large-v2 | 31,08 | 0,7548 | 0,9467 | 2/137 | 58,22 |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 0/137 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 2/137 | 46,61 |
| yolo26m-v5 | 21,78 | 0,6671 | 0,9358 | 4/137 | 25,85 |
| yolo11x-v5 | 56,88 | 0,6516 | 0,9243 | 1/137 | 34,64 |
| yolo12l-v5 (este modelo) | 26,39 | 0,6335 | 0,9228 | 3/137 | 37,49 |
| yolo11l-v5 | 25,31 | 0,6285 | 0,9273 | 1/137 | 48,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,39 M de parametros y entrada de 640 px, la huella es modesta y cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas por el autor: RTX 5090 o A100 para estaciones de tierra (GCS).
- Cabe en GPU de consumo: si, por tamano de parametros (26,39 M) es compatible con tarjetas consumer modernas; no se especifican modelos concretos ni VRAM minima.
- Opciones de despliegue: Ultralytics (libreria nativa), exportacion a ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: 37,49 ms/imagen en A100 con batch=1 (equivalente a unas 26,7 imagenes por segundo en ese hardware).

## Comparativa con modelos similares

| Modelo | Tipo | Params (M) | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| yolo12l-aerial-tank-v5 | YOLOv12 large | 26,39 | 0,6335 | 0,9228 | all-rights-reserved | Hugging Face (yehort) |
| yolo11l-v5 | YOLO11 large | 25,31 | 0,6285 | 0,9273 | no disponible | misma familia del autor |
| yolo26m-v5 | YOLO26 medium | 21,78 | 0,6671 | 0,9358 | no disponible | misma familia del autor |
| dfine-large-v2 | D-FINE large | 31,08 | 0,7548 | 0,9467 | no disponible | misma familia del autor |
| rfdetr-large-v2 | RF-DETR large | 33,62 | 0,7868 | 0,9493 | no disponible | misma familia del autor |

Dentro de la familia, los detectores basados en transformer (RF-DETR, D-FINE, RT-DETR) superan a YOLOv12l en mAP@50-95 sobre este benchmark, mientras que YOLOv12l queda en una posicion intermedia entre las variantes YOLO. La comparacion con modelos externos a la familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "all-rights-reserved": no se permite uso comercial sin autorizacion expresa del autor; contactar en `yehor.tereshchenko@outlook.com`.
- Solo dos clases (`tank`, `armored_vehicle`); cualquier otro objeto se ignora o puede generar falsos positivos.
- Tasa de falsos positivos en hard-negatives ligeramente elevada (3/137 a conf=0,25) frente a los mejores modelos de la familia, segun reconoce el propio autor.
- Entrenado principalmente para vistas aereas oblicuas de UAV; el rendimiento en vistas cenitales puras, satelite o angulos muy diferentes no esta documentado.
- El dataset incluye una proporcion significativa de datos sinteticos (renders 3D y refinamiento por difusion), lo que puede introducir sesgos de dominio frente a imagenes reales muy distintas.
- Riesgo de alucinacion inherente a los detectores: puede producir cajas sobre texturas o estructuras que se parezcan a vehiculos (arboles, sombras, edificios).
- No se publican datos de sesgo por geografia, iluminacion, clima ni tipo de camara; la generalizacion fuera del benchmark bloqueado es desconocida.
- El entrenamiento se interrumpio y reanudo dos veces; aunque el autor indica que se completo, no se detalla el impacto de las reanudaciones en la convergencia.
- No hay informacion sobre cuantizaciones publicadas ni metricas de rendimiento en GPUs de consumo o en dispositivos edge (Jetson).
- El modelo no es linguistico: no soporta texto, tool calling ni agentes; cualquier uso en pipelines multimodales requiere un componente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo12l-aerial-tank-v5
- Dataset sintetico referenciado: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
