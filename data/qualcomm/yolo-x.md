# qualcomm/Yolo-X

## Resumen

Yolo-X es una exportación optimizada del detector de objetos YOLOX Small, publicada por Qualcomm en su repositorio de Hugging Face como parte del ecosistema Qualcomm AI Hub Models. El modelo original YOLOX fue desarrollado por Megvii-BaseDetection y este artefacto consiste en pesos y binarios compilados específicamente para ejecutarse sobre la NPU Hexagon de los chipsets Snapdragon y Dragonwing de Qualcomm, con soporte para runtimes ONNX Runtime, QNN (Qualcomm Neural Network) y TensorFlow Lite.

El modelo resuelve la tarea de detección de objetos en tiempo real: dado un tensor de imagen de 640x640 píxeles, devuelve cajas delimitadoras y clases de objetos. Su relevancia radica en que está precompilado y cuantizado para aceleración por hardware en dispositivos móviles y de borde, con latencias de inferencia del orden de 5 a 22 milisegundos según el chipset, lo que lo hace apto para aplicaciones de visión por computador en tiempo real en teléfonos, cámaras inteligentes y plataformas IoT.

La arquitectura subyacente es YOLOX, un detector de una sola etapa (single-stage) basado en una red troncal CSPDarknet con cuello PAN y cabecera desacoplada (decoupled head) con predicción ancla-libre (anchor-free). El checkpoint exportado corresponde a la variante Small, con 8,98 millones de parámetros y un tamaño de 34,3 MB en precisión float.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector single-stage, CSPDarknet + PAN + cabecera desacoplada anchor-free) |
| Parametros totales | 8,98 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 px) |
| Tipos de cuantizacion | float, w8a16, w8a8, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y pesos PyTorch en el repo) |

## Arquitectura y entrenamiento

YOLOX es un detector de objetos de una sola etapa que introduce mejoras sobre la familia YOLO clásica: cabecera desacoplada (decoupled head) que separa las ramas de clasificación y regresión, predicción ancla-libre (anchor-free) que elimina la necesidad de clústeres de anclas, y una estrategia de asignación dinámica de etiquetas (SimOTA) durante el entrenamiento. La variante Small emplea una troncal CSPDarknet con bloques Focus y SPP, un cuello PAN para fusión multi-escala y tres niveles de detección (strides 8, 16 y 32). La entrada es de 640x640 píxeles.

El modelo original fue entrenado por Megvii sobre el conjunto de datos COCO (detección de 80 clases). La información proporcionada no detalla el número exacto de tokens ni la composición del dataset más allá de la referencia a COCO, ni especifica si hubo etapas de refinamiento posteriores. La innovación principal de esta publicación de Qualcomm no está en el entrenamiento sino en la compilación y cuantización para la NPU Hexagon: los artefactos QNN_DLC y TFLITE están optimizados para ejecutarse íntegramente en la unidad de procesamiento neuronal del chipset, con variantes de cuantización que reducen el tamaño del modelo de 34,3 MB (float) a 8,96 MB (w8a8).

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras y clases para las 80 categorías de COCO.
- Inferencia en tiempo real: latencias de 5 a 22 ms según chipset, aptas para vídeo a 30-60 FPS.
- Ejecución acelerada por NPU: los artefactos QNN_DLC y TFLITE están compilados para la Hexagon NPU de Qualcomm.
- Múltiples runtimes: soporte para ONNX Runtime, QNN SDK y TensorFlow Lite.
- Cuantización post-entrenamiento: variantes w8a16, w8a8 y w8a8_mixed_int16 para reducir memoria y latencia.
- Exportación personalizable: la librería ai-hub-models permite recompilar con pesos afinados, formas de entrada personalizadas y configuraciones de dispositivo específicas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Vigilancia y videovigilancia en el borde: el modelo puede procesar flujos de cámara en tiempo real directamente en la NPU de un dispositivo Snapdragon, detectando personas, vehículos y objetos sin enviar vídeo a la nube, con latencias de 5-13 ms que permiten 60 FPS.
- Automoción y ADAS de bajo coste: integrado en plataformas Dragonwing (QCS8550, IQ-8275), detecta peatones, vehículos y señales en tiempo real para sistemas de asistencia a la conducción embebidos.
- Inventario y logística: en dispositivos móviles con Snapdragon 8 Gen 3, detecta productos y paquetes en almacenes mediante la cámara del teléfono, con la ventaja de ejecución local sin conectividad.
- Robótica de consumo: permite a robots domésticos o drones identificar obstáculos y objetos con un consumo energético mínimo al ejecutarse en NPU dedicada.
- Control de calidad industrial: desplegado en cámaras inteligentes con chipset QCS8450, detecta defectos en líneas de producción a velocidades de línea (inferencia en ~21 ms).
- Aplicaciones móviles de realidad aumentada: la detección de objetos a 5-9 ms en Snapdragon 8 Elite permite superponer información sobre objetos reconocidos en tiempo real sin degradar la experiencia de usuario.
- Análisis de aforo y conteo: procesamiento de vídeo en dispositivos de borde para contar personas en espacios públicos, con cuantización w8a8 que reduce el modelo a menos de 9 MB.

