# Project-Daedalus-Open/fursuit-head-seg

## Resumen

fursuit-head-seg es un modelo de segmentación de instancias basado en RF-DETR-Seg, desarrollado por Project-Daedalus-Open, especializado en la detección y segmentación de cabezas de fursuit en fotografías. A diferencia de los detectores de objetos convencionales, devuelve en una sola pasada hacia delante tanto la caja delimitadora como la máscara de instancia de cada cabeza detectada, lo que permite aislar el sujeto del fondo con precisión de píxel.

El modelo se distribuye en tres variantes de resolución —Nano (312 px), Small (384 px) y Medium (432 px)—, cada una disponible como checkpoint de PyTorch y como exportación ONNX de opset 17, además de soportar TensorRT. Su relevancia actual radica en que resuelve un caso de uso de nicho (el fandom furry y la fotografía de convenciones) con un rendimiento muy superior al de los detectores genéricos adaptados, especialmente en escenas densas con muchas cabezas solapadas, donde los modelos comparables caen por debajo de 0,4 de AP50 en modo teselado mientras este alcanza valores en torno a 0,75.

El modelo se entrenó con 1.826 fotos de fursuits con 18.150 máscaras generadas automáticamente, más 300 negativos de caras humanas extraídos de Open Images. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 1 GB. No se especifican idiomas soportados porque la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg (transformer de detección con cabezal de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 312, 384 o 432 px según variante) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX opset 17 y soporte TensorRT; cuantizaciones específicas no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoints y ONNX (opset 17); soporte TensorRT |

## Arquitectura y entrenamiento

RF-DETR-Seg es una arquitectura de detección basada en transformer (DETR-like) con un cabezal de segmentación de instancias que produce máscaras por objeto en una única pasada. El modelo se distribuye en tres escalas de resolución de entrada: Nano a 312 px, Small a 384 px y Medium a 432 px, lo que permite ajustar el equilibrio entre precisión y coste computacional. La salida combina caja delimitadora y máscara de instancia para cada detección.

El entrenamiento se realizó sobre un conjunto de 1.826 fotos de fursuits con 18.150 máscaras de cabeza generadas automáticamente, complementado con 300 negativos de caras humanas de Open Images para reducir falsos positivos. El split de entrenamiento contiene 1.680 fotos de fursuits y 275 negativos; el de validación, 146 fotos de fursuits y 25 negativos. La model card documenta una auditoría de hashes SHA-256 (primeros 16 caracteres hexadecimales) que confirmó cero coincidencias entre las imágenes de evaluación y las del bundle de entrenamiento y validación (0/205, 0/8 y 0/31), lo que descarta fuga de datos en las métricas publicadas. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens o épocas de entrenamiento.

## Capacidades

- Detección de cabezas de fursuit con caja delimitadora e IoU de 0,50 como umbral de referencia en las métricas publicadas.
- Segmentación de instancias: genera una máscara por cada cabeza detectada en una sola pasada hacia delante.
- Inferencia multi-escala mediante teselado (tiled inference) para escenas densas con muchas cabezas solapadas.
- Exportación a ONNX opset 17 y soporte de TensorRT para despliegue optimizado.
- Ejecución en navegador mediante ONNX (la demo interactiva usa la variante Medium a 432 px).
- Generación de recortes con fondo gris (gray@1.0) a partir de las máscaras, útiles como preprocesado para tareas posteriores de recuperación de personajes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección y segmentación.

## Casos de uso

- Moderación y etiquetado automático de fotos en comunidades furry: el modelo detecta y segmenta cabezas de fursuit en una sola pasada, lo que permite clasificar y organizar grandes volúmenes de imágenes de convenciones sin intervención manual.
- Recuperación de personajes (character retrieval): al aplicar las máscaras y sustituir el fondo por gris (gray@1.0) antes de pasar los recortes por un encoder congelado como DINOv3 ViT-B/16, la precisión Top-1 entre escenas sube del 79,8 % (recorte de caja cruda) al 94,8 % con la variante Small, lo que lo hace adecuado para sistemas de búsqueda de personajes.
- Generación de recortes con fondo neutro para portfolios y redes sociales: la máscara de instancia permite aislar la cabeza del fursuit y exportar recortes listos para publicar con fondo gris uniforme.
- Análisis de afluencia en convenciones: con inferencia teselada, la variante Medium alcanza 371 de 473 cabezas anotadas (78,4 % de recall) en un conjunto de 31 imágenes de multitudes, útil para estimar asistencia o densidad en eventos.
- Preprocesado para pipelines de visión por computador: las máscaras sirven como entrada limpia para clasificadores de especie, estimación de pose o modelos de identificación de personajes, reduciendo el ruido del fondo.
- Despliegue en el navegador o en dispositivos con recursos limitados: la variante Nano (312 px) exportada a ONNX permite ejecutar la detección y segmentación en cliente sin GPU dedicada, como demuestra la demo interactiva.
- Automatización de catalogación de archivos fotográficos: integrado en un pipeline por lotes con ONNX Runtime o TensorRT, el modelo puede procesar miles de fotos de eventos y etiquetar automáticamente las que contienen fursuits.

## Benchmarks y rendimiento

Detección (AP50 de caja y F1 con umbral de IoU 0,50; el corte de confianza para F1 se indica entre paréntesis):

