# Renesas/RetinaNet-R101-ONNX

## Resumen

RetinaNet-R101-ONNX es un modelo de deteccion de objetos en formato ONNX FP32 publicado por Renesas, orientado a la inferencia sobre la plataforma R-Car X5H con acelerador NPU NPX6. Se trata de una adaptacion del modelo de referencia `retinanet-9` del ONNX Model Zoo, con backbone ResNet101 y Feature Pyramid Network (FPN), entrenado sobre el conjunto de datos COCO.

El modelo resuelve la tarea de deteccion de objetos en entornos embebidos y de automocion, donde el objetivo es ejecutar inferencia de vision por computador sobre hardware especifico de Renesas. Su relevancia radica en que proporciona un artefacto listo para desplegar en la NPU NPX6-48K del SoC R-Car X5H, con conversion automatica de FP32 a INT8 en tiempo de carga por parte de los runtimes soportados (ONNX Runtime con Custom NPU Execution Provider y MWMX Runtime), sin necesidad de un paso de cuantizacion separado.

El repositorio ocupa 0,2 GB y contiene el modelo en FP32 ONNX. La precision de referencia publicada es mAP = 0,376 en el conjunto de validacion de COCO. No se proporcionan datos de latencia ni throughput medidos (marcados como TBD en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet con backbone ResNet101 y Feature Pyramid Network (FPN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 en el artefacto distribuido; INT8 automatico en tiempo de carga por el runtime de NPU |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

RetinaNet es un detector de objetos de una sola etapa (single-stage) que combina un backbone convolucional ResNet101 con una Feature Pyramid Network para extraer caracteristicas a multiples escalas. Sobre la piramide se aplican cabezas de clasificacion y regresion de cajas ancladas (anchor boxes) en cinco niveles (P3 a P7). La innovacion principal de RetinaNet es la focal loss, que mitiga el desequilibrio extremo entre ejemplos positivos y negativos durante el entrenamiento.

El modelo deriva del `retinanet-9` del ONNX Model Zoo y fue entrenado sobre COCO. No se dispone de informacion detallada sobre el numero de tokens (no aplica), la composicion exacta del dataset, ni sobre procesos de ajuste adicional como RLHF o DPO (no aplicables a un detector). La adaptacion realizada por Renesas consiste en empaquetar el modelo para su ejecucion en la NPU NPX6-48K del R-Car X5H, con soporte para dos runtimes: ONNX Runtime con Custom NPU Execution Provider y MWMX Runtime.

## Capacidades

- Deteccion de objetos en imagenes RGB con entrada de shape `(N, 3, H, W)` en rango de pixeles `[0, 1]` y normalizacion ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`).
- Salida de 10 tensores: cinco cabezas de clasificacion (niveles P3-P7, 720 canales por nivel) y cinco cabezas de regresion de cajas (36 canales por nivel).
- Postprocesado requerido: generacion de anclas, decodificacion de cajas, filtrado por umbral de confianza y Non-Maximum Suppression (NMS).
- Ejecucion en NPU NPX6-48K del R-Car X5H con cuantizacion automatica a INT8.
- Compatibilidad con ONNX Runtime (Custom NPU Execution Provider) y MWMX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Deteccion de obstaculos en sistemas de asistencia a la conduccion (ADAS): el modelo puede procesar frames de camara a resolucion 480x640 en la NPU del R-Car X5H, identificando vehiculos, peatones y senales con las cabezas de clasificacion y regresion de RetinaNet.
- Monitorizacion de trafico en infraestructura vial: integrado en camaras de carretera con SoC R-Car X5H, permite contar y clasificar vehiculos en tiempo real sin depender de la nube.
- Robotica movil embebida: deteccion de objetos del entorno en robots con hardware Renesas, aprovechando la ejecucion INT8 en NPU para mantener consumo energetico bajo.
- Sistemas de vigilancia perimetral: deteccion de intrusiones en dispositivos edge con capacidad de vision, usando el modelo como componente de un pipeline de alertas.
- Automatizacion industrial: localizacion de piezas y defectos en lineas de produccion con camaras conectadas a placas R-Car X5H.
- Vehiculos autonomos de baja velocidad (AGV): percepcion de obstaculos y personas en almacenes o plantas, con latencia controlada al ejecutarse en NPU dedicada.
- Prototipado de pipelines de vision en ONNX: el modelo sirve como referencia FP32 para validar arquitecturas de deteccion antes de portar a hardware especifico.

## Benchmarks y rendimiento

| Runtime / Precision | mAP (IoU=0.50:0.95) | Notas |
|---|---|---|
| FP32 Reference | 0,376 | Referencia del ONNX Model Zoo |
| ORT Custom NPU EP (INT8) | TBD | Ejecucion en NPU |
| MWMX Runtime (INT8) | TBD | Ejecucion en NPU |

| Runtime | Precision | Dispositivo | Latencia (ms) | Throughput (fps) | Tipo |
|---|---|---|---|---|---|
| ORT Custom NPU EP | INT8 (auto) | X5H, 1 NPU, 1 core, 850 MHz | TBD | TBD | Medido |
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 1 core, 850 MHz | TBD | TBD | Medido |
| PPA Estimator | INT8 | X5H, 1 NPU, 1 core, 1066 MHz | TBD | no disponible | Estimado |

Configuracion de benchmark: 1 NPU, 1 AI core, entrada 3x480x640, batch size 1. Los valores de latencia y throughput no estan publicados (TBD).

## Requisitos de hardware

- Hardware objetivo: placa Renesas R-Car X5H con NPU NPX6-48K. El modelo esta disenado para ejecutarse en esta NPU, no en GPU de proposito general.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB en FP32 ONNX; la ejecucion en NPU usa INT8 tras la conversion automatica.
- GPU recomendadas: no aplica para el despliegue previsto; el modelo puede ejecutarse en CPU mediante ONNX Runtime (CPUExecutionProvider) como fallback, aunque sin las optimizaciones de la NPU.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,2 GB en FP32, es ejecutable en cualquier GPU consumer via ONNX Runtime, aunque el rendimiento optimizado solo se obtiene en la NPU NPX6.
- Opciones de despliegue: ONNX Runtime con Renesas NPU Custom Execution Provider, Renesas MWMX Runtime (Middleware MX), o ONNX Runtime con CPUExecutionProvider como alternativa.
- Latencia y throughput estimados: no disponibles (marcados como TBD en la model card).

## Comparativa con modelos similares

| Modelo | Backbone | mAP COCO | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/RetinaNet-R101-ONNX | ResNet101 + FPN | 0,376 | ONNX FP32 | Apache 2.0 | Hugging Face |
| onnxmodelzoo/retinanet-9 | ResNet101 + FPN | 0,376 | ONNX | Apache 2.0 | ONNX Model Zoo |
| RetinaNet (PyTorch, torchvision) | ResNet50 + FPN | no disponible en la informacion | PyTorch | BSD-3-Clause | torchvision |

El modelo de Renesas es esencialmente el `retinanet-9` del ONNX Model Zoo empaquetado para el ecosistema R-Car X5H. La diferencia principal frente al original es el soporte de runtimes especificos de Renesas y la conversion automatica a INT8 en la NPU. Frente a implementaciones en PyTorch, la ventaja es la portabilidad a hardware embebido de Renesas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre COCO, hereda los sesgos de dicho dataset (clases limitadas a las 80 categorias de COCO).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en detecciones, especialmente con objetos pequenos o condiciones de iluminacion adversas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: los valores de latencia, throughput y mAP en INT8 estan marcados como TBD, por lo que no hay validacion publicada del rendimiento real en la NPU. El modelo requiere postprocesado manual (generacion de anclas, decodificacion, NMS) que no viene incluido en el artefacto ONNX. La entrada debe normalizarse con los parametros ImageNet especificados. El despliegue optimizado depende de disponer de hardware Renesas R-Car X5H y de los runtimes propietarios correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/RetinaNet-R101-ONNX
- Modelo base en Hugging Face: https://huggingface.co/onnxmodelzoo/retinanet-9
- ONNX Model Zoo (repositorio GitHub): https://github.com/onnx/models
