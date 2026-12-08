# yehort/yolo12l-aerial-tank-v4

## Resumen

YOLO12l Aerial Tank & Armored Vehicle Detector (v4) es un modelo de detección de objetos desarrollado por el usuario yehort, especializado en la identificación de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas desde drones o UAV. Se basa en la arquitectura YOLO12 en su variante large, una evolución de la familia YOLO que incorpora mecanismos de atención (bloques A2C2f) en lugar de depender exclusivamente de convoluciones, y que Ultralytics distribuye como pesos preentrenados sobre los que se ha realizado un ajuste fino.

El modelo resuelve un problema muy concreto: la detección fiable de dos clases objetivo (`tank` y `armored_vehicle`) en escenarios aéreos con perspectivas cenitales u oblicuas, donde los objetos son pequeños, aparecen parcialmente ocluidos y el fondo (terreno, vegetación, infraestructura) genera falsos positivos. Para ello, el autor ha construido un pipeline de datos que combina imágenes reales, composiciones sintéticas 2D y renders 3D path-traced generados con Blender/Cycles, sumando un total de 5.620 imágenes de entrenamiento.

La relevancia de esta ficha reside en que se trata del primer modelo de la colección del autor entrenado sobre el dataset v4 (el primero con renders 3D genuinos) y el primero en emplear la arquitectura YOLO12. Con 26,39 M de parámetros y una latencia de 35,93 ms por imagen en una A100, se posiciona como una opción de gama media-alta dentro del leaderboard interno del autor, por detrás de detectores transformer como RF-DETR o D-FINE en precisión media (mAP@50-95), pero con un rendimiento competitivo en mAP@50 y un recall elevado en las clases de interés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 large (Ultralytics), atención con bloques A2C2f |
| Parametros totales | 26,39 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX y pesos Ultralytics; cuantización INT8/FP16 posible vía exportación, no documentada por el autor) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | all-rights-reserved (otros; ver LICENSE en el repositorio) |
| Formato de pesos | Ultralytics (.pt) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados `yolo12l.pt` de Ultralytics, correspondientes a la arquitectura YOLO12 en su tamaño large. YOLO12 es una evolución de la familia YOLO que sustituye parte de los bloques convolucionales por mecanismos de atención, organizados en bloques A2C2f, lo que permite modelar dependencias globales dentro de la imagen sin renunciar a la eficiencia de inferencia característica de la familia. El ajuste fino se realizó durante 100 épocas con un tamaño de lote de 32 e imágenes redimensionadas a 640×640, sobre una NVIDIA A100-SXM4-80GB.

El dataset de entrenamiento, denominado `dataset_v4`, es la principal innovación del modelo. Combina el `dataset_v3` (4.123 imágenes reales y composiciones sintéticas 2D) con 1.333 renders 3D path-traced genuinos generados en Blender/Cycles (mallas de vehículos CC0 sobre terreno procedural, con cámara configurada para simular el campo de visión de un dron tipo D455) y 164 imágenes procedentes del dataset público `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset` (muestra gratuita bajo licencia CC BY-NC 4.0). En total, 5.620 imágenes de entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de detección de objetos.

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: `tank` (índice 0) y `armored_vehicle` (índice 1).
- Localización con cajas delimitadoras y puntuaciones de confianza por clase, en formato estándar de detección de objetos.
- Funcionamiento sobre imágenes de dron con campo de visión tipo D455, incluyendo perspectivas cenitales y oblicuas.
- Robustez frente a negativos duros: solo 3 falsos positivos sobre 137 imágenes aéreas de VisDrone a confianza 0,25.
- Recall elevado en las clases objetivo: 0,9515 para tanques en imágenes UAV y 0,9394 para BMP-1.
- Exportación a ONNX para despliegue en entornos sin dependencia de PyTorch.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, ni procesamiento de lenguaje natural o audio.
- Capacidades multilingües: no aplica (modelo puramente visual).

