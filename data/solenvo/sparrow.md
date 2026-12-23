# Solenvo/sparrow

## Resumen

Sparrow es un modelo de visión por computador desarrollado por Solenvo que combina detección de objetos e instancia-segmentación en tiempo real sobre las 80 categorías del conjunto COCO. Con tan solo 2,72 millones de parámetros, el checkpoint principal está diseñado para inferencia en el borde (edge AI): móviles, navegador y dispositivos con recursos limitados, manteniendo una precisión competitiva frente a detectores-segmentadores más pesados.

El modelo se distribuye bajo licencia Apache 2.0 junto con su SDK de Python (`sparrow-vision`), que descarga y verifica los pesos en el primer uso. La familia incluye cuatro checkpoints: Sparrow (compacto), Sparrow-L (13,67 M de parámetros, +4,96 puntos de mask AP), Sparrow-Scratch (línea base sin profesor) y variantes exportadas a ONNX, Core ML, TensorRT y OpenVINO para despliegue multiplataforma.

Su relevancia actual radica en que demuestra que un modelo de menos de 3 M de parámetros puede igualar o superar ligeramente a alternativas como YOLO26n-seg en métricas de segmentación (34,86 frente a 34,32 de mask AP en COCO val2017), con latencias de milisegundos en GPU de consumo y capacidad de procesar vídeo a 30 fps en un teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector-segmentador de instancias, familia sparrow-vision) |
| Parametros totales | 2,72 M (Sparrow); 13,67 M (Sparrow-L); 2,79 M (Sparrow-Scratch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, resolución de inferencia 640×640 por defecto, también 416×416 y 512×288) |
| Tipos de cuantizacion | no disponible (exportaciones a ONNX, Core ML, TensorRT y OpenVINO; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), ONNX, Core ML, TensorRT, OpenVINO |
| Tamano del repositorio | 0,4 GB |
| Dataset de entrenamiento | COCO (80 categorías) |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de backbone, cabeza de detección o módulo de máscaras). El modelo pertenece a la librería `sparrow-vision` y produce simultáneamente cajas delimitadoras y máscaras por instancia, manteniendo cada máscara emparejada con su caja en la API de Python. El checkpoint compacto se seleccionó entre 24 candidatos evaluados sobre COCO val2017, y su calibrador de cajas se ajustó sobre train2017.

El entrenamiento utiliza el conjunto COCO como dataset principal. Sparrow-Scratch se entrenó sin profesor (from scratch), mientras que Sparrow y Sparrow-L parecen emplear destilación o inicialización desde un modelo docente, dado que Sparrow-L gana 4,96 puntos de mask AP con aproximadamente cinco veces más parámetros. No se especifican el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de visión). Como innovación destacable, el modelo mantiene precisión en umbrales de IoU estrictos (supera a YOLO26n-seg desde 0,65 IoU, con una ventaja máxima de 1,68 puntos en 0,85), lo que sugiere un diseño orientado a máscaras de alta fidelidad además de la detección.

## Capacidades

- Detección de objetos en 80 categorías COCO con cajas delimitadoras y puntuaciones de confianza.
- Segmentación de instancias: genera una máscara independiente por cada objeto detectado.
- Recorte automático de objetos (`crops`) con fondo transparente en PNG, agrupados por clase.
- Inferencia en tiempo real: 2,71 ms de mediana por imagen en RTX 4090 (64 imágenes Pillow decodificadas) y 30 fps en un OnePlus 15 con detector GPU 416×416.
- Seguimiento de vídeo (video tracking) mediante el SDK.
- Ajuste fino (fine-tuning) soportado por el SDK.
- Exportación a múltiples backends: PyTorch, ONNX/ONNXRuntime, Core ML (iOS), TensorRT y OpenVINO.
- Ejecución en navegador (JavaScript) con generación de recortes transparentes en el dispositivo.
- Fallback automático de GPU a CPU en Android cuando la GPU no está disponible.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling (no es un modelo de lenguaje).

