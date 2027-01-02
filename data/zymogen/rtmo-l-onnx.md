# zymogen/rtmo-l-onnx

## Resumen

RTMO-l (ONNX) es una exportación a formato ONNX del modelo RTMO (Real-Time Multi-person Optical flow-free, en su variante grande "l") desarrollado por OpenMMLab dentro del proyecto MMPose. Resuelve la estimación de pose multi-persona en tiempo real sin depender de detectores de persona separados, integrándolo todo en un único paso de inferencia. La versión que nos ocupa ha sido exportada a ONNX por el usuario Xenova y reempaquetada como copia sin cambios por Zymogen Studio para garantizar disponibilidad estable de la descarga.

El repositorio pesa aproximadamente 0,2 GB y contiene un único archivo `model.onnx` de unos 176 MB (175.926.543 bytes), lo que corresponde a una red de tamaño "large" en precisión FP32. Al ser un modelo de visión pura para keypoint detection, no maneja texto ni idiomas, y su licencia Apache 2.0 permite uso comercial y redistribución. Es relevante ahora porque permite desplegar estimación de pose multi-persona en entornos de producción (navegadores con ONNX Runtime Web, móviles con ONNX Runtime Mobile, servidores con ONNX Runtime/TensorRT) sin depender del ecosistema PyTorch ni de MMPose en tiempo de ejecución.

La información disponible en la model card es mínima: se trata de una copia íntegra de la exportación original, por lo que los detalles arquitectónicos proceden del proyecto RTMO upstream de OpenMMLab y no se incluyen resultados de benchmarks ni métricas en este repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMO (estimación de pose multi-persona sin detector separado, basada en transformer y head de regresión de keypoints con asociación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, ventana de entrada de imagen; sin contexto textual) |
| Tipos de cuantizacion | no disponible (el archivo distribuido está en FP32; admite cuantización con herramientas ONNX Runtime) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 175.926.543 bytes) |

## Arquitectura y entrenamiento

RTMO es un modelo de estimación de pose multi-persona propuesto por OpenMMLab que elimina la dependencia de un detector de personas en dos etapas y predice directamente las poses de todas las personas presentes en la imagen en una sola pasada. El backbone extrae características de la imagen y un head de detección de keypoints con asociación por centroide/región produce las predicciones, combinando ideas de detectores tipo YOLO con la regresión de keypoints de transformadores. La variante "l" corresponde al tamaño large de la familia, con mayor capacidad de representación que las versiones "s" y "m" de RTMO.

Los detalles finos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO, datasets concretos como COCO, CrowdPose o PoseTrack) no están documentados en este repositorio. La model card indica explícitamente que se trata de una copia sin cambios de la exportación realizada por Xenova a partir del modelo original de OpenMMLab, por lo que los detalles de entrenamiento deben consultarse en el repositorio upstream de mmpose y en el paper de RTMO. No se reporta decodificación especulativa, attention linear ni otras innovaciones más allá de la propia arquitectura RTMO.

## Capacidades

- Estimación de pose multi-persona en una sola pasada, sin detector de persona separado.
- Predicción de keypoints corporales (esqueleto humano) sobre imágenes estáticas.
- Detección y asociación de múltiples personas simultáneamente en la misma imagen.
- Inferencia en tiempo real (según el propio nombre y el diseño de RTMO).
- Ejecutable con ONNX Runtime en CPU, GPU y aceleradores compatibles (TensorRT, CoreML, WebGPU según el backend).
- Compatible con despliegue en navegador vía ONNX Runtime Web y en móvil vía ONNX Runtime Mobile.
- No soporta generación de texto, tool calling, agentes, visión-lenguaje ni capacidades multilingües: es un modelo puramente de visión para keypoints.
- No dispone de thinking mode ni de etiquetas think.

## Casos de uso