## Casos de uso

- Vigilancia aérea automatizada con drones: el modelo puede procesar el flujo de vídeo de un UAV y emitir detecciones de carros y blindados en tiempo casi real (35,93 ms/imagen en A100), adecuado para sistemas de alerta temprana en misiones de reconocimiento.
- Análisis posterior de misiones (post-flight analysis): dado su recall del 95,15 % en tanques sobre imágenes UAV, resulta útil para revisar grandes volúmenes de capturas aéreas y etiquetar automáticamente objetivos para informes.
- Monitorización de zonas de conflicto con fines humanitarios: organizaciones de verificación pueden emplear el modelo para detectar concentraciones de vehículos blindados en imágenes satelitales o de dron y documentar movimientos.
- Anotación asistida de datasets: el modelo sirve como preetiquetador en pipelines de anotación humana, reduciendo el coste de construir nuevos conjuntos de datos aéreos de vehículos militares.
- Investigación en visión por computador aplicada a teledetección: permite comparar arquitecturas YOLO12 frente a detectores transformer (RF-DETR, D-FINE) en un benchmark aéreo controlado de 505 imágenes, útil para estudios académicos sobre detección de objetos pequeños.
- Despliegue en sistemas de borde (edge): con 26,39 M de parámetros y exportación ONNX, puede integrarse en plataformas embebidas con GPU (Jetson Orin NX, RTX 5090 Laptop) para inferencia a bordo de drones, siempre que la licencia lo permita.
- Simulación y entrenamiento militar: generación de escenarios sintéticos donde el modelo actúa como detector de referencia para validar pipelines de percepción antes de desplegarlos en entornos reales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación aéreo bloqueado de 505 imágenes (439 `tank`, 202 `armored_vehicle`, 137 negativos duros de VisDrone):

| Métrica | Valor |
|---|---|
| mAP@50-95 | 0,5456 |
| mAP@50 | 0,8634 |
| Tank AP@50 | 0,8673 |
| Armored Vehicle AP@50 | 0,8595 |
| UAV Tank Recall@0,5 | 0,9515 |
| BMP-1 Recall@0,5 | 0,9394 |
| Falsos positivos en negativos duros (conf=0,25) | 3/137 |
| Parámetros | 26,39 M |
| Latencia en A100 (batch=1) | 35,93 ms/imagen |

Comparativa con otros modelos del mismo leaderboard interno del autor (mismo conjunto de validación):

| Modelo | Params (M) | mAP@50-95 | mAP@50 | Tank AP50 | AV AP50 | Recall UAV | FP negativos duros | ms/img A100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 0,9527 | 0,9459 | 0,9636 | 0/137 | 16,43 |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 0,9164 | 0,9389 | 0,9455 | 0/137 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 0,9234 | 0,9484 | 0,9212 | 2/137 | 46,61 |
| yolo26m-v3 | 21,78 | 0,5894 | 0,9200 | 0,9091 | 0,9308 | 0,9273 | 0/137 | 14,60 |
| yolo11s-v4 | 9,43 | 0,5731 | 0,8958 | 0,8898 | 0,9019 | 0,9515 | 0/137 | 27,07 |
| **yolo12l-v4** | **26,39** | **0,5456** | **0,8634** | **0,8673** | **0,8595** | **0,9515** | **3/137** | **35,93** |
| yolo11l-v3 | 25,31 | 0,5392 | 0,8667 | 0,8587 | 0,8747 | 0,9455 | 1/137 | 15,91 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Para un modelo de 26,39 M de parámetros en FP32, la estimación teórica ronda los 0,1 GB de pesos, pero el consumo real depende del tamaño de lote, resolución de entrada (640×640) y backend de ejecución.
- GPU recomendadas: el autor reporta latencia medida en NVIDIA A100-SXM4-80GB (35,93 ms/imagen con batch=1). Por tamaño, el modelo debería caber holgadamente en RTX 4090, RTX 3090, RTX 5090 y GPUs de gama media con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; se espera que funcione en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores, así como en plataformas embebidas tipo Jetson Orin NX o Orin Nano (el autor incluye estas plataformas en su leaderboard para otros modelos de la familia).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (previa exportación), y en general cualquier runtime compatible con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que son específicos de modelos de lenguaje.
- Latencia y throughput estimados: 35,93 ms/imagen en A100 con batch=1 según el autor; no se proporcionan cifras de throughput agregado ni latencias en otras GPUs.