## Casos de uso

- **Inspección visual en línea de producción**: el modelo detecta y segmenta objetos en cinta transportadora a 30 fps en dispositivos de borde, permitiendo contar piezas, verificar presencia y extraer recortes para control de calidad sin depender de servidores.
- **Aplicaciones móviles de cámara en vivo**: con Core ML en iPhone y el runtime Android, se integra en apps que dibujan cajas y máscaras sobre la imagen de la cámara en tiempo real, útil para realidad aumentada o asistencia visual.
- **Recorte automático de productos para comercio electrónico**: la API `crops(mask_cutout=True)` genera PNG transparentes por objeto, ideal para fondos de catálogo o procesado por lotes de imágenes de inventario.
- **Vigilancia y análisis de vídeo en el borde**: el soporte de tracking y la latencia de milisegundos permiten seguimiento de personas y objetos en cámaras IP con hardware modesto (CPU o GPU integrada).
- **Procesamiento en navegador sin servidor**: el ejemplo JavaScript crea recortes en el dispositivo, adecuado para herramientas web de edición de imágenes o privacidad por diseño (los datos no salen del cliente).
- **Automatización de flujos con ONNX/TensorRT/OpenVINO**: la exportación a estos backends facilita integrar el modelo en pipelines de CI/CD o servicios de inferencia existentes en infraestructura heterogénea (NVIDIA, Intel, Apple).
- **Ajuste fino para dominios específicos**: el SDK soporta fine-tuning, permitiendo adaptar el detector-segmentador a clases propias (por ejemplo, defectos industriales) partiendo de 2,72 M de parámetros, lo que reduce coste de entrenamiento frente a modelos de decenas de millones.

## Benchmarks y rendimiento

Evaluación sobre COCO val2017 (5.000 imágenes, vista única de 640×640, AP medio en IoU 0,50–0,95):

| Modelo | Params | MiB | Mask AP | Box AP |
|---|---:|---:|---:|---:|
| Sparrow | 2,72 M | 12,1 | 34,86 | 40,37 |
| Sparrow-L | 13,67 M | 56,4 | 39,82 | 45,92 |
| Sparrow-Scratch | 2,79 M | 12,1 | 32,73 | 38,32 |

Comparación directa en CPU FP32 (evaluación emparejada):

| Modelo | Mask AP | Box AP |
|---|---:|---:|
| Sparrow | 34,86 | 40,37 |
| YOLO26n-seg (con NMS) | 34,32 | 40,36 |

Rendimiento del runtime CUDA nativo con los mismos pesos: 34,85 mask AP y 40,36 box AP en COCO val2017. Tiempo de inferencia en RTX 4090: mediana de 2,71 ms por llamada `model(image)` sobre 64 imágenes Pillow decodificadas. En un OnePlus 15, el detector GPU a 416×416 procesó las 9.003 fotogramas de una prueba de cámara de cinco minutos a 30 fps (medición de detección de cajas).

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 2,72 M de parámetros y pesos de 12,1 MiB en FP32, el modelo cabe holgadamente en cualquier GPU (menos de 1 GB de VRAM en la práctica, incluyendo buffers de activación).
- **GPU recomendadas**: RTX 4090 para máxima velocidad (2,71 ms/imagen); funciona también en GPU integradas y en CPU (el ejemplo quickstart se ejecuta en CPU).
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo, incluidas GTX/RTX de gama baja y Apple Silicon vía Core ML.
- **Opciones de despliegue**: PyTorch, ONNXRuntime, Core ML (iOS), TensorRT, OpenVINO, SDK de Python `sparrow-vision`, runtime Android, ejemplo JavaScript en navegador.
- **Latencia y throughput**: 2,71 ms de mediana por imagen en RTX 4090; 30 fps en OnePlus 15 con GPU a 416×416; en CPU no se reporta cifra concreta, solo que el ejemplo funciona.

