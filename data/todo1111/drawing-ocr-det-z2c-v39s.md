# todo1111/drawing-ocr-det-z2c-v39s

## Resumen
`todo1111/drawing-ocr-det-z2c-v39s` es un modelo de detección de objetos basado en RF-DETR (variante LargeDeprecated) que identifica dos tipos de elementos en dibujos técnicos o planos: etiquetas de texto (clase 0, "項目" / ítems) y tablas (clase 1, "表"). Lo publica el usuario de Hugging Face `todo1111` y se distribuye con archivos de pesos propios del framework RF-DETR (`checkpoint_best_ema.pth`) junto con registros de entrenamiento.

Resuelve una tarea específica de OCR estructural: localizar recuadros y elementos textuales en planos antes de aplicar un OCR posterior, lo que permite separar contenido estructurado (tablas) de anotaciones sueltas (ítems) en documentos técnicos complejos, incluyendo formas complejas y texto girado que aparecen en los dibujos sintéticos de entrenamiento.

El modelo se ha entrenado únicamente con datos sintéticos (`drawing-ocr-synth-z2c-v39s-1500`, 1.500 imágenes) y reporta métricas altas sobre el conjunto de validación sintético: mAP50 de 0,987 y mAP50-95 de 0,929 en 50 dibujos. Publicado el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y un repositorio de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR, variante LargeDeprecated (`--size LargeDeprecated`), con 2 clases (`num_classes=2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de detección; resolución de entrada 896×896 tras redimensionado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (detector de regiones, no de texto; entrenado con etiquetas en japonés en la documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch de RF-DETR: `checkpoint_best_ema.pth`) |

Otros parámetros relevantes del entrenamiento:

| Parametro | Valor |
|---|---|
| Resolución de entrada | 896×896 (recorte cuadrado tras redimensionar el lado largo a 2400 px, con paso de ventana 672) |
| Épocas | 8 |
| Batch | 2 con acumulación 8 (tamaño efectivo 16) |
| Learning rate | 2e-4 |
| Inicialización | pesos preentrenados en COCO |
| Conjunto de entrenamiento | 1.450 dibujos → 17.400 regiones y 366.679 cajas |
| Conjunto de validación | 50 dibujos → 600 regiones y 7.705 cajas |
| Tamaño del repositorio | 0,5 GB |
| Ficheros incluidos | `checkpoint_best_ema.pth`, `metrics.csv`, `training_config.json`, `train.log` |

## Arquitectura y entrenamiento
El modelo emplea RF-DETR en configuración LargeDeprecated, un detector basado en transformer (DETR con backbone Real-Time y decodificador de queries) especializado en detección end-to-end de cajas y clases. La salida son dos clases: 項目 (ítems/etiquetas de texto) y 表 (tablas). Se entrenó partiendo de pesos preentrenados en COCO usando el script `train/det_train.py` del kit `drawing-ocr-v15-kit` sin modificaciones, con `--size LargeDeprecated --epochs 8 --batch 2 --accum 8 --lr 2e-4`.

El entrenamiento se realizó sobre `drawing-ocr-synth-z2c-v39s-1500`, un dataset sintético con formas complejas y texto inclinado: 1.000 hojas de formato normal y 500 de formato grande. El preprocesado redimensiona el lado largo a 2.400 píxeles y extrae recortes cuadrados de 896×896 con desplazamiento de 672 píxeles, igual que hace `det_serve.py`. No se informa de una fase de ajuste con datos reales ni de etapas de RLHF/DPO, algo esperable en un detector. Los autores indican que las métricas de validación no son comparables directamente con una versión previa denominada "slant" porque el conjunto de validación cambia.

## Capacidades
- Detección de cajas delimitadoras de dos clases: regiones de texto o ítems (clase 0) y tablas (clase 1).
- Manejo de texto inclinado y formas complejas, gracias al dataset de entrenamiento.
- Segmentación de planos de gran tamaño mediante recortes cuadrados de 896×896 con solapamiento (ventana 672) y reconstrucción posterior.
- Modelo unificado (end-to-end) propio de la familia DETR: devuelve cajas y clases sin necesidad de NMS.
- No soporta generación de texto, OCR de caracteres, tool calling, agentes, razonamiento multilingüe ni visión general fuera del dominio de detección estructural.
- Inferencia vía librería `rfdetr` y script `det_serve.py`.

## Casos de uso
- Digitalización de planos técnicos: el modelo localiza primero ítems y tablas en planos de gran tamaño y entrega las bbox al OCR para transcribir solo las regiones relevantes, reduciendo el coste computacional frente a OCR sobre la imagen completa.
- Extracción de tablas de planos de ingeniería: la clase 1 permite aislar tablas de mediciones, notas o listados de materiales para enviarlas a un parser de tablas.
- Pipelines de documentación de taller: en planos con anotaciones inclinadas, la detección robusta a inclinación permite pasos posteriores de extracción de texto sin escritorio alineado.
- Clasificación previa de regiones antes de OCR especializado: distinguir ítems sueltos de tablas permite enrutar cada recorte a un motor de OCR o parser distinto.
- Preextracción de regiones para revisión humana: en herramientas de gestión documental, las bboxes se muestran al revisor para priorizar la revisión de tablas o anotaciones.
- Construcción de datasets supervisados para OCR: el detector puede usarse como anotador automático sobre planos reales y validarse con revisión manual, generando nuevas etiquetas de regiones.
- Detección de tablas en documentos arquitectónicos escaneados para clasificación de documentos por tipo de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos en la información disponible. El autor reporta métricas de validación sobre el conjunto sintético de 50 dibujos con EMA:

| Métrica | Valor |
|---|---|
| mAP50 | 0,987 |
| mAP50-95 | 0,929 |
| Dataset de validación | 50 dibujos sintéticos, 600 regiones y 7.705 cajas |

El autor advierte que estos valores no comparables con la versión previa "slant" porque el conjunto de validación cambia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,5 GB, lo que da una cota inferior orientativa del peso del checkpoint en `float32`/`float16`.
- GPU recomendadas: no disponible. Por la resolución de inferencia (896×896) y la variante `LargeDeprecated`, una GPU con al menos 8 GB de VRAM es razonable, aunque el autor no lo especifica.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090), pero no está confirmado por el autor.
- Opciones de despliegue: inferencia con la librería `rfdetr` y el script `det_serve.py --ckpt checkpoint_best_ema.pth --size LargeDeprecated` con `num_classes=2` y `resolution=896`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `todo1111/drawing-ocr-det-z2c-v39s` | RF-DETR (LargeDeprecated) | 2 (ítem y tabla) | Apache 2.0 | Hugging Face, 0 descargas | Entrenado con 1.500 dibujos sintéticos; mAP50 0,987 en validación sintética |
| Familia RF-DETR base (preentrenada en COCO) | RF-DETR | 80 clases COCO | Apache 2.0 (según versión) | Roboflow / repositorios públicos | No especializada en planos; no detecta clases ítem/tabla |
| Otros detectores DETR o YOLO personalizados en documentación | Varias | Configurable | Varias | Varias | No disponibles datos comparables en la información proporcionada |

Los datos de comparación con otros detectores de OCR sobre planos no están disponibles en la información suministrada.

## Limitaciones y advertencias
- Modelo entrenado únicamente con datos sintéticos: la transferencia a planos reales con ruido de escaneo, resoluciones distintas o estilos tipográficos no representados no está verificada.
- Las métricas de mAP se midieron sobre 50 dibujos sintéticos de validación; con solo 600 regiones y 7.705 cajas, la variabilidad estadística puede ser significativa.
- No se documenta soporte multilingüe de OCR ni reconocimiento de texto; el modelo solo detecta regiones.
- Riesgo de falsos positivos en dibujos con elementos geométricos que se parezcan a tablas o ítems sin serlo.
- No se informa del rendimiento en imágenes más grandes que el tamaño de ventana 896×896: la segmentación por recortes puede introducir cajas partidas en los bordes.
- Depende de la librería `rfdetr` y de la variante `LargeDeprecated`; la carga debe especificar `--size LargeDeprecated` explícitamente.
- Sin descargas ni validación de la comunidad en el momento de la consulta; el modelo es reciente y no ha sido evaluado de forma independiente.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones de atribución más allá de las habituales.

## Enlaces
- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-det-z2c-v39s
- Repositorio RF-DETR: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo o Space: no disponible en la información proporcionada
- Scripts asociados (`det_serve.py`, `train/det_train.py`): mencionados en la model card, pero sin URL pública en la información suministrada