| Modelo | Grupo pequeño (205 imágenes), pasada única | Multitud CC (8 imágenes, 201 cabezas), pasada única | Multitud CC, teselado | Multitudes densas (31 imágenes), teselado | Máscara |
|---|---:|---:|---:|---:|:---:|
| nexwayne/fursuit-yolo11m-v2 (640 px) | 0,9699 / 0,9720 (0,35) | 0,1230 / 0,1215 (0,35) | 0,3730 / 0,3755 (0,35) | 0,3390 / 0,3406 (0,35) | No |
| aibyou0830/rf-detr-for-fur (576 px) | 0,9854 / 0,9578 (0,50) | 0,1498 / 0,1302 (0,35) | 0,2822 / 0,2489 (0,50) | 0,2453 / 0,2544 (0,35) | No |
| fursuit-head-seg Nano (312 px) | 0,9765 / 0,9630 (0,50) | 0,4943 / 0,5455 (0,35) | 0,7417 / 0,7116 (0,50) | 0,7288 / 0,7182 (0,35) | Sí |
| fursuit-head-seg Small (384 px) | 0,9850 / 0,9458 (0,50) | 0,5356 / 0,5758 (0,35) | 0,7424 / 0,7346 (0,50) | 0,7505 / 0,7313 (0,35) | Sí |
| fursuit-head-seg Medium (432 px) | 0,9812 / 0,9679 (0,50) | 0,5863 / 0,5833 (0,35) | 0,7308 / 0,7127 (0,50) | 0,7891 / 0,7518 (0,35) | Sí |

Recuperación de personajes con DINOv3 congelado (972 fotos, 385 personajes, 809 consultas):

| Preprocesado (margin=1.0) | dinov3_vitb16 Top-1 global | dinov3_vitb16 Top-1 entre escenas | dinov3_vits16 Top-1 entre escenas |
|---|---:|---:|---:|
| Recorte de caja cruda (Small) | 90,2 % | 79,8 % | 83,8 % |
| Caja + máscara de fondo SAM 2.1 | 94,1 % | 88,2 % | 85,5 % |
| fursuit-head-seg Nano + gray@1.0 | 97,9 % | 93,0 % | 93,5 % |
| fursuit-head-seg Small + gray@1.0 | 98,2 % | 94,8 % | 93,9 % |
| fursuit-head-seg Medium + gray@1.0 | 98,3 % | 93,7 % | 92,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo DETR de resolución moderada (312 a 432 px), las variantes Nano y Small son aptas para GPU de consumo, aunque no se documentan cifras exactas.
- GPU recomendadas: no especificadas por el autor; por el rango de resolución y el soporte de TensorRT, cabe esperar buen rendimiento en RTX 3060/4060 en adelante, y despliegue en A100/H100 para lotes grandes, si bien no hay datos confirmados.
- Cabe en GPU de consumo: sí, especialmente las variantes Nano y Small en ONNX; la demo interactiva ejecuta la variante Medium en el navegador.
- Opciones de despliegue: ONNX Runtime (opset 17), TensorRT, PyTorch nativo y ejecución en navegador mediante ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Resolución | Máscara de instancia | AP50 grupo pequeño | AP50 multitud teselado | Licencia |
|---|---|---:|---:|---:|---|
| fursuit-head-seg (Medium) | 432 px | Sí | 0,9812 | 0,7891 | Apache 2.0 |
| nexwayne/fursuit-yolo11m-v2 | 640 px | No | 0,9699 | 0,3390 | no disponible |
| aibyou0830/rf-detr-for-fur | 576 px | No | 0,9854 | 0,2453 | no disponible |

La ventaja principal de fursuit-head-seg frente a los detectores comparables es doble: por un lado, es el único de los tres que produce máscaras de instancia; por otro, su rendimiento en escenas densas con teselado (en torno a 0,73-0,79 de AP50) supera ampliamente al de los otros modelos (0,24-0,34), que fallan en condiciones de multitud.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para cabezas de fursuit; no detecta cuerpos completos ni otras clases de objetos.
- El conjunto de entrenamiento es relativamente pequeño (1.826 fotos), lo que puede limitar la generalización a estilos, especies o condiciones de iluminación poco representadas.
- En el conjunto de multitudes densas, la variante Medium con teselado deja 102 de 473 cabezas anotadas sin detectar (78,4 % de recall), por lo que en escenas muy densas pueden perderse instancias.
- El color de relleno gris usado en la evaluación (gray@1.0) no tiene registrado el valor RGB exacto en tiempo de ejecución; la demo usa RGB (128, 128, 128) mientras que el código de evaluación fija RGB (124, 116, 104), y la puntuación de recuperación con el color de la demo no está verificada.
- No se documentan sesgos demográficos ni de otro tipo, pero al tratarse de un dataset de fotos de fursuits, la diversidad de sujetos y contextos está acotada por la composición de ese conjunto.
- Riesgo de alucinación en el sentido de falsos positivos: los 300 negativos de caras humanas de Open Images mitigan, pero no eliminan, la posibilidad de detectar caras humanas u objetos similares como cabezas de fursuit.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de las fotos de fursuits.
- No hay información sobre cuantizaciones específicas ni sobre latencia en producción, lo que obliga a validar el despliegue en el hardware objetivo antes de usarlo en un sistema real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Daedalus-Open/fursuit-head-seg
- Demo interactiva en el navegador: https://huggingface.co/spaces/Project-Daedalus-Open/fursuit-head-seg-demo
- Informe técnico (PDF en japonés): https://huggingface.co/Project-Daedalus-Open/fursuit-head-seg/resolve/main/docs/fursuit-head-seg-technical-report-ja.pdf
- Atribuciones de las fotos: https://huggingface.co/Project-Daedalus-Open/fursuit-head-seg/blob/main/ATTRIBUTIONS.csv
- Modelo comparable nexwayne/fursuit-yolo11m-v2: https://huggingface.co/nexwayne/fursuit-yolo11m-v2
- Modelo comparable aibyou0830/rf-detr-for-fur: https://huggingface.co/aibyou0830/rf-detr-for-fur
