# wesleymqsss/yolov8m-construction-site-safety

## Resumen

El modelo `wesleymqsss/yolov8m-construction-site-safety` es un detector de objetos basado en YOLOv8 en su variante media (sufijo `m`), entrenado para identificar equipos de protección individual (EPI) y personas en entornos de obra. Lo publica el usuario wesleymqsss como parte de un proyecto académico de la asignatura de Visión por Computador y Reconocimiento de Patrones, y su propósito es localizar tres clases: personas, cascos de seguridad y chalecos reflectantes.

El modelo se distribuye como pesos PyTorch (`.pt`) compatibles con la librería Ultralytics, con un tamaño de repositorio de 0,1 GB, lo que corresponde a los aproximadamente 25,9 millones de parámetros de YOLOv8m. La licencia MIT permite uso comercial sin restricciones de atribución más allá del aviso de copyright, lo que lo hace atractivo para prototipos de seguridad laboral.

Su relevancia es limitada pero concreta: cubre un caso de uso muy específico (detección de EPI en obra) con un modelo de tamaño medio que puede ejecutarse en GPU de consumo. No es un modelo de lenguaje ni un modelo fundacional multimodal; es un detector de visión puro, y la ficha debe leerse en esa clave.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN de detección de objetos, familia Ultralytics) |
| Parámetros totales | no disponible en la información proporcionada (YOLOv8m tiene ~25,9 M en la implementación oficial de Ultralytics) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible en la información proporcionada; al ser PyTorch, admite exportación a ONNX, TensorRT y cuantización INT8 vía Ultralytics |
| Idiomas soportados | portugués (etiqueta `language: pt` en la model card); las clases del detector están en inglés (`Person`, `Helmet`, `Safety Vest`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

YOLOv8m es una red neuronal convolucional de una sola etapa para detección de objetos, con un backbone tipo CSPDarknet y una cabeza desacoplada (decoupled head) que predice clase, caja delimitadora y confianza. La variante `m` (medium) escala la profundidad y anchura del modelo respecto a `n`/`s` y por debajo de `l`/`x`. El modelo se entrenó sobre el dataset público *Construction Site Safety* de Kaggle (snehilsanyal), con 2.834 imágenes anotadas en formato YOLO (`.txt`), y se evaluó con métricas mAP, IoU y precisión/recall. La model card menciona además un pipeline de segmentación (YOLO-seg o Mask R-CNN) como componente complementario del sistema, aunque el repositorio publicado contiene los pesos de detección.

No se especifican en la información disponible el número de épocas, el tamaño de imagen de entrenamiento, la composición exacta del split train/val/test ni si se aplicaron técnicas de aumento de datos o ajuste fino desde pesos preentrenados en COCO. Tampoco se documenta el proceso de anotación ni la distribución de clases del dataset.

## Capacidades

- Detección de objetos en imágenes de obras: localiza personas, cascos de seguridad y chalecos reflectantes con caja delimitadora y puntuación de confianza.
- Inferencia sobre vídeo: la model card describe explícitamente una etapa de inferencia en vídeo dentro del pipeline.
- Integración con Ultralytics: carga directa mediante `YOLO('model.pt')` y API de predicción, entrenamiento y exportación.
- Exportación a otros formatos: al ser un modelo Ultralytics, es exportable a ONNX, TensorRT, OpenVINO y TFLite (no documentado en la model card, pero soportado por la librería).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un detector de visión.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Monitorización de seguridad en obra en tiempo real: el detector procesa el flujo de una cámara fija o drone y alerta cuando se detecta una persona sin casco o sin chaleco en la zona de riesgo, usando las clases `Person`, `Helmet` y `Safety Vest`.
- Auditoría de imágenes históricas: se ejecuta por lotes sobre archivos fotográficos de obra para cuantificar el porcentaje de trabajadores con EPI completo y generar informes de cumplimiento.
- Control de acceso a zonas peligrosas: combinado con una regla de negocio que verifique la presencia simultánea de `Person` y `Helmet` en la región de interés, se puede bloquear el paso o emitir una alerta.
- Análisis de vídeo post-evento: procesar grabaciones para reconstruir si un incidente ocurrió con EPI puesto, con las cajas y confianzas exportadas a CSV o JSON.
- Prototipado rápido en GPU de consumo: al ser un YOLOv8m, cabe en una RTX 3060 o superior y permite ciclos de iteración cortos en un entorno de investigación o docencia.
- Integración en pipelines de inspección con Ultralytics: el formato `.pt` permite incorporar el detector a un servicio Python existente con pocas líneas y sin dependencias pesadas adicionales.
- Base para ajuste fino: sirve como punto de partida para reentrenar con un dataset propio de otra obra o con clases adicionales (guantes, arnés, gafas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se calcularon mAP, IoU y precisión/recall, pero no incluye los valores numéricos en el extracto proporcionado. No se deben inferir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: YOLOv8m en FP32 requiere aproximadamente 1-2 GB de VRAM para lotes pequeños a 640×640; en FP16 se reduce a la mitad. Cifra orientativa basada en el tamaño del modelo (~25,9 M de parámetros), no confirmada en la información del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para entrenamiento se recomienda al menos 8 GB.
- Cabe en GPU de consumo: sí, en RTX 3050/3060/4060 y superiores.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX Runtime, TensorRT, OpenVINO, TFLite; también es posible servir con TorchServe o como endpoint FastAPI personalizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesleymqsss/yolov8m-construction-site-safety | ~25,9 M (YOLOv8m) | no aplica | Detección de EPI (3 clases) | MIT | Hugging Face, 60 descargas |
| YOLOv8m preentrenado en COCO (Ultralytics) | ~25,9 M | no aplica | Detección genérica (80 clases) | AGPL-3.0 | Ultralytics, ampliamente disponible |
| YOLOv8n-construction (variantes comunitarias) | ~3,2 M | no aplica | Detección de EPI | variable | Hugging Face, múltiples repositorios |
| Mask R-CNN (detectron2) | ~44 M (ResNet-50 FPN) | no aplica | Detección + segmentación de instancias | Apache 2.0 | GitHub, disponible |

La comparativa se limita a alternativas de la misma categoría (detección de objetos en visión). No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó con un dataset académico de 2.834 imágenes; la generalización a obras reales con condiciones de iluminación, ángulos y equipos distintos puede degradarse.
- Solo detecta tres clases (`Person`, `Helmet`, `Safety Vest`); no cubre otros EPI como guantes, gafas, arnés o calzado de seguridad.
- La model card no reporta métricas numéricas de validación, por lo que no es posible evaluar su precisión real antes de desplegarlo.
- Riesgo de falsos positivos y falsos negativos en escenas con oclusiones, cascos de colores atípicos o personas de espaldas; la model card menciona una etapa de análisis de errores, pero no publica sus conclusiones.
- El modelo está etiquetado con idioma `pt`, pero las clases y la documentación técnica están en inglés y portugués; no hay soporte multilingüe en el sentido de un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el dataset de origen (Kaggle, snehilsanyal) puede tener sus propias condiciones que conviene revisar antes de un despliegue en producción.
- No es un modelo generativo: no produce texto, no razona y no debe presentarse como un sistema de IA general.
- El repositorio tiene 60 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesleymqsss/yolov8m-construction-site-safety
- Dataset de origen: https://www.kaggle.com/datasets/snehilsanyal/construction-site-safety-image-dataset-roboflow
- Carpeta de Google Drive con vídeo-pitch y notebook Colab: https://drive.google.com/drive/folders/1KyuTexI0jCuqjfX3R0r7nFwlbSiWbJhy?usp=drive_link
- Documentación de Ultralytics YOLOv8: https://docs.ultralytics.com/models/yolov8/