## Comparativa con modelos similares

| Modelo | Params | Mask AP (COCO val2017) | Box AP | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sparrow | 2,72 M | 34,86 | 40,37 | Apache 2.0 | Hugging Face, PyPI, GitHub |
| Sparrow-L | 13,67 M | 39,82 | 45,92 | Apache 2.0 | Hugging Face |
| Sparrow-Scratch | 2,79 M | 32,73 | 38,32 | Apache 2.0 | Hugging Face |
| YOLO26n-seg (con NMS) | no disponible | 34,32 | 40,36 | no disponible en la informacion | no disponible en la informacion |

Sparrow compite directamente con YOLO26n-seg en el segmento de segmentación de instancias en tiempo real: iguala el box AP y supera ligeramente el mask AP, con ventaja en umbrales de IoU estrictos (≥0,65). No se dispone de datos de otros comparables (por ejemplo, variantes de YOLO-seg o modelos de segmentación de borde) en la información proporcionada.

## Limitaciones y advertencias

- **Clases limitadas**: solo detecta las 80 categorías de COCO; cualquier objeto fuera de ese conjunto no será reconocido sin fine-tuning.
- **Resolución de entrada**: el benchmark usa una vista única de 640×640; objetos pequeños o escenas muy densas pueden degradar la precisión. No se reportan resultados con entradas de mayor resolución.
- **Máscaras en solapamientos**: en objetos superpuestos (ejemplo del vaso delante de la planta), el modelo compacto incluye parte del objeto frontal en la máscara del objeto posterior; Sparrow-L traza mejor el borde. Para aplicaciones que requieran máscaras precisas en oclusiones, considerar Sparrow-L.
- **Riesgo de alucinación**: como todo detector, puede producir falsos positivos con confianza baja; se recomienda ajustar el umbral `conf` (el ejemplo usa 0,35) según el caso de uso.
- **Métricas de validación**: los resultados publicados son de validación (selección de checkpoint sobre val2017 y calibrador de cajas sobre train2017), no de un conjunto de test independiente.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- **Documentación incompleta**: no se detalla la arquitectura interna, los tipos de cuantización soportados ni el proceso exacto de entrenamiento (datos, épocas, técnicas de destilación).
- **Idiomas**: no aplica, pero tampoco se documenta el comportamiento en dominios no fotorrealistas (ilustraciones, imágenes médicas, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Solenvo/sparrow
- Pesos: https://huggingface.co/Solenvo/sparrow/tree/main
- Documentación: https://sparrow.solenvo.com/docs/
- Demo: https://sparrow.solenvo.com/#inspection
- GitHub: https://github.com/Solenvo/sparrow
- SDK Python (PyPI): https://pypi.org/project/sparrow-vision/
- Documentación Python SDK: https://sparrow.solenvo.com/docs/python/
- Seguimiento de vídeo: https://sparrow.solenvo.com/docs/tracking/
- Fine-tuning: https://sparrow.solenvo.com/docs/training/
- Exportación ONNX: https://sparrow.solenvo.com/docs/onnx/
- Evaluación y validación: https://sparrow.solenvo.com/docs/validation/
- Benchmarks: https://sparrow.solenvo.com/docs/benchmarks/
- Puntuaciones por categoría COCO (CSV): https://sparrow.solenvo.com/docs/assets/coco-category-scores.csv
- Documentación móvil (Android): https://sparrow.solenvo.com/docs/mobile/
- Documentación móvil (iOS): https://sparrow.solenvo.com/docs/mobile/ios/
- Documentación móvil (JavaScript): https://sparrow.solenvo.com/docs/mobile/web/
- Ejemplo en navegador: https://sparrow.solenvo.com/examples/web/
- Métodos de scoring y timing: https://github.com/Solenvo/sparrow/blob/v1.2.1/runs/README.md#python-predictions
- Licencia: https://huggingface.co/Solenvo/sparrow/blob/main/LICENSE
