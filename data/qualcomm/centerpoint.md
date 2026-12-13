# qualcomm/CenterPoint

## Resumen

CenterPoint es un modelo de deteccion de objetos 3D sobre nubes de puntos LiDAR, desarrollado originalmente en el ambito academico y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleradores neuronales (NPU) de la familia Snapdragon y Dragonwing. El modelo detecta objetos prediciendo sus centros y regresando atributos asociados (dimensiones, orientacion y velocidad), un enfoque que sustituye la deteccion basada en anclas por una representacion sin anclas centrada en el objeto. Qualcomm distribuye en este repositorio los artefactos ya exportados (ONNX, QNN_DLC y TFLITE) listos para ejecutarse en hardware Qualcomm, no los pesos de entrenamiento originales en formato de framework.

El checkpoint concreto empaquetado corresponde a una variante PointPillars de CenterPoint, con 21,8 millones de parametros y un tamano de modelo de 83,3 MB. La entrada declarada es una nube de puntos con resolucion 5x20x5 y metadatos auxiliares 5x4 y 5, orientada a tareas de asistencia a la conduccion (driver_assistance). Es relevante ahora porque permite ejecutar deteccion 3D en tiempo real en plataformas moviles y de automocion sin GPU dedicada, con latencias en el rango de 90 a 435 ms segun chipset y runtime.

Este repositorio no es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Es un modelo de vision 3D para percepcion. Cualquier uso previsto debe enmarcarse en pipelines de percepcion LiDAR, no en aplicaciones conversacionales o de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 3D sin anclas basado en centros, variante PointPillars (checkpoint PointPillars) |
| Parametros totales | 21,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D; entrada 5x20x5, 5x4, 5) |
| Tipos de cuantizacion | float (precision float en todos los artefactos publicados) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); tamano de modelo 83,3 MB |

## Arquitectura y entrenamiento

CenterPoint emplea una arquitectura de deteccion 3D sin anclas que representa los objetos mediante su centro y regresa el resto de atributos (tamano, orientacion, velocidad) a partir de caracteristicas extraidas de la nube de puntos. La variante empaquetada en este repositorio usa un backbone PointPillars, que proyecta la nube LiDAR en pseudo-imagenes de pillars para procesarla con convoluciones 2D, lo que reduce el coste computacional frente a approaches basados en voxels 3D y facilita el despliegue en NPU.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o muestras, ni sobre si se aplicaron etapas de refinamiento o ajuste fino posteriores. El repositorio de Qualcomm contiene unicamente los artefactos de exportacion optimizados; la libreria ai-hub-models permite reexportar con pesos personalizados, formas de entrada propias y configuraciones de dispositivo y runtime especificas.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR, prediciendo centros y atributos (dimensiones, orientacion, velocidad).
- Percepcion para asistencia a la conduccion: deteccion de vehiculos, peatones y otros agentes del entorno viario.
- Ejecucion en NPU de Qualcomm con los runtimes ONNX, QNN_DLC y TFLITE.
- Exportacion con configuraciones personalizadas (pesos ajustados, formas de entrada propias) mediante la libreria ai-hub-models.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, vision 2D general, audio ni modo de razonamiento.

## Casos de uso

