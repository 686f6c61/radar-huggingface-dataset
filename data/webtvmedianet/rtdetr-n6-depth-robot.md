# webtvmedianet/rtdetr-n6-depth-robot

## Resumen

RT-DETR-N6-Depth es un modelo de visión por computador orientado a robótica de manipulación, desarrollado por el usuario webtvmedianet. Se trata de una variante del detector RT-DETR adaptada y cuantizada para ejecutarse de forma nativa sobre la NPU Neural-ART del microcontrolador STM32N6, combinando en una sola red tres tareas: detección de cajas 2D sobre 20 clases de objetos agarrables, predicción de máscaras prototipo de instancia para estimar orientación y anchura de agarre, y estimación de profundidad métrica tanto por objeto como en forma de mapa denso.

El modelo resuelve el problema de dotar a un robot de bajo consumo (un MCU, no una GPU) de percepción 3D en tiempo real: detección, segmentación y profundidad en un único grafo INT8 sin operadores en software. Su relevancia radica en que demuestra un pipeline completo de entrenamiento en PyTorch, exportación a ONNX con cuantización INT8 QDQ y despliegue sobre NPU embebida con artefactos listos para flashear.

La información pública es escasa (0 descargas y 0 likes en el momento de la consulta) y no se especifican parámetros totales, longitud de contexto ni idiomas. La model card sí detalla el esquema de entrenamiento en dos etapas, métricas de convergencia y el diseño de despliegue sobre STM32N6570-DK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (transformer detector, NMS-free con queries Hungarian-matched) con cabezas adicionales: MaskProtoHead (máscaras prototipo 64x64), cabeza de profundidad por objeto (z, log sigma) y decodificador FastDepth para mapa denso de profundidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no se especifica resolución de entrada) |
| Tipos de cuantizacion | INT8 QDQ (100% operadores 4D estáticos), exportación FP32 e INT8 en ONNX |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), ONNX (FP32 e INT8 QDQ), binarios NPU Neural-ART (`rtdetr_n6_atonbuf.xSPI2.raw`) y firmware firmado (`rtdetr_n6_cam_trusted.bin`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura RT-DETR, un detector transformer que elimina la supresión no máxima mediante emparejamiento húngaro de queries, y le añade tres cabezas auxiliares: una cabeza de máscaras prototipo de 64x64 píxeles para segmentación de instancia, una cabeza de profundidad por objeto que predice profundidad métrica z y su incertidumbre logarítmica (log sigma), y un decodificador tipo FastDepth que produce un mapa denso de profundidad métrica. La combinación permite retroproyectar cada detección a coordenadas 3D (X, Y, Z) en el marco de cámara o del robot, y calcular la orientación de agarre mediante PCA sobre la máscara de instancia.

El entrenamiento se realizó en dos etapas. La etapa 1 usó COCO 2017 filtrado a 20 clases de objetos agarrables junto con datos de profundidad métrica de interior de Depth Anything V2, durante 72 épocas, alcanzando una pérdida final de 6,651, F1@50 de 0,110, RMSE de profundidad de 1,126 m, delta < 1,25 de 0,511 y error 3D de 22,1 cm. La etapa 2 afinó sobre un conjunto sintético generado con MuJoCo (brazo robótico de 6 grados de libertad con cámara eye-in-hand) y Azure Digital Twins (DTDL v3) durante 30 épocas, con pérdida final de 4,209, F1@50 de 0,385, RMSE de profundidad de 0,101 m, delta < 1,25 de 0,932 y error 3D de 3,4 cm. No se menciona uso de RLHF ni DPO, algo esperable en un modelo puramente visual.

La innovación técnica principal es la compilación con ST Edge AI 4.0 usando exclusivamente operadores QDQ 4D estáticos, con cero épocas en software puro y cero desbordamiento a PSRAM en la placa STM32N6570-DK, lo que permite ejecutar el grafo completo en la NPU Neural-ART del microcontrolador.

## Capacidades

- Detección de objetos 2D en 20 clases de objetos agarrables por robot, sin NMS.
- Segmentación de instancia mediante máscaras prototipo de 64x64 para estimar orientación de agarre (theta por PCA) y anchura de agarre en el eje menor.
- Estimación de profundidad métrica por objeto (z y log sigma) y mapa denso de profundidad métrica.
- Retroproyección a coordenadas 3D (X, Y, Z) en marco de cámara o de robot.
- Ejecución nativa sobre NPU Neural-ART de STM32N6 con cuantización INT8.
- Prueba en PC con cámara web usando exactamente el mismo grafo ONNX INT8 QDQ que en el microcontrolador.
- Evaluación en bucle cerrado de servoing visual en simulación (MuJoCo).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni razonamiento textual, por tratarse de un modelo de visión.

## Casos de uso

- Manipulación robótica con agarre guiado por visión: el modelo proporciona caja, máscara y orientación PCA de cada objeto, lo que permite calcular el punto y ángulo de agarre de una pinza sin sensores adicionales.
- Servoing visual en bucle cerrado: la etapa 2 incluye evaluación de servoing visual en MuJoCo, de modo que el modelo puede integrarse en el lazo de control del brazo para corregir la posición en tiempo real a partir de la retroproyección 3D.
- Robótica embebida de bajo consumo: al ejecutarse en la NPU de un STM32N6570-DK con cero desbordamiento a PSRAM, es adecuado para robots autónomos donde no cabe una GPU ni se dispone de presupuesto energético para ella.
- Prototipado rápido con cámara web: el script `test_camera_pc.py` permite validar el mismo grafo INT8 en un PC antes de flashear el microcontrolador, reduciendo el ciclo de iteración.
- Gemelos digitales y simulación: el entrenamiento con Azure Digital Twins (DTDL v3) y MuJoCo facilita trasladar el modelo a entornos simulados para validación previa al despliegue físico.
- Clasificación y localización de objetos en líneas de montaje: las 20 clases agarrables y la profundidad métrica permiten estimar distancias de picking en cintas transportadoras.
- Investigación en cuantización INT8 para NPU: los artefactos exportados (FP32 e INT8 QDQ) sirven como referencia reproducible de un pipeline de despliegue completo.

## Benchmarks y rendimiento

Datos de convergencia reportados en la model card (no son benchmarks estándar de la comunidad, sino métricas del propio entrenamiento):

| Etapa | Dataset | Epocas | Perdida final | F1@50 | RMSE profundidad | delta < 1,25 | Error 3D |
|---|---|---:|---:|---:|---:|---:|---:|
| Etapa 1 | COCO 2017 (20 clases) + Depth Anything V2 Metric Indoor | 72 | 6,651 | 0,110 | 1,126 m | 0,511 | 22,1 cm |
| Etapa 2 | MuJoCo 6-DOF eye-in-hand + Azure Digital Twins | 30 | 4,209 | 0,385 | 0,101 m | 0,932 | 3,4 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP oficial) en la información disponible. El F1@50 de 0,110 en la etapa 1 es bajo en términos absolutos y sugiere que el modelo no está pensado como detector de propósito general, sino como componente especializado tras el ajuste sintético de la etapa 2.

