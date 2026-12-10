# WenDEVLIFE/canalguard-ai

## Resumen

CanalGuard AI es un repositorio de modelos de deteccion de objetos compuesto por dos detectores YOLO11n independientes, desarrollados por el usuario WenDEVLIFE, orientados a la inspeccion visual preliminar de canales de drenaje de hormigon abiertos. El primero detecta danos estructurales (grietas y desprendimientos) y el segundo detecta residuos flotantes en el agua. Ambos estan disenados para ejecutarse en el propio dispositivo movil (edge AI), de modo que ninguna imagen abandona el telefono.

La relevancia del proyecto reside en su enfoque practico de despliegue: se distribuyen artefactos ya convertidos y optimizados para Android mediante LiteRT y TFLite, ademas de ONNX para inferencia en CPU con ONNX Runtime. El modelo base es YOLO11n de Ultralytics, una variante nano de la familia YOLO11, con entrada de 640x640 pixeles y un contrato de tensores documentado de forma explicita, lo que facilita la integracion en aplicaciones moviles.

Es importante subrayar que se trata de una ayuda a la inspeccion preliminar y no de una herramienta de certificacion estructural. El modelo de residuos flotantes es notablemente mas preciso (mAP50 de 0.9133) que el de danos (mAP50 de 0.5432), diferencia atribuida por el autor a la propia naturaleza de las tareas: las grietas son objetivos de bajo contraste y limites ambiguos, mientras que los residuos flotantes destacan claramente sobre el agua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (variante nano de YOLO11; pesos de 5.26 MiB en PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | float32, float16, INT8 dinamico (dynamic-range); INT8 full-integer desaconsejado |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17), TFLite (float32, float16, dynamic INT8) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, un detector de objetos de una sola etapa basado en redes convolucionales, en su variante nano (la mas pequena de la familia YOLO11). El modelo recibe una imagen de entrada de 640x640 pixeles y produce una salida con formato (1, C, 8400): las filas 0-3 contienen las coordenadas de caja cx, cy, w, h en pixeles (rango 0-640, sin normalizar) y las filas restantes contienen las puntuaciones por clase entre 0 y 1. La NMS no esta embebida en el modelo y debe aplicarse en el dispositivo con un umbral de IoU de 0.7. Los artefactos ONNX usan entrada NCHW, mientras que los TFLite usan NHWC.

El modelo de danos se entreno con el dataset DamSegment (Mendeley, DOI 10.17632/z5z6gtt5t4.1), compuesto por 1500 imagenes bajo licencia CC BY 4.0, con dos clases: `damage_0` (grieta) y `damage_1` (desprendimiento). El modelo de residuos se entreno con el dataset IWHR_AI_Lable_Floater_V1 (figshare, DOI 10.6084/m9.figshare.27376851.v1), de 3000 imagenes y licencia no declarada, con una unica clase `floater`. Los splits son group-aware: se fusionaron fotogramas casi duplicados mediante similitud dHash y ningun grupo cruza entre train, val y test. La correspondencia de clases del modelo de danos se corrobora a partir de las figuras de la publicacion de DamSegment, no de una declaracion en prosa de sus autores.

## Capacidades

- Deteccion de grietas y desprendimientos en hormigon (modelo de danos, clases `damage_0` y `damage_1`).
- Deteccion de residuos flotantes en el agua (modelo de residuos, clase `floater`).
- Inferencia en dispositivo (edge AI) sin envio de imagenes a servidores externos.
- Despliegue en Android mediante LiteRT (artefactos TFLite dynamic INT8, float16 y float32).
- Inferencia en Python mediante ONNX Runtime con artefactos ONNX FP32 e INT8 dinamico.
- Preprocesamiento documentado: redimensionado manteniendo aspecto, padding gris centrado (114, 114, 114), conversion BGR a RGB y division por 255.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Inspeccion preliminar de canales en campo desde movil: un operario fotografia el canal y la aplicacion ejecuta el detector en el propio telefono, marcando grietas, desprendimientos o residuos flotantes sin necesidad de conectividad ni de subir imagenes.
- Triaje de mantenimiento: el modelo de residuos, con mAP50 de 0.9133, permite priorizar que tramos de canal requieren limpieza de flotantes antes de una inspeccion presencial mas detallada.
- Aplicaciones Android offline: integracion mediante LiteRT 2.3.0 en una app Jetpack Compose, cargando el interprete una sola vez y reutilizandolo entre fotogramas para evitar reconstrucciones costosas.
- Procesamiento por lotes en servidor con ONNX Runtime: uso del artefacto ONNX FP32 o INT8 dinamico para analizar archivos de imagenes historicas de inspeccion con CPUExecutionProvider.
- Documentacion de estado de infraestructura: registro automatico de detecciones que sirva como evidencia visual preliminar en informes de mantenimiento, siempre acompanado de inspeccion humana.
- Prototipado e investigacion en deteccion de danos estructurales: punto de partida reproducible (pesos, contratos de tensores y checksums SHA-256) para experimentar con fine-tuning sobre nuevos dominios.
- Despliegue en dispositivos de bajo consumo: los modelos dynamic INT8 de 2.77 MiB permiten ejecutar la deteccion en telefonos Android de gama media sin aceleracion dedicada.

