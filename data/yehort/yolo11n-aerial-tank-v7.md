# yehort/yolo11n-aerial-tank-v7

## Resumen

YOLO11n Aerial Tank & Armored Vehicle Detector (v7) es un modelo de detección de objetos basado en la arquitectura YOLO11n de Ultralytics, afinado por el autor yehort para la detección de carros de combate y vehículos blindados en imágenes aéreas capturadas por UAV o dron. Se trata de un modelo de muy pequeño tamaño (2,61 millones de parámetros) pensado para despliegue en el borde (edge), concretamente en dispositivos Jetson Orin Nano, donde la latencia y el consumo energético son críticos.

La versión v7 es la primera de la familia entrenada sobre el conjunto de datos `dataset_v7`, que incorpora 448 fotografías reales de carros de combate procedentes de un dataset público de Mendeley (DOI 10.17632/9z7yrcrpjk.1), auditadas manualmente y sobremuestreadas 3x para incrementar el peso de datos reales frente a datos sintéticos o renderizados. El modelo distingue dos clases: `tank` (carro de combate) y `armored_vehicle` (vehículo blindado).

El modelo resulta relevante en el contexto de la familia de modelos del autor porque ofrece el mejor equilibrio entre tamaño mínimo y rendimiento en la categoría Edge-Fast, con un mAP@50-95 de 0,5845 sobre un conjunto de validación aéreo bloqueado de 505 imágenes, superando a otros modelos de su misma categoría como `yolo26n-v5` (0,5859) y `yolo26n-v3` (0,5981) en algunos aspectos, aunque con un rendimiento global inferior a los modelos Transformer de mayor tamaño de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de una etapa basado en CNN |
| Parametros totales | 2,61 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX disponible; cuantización INT8 no documentada en la información proporcionada) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | all-rights-reserved (otros, según model card) |
| Formato de pesos | no disponible explícitamente; se menciona exportación ONNX en los tags y la librería ultralytics |

## Arquitectura y entrenamiento

El modelo se basa en los pesos preentrenados `yolo11n.pt` de Ultralytics, un detector de objetos de una etapa con arquitectura CNN, y se afina durante 100 épocas con un tamaño de lote de 24 y resolución de entrada de 640x640 sobre una NVIDIA A100-SXM4-80GB. El conjunto de entrenamiento `dataset_v7` contiene 10.838 imágenes, compuesto por `dataset_v6` (9.494 imágenes) más 448 fotografías reales de carros de combate filtradas por calidad y sobremuestreadas 3x (1.344 copias). El autor documenta que el dataset original de Mendeley declaraba 3.000 imágenes reales, pero una auditoría visual manual detectó que aproximadamente el 85% estaban contaminadas (deriva de etiquetas de vídeo, capturas de videojuegos, un modelo a escala y diagramas), por lo que solo se conservaron las 448 imágenes genuinas confirmadas.