## Comparativa con modelos similares

| Modelo | Arquitectura | Params (M) | Contexto/entrada | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| yolo12l-v4 (este modelo) | YOLO12 large (atención) | 26,39 | 640×640 | 0,5456 | all-rights-reserved | Hugging Face (yehort) |
| yolo11l-v3 | YOLO11 large | 25,31 | 640×640 | 0,5392 | no disponible | Hugging Face (misma colección) |
| yolo11s-v4 | YOLO11 small | 9,43 | 640×640 | 0,5731 | no disponible | Hugging Face (misma colección) |
| rfdetr-large-v2 | RF-DETR (DINOv2) | 33,62 | 728×728 | 0,7868 | no disponible | Hugging Face (misma colección) |
| dfine-medium-v2 | D-FINE (transformer) | 19,44 | 640×640 | 0,7146 | no disponible | Hugging Face (misma colección) |

La comparación se limita a los modelos del mismo leaderboard interno del autor, ya que no se dispone de datos de benchmarks externos para esta tarea específica. Frente a los detectores transformer (RF-DETR, D-FINE, RT-DETR), el modelo queda por debajo en mAP@50-95 pero compite en mAP@50 y ofrece un recall muy alto en la clase tanque. Frente a YOLO11 large, mejora ligeramente en mAP@50-95 y mAP@50, aunque con mayor latencia en A100.

## Limitaciones y advertencias

- Licencia `all-rights-reserved`: no se permite ningún uso, incluido el comercial, sin autorización expresa del autor. Contacto indicado: yehor.tereshchenko@outlook.com.
- El subconjunto de 164 imágenes procedente de `Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset` está bajo CC BY-NC 4.0 (no comercial), lo que añade una restricción adicional al uso del modelo entrenado con esos datos.
- El modelo está entrenado exclusivamente para dos clases (`tank` y `armored_vehicle`); no detecta otras categorías y fallará o dará falsos positivos ante vehículos civiles, infantería u otros objetos.
- Sesgos de dominio: el entrenamiento se apoya en gran medida en datos sintéticos (composiciones 2D y renders 3D), lo que puede generar una brecha de dominio respecto a imágenes reales de sensores, condiciones meteorológicas, iluminación nocturna o terrenos no representados en el dataset.
- Riesgo de alucinación (falsos positivos) en escenarios con objetos visualmente similares (contenedores, maquinaria agrícola, vehículos recreativos) y en negativos duros no cubiertos por VisDrone.
- El rendimiento en mAP@50-95 (0,5456) es moderado en comparación con detectores transformer del mismo leaderboard, lo que limita su uso en aplicaciones que requieran localización muy precisa.
- No se documentan sesgos demográficos ni geográficos específicos más allá de la composición del dataset, que no está detallada por regiones.
- No hay información sobre el rendimiento en imágenes nocturnas, infrarrojas o con baja visibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- El uso del modelo en contextos militares reales puede estar sujeto a regulaciones nacionales e internacionales sobre exportación de tecnología de doble uso; el autor no proporciona guía al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo12l-aerial-tank-v4
- Dataset sintético 3D: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Dataset de composición sintética 2D: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset público de referencia (muestra CC BY-NC 4.0): https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Repositorio Ultralytics YOLO12: https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
- Contacto del autor: yehor.tereshchenko@outlook.com
