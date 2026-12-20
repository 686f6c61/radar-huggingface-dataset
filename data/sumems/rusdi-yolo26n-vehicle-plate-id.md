# sumems/rusdi-yolo26n-vehicle-plate-id

## Resumen

`rusdi-yolo26n-vehicle-plate-id` es un detector de objetos de una sola etapa basado en Ultralytics YOLO26n, desarrollado por el usuario `sumems` y publicado en Hugging Face. El modelo detecta vehículos y matrículas en seis clases (`car`, `motorcycle`, `truck`, `bus`, `license_plate`, `bicycle`) y está pensado para pipelines de reconocimiento automático de matrículas (ALPR/ANPR), con especial foco en el contexto indonesio. Se distribuye en formato ONNX y PyTorch, con exportación `nms=False` (end-to-end sin NMS externo), lo que simplifica la inferencia en producción.

El modelo deriva del checkpoint base `yolo26n.pt` de Ultralytics y se ha ajustado sobre un conjunto de 12.902 imágenes (11.286 de entrenamiento, 922 de validación y 694 de prueba) publicado por el mismo autor. Su tamaño reducido (9,41 MB en ONNX FP32, 5,25 MB en PyTorch) y su latencia de unos 28-36 ms en CPU lo hacen adecuado para despliegues en dispositivos con recursos limitados o entornos sin GPU.

