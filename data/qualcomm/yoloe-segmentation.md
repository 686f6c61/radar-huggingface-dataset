# qualcomm/YOLOE-Segmentation

## Resumen

YOLOE-Segmentation es una versión optimizada para dispositivos Qualcomm del modelo Ultralytics YOLOE, una arquitectura de visión por computador que predice cajas delimitadoras, máscaras de segmentación y clases de objetos en una imagen. El repositorio, publicado por Qualcomm bajo el identificador `qualcomm/YOLOE-Segmentation`, no contiene pesos pre-exportados: distribuye únicamente la configuración y las herramientas para compilar y exportar el modelo mediante la librería Qualcomm AI Hub Models.

El modelo base es YOLOE-v8L-SEG, con 53,47 millones de parámetros, una resolución de entrada de 640x640 y un tamaño en precisión float de 103 MB. Su relevancia radica en que permite ejecutar segmentación de instancias en tiempo real sobre la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia que van desde aproximadamente 4 ms (cuantización w8a8 en Snapdragon 8 Elite Gen 5) hasta decenas de milisegundos en plataformas de gama inferior.

La licencia AGPL-3.0 y la restricción de redistribución de assets pre-exportados condicionan su uso en producción: cualquier integración debe compilar el modelo localmente y cumplir las obligaciones de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE (familia YOLO de detección y segmentación, checkpoint YOLOE-v8L-SEG) |
| Parametros totales | 53,47 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no se distribuyen pesos pre-exportados; exportación vía Qualcomm AI Hub Models (runtime ONNX en los benchmarks) |

## Arquitectura y entrenamiento

YOLOE-Segmentation es un modelo de segmentación de instancias basado en la implementación de THU-MIG (YOLOE), que combina detección de objetos con predicción de máscaras de segmentación y clasificación. La variante concreta es YOLOE-v8L-SEG, con 53,47 M de parámetros y entrada fija de 640x640 píxeles. El repositorio de Qualcomm no describe la arquitectura interna ni el proceso de entrenamiento del modelo base.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo de visión). La innovación destacable en este repositorio es la optimización para la NPU de Qualcomm mediante Qualcomm AI Hub Workbench, que compila, perfila y evalúa el modelo para distintos chipsets y precisiones (float, w8a16, w8a8).

## Capacidades

- Segmentación de instancias: predice máscaras de segmentación por objeto.
- Detección de objetos: predice cajas delimitadoras y clases.
- Clasificación de objetos detectados.
- Ejecución en tiempo real sobre NPU de dispositivos Qualcomm (Snapdragon y Dragonwing).
- Soporte de cuantización w8a16 y w8a8 para reducir latencia y memoria.
- Exportación con formas de entrada personalizadas y pesos ajustados mediante la librería Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Segmentación en tiempo real en móviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Elite Gen 5 con latencias de 4-12 ms según precisión, lo que permite segmentación por fotograma en aplicaciones de cámara o vídeo.
- Edición de imagen en el dispositivo: separar objetos del fondo para recortes, fondos virtuales o retoque fotográfico sin enviar datos a la nube, aprovechando la inferencia local en NPU.
- Automoción y robótica embebida: detección y segmentación de obstáculos en plataformas Dragonwing (QCS8550, QCS6490) con latencias de 22-96 ms según chipset y cuantización.
- Realidad aumentada: superposición de elementos virtuales sobre objetos segmentados en tiempo real en gafas o visores con Snapdragon X Elite/X2 Elite.
- Análisis de imágenes industriales: inspección de piezas o detección de defectos en dispositivos edge con NPU, usando la exportación con pesos ajustados para dominios específicos.
- Segmentación interactiva o por prompts: al estar basado en YOLOE, puede emplearse para segmentar objetos según clases o prompts definidos por el usuario en aplicaciones de etiquetado asistido.
- Procesamiento de vídeo en cámaras inteligentes: integración en pipelines ONNX sobre chipsets QCS para segmentación continua con memoria pico controlada (por ejemplo, 1-279 MB en Snapdragon 8 Gen 3 en float).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, IoU) en la información disponible. Sí se publican tiempos de inferencia y memoria pico por chipset y precisión:

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 5,988 | 9 - 333 |
| Snapdragon 8 Elite Gen 6 Mobile | w8a16 | 7,608 | 8 - 319 |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a8 | 4,336 | 1 - 251 |
| Snapdragon 8 Elite Gen 5 For Galaxy | float | 12,026 | 13 - 231 |
| Snapdragon 8 Elite For Galaxy | w8a8 | 5,326 | 0 - 243 |
| Snapdragon X2 Elite | w8a8 | 4,363 | 1 - 1 |
| Snapdragon X Elite | w8a8 | 9,727 | 40 - 40 |
| Snapdragon 8 Gen 3 Mobile | w8a8 | 6,513 | 3 - 327 |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 12,115 | 3 - 329 |
| Dragonwing QCS6490 | w8a8 | 36,325 | 6 - 9 |
| Dragonwing QCS6490 | w8a16 | 96,459 | 8 - 11 |
| Dragonwing IQ-8275 | w8a16 | 22,673 | 8 - 12 |
| Dragonwing QCS8550 (Proxy) | w8a16 | 22,414 | 0 - 48 |
| Dragonwing Q-6690 | w8a16 | 337,699 | 9 - 381 |

Todos los datos corresponden al runtime ONNX con unidad de cómputo NPU.

## Requisitos de hardware

- VRAM/memoria: el modelo en float ocupa 103 MB de pesos; la memoria pico medida en NPU varía entre 0 y 419 MB según chipset y precisión.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750, Snapdragon 7 Gen 4).
- Cabe en dispositivos móviles y edge con NPU Qualcomm; no se documenta ejecución en GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: Qualcomm AI Hub Models (exportación y compilación), runtime ONNX sobre NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia: desde 4,3 ms (w8a8, Snapdragon 8 Elite Gen 5) hasta 337,7 ms (w8a16, Dragonwing Q-6690); throughput no disponible explícitamente, pero las latencias por fotograma permiten inferencia en tiempo real en la mayoría de chipsets.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el modelo base YOLOE-v8L-SEG de THU-MIG y otras variantes YOLO de segmentación (YOLOv8-seg, YOLO11-seg) cubren la misma tarea, pero no se dispone de cifras de parámetros, contexto ni rendimiento de esas alternativas en la información suministrada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluar el cumplimiento legal.
- No se distribuyen pesos pre-exportados por restricciones de licencia; es obligatorio compilar y exportar localmente con Qualcomm AI Hub Models.
- No se han publicado métricas de precisión (mAP, IoU) en la información disponible; no se puede evaluar la calidad de segmentación sin pruebas propias.
- Resolución de entrada fija de 640x640 en la configuración documentada; objetos pequeños o escenas de alta resolución pueden requerir ajustes.
- Optimizado exclusivamente para NPU Qualcomm; el rendimiento en otras plataformas no está documentado.
- Riesgo de sesgos y alucinaciones visuales propio de modelos de detección/segmentación entrenados con datasets no especificados; no se detalla la composición del entrenamiento.
- Idiomas soportados no disponibles (no aplica a un modelo de visión, pero las etiquetas de clase pueden estar en inglés).
- La memoria pico puede alcanzar 419 MB en algunos chipsets con w8a16, lo que condiciona la integración en dispositivos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOE-Segmentation
- Repositorio Qualcomm AI Hub Models (YOLOE-Segmentation): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yoloe_seg
- Implementación original YOLOE (THU-MIG): https://github.com/THU-MIG/yoloe
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper referenciado (arXiv:2503.07465): https://arxiv.org/abs/2503.07465