Las aumentaciones aplicadas incluyen mosaic, escalado de 0,25 a 1,75x, rotación de 45 grados, perspectiva y cizalladura, jitter HSV fuerte y transformaciones de Albumentations (desenfoque, escala de grises y CLAHE). La receta de aumentación es idéntica en toda la familia de modelos del autor para permitir una comparación justa. No se documenta el uso de RLHF, DPO ni técnicas de destilación; se trata de un ajuste fino supervisado convencional sobre un detector preentrenado.

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: `tank` (carro de combate) y `armored_vehicle` (vehículo blindado).
- Detección sobre imágenes de UAV y dron, incluyendo vistas oblicuas y cenitales.
- Capacidad de discriminación frente a negativos duros aéreos (imágenes de VisDrone sin vehículos militares), con solo 2 falsos positivos sobre 137 en el conjunto de validación a confianza 0,25.
- Reconocimiento específico de vehículos blindados tipo BMP-1 (recall@0,5 de 0,9394).
- Detección sobre imágenes aéreas de carros de combate generadas por UAV simulado (recall@0,5 de 0,9455).
- Exportación a formato ONNX para despliegue en entornos de inferencia diversos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia aérea con dron en tiempo real: el modelo se integra en la carga útil de un UAV con Jetson Orin Nano para detectar carros de combate y vehículos blindados en el flujo de vídeo, gracias a sus 2,61 M de parámetros y su latencia de 26,70 ms por imagen en A100 (adecuada para despliegue en el borde).
- Análisis posterior de misiones (post-mission analysis): procesamiento por lotes de imágenes capturadas por UAV para inventariar vehículos militares en un área de operaciones, aprovechando el recall@0,5 de 0,9455 en carros de combate.
- Monitorización de zonas de conflicto para organizaciones humanitarias: detección automatizada de vehículos blindados en imágenes aéreas de acceso público para documentar despliegues, con la advertencia de que la licencia all-rights-reserved restringe el uso comercial.
- Investigación académica en visión por computador aplicada a teledetección: el modelo sirve como línea base ligera para experimentos de detección de objetos militares en imágenes aéreas, con un rendimiento documentado y reproducible sobre un conjunto de validación bloqueado.
- Despliegue en sistemas embarcados de bajo consumo: al caber en Jetson Orin Nano, se puede ejecutar en plataformas con presupuesto energético limitado para tareas de detección continua en el borde.
- Evaluación comparativa de detectores en el dominio aéreo militar: el modelo forma parte de una familia con un leaderboard público que permite comparar arquitecturas CNN y Transformer bajo la misma receta de entrenamiento y el mismo conjunto de validación.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación aéreo bloqueado de 505 imágenes (439 `tank`, 202 `armored_vehicle`, incluyendo 32 imágenes de BMP-1 y 32 de carros aéreos de UAV simulado, más 137 negativos duros aéreos de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5845 |
| mAP@50 | 0,9028 |
| Tank AP@50 | 0,8928 |
| Armored Vehicle AP@50 | 0,9128 |
| UAV Tank Recall@0,5 | 0,9455 |
| BMP-1 Recall@0,5 | 0,9394 |
| Falsos positivos en negativos duros (conf=0,25) | 2/137 |
| Parametros | 2,61 M |
| Latencia en A100 (batch=1) | 26,70 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (2,61 M de parámetros), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA A100-SXM4-80GB para entrenamiento (documentado); para inferencia, el modelo está pensado para Jetson Orin Nano (edge). Cabe en RTX 4090, RTX 3090, RTX 2080 y GPUs de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM; también en dispositivos embebidos tipo Jetson Orin Nano.
- Opciones de despliegue: Ultralytics (librería nativa), exportación ONNX para ONNX Runtime, TensorRT (habitual en Jetson), y otros runners compatibles con ONNX.
- Latencia y throughput estimados: 26,70 ms/imagen en A100 con batch=1 (documentado). No se proporcionan datos de throughput ni latencia en Jetson Orin Nano en la información disponible.

## Comparativa con modelos similares

Comparación con modelos de la misma familia y categoría Edge-Fast, evaluados sobre el mismo conjunto de validación bloqueado de 505 imágenes:

| Modelo | Tier | Parametros (M) | mAP@50-95 | mAP@50 | UAV Recall@0,5 | BMP-1 Recall@0,5 | FP duros (c=0,25) | Latencia A100 (ms/img) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `yolo11n-v7` (este modelo) | Edge-Fast (Orin Nano) | 2,61 | 0,5845 | 0,9028 | 0,9455 | 0,9394 | 2/137 | 26,70 |
| `yolo26n-v3` | Edge-Fast-NextGen (Orin Nano) | 2,53 | 0,5981 | 0,9163 | 0,9273 | 0,9697 | 2/137 | 30,24 |
| `yolo26n-v5` | Edge-Fast-NextGen (Orin Nano) | 2,53 | 0,5859 | 0,9066 | 0,9394 | 0,9091 | 4/137 | 26,60 |
| `yolo11s-v6` | Edge (Orin Nano) | 9,43 | 0,6152 | 0,9171 | 0,9576 | 0,9697 | 1/137 | 35,30 |

El modelo se sitúa en la parte media-baja del leaderboard de la familia, con un rendimiento inferior al `yolo26n-v3` en mAP global pero con mejor recall en UAV Tank y menor latencia que este. Frente al `yolo11s-v6`, de mayor tamaño, pierde en mAP global pero gana en latencia y tamaño.

## Limitaciones y advertencias

- Licencia all-rights-reserved: el uso comercial está restringido y requiere contacto con el autor (`yehor.tereshchenko@outlook.com`); no es una licencia de código abierto.
- El modelo está entrenado exclusivamente para dos clases (`tank` y `armored_vehicle`); no detecta otras categorías de objetos y no debe emplearse fuera de ese dominio.
- El conjunto de datos de entrenamiento incluye una proporción significativa de imágenes renderizadas o sintéticas (además de las 448 fotografías reales auditadas), lo que puede introducir un sesgo de dominio respecto a imágenes reales de campo.
- El autor documenta que el dataset original de Mendeley estaba contaminado en un 85% (deriva de etiquetas, capturas de videojuegos, modelos a escala, diagramas); aunque se filtró, persiste el riesgo de que queden ejemplos ruidosos.
- Riesgo de alucinación: como todo detector de objetos, puede generar falsos positivos en escenas con objetos visualmente similares (vehículos civiles grandes, maquinaria pesada) o en condiciones de baja resolución; el benchmark reporta 2 falsos positivos sobre 137 negativos duros, pero no se documenta el comportamiento en otros dominios.
- No se dispone de información sobre sesgos geográficos, condiciones meteorológicas, horarios del día ni tipos de sensores (RGB, infrarrojo) cubiertos por el entrenamiento.
- El modelo no procesa lenguaje natural ni tiene capacidades multimodales más allá de la detección de objetos en imágenes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles públicamente o que el repositorio está vacío; conviene verificar la disponibilidad real de los artefactos antes de usarlo en producción.
- No se documentan resultados de latencia ni consumo en el dispositivo objetivo declarado (Jetson Orin Nano), solo en A100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11n-aerial-tank-v7
- Dataset de imágenes reales filtradas: https://huggingface.co/yehort/real-tank-images-mendeley-filtered-v1
- Dataset de imágenes aéreas renderizadas oblicuas: https://huggingface.co/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Dataset original de Mendeley (DOI): https://doi.org/10.17632/9z7yrcrpjk.1
- Ultralytics YOLO11 (documentación): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