Es relevante ahora porque combina en una única etapa la detección de vehículos y de matrículas, evitando cadenas multi-etapa, y porque la exportación sin NMS reduce la complejidad del pipeline de inferencia en ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector de objetos de una sola etapa, CNN) |
| Parametros totales | No disponible (checkpoint PyTorch de 5,25 MB; ONNX FP32 de 9,41 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es FP32 |
| Idiomas soportados | `id`, `en` (etiquetas de clases y documentación; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`nms=False`, FP32) y PyTorch checkpoint (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n de Ultralytics, una red convolucional de una sola etapa optimizada para detección en tiempo real. La entrada es un tensor `[1, 3, 640, 640]` `float32` en RGB normalizado a `[0.0, 1.0]`, con redimensionado letterbox que preserva la relación de aspecto y relleno gris `(114, 114, 114)`. La salida es end-to-end `[1, max_det, 6]` con formato `(x1, y1, x2, y2, score, class_id)` en coordenadas letterbox, sin necesidad de NMS externo. Los umbrales recomendados son `conf = 0.45` y `max_det = 100`.

El entrenamiento se realizó sobre el dataset `sumems/rusdi-alpr-detection-id` con 12.902 imágenes (11.286 train / 922 val / 694 test), con sobremuestreo de las clases `bus` y `motorcycle` hasta 15.038 entradas efectivas de entrenamiento. Se usó una NVIDIA GeForce RTX 3060 (12 GiB), 100 épocas, `patience=20`, `batch=40`, `imgsz=640`, `cos_lr=true`, optimizador `auto` (`lr0=0.01`, `lrf=0.01`, `weight_decay=0.0005`, `amp=true`, `seed=42`). Las aumentaciones incluyen `mosaic=1.0`, `close_mosaic=15`, `mixup=0.1`, `fliplr=0.5`, `degrees=10.0`, `perspective=0.0005` y `scale=0.5`. La paridad PyTorch-ONNX se verificó sobre 20 imágenes con 57 cajas emparejadas, IoU medio de 0,99984 y diferencia máxima de confianza de 0,00059.

## Capacidades

- Detección de objetos en seis clases: `car`, `motorcycle`, `truck`, `bus`, `license_plate` y `bicycle`.
- Detección de matrículas indonesias e internacionales como clase dedicada (`license_plate`).
- Inferencia end-to-end sin NMS externo gracias a la exportación `nms=False`.
- Ejecución en ONNX Runtime, con soporte para CPU y GPU.
- Preprocesamiento estándar Ultralytics (letterbox a 640×640 con relleno gris).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Control de acceso en parkings y garajes: el modelo detecta simultáneamente el vehículo y su matrícula en una sola pasada, lo que permite asociar la placa al tipo de vehículo y decidir la apertura de barrera con una latencia de decenas de milisegundos en CPU.
- Peajes y vías urbanas en Indonesia: la clase `license_plate` cubre matrículas indonesias e internacionales, y la detección conjunta de `car`, `motorcycle`, `truck` y `bus` permite clasificar el vehículo para tarificación diferencial.
- Auditoría de flotas y estacionamiento en vía pública: integrado en cámaras fijas, el modelo puede registrar matrículas y tipo de vehículo en cada frame, con umbral `conf = 0.45` y `max_det = 100` para escenas con varios vehículos.
- Pipelines ALPR de dos etapas: el detector localiza la matrícula (`license_plate`, mAP@0.5 de 0,9409 en el split ID-454) y un OCR posterior lee el texto; el modelo actúa como primera etapa robusta y ligera.
- Despliegue en dispositivos edge sin GPU: con 9,41 MB en ONNX FP32 y latencia p50 de 28-36 ms en CPU, cabe en Raspberry Pi, mini-PC o cámaras con NPU que ejecuten ONNX Runtime.
- Análisis de tráfico y conteo vehicular: las cinco clases de vehículos permiten generar estadísticas de flujo por tipo (coches, motos, camiones, autobuses, bicicletas) sin necesidad de un segundo modelo.
- Monitorización de carriles bici: la clase `bicycle` se añadió específicamente para evitar confusiones con `motorcycle`, lo que permite distinguir ambos modos en estudios de movilidad.

## Benchmarks y rendimiento

Validación (922 imágenes, 6 clases):

| Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|
| 0,8041 | 0,7259 | 0,7895 | 0,5932 |

Evaluación aislada ONNX en test (694 imágenes, 6 clases):

| Clase | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|
| Overall | 0,7806 | 0,5654 |
| `car` | 0,8475 | 0,7014 |
| `motorcycle` | 0,7824 | 0,4970 |
| `truck` | 0,7343 | 0,5719 |
| `bus` | 0,7564 | 0,6054 |
| `license_plate` | 0,9409 | 0,6597 |
| `bicycle` | 0,6218 | 0,3568 |

Latencia aislada en ONNX Runtime CPU (50 muestras): p50 = 36,16 ms, p95 = 38,80 ms.

Comparativa de modelos standalone ONNX (sin encadenamiento ni fallback; latencia CPU con 4 hilos intra-op, entrada `[1, 3, 640, 640]` `float32`):

| Modelo | Rol | Tamano | CPU p50 | Media 5 clases vehiculos (Full-694) | `car` | `motorcycle` | `truck` | `bus` | `bicycle` | `license_plate` (ID-454 / Full-694) | `bike→moto FP` (140 GT) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rusdi-yolo26n-vehicle-plate-id` | Fine-tuned (6-cls) | 9,41 MB | 28,0 ms | 0,7480 | 0,8572 | 0,7849 | 0,7329 | 0,7579 | 0,6073 | 0,9509 / 0,9464 | 0 |
| `yolo26n` (COCO) | Base (vehiculos) | 9,48 MB | 28,6 ms | 0,7251 | 0,8591 | 0,7552 | 0,7061 | 0,7680 | 0,5369 | — | 1 |
| `FastALPR YOLOv9-t` | Solo matricula (1-cls) | 7,47 MB | 38,3 ms | — | — | — | — | — | — | 0,8121 / 0,7870 | — |
| `alpr_26n` | Solo matricula (1-cls) | 9,34 MB | 30,1 ms | — | — | — | — | — | — | 0,7820 / 0,7482 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo de 9,41 MB en FP32 y entrada 640×640, el consumo en GPU es del orden de cientos de MB, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA GeForce RTX 3060 (12 GiB).
- Cabe en GPU de consumo: sí, por tamaño y latencia; no se especifican modelos concretos más allá de la RTX 3060 usada para entrenar.
- Opciones de despliegue: ONNX Runtime (formato publicado, con `nms=False`), PyTorch (checkpoint `.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: latencia CPU aislada en ONNX Runtime de p50 = 28,0 ms y p95 = 38,80 ms (medida con 4 hilos intra-op); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rusdi-yolo26n-vehicle-plate-id` | 9,41 MB ONNX FP32 | No aplica | mAP@0.5 global 0,7806; `license_plate` 0,9409 | AGPL-3.0 | Hugging Face (`sumems/rusdi-yolo26n-vehicle-plate-id`) |
| `yolo26n` (COCO) | 9,48 MB ONNX | No aplica | Media 5 clases vehiculos 0,7251; sin clase matricula | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| `FastALPR YOLOv9-t` | 7,47 MB ONNX | No aplica | `license_plate` 0,8121 (ID-454) / 0,7870 (Full-694) | No disponible | No disponible |
| `alpr_26n` | 9,34 MB ONNX | No aplica | `license_plate` 0,7820 (ID-454) / 0,7482 (Full-694) | No disponible | No disponible |

El modelo fine-tuned supera al `yolo26n` base en la media de las cinco clases de vehículos (0,7480 frente a 0,7251) y añade la clase `license_plate`, con mejor mAP@0.5 que los dos detectores específicos de matrícula comparados (0,9509 frente a 0,8121 y 0,7820 en ID-454).

## Limitaciones y advertencias

- El modelo está especializado en el contexto indonesio; el rendimiento en matrículas de otros países no está cuantificado, aunque la clase se describe como "indonesian and international license plates".
- La clase `bicycle` tiene el rendimiento más bajo (mAP@0.5 de 0,6218 y mAP@0.5:0.95 de 0,3568), por lo que puede confundirse con `motorcycle` en escenas difíciles.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir liberar el código del servicio; conviene revisar el cumplimiento antes de producción.
- No se publican datos sobre sesgos, tasas de alucinación (no aplica a un detector) ni robustez ante condiciones de baja iluminación, lluvia u oclusión.
- El modelo no realiza OCR: detecta la matrícula, pero la lectura del texto requiere una etapa posterior.
- La latencia publicada corresponde a CPU con 4 hilos intra-op; el rendimiento en GPU o en otros hardware no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sumems/rusdi-yolo26n-vehicle-plate-id
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/sumems/rusdi-alpr-detection-id
- Especificación de inferencia de Ultralytics: https://docs.ultralytics.com/inference
- Pesos ONNX: https://huggingface.co/sumems/rusdi-yolo26n-vehicle-plate-id/blob/main/rusdi-yolo26n-vehicle-plate-id.onnx
- Pesos PyTorch: https://huggingface.co/sumems/rusdi-yolo26n-vehicle-plate-id/blob/main/rusdi-yolo26n-vehicle-plate-id.pt