- Percepcion LiDAR en vehiculos y ADAS: el modelo procesa la nube de puntos y devuelve cajas 3D con centro, dimensiones y orientacion, adecuado para modulos de fusion y planificacion en sistemas de asistencia a la conduccion.
- Deteccion en tiempo real en plataformas de automocion: con QNN_DLC sobre NPU se obtienen latencias de 90 a 293 ms en chipsets como Snapdragon 8 Elite Extreme Gen 6 o SA8295P, lo que permite integrarlo en unidades de control de a bordo.
- Robotica movil y AGV: deteccion de obstaculos y agentes en entornos industriales o de almacen, desplegando el modelo en modulos Dragonwing (QCS8550, IQ-9075, IQ-X7181) con consumo energetico contenido.
- Prototipado en movil: los artefactos ONNX y TFLITE permiten validar el pipeline de percepcion en telefonos Snapdragon 8 Gen 1, 8 Gen 3 o 8 Elite antes de portar a hardware de automocion.
- Investigacion en percepcion 3D: la licencia MIT y la posibilidad de reexportar con pesos propios facilitan experimentar con variantes PointPillars y comparar latencias entre chipsets.
- Evaluacion comparativa de runtimes: el repositorio publica metricas de tiempo de inferencia y memoria pico para ONNX, QNN_DLC y TFLITE, util para decidir el runtime en funcion del presupuesto de latencia y memoria (por ejemplo, QNN_DLC reduce la memoria pico a 0-598 MB frente a 994-1863 MB de ONNX/TFLITE).
- Integracion en pipelines de percepcion embebida: el modelo puede encadenarse con modulos de seguimiento o fusion sensor tras la deteccion, dado su formato de salida estandar de cajas 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, NDS u otros) en la informacion disponible. Si se publican metricas de latencia y memoria pico por chipset y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 90,514 | 0 - 441 | NPU |
| QNN_DLC | Snapdragon X2 Elite | 119,594 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | 121,796 | 0 - 517 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 127,511 | 0 - 375 | NPU |
| QNN_DLC | Snapdragon 8 Elite For Galaxy Mobile | 149,625 | 0 - 362 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | 161,847 | 0 - 598 | NPU |
| QNN_DLC | Snapdragon X Elite | 199,296 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | 289,372 | 0 - 580 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 101,457 | 1053 - 1551 | NPU |
| ONNX | Snapdragon X2 Elite | 162,184 | 1062 - 1062 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 164,922 | 1056 - 1538 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy Mobile | 196,166 | 1056 - 1531 | NPU |
| ONNX | Snapdragon 8 Gen 3 Mobile | 240,951 | 1056 - 1835 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 434,187 | 1052 - 1817 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 870,645 | 1852 - 1863 | CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU dedicada; el modelo esta pensado para NPU integrada. La memoria pico medida oscila entre 0 y 598 MB con QNN_DLC, entre 994 y 1835 MB con ONNX, y entre 1851 y 1863 MB con TFLITE.
- GPU recomendadas: no disponible; el modelo se ha optimizado y medido exclusivamente sobre NPU de Qualcomm.
- Cabe en consumer GPU: no disponible; no se han publicado metricas para GPU de consumo.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Runtime (QAIRT 2.51) con QNN_DLC, y TFLITE. La exportacion personalizada se realiza con la libreria ai-hub-models.
- Latencia y throughput estimados: latencias de 90,5 a 293,5 ms con QNN_DLC y de 101,5 a 434,2 ms con ONNX en los chipsets medidos; TFLITE sobre CPU alcanza 870,6 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CenterPoint (este repositorio, variante PointPillars) | 21,8 M | 5x20x5, 5x4, 5 | MIT | ONNX, QNN_DLC, TFLITE en Hugging Face |
| CenterPoint original (referencia academica) | no disponible | no disponible | no disponible | no disponible |
| PointPillars | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de precision para establecer una comparativa cuantitativa con alternativas. Cualquier comparacion deberia hacerse sobre el mismo conjunto de evaluacion LiDAR y con las mismas metricas (mAP/NDS), datos que no se incluyen en este repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Su uso esta limitado a percepcion 3D.
- No se han publicado metricas de precision (mAP, NDS) en la informacion disponible; no es posible validar la calidad de deteccion solo con los datos del repositorio.
- El checkpoint empaquetado es una variante PointPillars, no la configuracion completa de CenterPoint; el rendimiento puede diferir de la publicacion original.
- Dependencia de hardware Qualcomm: las metricas y la optimizacion estan ligadas a NPU Snapdragon y Dragonwing; el rendimiento en otras plataformas no esta documentado.
- Solo se distribuyen artefactos en precision float; no hay variantes cuantizadas publicadas en este repositorio.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros y de los runtimes (QAIRT, ONNX Runtime) que se utilicen en produccion.
- Riesgo de fallo en condiciones de LiDAR degradado (lluvia, nieve, baja reflectividad) no documentado en la informacion disponible; debe validarse en el dominio de despliegue.
- No se especifican sesgos conocidos ni limitaciones idiomaticas porque el modelo no procesa lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/CenterPoint
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/centerpoint
- Libreria Qualcomm AI Hub Models (CenterPoint): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/centerpoint
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.68.0/centerpoint-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.68.0/centerpoint-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.68.0/centerpoint-tflite-float.zip