## Benchmarks y rendimiento

La model card proporciona latencias de inferencia medidas sobre hardware Qualcomm, no benchmarks de precisión (mAP) sobre COCO. Se presentan a continuación los datos de latencia disponibles:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 5,462 | 5 - 157 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 5,889 | 5 - 157 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 6,396 | 5 - 162 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 7,671 | 3 - 159 | NPU |
| Snapdragon X2 Elite | ONNX | float | 7,837 | 5 - 5 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 9,082 | 2 - 177 | NPU |
| Snapdragon X Elite | ONNX | float | 13,399 | 14 - 14 | NPU |
| Dragonwing QCS8550 (proxy) | ONNX | float | 13,326 | 0 - 18 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 15,181 | 5 - 9 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 17,319 | 5 - 8 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 21,619 | 1 - 203 | NPU |
| QCS8450 | ONNX | float | 21,619 | 1 - 203 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 10,762 | 6 - 209 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a16 | 8,815 | 2 - 201 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 11,197 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 14,371 | 3 - 3 | NPU |

No se han publicado resultados de precisión (mAP, recall) en la información disponible. Para métricas de calidad del modelo original YOLOX Small se recomienda consultar el repositorio de Megvii-BaseDetection.

## Requisitos de hardware

- VRAM/RAM: el modelo en float ocupa 34,3 MB; en w8a16, 9,53 MB; en w8a8, 8,96 MB. La memoria pico durante la inferencia varía entre 2 MB y 209 MB según chipset y precisión.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está optimizado para la NPU Hexagon de Qualcomm. Puede ejecutarse en CPU/GPU genérica vía ONNX Runtime, pero sin las optimizaciones de latencia mostradas.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 100 MB de VRAM puede ejecutar la variante float vía ONNX Runtime, aunque el rendimiento óptimo se obtiene en NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime (1.28-1.30), Qualcomm QNN SDK (QAIRT 2.51), TensorFlow Lite, y la librería ai-hub-models para exportación personalizada.
- Latencia y throughput: 5,46 ms en el chipset más rápido (Snapdragon 8 Elite Extreme Gen 6), lo que equivale a más de 180 FPS teóricos; 21,6 ms en Snapdragon 8 Gen 1 (~46 FPS). La cuantización w8a16 incrementa la latencia en algunos chipset (por ejemplo, de 6,4 a 10,8 ms en el 8 Elite Gen 5 For Galaxy), por lo que la variante float puede ser preferible en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yolo-X (YOLOX Small, Qualcomm) | 8,98 M | 640x640 | Deteccion de objetos, optimizado NPU Qualcomm | Apache 2.0 | Hugging Face, AI Hub |
| YOLOX Small (Megvii original) | 8,94 M | 640x640 | Deteccion de objetos, PyTorch generico | Apache 2.0 | GitHub Megvii |
| YOLOv8n (Ultralytics) | 3,2 M | 640x640 | Deteccion de objetos, multiplataforma | AGPL-3.0 | Ultralytics |
| YOLOv5s (Ultralytics) | 7,2 M | 640x640 | Deteccion de objetos, multiplataforma | GPL-3.0 | Ultralytics |

La ventaja diferencial de Yolo-X frente a los originales es la compilación y cuantización para NPU Qualcomm, con latencias medidas y artefactos listos para desplegar. Frente a YOLOv8n, ofrece mayor número de parámetros pero licencia Apache 2.0 (más permisiva que AGPL-3.0) y optimización específica para hardware móvil Qualcomm. No se dispone de datos de mAP comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de detección de objetos, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Las clases detectables están limitadas a las 80 categorías de COCO; objetos fuera de ese vocabulario no se reconocerán.
- No se han publicado métricas de precisión (mAP) en la información disponible, por lo que no es posible evaluar la calidad de detección a partir de los datos de la model card.
- La cuantización w8a8 y w8a16 puede degradar la precisión de detección respecto a float; no se documenta la pérdida exacta.
- El rendimiento óptimo depende de la NPU Hexagon de Qualcomm; en otras plataformas (GPU NVIDIA, CPU genérica) las latencias serán sustancialmente mayores.
- Riesgo de alucinación en el sentido de falsos positivos y detecciones espurias, inherente a los detectores de una etapa en escenas con oclusión o baja iluminación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original YOLOX y sus dependencias deben verificarse por separado.
- El repositorio ocupa 5,3 GB debido a los múltiples artefactos compilados; no todos son necesarios para un despliegue concreto.
- La fecha de actualización del repositorio (2026-12-02) es posterior a la de creación (2025-03-14), lo que sugiere revisiones; conviene verificar la versión de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-X
- Qualcomm AI Hub (modelo Yolo-X): https://aihub.qualcomm.com/models/yolox
- Repositorio ai-hub-models (Yolo-X): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolox
- Implementación original YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX/
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
