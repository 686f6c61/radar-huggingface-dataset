# yehort/rtdetr-x-aerial-tank-v3-synth

## Resumen

RT-DETR-X Aerial Tank & Armored Vehicle Detector (v3) es un modelo de detección de objetos basado en la arquitectura RT-DETR-X de Ultralytics, la variante más grande de la familia RT-DETR (detector transformer en tiempo real sin NMS). Lo desarrolla el autor independiente yehort y está especializado en la detección de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas desde UAV o dron.

El modelo se ha afinado sobre el dataset `v3`, una mezcla de imágenes reales y sintéticas (4.123 imágenes de entrenamiento), partiendo de los pesos `rtdetr-x.pt` de Ultralytics durante 80 épocas con resolución de 640 píxeles. Con 67,31 M de parámetros, es la variante de mayor tamaño de la familia RT-DETR evaluada por el autor, y su propósito declarado es comprobar si el backbone más grande cierra la brecha con los líderes de la familia DETR (RF-DETR, RT-DETRv2, D-FINE) sobre los mismos datos de entrenamiento reales más sintéticos.

Es relevante como caso de estudio de escalado dentro de la familia RT-DETR en un dominio muy específico (detección aérea de vehículos militares) y por publicar una comparativa completa contra 22 modelos alternativos sobre un benchmark fijo de 505 imágenes. La licencia es "all rights reserved", lo que restringe seriamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-X (transformer detector en tiempo real, NMS-free), Ultralytics |
| Parametros totales | 67,31 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (librería Ultralytics); pesos .pt no confirmados en la información disponible |

## Arquitectura y entrenamiento

RT-DETR (Real-Time Detection Transformer) es un detector transformer end-to-end que elimina la necesidad de supresión no máxima (NMS) mediante un decodificador con consultas de objeto y asignación húngara. La variante X es la de mayor capacidad de la familia en Ultralytics, con un backbone convolucional más profundo que la variante L (32,81 M de parámetros). El modelo se inicializa desde `rtdetr-x.pt` y se afina durante 80 épocas con `batch=24`, `imgsz=640`, optimizador AdamW, `lr0=1e-4`, `lrf=0.01` y `warmup_epochs=3`, receta que el autor ya validó en `rtdetr-l-v3` para evitar la divergencia a NaN que provocaba el schedule `optimizer=auto` por defecto de Ultralytics.

El entrenamiento se realizó sobre `dataset_v3` (4.123 imágenes reales más sintéticas) en una NVIDIA A100-SXM4-80GB. Las aumentaciones incluyen mosaic a 0,5, sin mixup ni copy-paste, y el resto de rotación, jitter HSV y perspectiva usadas en toda la familia. El dataset combina imágenes aéreas reales con composiciones sintéticas (dataset `yehort/synthetic-aerial-tank-compositing-v1`) y negativos duros de VisDrone. Las clases objetivo son dos: `tank` (0) y `armored_vehicle` (1).

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: carro de combate (`tank`) y vehículo blindado (`armored_vehicle`).
- Detección end-to-end sin NMS, lo que simplifica el postprocesado en pipelines de producción.
- Inferencia en tiempo real: 43,16 ms/imagen en A100 con batch=1 (aproximadamente 23 FPS).
- Robustez ante negativos duros: 8 falsos positivos sobre 137 imágenes de VisDrone a confianza 0,25.
- Alta sensibilidad sobre objetivos concretos: recall@0,5 de 0,9394 sobre imágenes de dron y 1,0000 sobre BMP-1.
- No soporta tool calling, agentes, texto ni multimodalidad; es exclusivamente un detector de visión.
- No dispone de capacidades multilingües ni de razonamiento; su única salida son cajas y etiquetas de clase.

## Casos de uso

