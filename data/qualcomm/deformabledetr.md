# qualcomm/DeformableDETR

## Resumen

DeformableDETR es una exportación optimizada del modelo Deformable DETR, un detector de objetos basado en transformers deformables y entrenado sobre el conjunto COCO. El modelo original fue desarrollado por SenseTime y la Universidad de Hong Kong (Fundamental Vision), y esta variante la publica Qualcomm dentro de su catálogo Qualcomm AI Hub Models, orientada a la ejecución en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing).

Con 40 millones de parámetros y un checkpoint de 160 MB, el modelo procesa imágenes de 480x480 píxeles y está diseñado para tareas de detección de objetos en el borde (edge), no para generación de texto. Qualcomm proporciona artefactos pre-exportados en ONNX en precisión float y w8a16, listos para desplegar con ONNX Runtime 1.28.0, además de la librería `qai-hub-models` para exportar con configuraciones personalizadas.

Su relevancia actual reside en que permite ejecutar detección de objetos end-to-end en NPUs de Qualcomm con latencias del orden de 150-700 ms por imagen, según chipset y precisión, lo cual resulta útil para aplicaciones móviles, automoción y dispositivos embebidos que requieren inferencia local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección con atención deformable (Deformable DETR) |
| Parametros totales | 40M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 480x480) |
| Tipos de cuantizacion | Float y w8a16 (ONNX) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (float y w8a16); el original basado en PyTorch |

## Arquitectura y entrenamiento

Deformable DETR es un detector de objetos end-to-end que combina un backbone convolucional (extracción de características) con un transformer encoder-decoder que emplea atención deformable, un mecanismo que muestrea solo un pequeño conjunto de puntos clave alrededor de cada referencia, reduciendo la complejidad cuadrática de la atención tradicional. Esta innovación permite procesar imágenes de forma más eficiente que el DETR original y mejorar la convergencia del entrenamiento.

El modelo se entrenó sobre el dataset COCO para detección de objetos de 80 categorías. En esta variante de Qualcomm no se documentan detalles adicionales sobre datos de entrenamiento, número de tokens o técnicas de ajuste como RLHF o DPO, que no aplican a un detector de objetos. La exportación está ajustada a una resolución de entrada de 480x480 píxeles y se compila para ejecución en NPU mediante Qualcomm AI Hub Workbench.

## Capacidades

- Detección de objetos en imágenes de 480x480 píxeles sobre las 80 categorías de COCO.
- Predicción end-to-end de cajas delimitadoras y categorías sin necesidad de supresión de no-máximos (NMS) posterior.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-X7181, Q-8750, entre otros).
- Inferencia con precisión float o cuantización w8a16.
- Exportación con pesos, formas de entrada y configuraciones de dispositivo personalizados mediante `qai-hub-models`.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Detección de objetos en aplicaciones móviles: el modelo puede integrarse en apps Android para identificar objetos en tiempo real con latencias de 190-260 ms en chipsets Snapdragon 8 Elite, gracias a la ejecución en NPU.
- Sistemas de visión para automoción embebida: sobre plataformas Dragonwing orientadas a vehículos, el modelo permite detectar obstáculos o señales con latencias de 240-690 ms según el chipset.
- Cámaras inteligentes y dispositivos IoT: con 160 MB de checkpoint y precisión w8a16 de menor huella de memoria (hasta 71 MB en algunos chipsets), encaja en dispositivos con recursos limitados.
- Asistencia a personas con discapacidad visual: un móvil puede usar el detector para describir objetos del entorno mediante inferencia local, sin enviar imágenes a la nube por privacidad.
- Control de calidad en línea de producción: integración en cámaras industriales con NPUs Qualcomm para inspeccionar piezas y detectar defectos.
- Robótica y drones: detección de obstáculos o localización de objetos en plataformas con SoC Snapdragon, aprovechando el consumo energético reducido de la NPU.
- Aplicaciones de realidad aumentada: segmentación y localización de objetos para superponer información sobre la escena en dispositivos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia medidas por Qualcomm en distintos chipsets:

