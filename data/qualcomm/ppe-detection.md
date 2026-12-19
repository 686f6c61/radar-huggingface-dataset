# qualcomm/PPE-Detection

## Resumen

PPE-Detection (nombre interno `gear_guard_net`) es un modelo de detección de objetos desarrollado por Qualcomm que identifica en tiempo real si una persona lleva puesto equipo de protección individual (EPI). A diferencia de un modelo de lenguaje, es una red convolucional de visión de 6,19 millones de parámetros, con una resolución de entrada de 320x192 píxeles y dos clases de salida, pensada para ejecutarse en el NPU de los chipsets Snapdragon y Dragonwing de Qualcomm.

El repositorio de Hugging Face no distribuye pesos en formato PyTorch estándar, sino artefactos pre-exportados y optimizados para los runtimes de Qualcomm: ONNX (float, w8a16, w8a8), QNN_DLC y TFLite. El modelo se entrenó sobre un dataset propietario de Qualcomm y se publica bajo licencia BSD-3-Clause, lo que permite uso comercial.

Su relevancia actual radica en la inferencia en el borde: con latencias inferiores a 1 ms en los NPU de gama alta (Snapdragon 8 Elite Gen 5, X2 Elite) y un tamaño de 6,23-6,65 MB en cuantización entera, es una pieza viable para vigilancia de seguridad laboral en dispositivos móviles, cámaras industriales y equipos IoT sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de objetos (desarrollada por Qualcomm; familia no detallada) |
| Parametros totales | 6,19 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 320x192) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | No aplica (vision; no se declaran idiomas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pre-exportados); exportacion personalizada via libreria Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo es una red de deteccion de objetos de 6,19 M de parametros con entrada fija de 320x192 pixeles y dos clases de salida. La model card indica que la arquitectura fue desarrollada por Qualcomm y que el entrenamiento se realizo sobre un dataset propietario de la compania; no se especifican el numero de tokens, la composicion del dataset, la funcion de perdida ni si se emplearon tecnicas de ajuste fino o destilacion. Tampoco se detalla el backbone ni si se trata de un detector de una o dos etapas.

La innovacion tecnica relevante no esta en la arquitectura sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para ejecutarse en el NPU (unidad de procesamiento neuronal) de los chipsets Qualcomm. El repositorio ofrece artefactos ya compilados para tres runtimes (ONNX Runtime 1.30.0, QAIRT 2.51 y TFLite) y permite reexportar con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo mediante la libreria Python `ai-hub-models`.

## Capacidades

- Deteccion de objetos en imagenes: identifica si una persona lleva equipo de proteccion individual, con dos clases de salida.
- Inferencia en tiempo real: latencias por debajo de 1 ms en NPU de gama alta (Snapdragon 8 Elite Gen 5: 0,553 ms en float; 0,367 ms en w8a16).
- Ejecucion en el borde: soporte para moviles Android, IoT industrial y plataformas Dragonwing.
- Multiples precisiones: float, w8a16 y w8a8, con tamanos de 23,6 MB, 6,65 MB y 6,23 MB respectivamente.
- Compatibilidad con ONNX Runtime, QNN_DLC (Qualcomm) y TFLite.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Vigilancia de seguridad en obra: el modelo se ejecuta en una camara IP o un movil Android con chipset Snapdragon para detectar en tiempo real si los operarios llevan casco, chaleco u otro EPI, con latencias sub-milisegundo que permiten procesar video a 30 fps sin sobrecarga.
- Control de acceso en planta industrial: integrado en un panel con NPU, verifica el cumplimiento de EPI antes de permitir el paso a zonas restringidas, con inferencia local que evita enviar video a la nube.
- Auditoria de cumplimiento en moviles: una aplicacion Android con el artefacto TFLite w8a8 (6,23 MB) permite a inspectores de prevencion de riesgos laborales fotografiar y clasificar el cumplimiento de EPI sin conexion.
- Monitorizacion de flotas y logistica: en vehiculos o almacenes con chipsets Dragonwing QCS8550/IQ-8275, el modelo detecta en tiempo real si el personal de carga lleva el equipo requerido.
- Sistemas de alerta temprana en IoT: con el artefacto ONNX w8a16 (0,395 ms en Snapdragon X2 Elite), se puede desplegar en gateways industriales para disparar alertas cuando se detecta personal sin proteccion.
- Prototipado rapido con reexportacion: usando la libreria `ai-hub-models`, un equipo puede ajustar el modelo con su propio dataset de EPI y reexportarlo para el chipset objetivo, manteniendo el pipeline de compilacion y perfilado de Qualcomm.

## Benchmarks y rendimiento

La model card proporciona metricas de latencia y memoria por chipset, no benchmarks de precision (mAP, recall, etc.):

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,51 | 1-53 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,553 | 0-54 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,588 | 2-2 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 0,653 | 0-45 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 0,681 | 0-57 | NPU |
| ONNX | float | Snapdragon X Elite | 1,274 | 12-12 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 2,114 | 1-60 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,367 | 0-46 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 0,455 | 0-45 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 0,395 | 1-1 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 0,937 | 6-6 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 Mobile | 1,112 | 0-70 | NPU |

No se han publicado resultados de benchmarks de precision (mAP, IoU, recall) en la informacion disponible. La model card enlaza a la pagina de Qualcomm AI Hub para metricas adicionales por dispositivo.

## Requisitos de hardware

- VRAM/RAM: el modelo ocupa 23,6 MB en float, 6,65 MB en w8a16 y 6,23 MB en w8a8; la memoria pico medida durante la inferencia oscila entre 1 MB y 70 MB segun chipset y precision.
- GPU/NPU recomendados: NPU de Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750 y QCS8550/QCS8450.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090): los artefactos publicados son para runtimes de Qualcomm y TFLite, no para CUDA.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite; exportacion personalizada con la libreria `ai-hub-models`.
- Latencia y throughput: 0,367-2,114 ms por inferencia en NPU segun chipset y precision, lo que permite decenas o cientos de inferencias por segundo en dispositivos moviles.

## Comparativa con modelos similares

No se dispone de datos de precision ni de comparativas publicadas con otros detectores de EPI en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Entrada | Licencia | Despliegue |
|---|---|---|---|---|
| PPE-Detection (Qualcomm) | 6,19 M | 320x192 | BSD-3-Clause | ONNX, QNN_DLC, TFLite en NPU Qualcomm |
| Detectores genericos tipo YOLO (referencia) | No disponible en la informacion | No disponible | Variable | GPU, CPU, edge |

No disponible: comparativa de rendimiento (mAP) frente a alternativas.

## Limitaciones y advertencias

- No se publican metricas de precision (mAP, recall, falsos positivos), por lo que no es posible evaluar su fiabilidad antes de desplegarlo en produccion.
- Entrenado sobre un dataset propietario de Qualcomm; se desconoce su composicion, diversidad demografica y condiciones de iluminacion, lo que puede introducir sesgos no documentados.
- Solo dos clases de salida: no cubre todos los tipos de EPI ni distingue categorias finas.
- Resolucion de entrada fija de 320x192: objetos pequenos o lejanos pueden no detectarse.
- Dependencia del ecosistema Qualcomm: los artefactos optimizados requieren NPU Snapdragon/Dragonwing; en otros hardware habria que reexportar y el rendimiento no esta garantizado.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos exactos del repositorio y de los runtimes de Qualcomm.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier integracion requiere un pipeline de vision externo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PPE-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/gear_guard_net
- Repositorio GitHub ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/gear_guard_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