- Vigilancia aérea con dron: integración en la carga útil de un UAV para detectar vehículos blindados en tiempo real, aprovechando los 43 ms/imagen en A100 o su despliegue en GPU de gama alta.
- Análisis posterior de misiones: procesado por lotes de capturas aéreas para inventariar vehículos militares en un área, con recuento por clase y geolocalización aproximada.
- Monitorización de zonas de conflicto: detección automática sobre imágenes satelitales o de dron de baja altitud para alertar de concentraciones de blindados.
- Evaluación de daños y verificación de objetivos: comparación de capturas antes y después para confirmar presencia o ausencia de vehículos en coordenadas concretas.
- Filtrado de negativos en datasets: uso como preetiquetador para descartar imágenes sin vehículos militares antes de un etiquetado manual, gracias a su bajo número de falsos positivos sobre VisDrone.
- Investigación en detección aérea: modelo de referencia para estudiar el escalado de RT-DETR en dominios de objetos pequeños y clases militares, con benchmark reproducible de 505 imágenes.
- Despliegue en estaciones de tierra (GCS): ejecución en GPU de escritorio (RTX 5090, A100) para análisis en cuasi tiempo real de flujos de vídeo de dron.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación fijo de 505 imágenes aéreas (439 `tank`, 202 `armored_vehicle`, incluidos 32 BMP-1 y 32 imágenes sintéticas de dron, más 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5759 |
| mAP@50 | 0,9254 |
| Tank AP@50 | 0,9253 |
| Armored Vehicle AP@50 | 0,9255 |
| UAV Tank Recall@0,5 | 0,9394 |
| BMP-1 Recall@0,5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 8/137 |
| Parametros | 67,31 M |
| Latencia A100 (batch=1) | 43,16 ms/img |

Comparativa con los modelos líderes del mismo benchmark (extracto de la tabla del autor):

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 46,61 |
| dfine-medium-v2 | 19,44 | 0,7146 | 0,9170 | 42,24 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |
| rtdetr-x-v3 (este modelo) | 67,31 | 0,5759 | 0,9254 | 43,16 |
| rtdetr-l-v3 | 32,81 | 0,4784 | 0,8943 | 21,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 67,31 M de parámetros en FP32 son aproximadamente 270 MB de pesos, y en FP16 unos 135 MB, más memoria de activaciones para entrada a 640 px (estimación orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada para el benchmark y el entrenamiento). Por su latencia de 43 ms/imagen, encaja en GPU de gama alta de centro de datos o estación de trabajo.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM (RTX 3060/4060 en adelante); el autor la clasifica como "GCS-Transformer-Heavy" y la asocia a RTX 5090 o A100 para uso en estación de tierra.
- Opciones de despliegue: Ultralytics (librería nativa), ONNX Runtime (formato publicado), y conversión a TensorRT o OpenVINO para aceleración; no se documenta soporte directo en llama.cpp u Ollama (no aplica a un detector de visión).
- Latencia y throughput: 43,16 ms/imagen en A100 con batch=1; el throughput con lotes mayores no está publicado.
- Despliegue en borde: el autor no lo sitúa en la categoría de borde (Jetson Orin Nano), a diferencia de las variantes YOLO de su familia; su uso previsto es estación de tierra.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) | Licencia |
|---|---:|---:|---:|---:|---|
| rtdetr-x-v3 (este modelo) | 67,31 | 0,5759 | 0,9254 | 43,16 | all-rights-reserved |
| rtdetr-l-v3 | 32,81 | 0,4784 | 0,8943 | 21,36 | no disponible |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 46,61 | no disponible |
| dfine-xlarge-v2 | 62,46 | 0,7374 | 0,9277 | 120,18 | no disponible |
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 | no disponible |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 | no disponible |

Dentro de la propia familia RT-DETR, el salto de L a X mejora el mAP@50-95 de 0,4784 a 0,5759 con el doble de parámetros y el doble de latencia. Sin embargo, el modelo queda por debajo de alternativas transformer más pequeñas y rápidas en el mismo benchmark (rfdetr-large-v2, rtdetrv2-r50-v2, dfine-xlarge-v2), e incluso por debajo de detectores YOLO de 2,53 M de parámetros en mAP@50-95 (yolo26n-v3, 0,5981). El autor reconoce explícitamente que el escalado no cierra la brecha con los líderes.

## Limitaciones y advertencias

- Licencia "all rights reserved": no se permite uso comercial sin autorización expresa del autor; contactar en yehor.tereshchenko@outlook.com.
- Dominio muy restringido: solo dos clases (`tank`, `armored_vehicle`) y solo vista aérea; no detecta otros objetos ni funciona en vista terrestre.
- Rendimiento por debajo de alternativas más pequeñas en el mismo benchmark: 0,5759 de mAP@50-95 frente a 0,7868 de rfdetr-large-v2 con la mitad de parámetros.
- 8 falsos positivos sobre 137 negativos duros a confianza 0,25, el peor registro entre los modelos transformer de la comparativa (frente a 0 de rfdetr-large-v2 y dfine-xlarge-v2).
- Sesgos de dataset: entrenado sobre una mezcla de imágenes reales y sintéticas; el rendimiento en escenarios reales fuera de la distribución (otras altitudes, sensores, condiciones meteorológicas) no está validado.
- Riesgo de alucinación en forma de falsos positivos sobre texturas o estructuras que se parezcan a vehículos blindados; requiere umbral de confianza ajustado en producción.
- Latencia de 43 ms/imagen en A100 lo hace poco adecuado para despliegue en borde (Jetson Orin Nano) sin cuantización adicional no documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa por la comunidad.
- No se documentan resultados de robustez ante oclusión, objetos pequeños o imágenes nocturnas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/rtdetr-x-aerial-tank-v3-synth
- Dataset de composición sintética: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Repositorio de Ultralytics (RT-DETR): https://github.com/ultralytics/ultralytics
- Paper de RT-DETR: https://arxiv.org/abs/2304.08069
- Paper de RT-DETRv2: https://arxiv.org/abs/2407.17140
- Contacto del autor: yehor.tereshchenko@outlook.com
