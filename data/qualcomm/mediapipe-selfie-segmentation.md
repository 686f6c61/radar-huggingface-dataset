# qualcomm/MediaPipe-Selfie-Segmentation

## Resumen

MediaPipe-Selfie-Segmentation (optimizado para dispositivos Qualcomm) es un modelo ligero de segmentación semántica de imágenes que separa a una persona del fondo en capturas de selfie o videoconferencia, tanto en formato cuadrado como apaisado. Lo publica Qualcomm dentro de su catálogo Qualcomm AI Hub Models, y está basado en la implementación original de MediaPipe Selfie Segmentation de Google.

El modelo es extremadamente pequeño: 106 000 parámetros y un checkpoint en precisión float de 447 KB, con resoluciones de entrada de 256x256 (cuadrado) y 144x256 (apaisado) y 6 clases de salida. Su relevancia radica en que Qualcomm distribuye versiones preexportadas y optimizadas para aceleración en NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia inferiores a 1 ms en varios de ellos, lo que lo hace apto para procesamiento en tiempo real en dispositivos móviles y de borde.

No es un modelo de lenguaje ni un transformer generativo: es una red de segmentación de propósito específico, pensada para integrarse en pipelines de visión por computador en Android y otros entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación semántica ligera (MediaPipe Selfie Segmentation); arquitectura interna no detallada en la información disponible |
| Parametros totales | 106K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | No aplica (modelo de visión; no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como segmentación semántica y remitir a la implementación de MediaPipe Selfie Segmentation de Google. Tampoco se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens o imágenes, ni sobre si se emplearon técnicas de ajuste fino supervisado o refuerzo.

Lo que sí se documenta es el proceso de optimización de Qualcomm: el modelo se compila, perfila y evalúa mediante Qualcomm AI Hub Workbench, y se exporta a múltiples runtimes (ONNX, QNN_DLC, TFLITE) con precisiones float, w8a16 y w8a8. La entrada admite dos resoluciones según la orientación: 144x256 en apaisado y 256x256 en cuadrado, con 6 clases de salida. El checkpoint incluido en el repositorio corresponde a la variante cuadrada.

## Capacidades

- Segmentación semántica de primer plano (persona) frente a fondo en imágenes de selfie y videoconferencia.
- Soporte de dos formatos de entrada: cuadrado (256x256) y apaisado (144x256).
- Salida con 6 clases de segmentación.
- Inferencia acelerada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Exportación a ONNX, QNN_DLC y TFLITE con cuantización float, w8a16 y w8a8.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Videollamadas con sustitución de fondo en tiempo real: el modelo segmenta a la persona del fondo en resoluciones de 256x256 o 144x256, y con tiempos de inferencia por debajo de 1 ms en NPU permite aplicar fondos virtuales o desenfoque sin latencia perceptible en móviles.
- Efectos de cámara en aplicaciones Android: integrado en el pipeline de cámara, permite aplicar filtros, recortes o composiciones que requieren máscara de persona en cada fotograma.
- Procesamiento en el dispositivo (edge) sin conexión: al ocupar 447 KB en float y ejecutarse en NPU, es viable en dispositivos con recursos limitados y sin enviar imágenes a la nube, lo que reduce latencia y mejora la privacidad.
- Segmentación por lotes en servidores con ONNX Runtime: las versiones ONNX float, w8a16 y w8a8 permiten desplegar el modelo en infraestructura estándar para preprocesar imágenes de usuario antes de otras etapas de visión.
- Prototipado rápido con la librería Qualcomm AI Hub Models: permite reexportar el modelo con pesos personalizados, formas de entrada propias y configuraciones de dispositivo y runtime específicas.
- Integración en pipelines de visión embebida (cámaras de videoconferencia, kioscos, dispositivos IoT con Snapdragon): el bajo consumo de memoria (rangos de 0 a 52 MB según chipset) facilita su inclusión en sistemas con presupuesto de memoria reducido.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento por chipset con runtime ONNX y precisión float (la tabla se corta en la información disponible, por lo que solo se recogen las filas completas):

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0.342 | 0 - 32 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0.377 | 0 - 30 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0.345 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 0.699 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0.459 | 0 - 42 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0.977 | 1 - 52 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 0.781 | 0 - 5 | NPU |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 0.694 | 1 - 3 | NPU |
| Qualcomm QCS8450 | ONNX | float | 0.977 | 1 - 52 | NPU |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 0.843 | 1 - 5 | NPU |
| Qualcomm Dragonwing IQ-X7181 | ONNX | float | 0.699 | 2 - 2 | NPU |
| Qualcomm Dragonwing Q-8750 | ONNX | float | 0.377 | 0 - 30 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0.311 | 1 - 32 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0.33 | 1 - 30 | NPU |

No se han publicado en la información disponible métricas de calidad de segmentación (IoU, mIoU, precisión) ni resultados en benchmarks estándar de visión.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 447 KB en float y la memoria pico reportada en NPU va de 0 a 52 MB según el chipset.
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550). No se documentan requisitos para GPU de escritorio.
- Cabe en cualquier dispositivo móvil o embebido moderno; no requiere GPU de consumo dedicada.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 documentada), QAIRT 2.51, QNN_DLC, TFLITE, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: entre 0.311 ms y 0.977 ms por inferencia en los chipsets listados con runtime ONNX float; no se reporta throughput agregado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de segmentación de selfie comparables (parámetros, contexto, rendimiento o licencia). Por tanto, la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo está especializado en segmentación de personas en selfies y videoconferencia; no es un modelo general de segmentación ni de lenguaje.
- No se documentan sesgos conocidos ni tasas de error o de alucinación, pero al ser un modelo de segmentación entrenado con datos no especificados, puede degradarse con condiciones de iluminación, fondos complejos o personas parcialmente fuera de cuadro.
- La información disponible no detalla la composición del conjunto de entrenamiento ni el rendimiento en escenarios diversos (tonos de piel, edad, accesorios), por lo que conviene validar en el caso de uso concreto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Las versiones preexportadas están orientadas a chipsets Qualcomm; en otras plataformas habría que usar las variantes ONNX o TFLITE y validar el rendimiento.
- La tabla de rendimiento de la model card está truncada en la información disponible; faltan filas con cuantización w8a16 y w8a8.
- El repositorio de Hugging Face tiene un tamaño de 0.1 GB y solo 171 descargas y 10 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mediapipe_selfie
- Repositorio Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/mediapipe_selfie
- Implementación original de MediaPipe Selfie Segmentation (Google): https://github.com/google/mediapipe/tree/master/mediapipe/modules/selfie_segmentation
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Información corporativa de Qualcomm: https://www.qualcomm.com/company