| Chipset | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | float | 191.109 | 175 - 1203 | NPU |
| Snapdragon 8 Elite For Galaxy | float | 239.436 | 175 - 1215 | NPU |
| Snapdragon X2 Elite | float | 170.183 | 265 | NPU |
| Snapdragon X Elite | float | 643.054 | 265 | NPU |
| Dragonwing IQ-X7181 | float | 643.054 | 265 | NPU |
| Dragonwing Q-8750 | float | 239.436 | 175 - 1215 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 | float | 190.52 | 179 - 1208 | NPU |
| Snapdragon 8 Elite Gen 6 | float | 260.657 | 133 - 1218 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a16 | 196.764 | 118 - 1057 | NPU |
| Snapdragon 8 Elite For Galaxy | w8a16 | 241.495 | 101 - 1020 | NPU |
| Snapdragon X2 Elite | w8a16 | 148.805 | 132 | NPU |
| Snapdragon X Elite | w8a16 | 690.27 | 132 | NPU |
| Dragonwing IQ-8275 | w8a16 | 404.694 | 116 - 119 | NPU |
| Dragonwing IQ-9075 | w8a16 | 419.587 | 120 - 122 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 | w8a16 | 160.638 | 119 - 1368 | NPU |
| Snapdragon 8 Elite Gen 6 | w8a16 | 207.957 | 71 - 1329 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como requisito de GPU de escritorio; el modelo está orientado a NPUs embebidas. La memoria pico reportada varía entre 71 MB y 1368 MB según chipset y precisión.
- GPU recomendadas: no hay GPU de escritorio recomendadas en la documentación; el objetivo son NPUs Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- ¿Cabe en consumer GPU? No se especifica soporte para GPUs de consumo; el modelo se distribuye en ONNX y podría ejecutarse en CPU/GPU con ONNX Runtime, aunque no se documentan métricas.
- Opciones de despliegue: ONNX Runtime 1.28.0 en dispositivos Qualcomm; librería `qai-hub-models` para exportar configuraciones personalizadas; el original de PyTorch se puede ejecutar desde el repositorio Deformable-DETR.
- Latencia y throughput: latencias de 148.8 ms (w8a16 en Snapdragon X2 Elite) a 690.27 ms (w8a16 en Snapdragon X Elite) por imagen de 480x480. El throughput no se documenta explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeformableDETR (Qualcomm) | 40M | 480x480 px | Apache-2.0 | Hugging Face, Qualcomm AI Hub | Exportación ONNX optimizada para NPU |
| DETR original (Facebook) | ~41M | Resolución variable | Apache-2.0 (según repositorio) | GitHub facebookresearch/detr | Detector end-to-end, atención estándar |
| YOLO (familia, p. ej. YOLOv8n) | ~3M-68M según variante | Resolución variable | AGPL/GPL según variante | Ultralytics | Detectores convolucionales basados en NMS |
| DINO / DETR mejorados | ~40M-200M | Resolución variable | Variable | GitHub | Mejoras sobre DETR original |

Los datos de parámetros y disponibilidad de las alternativas se incluyen como referencia general; no se dispone de comparativas de precisión (mAP) en la información proporcionada.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no soporta generación de texto, razonamiento, tool calling ni agentes.
- No se han publicado métricas de precisión (mAP) en la información disponible, por lo que no se puede evaluar su exactitud frente a otras versiones.
- La entrada está fija a 480x480 píxeles en esta exportación; no se documenta resolución variable.
- Los sesgos del modelo dependen del dataset COCO (80 categorías) y de su distribución, que puede infrarepresentar ciertos objetos o escenarios.
- La cuantización w8a16 puede introducir degradación de precisión respecto a float, aunque no se cuantifica en la documentación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo original de Deformable DETR proviene de un repositorio con su propia licencia; conviene revisar la licencia del código fuente original.
- El rendimiento depende fuertemente del chipset: en Snapdragon X Elite la latencia supera los 640 ms, lo que limita casos de tiempo real en esos dispositivos.
- No se dispone de documentación sobre el proceso de entrenamiento, datos, ni técnicas de ajuste, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/DeformableDETR
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/deformable_detr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería qai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/deformable_detr
- Repositorio original Deformable-DETR: https://github.com/fundamentalvision/Deformable-DETR
- Paper Deformable DETR: https://arxiv.org/abs/2010.04159
- Licencia DETR original: https://github.com/facebookresearch/detr/blob/main/LICENSE
- Comunidad Slack Qualcomm AI Hub: https://aihub.qualcomm.com/community/slack
- Correo de soporte: mailto:ai-hub-support@qti.qualcomm.com
