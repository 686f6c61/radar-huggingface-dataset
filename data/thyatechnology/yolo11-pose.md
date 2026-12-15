# ThyaTechnology/yolo11-pose

## Resumen

YOLO11n-pose es un modelo de estimación de pose humana basado en la arquitectura YOLO11 de Ultralytics, exportado a formato ONNX (FP32 dinámico, opset 12) por ThyaTechnology a partir del export de unileon-robotics. Detecta 17 keypoints corporales del conjunto COCO por persona en una sola imagen, devolviendo cajas delimitadoras, puntuación de persona y coordenadas con confianza para cada articulación.

El modelo es la variante "n" (nano) de YOLO11-pose, pensada para inferencia en tiempo real en dispositivos con recursos limitados, incluyendo navegadores mediante ONNX Runtime Web. La entrada esperada es un tensor `[1, 3, 640, 640]` con valores RGB normalizados entre 0 y 1, y la salida `output0` tiene forma `[1, 56, 8400]`, requiriendo NMS en la aplicación.

Su relevancia radica en que ofrece un pipeline de pose estimation ligero y portable (ONNX) bajo licencia AGPL-3.0, aunque el repositorio de ThyaTechnology no aporta pesos más allá de una copia sin modificar del export de terceros y no incluye datos de entrenamiento propios ni benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante nano, detector de keypoints) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (export dinámico ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12, FP32 dinámico) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11 de Ultralytics en su variante nano orientada a pose estimation. Es un detector de una sola etapa que predice simultáneamente cajas delimitadoras y 17 keypoints COCO (x, y, confianza) por persona. La salida `output0` con forma `[1, 56, 8400]` codifica, por cada una de las 8400 propuestas: centro x, centro y, ancho, alto, puntuación de persona y 17 triples de coordenadas y confianza. El export es dinámico en FP32 con opset 12 y requiere NMS en la aplicación cliente.

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento, ni si hubo etapas de ajuste fino o RLHF (no aplica a un modelo de visión). El archivo distribuido es una copia sin modificar del export ONNX de unileon-robotics del modelo Ultralytics YOLO11, con SHA-256 `0cb2a22b5a78f6dce38a349af7605bee05580372efb5b846cd4a08848a1ea53b`. No se documentan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Estimación de pose humana con 17 keypoints COCO por persona en una imagen.
- Detección de múltiples personas en una misma imagen (con NMS aplicado en la app).
- Salida con cajas delimitadoras, puntuación de persona y coordenadas con confianza por articulación.
- Inferencia en navegador mediante ONNX Runtime Web (demo móvil de Thya).
- Preprocesado documentado: imagen redimensionada centrada en lienzo negro de 640 × 640 preservando relación de aspecto, RGB normalizado [0, 1].
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan modos especiales (thinking, visión adicional, audio).

## Casos de uso

- Análisis de movimiento en navegador: la demo móvil de Thya usa el ONNX con ONNX Runtime Web para procesar streams de cámara en cliente, aprovechando que el modelo nano cabe en el runtime web y no requiere backend.
- Seguimiento de personas en aplicaciones de fitness o rehabilitación: los keypoints COCO permiten estimar ángulos articulares y posturas; los IDs de tracking se asignan en la app Thya y son locales a la sesión.
- Detección de posturas ergonómicas en puestos de trabajo: el modelo puede procesar fotogramas de cámara para señalar posturas anómalas, con la advertencia de que poses parciales u oclusiones pueden dar resultados incorrectos.
- Prototipado rápido de pipelines de visión: al ser un ONNX estándar con entrada y salida documentadas, se integra en cualquier runtime (ONNX Runtime, OpenCV DNN) sin dependencias de PyTorch.
- Control gestual o interacción sin contacto: los 17 keypoints permiten construir clasificadores ligeros de gestos sobre las coordenadas de brazos y manos (aunque el modelo no incluye keypoints de mano finos).
- Investigación y docencia en visión por computador: sirve como referencia reproducible de un export ONNX de YOLO11-pose con forma de salida documentada y hash verificable.
- Monitorización de aforo y presencia: la detección de múltiples personas con cajas y puntuación permite contar individuos, siempre que se aplique NMS en la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al ser un modelo nano en FP32 con entrada 640 × 640, es apto para GPU de gama baja y CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en navegador (ONNX Runtime Web) y dispositivos con recursos limitados.
- Cabe en GPU de consumo: sí, por su variante nano y formato ONNX FP32; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web), OpenCV DNN u otros runtimes compatibles con ONNX opset 12; requiere NMS en la aplicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/yolo11-pose (YOLO11n-pose ONNX) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face (copia de export de unileon-robotics) |
| Ultralytics YOLO11 (upstream) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Hugging Face (Ultralytics/YOLO11) |
| unileon-robotics/YOLO11-ONNX | no disponible | no aplica | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas como MediaPipe Pose o OpenPose.

## Limitaciones y advertencias

- Las articulaciones ocultas pueden no detectarse y las poses parciales pueden ser incorrectas.
- Los IDs de tracking pueden cambiar tras una oclusión; son locales a la sesión y los asigna la app Thya, no el modelo.
- Los resultados no deben usarse para identificación de personas.
- Requiere aplicar NMS en la aplicación cliente; el export no lo incluye.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; revisar compatibilidad antes de uso comercial propietario.
- El repositorio no aporta pesos propios ni datos de entrenamiento: es una copia sin modificar de un export de terceros, por lo que la trazabilidad y el soporte dependen de Ultralytics y unileon-robotics.
- No se documentan sesgos específicos, pero al entrenarse sobre COCO puede heredar los sesgos de dicho conjunto (variabilidad de iluminación, vestimenta, etnia, etc.).
- No es un modelo de lenguaje: no soporta texto, tool calling ni contexto conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolo11-pose
- Demo móvil de Thya: https://demo.thya-technology.com/mobile/
- Export de origen (unileon-robotics): https://huggingface.co/unileon-robotics/YOLO11-ONNX/blob/0e2a3f195ae62a25bc038ee9665b8e4ac5b98793/dynamic/yolo11n-pose.onnx
- Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Instrucciones de export: https://docs.ultralytics.com/modes/export/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