## Benchmarks y rendimiento

Metricas de los splits de test con `rect=False`, `conf=0.001`, `iou=0.7`:

| Modelo | Version | Clases | mAP50 | mAP50-95 |
|---|---|---|---:|---:|
| Danos | `damage-yolo11n-640-20261203` | `damage_0` (grieta), `damage_1` (desprendimiento) | 0.5432 | 0.3253 |
| Residuos | `waste-yolo11n-640-20261207` | `floater` | 0.9133 | 0.6447 |

AP50 por clase en test para el modelo de danos: `damage_0` 0.4544, `damage_1` 0.6319.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos (2.77 MiB en dynamic INT8, 5.10 MiB en float16, 10.08 MiB en float32), el consumo de memoria es muy reducido y apto para moviles.
- GPU recomendadas: no se especifican; el diseno apunta a inferencia en CPU movil (LiteRT en Android) y CPU de escritorio (ONNX Runtime con CPUExecutionProvider).
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna puede ejecutar los artefactos ONNX, aunque el objetivo del proyecto es el edge.
- Opciones de despliegue: LiteRT 2.3.0 en Android (artefactos TFLite), ONNX Runtime en Python (artefactos ONNX), y PyTorch con los checkpoints `.pt` mediante Ultralytics.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanalGuard AI (danos) | YOLO11n (nano) | 640x640 | 0.5432 | AGPL-3.0 | Hugging Face |
| CanalGuard AI (residuos) | YOLO11n (nano) | 640x640 | 0.9133 | AGPL-3.0 | Hugging Face |
| YOLO11n base (Ultralytics) | nano | 640x640 | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores de grietas en hormigon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos comparables en la informacion proporcionada; la comparativa se limita al modelo base YOLO11n del que derivan los pesos.

## Limitaciones y advertencias

- Entrenado con datos de Estados Unidos (danos) y China (residuos); nunca validado en canales de Filipinas, por lo que cabe esperar una brecha de dominio.
- La precision del modelo de danos es modesta (mAP50 0.543); el autor atribuye la causa a la ambiguedad de anotacion en la extension de las cajas de grietas, no a la capacidad del modelo (un modelo 3.6 veces mayor no mejoro la clase dificil).
- No es una certificacion de seguridad estructural: no ve defectos ocultos o sumergidos y no prescribe reparaciones. "Nada detectado" significa que no era visible en esa foto, no que el canal sea seguro.
- La licencia del dataset de residuos no esta declarada, por lo que los terminos de redistribucion quedan sin resolver.
- Los pesos derivan de Ultralytics YOLO (AGPL-3.0): distribuir una aplicacion construida sobre ellos exige publicar todo el proyecto bajo AGPL-3.0 o adquirir una licencia empresarial de Ultralytics.
- Las licencias de los datasets aplican por separado (DamSegment es CC BY 4.0).
- No usar las variantes TFLite full-integer: una unica escala por tensor no cubre coordenadas de caja (0-672 px) y puntuaciones (0-1), todas las puntuaciones se redondean a cero y el mAP resulta 0.0000.
- La correspondencia de clases del modelo de danos esta corroborada por figuras, no confirmada en prosa por los autores del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/WenDEVLIFE/canalguard-ai
- Dataset DamSegment (Mendeley): https://doi.org/10.17632/z5z6gtt5t4.1
- Dataset IWHR_AI_Lable_Floater_V1 (figshare): https://doi.org/10.6084/m9.figshare.27376851.v1
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- ONNX Runtime: https://onnxruntime.ai/