## Requisitos de hardware

- Despliegue objetivo: STM32N6570-DK con NPU Neural-ART; los pesos INT8 caben sin desbordamiento a PSRAM según la model card.
- Inferencia en PC: cualquier GPU o CPU capaz de ejecutar ONNX Runtime con el grafo INT8 QDQ; no se especifican requisitos mínimos de VRAM.
- VRAM estimada: no disponible (no se publican parámetros totales ni tamaño del grafo).
- GPU recomendadas: no disponible; para pruebas en PC basta con una GPU consumer moderna con soporte ONNX Runtime, pero no se documenta ninguna en concreto.
- Cabe en GPU consumer: probablemente sí por el tamaño del repositorio (0,2 GB), pero no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (grafo INT8 QDQ), ST Edge AI 4.0 para compilación a NPU, firmware de cámara firmado para STM32N6570-DK.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-DETR-N6-Depth (este) | Detección + segmentación + profundidad, INT8 para NPU | no disponible | imagen (resolución no disponible) | MIT | Hugging Face, GitHub |
| RT-DETR original | Detección de objetos NMS-free | no disponible en esta ficha | imagen | MIT (repo oficial) | Hugging Face, GitHub |
| Depth Anything V2 | Profundidad monocular | no disponible en esta ficha | imagen | licencia propia del proyecto | Hugging Face |
| YOLOv8 / YOLO11 (detección) | Detección de objetos en tiempo real | no disponible en esta ficha | imagen | AGPL-3.0 (Ultralytics) | Hugging Face, GitHub |

La comparación cuantitativa no está disponible: no se publican parámetros ni mAP oficial de este modelo frente a las alternativas. La diferencia cualitativa principal es la integración de tres tareas en un único grafo INT8 ejecutable en NPU de microcontrolador, algo que las alternativas citadas no ofrecen de forma nativa.

## Limitaciones y advertencias

- Métricas de detección modestas: F1@50 de 0,110 en la etapa 1 y 0,385 tras el ajuste sintético de la etapa 2; no es un detector de propósito general.
- El ajuste final se realizó sobre datos sintéticos (MuJoCo y Azure Digital Twins); el rendimiento en entornos reales puede degradarse por la brecha simulación-realidad.
- Solo 20 clases de objetos agarrables; fuera de ese conjunto la detección no está garantizada.
- No se documentan sesgos demográficos ni sociales, pero al entrenar sobre COCO y datos sintéticos puede heredar sesgos de composición y distribución de dichos datasets.
- Riesgo de alucinación de detecciones en escenas fuera de distribución, especialmente con cuantización INT8 que puede degradar la calibración de la profundidad.
- No se especifican idiomas ni procesamiento de lenguaje; no es aplicable a tareas de texto.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de los datasets subyacentes (COCO, Depth Anything V2) antes de un despliegue comercial.
- No se publican parámetros totales, resolución de entrada, latencia ni throughput, lo que dificulta estimar el coste de despliegue en otras plataformas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webtvmedianet/rtdetr-n6-depth-robot
- Repositorio fuente citado en la model card: https://github.com/wwebtvmedia/rtdetrn6
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Depth Anything V2 (datos de profundidad de la etapa 1): no disponible en la información proporcionada
- Paper de RT-DETR: no disponible en la información proporcionada
- Documentación de ST Edge AI: no disponible en la información proporcionada
