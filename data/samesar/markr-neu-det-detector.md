# samesar/markr-neu-det-detector

## Resumen

Markr NEU-DET es un detector de objetos basado en Faster R-CNN con backbone ResNet50-FPN, ajustado (fine-tuning) sobre el conjunto de datos NEU-DET de defectos superficiales en acero laminado en caliente. Lo desarrolla el autor independiente `samesar` como caso de estudio de entrenamiento dentro de Markr, una plataforma de anotación de imágenes asistida por IA. No es un modelo de lenguaje: es un modelo de visión por computador para inspección industrial, con seis clases de defecto (crazing, inclusion, patches, pitted_surface, rolled-in_scale y scratches).

El modelo parte de pesos preentrenados en COCO y sustituye la cabeza de clasificación para las seis clases de defecto más fondo. Sobre el conjunto de test reservado alcanza un mAP@0.5 de 0,778 y un mAP@0.5:0.95 de 0,418, mientras que la línea base COCO sin ajuste obtiene 0,000 mAP@0.5 en defectos, lo que evidencia que el ajuste fino es imprescindible para esta tarea. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de detección de defectos y como ejemplo de integración de entrenamiento dentro de una herramienta de anotación, no como modelo de propósito general.

El repositorio ocupa 0,2 GB y contiene los pesos en formato `.pth` de PyTorch. La información disponible no detalla arquitectura más allá de Faster R-CNN ResNet50-FPN, ni datos sobre parámetros totales, contexto (no aplica, es un detector) o cuantizaciones soportadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet50-FPN (torchvision) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pth` (state_dict con `model` y `class_names`) |

## Arquitectura y entrenamiento

El modelo es un detector de dos etapas Faster R-CNN con extractor de características ResNet50 combinado con FPN, tomado de torchvision y preentrenado en COCO. La cabeza de clasificación se reemplaza por una de 7 salidas (6 clases de defecto más fondo). El checkpoint se guarda como diccionario con el `state_dict` y la lista `class_names`, y se carga reconstruyendo el modelo con `torchvision.models.detection.fasterrcnn_resnet50_fpn(weights=None, num_classes=n)`.

El entrenamiento se realizó sobre NEU-DET, un conjunto de 1.800 imágenes de defectos superficiales en acero laminado en caliente, dividido en 1.440 para entrenamiento y 360 para validación/test. Los scripts de entrenamiento (`scripts/train_detector.py`) y de evaluación por clase (`scripts/per_class_ap.py`) están en el repositorio markr-annotate. No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño de lote ni si se aplicaron aumentos de datos; tampoco se menciona RLHF/DPO (no aplica a un detector).

## Capacidades

- Detección de objetos en imágenes industriales de superficies de acero laminado en caliente.
- Clasificación y localización de seis tipos de defecto: crazing, inclusion, patches, pitted_surface, rolled-in_scale y scratches.
- Salida de cajas delimitadoras con etiqueta de clase y puntuación de confianza (formato estándar de detección de torchvision).
- Evaluación por clase disponible mediante pycocotools (AP@0.5 por clase).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking ni de generación de texto.

## Casos de uso

- Inspección automatizada de líneas de laminación en caliente: el modelo recibe imágenes de la superficie del acero y devuelve cajas con la clase de defecto, permitiendo clasificar y localizar rayones, inclusiones o picaduras en tiempo de producción.
- Control de calidad en fábrica: integrado en un pipeline de captura de imágenes, se usa para marcar automáticamente piezas con defectos y derivarlas a revisión humana, reduciendo el trabajo manual de inspección visual.
- Etiquetado asistido dentro de la plataforma Markr: el detector preanota imágenes nuevas del mismo dominio (acero laminado en caliente) y el anotador corrige las cajas, acelerando la creación de nuevos conjuntos de datos.
- Caso de estudio reproducible de fine-tuning: sirve como plantilla para adaptar un Faster R-CNN preentrenado en COCO a un dominio industrial con pocas clases y un conjunto pequeño (1.800 imágenes).
- Investigación en detección de defectos superficiales: referencia de resultados por clase (por ejemplo, crazing con AP@0.5 de 0,44 frente a scratches con 0,96) para comparar métodos sobre NEU-DET.
- Monitorización de degradación de equipos: el análisis de la frecuencia y tipo de defectos detectados en lotes sucesivos puede alimentar alertas sobre el estado de los rodillos o del proceso.
- Docencia y demostración de pipelines de visión: ejemplo completo de carga del checkpoint, inferencia y evaluación con pycocotools en un repositorio pequeño (0,2 GB).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (360 imágenes), evaluados con pycocotools:

| Métrica | Valor |
|---|---|
| mAP@0.5 | 0,778 |
| mAP@0.5:0.95 | 0,418 |
| Línea base COCO (sin ajuste), mAP@0.5 | 0,000 |

AP@0.5 por clase:

| Clase | AP@0.5 |
|---|---|
| scratches | 0,96 |
| patches | 0,92 |
| inclusion | 0,86 |
| pitted_surface | 0,83 |
| rolled-in_scale | 0,67 |
| crazing | 0,44 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre NEU-DET ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa de la arquitectura (Faster R-CNN ResNet50-FPN en FP32), suele requerir del orden de 2-4 GB de VRAM para lotes pequeños, pero este dato no procede de la model card y debe verificarse empíricamente.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA y memoria suficiente para ResNet50-FPN debería poder ejecutar el modelo; una RTX 3060 o superior es un punto de partida razonable para inferencia.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por el tamaño del backbone (ResNet50) es probable que sí en GPUs de consumo con al menos 4-6 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: el checkpoint se carga con PyTorch y torchvision (`fasterrcnn_resnet50_fpn`). No se mencionan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí). El código de carga está en `model/app/detector.py` del repositorio markr-annotate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre NEU-DET ni de una comparativa publicada por el autor. Como referencia de categoría, se puede comparar con la línea base COCO del mismo backbone:

| Modelo | Backbone | Clases | mAP@0.5 (NEU-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Markr NEU-DET detector | Faster R-CNN ResNet50-FPN | 6 defectos | 0,778 | CC-BY-4.0 | Hugging Face |
| Faster R-CNN COCO (sin ajuste) | ResNet50-FPN | 80 COCO | 0,000 | BSD-3 (torchvision) | torchvision |
| Otros detectores sobre NEU-DET | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas como YOLO, RetinaNet o Detectron2 ajustados a NEU-DET; se indica "no disponible".

## Limitaciones y advertencias

- Entrenado exclusivamente sobre NEU-DET (acero laminado en caliente); no se espera que generalice a otros materiales, superficies o condiciones de imagen distintas.
- Los defectos difusos (crazing y rolled-in_scale) se detectan con menor fiabilidad: AP@0.5 de 0,44 y 0,67 respectivamente, frente a 0,96 en scratches.
- Riesgo de falsos positivos y negativos en imágenes con iluminación, escala o resolución diferentes a las del conjunto de entrenamiento; no se documentan análisis de robustez.
- No se han publicado análisis de sesgos; al ser un modelo industrial, el sesgo relevante es de dominio (tipo de acero, cámara, proceso), no demográfico.
- Licencia CC-BY-4.0: permite uso comercial con atribución al autor y a la fuente de datos NEU-DET; conviene revisar los términos de la licencia del dataset original (Song y Yan, 2013).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto de caso de estudio, sin mantenimiento ni garantías documentadas.
- No se especifican umbrales de confianza recomendados, ni procesado previo de imagen, ni formato de entrada esperado más allá del estándar de torchvision (tensores normalizados).
- No apto para sustituir la inspección humana en entornos críticos sin validación previa en el dominio de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samesar/markr-neu-det-detector
- Repositorio del proyecto Markr (código, scripts de entrenamiento y evaluación): https://github.com/simranamesar/markr-annotate
- Artículo de referencia de NEU-DET: K. Song y Y. Yan, "A noise robust method based on completed local binary patterns for hot-rolled steel strip surface defects", Applied Surface Science, 2013 (no se proporciona URL en la información disponible).