- Análisis deportivo en vídeo: RTMO-l detecta y sigue las poses de varios jugadores en una misma escena sin necesidad de un detector previo, lo que simplifica el pipeline y reduce la latencia total; adecuado para entrenamiento de gestos técnicos y biomecánica.
- Vigilancia de seguridad laboral: detección de posturas peligrosas o caídas en entornos industriales, aprovechando la salida ONNX para integrarse en un servicio de visión por computador desplegado con ONNX Runtime o TensorRT.
- Rehabilitación y fisioterapia: seguimiento de ejercicios desde cámara web o móvil, ejecutando el modelo en el navegador con ONNX Runtime Web sin enviar la imagen a un servidor, lo que ayuda con la privacidad del paciente.
- Aplicaciones de fitness en tiempo real: conteo de repeticiones y corrección postural con baja latencia gracias a la ejecución en dispositivo (ONNX Runtime Mobile o WebGPU), sin dependencias de PyTorch en el cliente.
- Animación y motion capture de bajo coste: extracción de esqueletos multi-persona a partir de un vídeo monocámara para alimentar motores de animación o avatares, gracias a la capacidad de asociar múltiples personas en la misma imagen.
- Análisis de afluencia y comportamiento en retail: estimación de posturas y movimientos de varias personas en una tienda combinando RTMO-l con modelos de detección de objetos ligeros, con la ventaja de que el modelo ONNX es portable a dispositivos edge.
- Investigación en visión por computador: uso como baseline reproducible en formato ONNX para comparar pipelines de estimación de pose dentro de frameworks no basados en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio es una simple copia de la exportación y no incluye métricas de AP, precisión de keypoints ni comparativas con otros modelos. Para referencias de rendimiento de RTMO-l debe consultarse el paper de RTMO y el repositorio mmpose upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El archivo ONNX pesa aproximadamente 176 MB en FP32, lo que sugiere un consumo de memoria en el entorno de 300-500 MB durante la inferencia en GPU (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU con al menos 2 GB de VRAM debería poder ejecutarlo en FP32; GPUs de gama media como RTX 3060, RTX 4060 o superiores son adecuadas, y GPUs de datacenter (A100, H100) son sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: previsiblemente sí, incluso en GPUs integradas o modelos móviles con cuantización INT8; no se ofrecen cifras confirmadas en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, OpenVINO, CoreML, DirectML), ONNX Runtime Web y ONNX Runtime Mobile. No aplican vLLM, llama.cpp ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMO-l (ONNX) | no disponible | no disponible | Pose multi-persona sin detector | Apache 2.0 | Hugging Face (este repo) |
| RTMO-s / RTMO-m (ONNX, Xenova) | no disponible | no disponible | Pose multi-persona sin detector | Apache 2.0 | Hugging Face |
| YOLO-based pose (p. ej. YOLOv8-pose) | no disponible | no disponible | Pose multi-persona con detector integrado | AGPL-3.0 o Ultralytics | Hugging Face / Ultralytics |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada. La comparativa se ofrece por categoría de tarea, pero los números concretos de precisión y latencia no están disponibles.

## Limitaciones y advertencias

- Modelo puramente de visión: no procesa texto ni idiomas, por lo que no debe usarse para tareas de NLP o generación.
- Riesgo de alucinación: no aplica en el sentido textual; sí existe riesgo de detecciones espurias de keypoints en oclusiones severas, poses extremas o imágenes con baja resolución, algo común en modelos de pose.
- La model card no documenta sesgos específicos del dataset de entrenamiento ni limitaciones de contexto o resolución; se recomienda revisar el paper de RTMO y la documentación de mmpose.
- Al ser una copia sin cambios de la exportación de Xenova, las actualizaciones, correcciones de errores o mejoras del modelo original no se propagarán automáticamente a este repositorio.
- No se ofrece información sobre versiones de ONNX Runtime compatibles ni sobre opsets requeridos; conviene validar la carga del `.onnx` con la versión concreta de ONNX Runtime antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero es obligatorio mantener el aviso de licencia y citar los autores originales (OpenMMLab y Xenova) según buenas prácticas y los términos de la model card.
- No se han publicado métricas de precisión ni benchmarks; cualquier decisión de producción basada en este modelo debería acompañarse de una evaluación propia sobre el conjunto de datos objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zymogen/rtmo-l-onnx
- Modelo original exportado por Xenova: https://huggingface.co/Xenova/RTMO-l
- Proyecto RTMO en OpenMMLab: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
- Organización Zymogen Studio: https://huggingface.co/zymogen
- Repositorio MMpose: https://github.com/open-mmlab/mmpose
