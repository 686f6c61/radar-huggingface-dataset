# qualcomm/CenterPoint

## Resumen

CenterPoint es un modelo de deteccion de objetos 3D sobre nubes de puntos LiDAR que funciona prediciendo el centro de cada objeto y regresando despues sus atributos (dimensiones, orientacion y velocidad). Lo publica Qualcomm dentro de su ecosistema Qualcomm AI Hub Models, con el objetivo de ofrecer inferencia en tiempo real sobre dispositivos con aceleradores NPU de Qualcomm, no de ser un modelo de proposito general. El checkpoint incluido es PointPillars, con 21,8 millones de parametros y un tamano de pesos de 83,3 MB.

El repositorio de Hugging Face no contiene pesos en formato safetensors ni GGUF, sino exportaciones ya compiladas para tres runtimes: ONNX en precision float, QNN_DLC en precision float y TFLite en precision float, todas ellas universales y con SDK indicados en la model card. Se trata, por tanto, de un artefacto de despliegue para Android y plataformas Snapdragon, Dragonwing y SA8295P, no de un modelo entrenable desde el propio repositorio.

Su relevancia ahora radica en que permite ejecutar deteccion 3D LiDAR en el propio dispositivo con latencias que van de 90 ms a 434 ms segun chipset y runtime, lo que abre la puerta a sistemas de asistencia a la conduccion sin depender de la nube. El repo ocupa 1,1 GB y acumula 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos 3D sobre LiDAR basada en PointPillars (checkpoint PointPillars), exportada a ONNX, QNN_DLC y TFLite |
| Parametros totales | 21,8 millones (21.8M segun la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una nube de puntos con resolucion 5x20x5, 5x4 y 5) |
| Tipos de cuantizacion | No disponible; las exportaciones publicadas son en precision float (ONNX float, QNN_DLC float, TFLITE float) |
| Idiomas soportados | No disponible (modelo de vision 3D, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC y TFLite; el repositorio se etiqueta como libreria pytorch |

## Arquitectura y entrenamiento

CenterPoint es un detector de objetos 3D para nubes de puntos LiDAR que predice el centro de cada objeto y regresa a continuacion sus atributos. En este repositorio concreto, el checkpoint empleado es PointPillars, un enfoque que convierte la nube de puntos en columnas (pillars) y las procesa con una red de tipo transformer y convolucional para producir mapas de calor de centro y regresiones de caja. La model card no detalla la composicion interna de capas ni si se empleo atencion lineal o decodificacion especulativa, por lo que esos extremos quedan como no disponibles.

La model card no aporta informacion sobre el dataset de entrenamiento, el numero de tokens o muestras, ni sobre si hubo etapas de RLHF o DPO (no aplicables a un detector). Lo que si documenta es el proceso posterior de compilacion y perfilado mediante Qualcomm AI Hub Workbench, con exportaciones a ONNX Runtime 1.30.0, QAIRT 2.51 y TFLite, y la posibilidad de reexportar con pesos propios, formas de entrada personalizadas y configuraciones de dispositivo mediante la libreria Qualcomm AI Hub Models. El pipeline declarado en Hugging Face es `other` y el tipo de caso de uso es `driver_assistance`.

## Capacidades

- Deteccion de objetos 3D sobre nubes de puntos LiDAR: prediccion de centros y regresion de atributos de caja (dimensiones, orientacion, velocidad), segun describe la model card.
- Orientado a asistencia a la conduccion y conduccion autonoma, con enfasis declarado en precision y rendimiento en tiempo real.
- Inferencia en dispositivo sobre NPU de Qualcomm (y en CPU cuando se usa el runtime TFLite), con metricas de tiempo de inferencia y memoria pico publicadas por chipset.
- Soporte de tres runtimes de despliegue: ONNX, QNN_DLC y TFLite.
- Posibilidad de reexportar el modelo con pesos personalizados (por ejemplo, checkpoints afinados) y formas de entrada propias.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, multilingues ni vision 2D convencional: su unica modalidad es LiDAR 3D.

## Casos de uso

- Asistencia a la conduccion en vehiculo: el detector procesa la nube LiDAR y devuelve cajas 3D con centro, dimensiones y velocidad, lo que permite alimentar modulos de percepcion de ADAS en tiempo real. Con 90,5 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile (QNN_DLC) entra en presupuestos de cuadro compatibles con sistemas embarcados.
- Percepcion en robots moviles y AMR: un robot con SoC QCS8550 o QCS8450 puede ejecutar CenterPoint en la NPU a 214 ms (QNN_DLC) para localizar obstaculos y personas en el entorno, reduciendo la dependencia de un servidor externo.
- Sistemas de vision 3D en vehiculos industriales y maquinaria: el chip SA8295P, pensado para automocion, ejecuta el modelo en 293,5 ms con QNN_DLC y 344 MB de pico de memoria, un presupuesto adecuado para cabinas y plataformas de obra.
- Validacion y prototipado rapido en Android: la exportacion TFLite float corre en CPU (por ejemplo, 870,6 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile), lo que sirve para probar la integracion y el postprocesado sin depender de la NPU.
- Fine-tuning y despliegue personalizado: usando la libreria Qualcomm AI Hub Models se pueden exportar checkpoints propios afinados con datos de un dominio concreto (por ejemplo, almacenes o mineria) manteniendo el formato de entrada 5x20x5, 5x4 y 5.
- Auditoria de rendimiento en parque de dispositivos: la tabla de rendimiento por chipset permite decidir que dispositivos soportan el modelo con la latencia objetivo antes de desplegar en produccion, usando el Workbench para perfilar en dispositivos alojados.
- Investigacion en percepcion 3D: al ser un artefacto MIT con exportaciones ONNX, se puede emplear como linea base reproducible para comparar tecnicas de deteccion 3D en plataformas de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, NDS, etc.) en la informacion disponible. La model card si publica metricas de rendimiento de inferencia por runtime, chipset y unidad de computo:

| Runtime | Precision | Chipset | Tiempo de inferencia | Memoria pico | Unidad |
|---|---|---|---|---|---|
| QNN_DLC | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 90,514 ms | 0 - 441 MB | NPU |
| QNN_DLC | float | Snapdragon X2 Elite | 119,594 ms | 0 - 0 MB | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 6 Mobile | 121,796 ms | 0 - 517 MB | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 127,511 ms | 0 - 375 MB | NPU |
| QNN_DLC | float | Snapdragon 8 Elite For Galaxy Mobile | 149,625 ms | 0 - 362 MB | NPU |
| QNN_DLC | float | Snapdragon X Elite | 199,296 ms | 0 - 0 MB | NPU |
| QNN_DLC | float | Dragonwing QCS8550 (proxy) | 214,074 ms | 0 - 2 MB | NPU |
| QNN_DLC | float | Dragonwing IQ-9075 | 270,348 ms | 2 - 9 MB | NPU |
| QNN_DLC | float | Dragonwing IQ-8275 | 277,601 ms | 0 - 8 MB | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 1 Mobile / QCS8450 | 289,372 ms | 0 - 580 MB | NPU |
| QNN_DLC | float | Qualcomm SA8295P | 293,484 ms | 1 - 344 MB | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 101,457 ms | 1053 - 1551 MB | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 164,922 ms | 1056 - 1538 MB | NPU |
| ONNX | float | Snapdragon X2 Elite | 162,184 ms | 1062 - 1062 MB | NPU |
| ONNX | float | Snapdragon X Elite | 266,584 ms | 1060 - 1060 MB | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile / QCS8450 | 434,187 ms | 1052 - 1817 MB | NPU |
| TFLITE | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 870,645 ms | 1852 - 1863 MB | CPU |
| TFLITE | float | Snapdragon 8 Elite For Galaxy Mobile | 2647,025 ms | 1851 - 1860 MB | CPU |
| TFLITE | float | Snapdragon 8 Gen 1 Mobile | 5091,854 ms | 1837 - 1847 MB | CPU |
| TFLITE | float | Dragonwing IQ-8275 | 6091,184 ms | 1855 - 1877 MB | CPU |

## Requisitos de hardware

- No se trata de un modelo de lenguaje: el presupuesto de memoria es el de un detector 3D. El tamano de pesos es de 83,3 MB en float, muy por debajo de los 21,8 millones de parametros que implicaria un transformer grande.
- Memoria pico observada en dispositivo: entre 362 y 580 MB con QNN_DLC, entre 994 y 1817 MB con ONNX y entre 1837 y 1877 MB con TFLite, segun el chipset.
- Chipsets objetivo y validados: Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon 8 Gen 1, QCS8450, QCS8550, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750 y SA8295P.
- No cabe en GPU consumer por la via oficial: las exportaciones estan compiladas para NPU de Qualcomm y CPU con TFLite. El ONNX float se podria ejecutar potencialmente en una GPU de escritorio con ONNX Runtime, pero no hay metricas publicadas para ese escenario.
- Opciones de despliegue: Qualcomm AI Hub Workbench, libreria Qualcomm AI Hub Models v0.70.0, ONNX Runtime 1.30.0 y QAIRT 2.51. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables a un detector 3D.
- Latencia y throughput: el mejor tiempo publicado es 90,514 ms (QNN_DLC en Snapdragon 8 Elite Extreme Gen 6 Mobile), equivalente a unas 11 inferencias por segundo; el peor es 6091,184 ms en TFLite sobre Dragonwing IQ-8275. Al ser una inferencia por cuadro, el throughput va ligado a la latencia.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores 3D LiDAR (por ejemplo, variantes de CenterPoint, PointPillars o BEVFusion). La siguiente tabla recoge los datos objetivos del propio artefacto frente a lo que la model card permite afirmar:

| Modelo | Parametros | Entrada | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterPoint (este repo, checkpoint PointPillars) | 21,8 M | Nube LiDAR con forma 5x20x5, 5x4 y 5 | No aplica | MIT | ONNX, QNN_DLC y TFLite en Hugging Face y Qualcomm AI Hub |
| CenterPoint en version generica de Qualcomm AI Hub | No disponible | No disponible | No disponible | MIT (segun este repo) | https://aihub.qualcomm.com/models/centerpoint |
| Otros detectores 3D LiDAR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de vision 3D especifico: no puede usarse para generacion de texto, codigo ni tareas linguisticas. Cualquier expectativa de comportamiento de LLM es incorrecta.
- La model card no publica metricas de precision (mAP/NDS) ni detalle del dataset de entrenamiento, por lo que el rendimiento de deteccion debe validarse de forma independiente antes de usarlo en produccion.
- La forma de entrada declarada (5x20x5, 5x4 y 5) esta asociada al checkpoint PointPillars y a las exportaciones precompiladas; cambiar la resolucion exige reexportar con la libreria Qualcomm AI Hub Models.
- Las metricas de rendimiento son propias de los runtimes y chipsets listados; extrapolarlas a otros chips o a una GPU de escritorio no esta respaldado por datos.
- El runtime TFLite en CPU es unas 30 veces mas lento que QNN_DLC en NPU en los extremos publicados (5091,854 ms frente a 90,514 ms), lo que lo descarta para aplicaciones en tiempo real.
- No hay informacion sobre sesgos del dataset, condiciones ambientales cubiertas (lluvia, niebla, noche) ni cobertura geografica de entrenamiento.
- La licencia MIT es permisiva para uso comercial, pero al derivarse del ecosistema Qualcomm AI Hub conviene revisar las condiciones de uso de los SDK QAIRT y ONNX Runtime en el producto final.
- Existe un riesgo evidente de alucinacion en el sentido de detecciones falsas o cajas mal regresadas en escenarios fuera de distribucion (objetos no vistos, densidad de puntos atipica), agravado por la ausencia de umbrales de confianza documentados.
- El repo es muy reciente y practicamente sin traccion (0 descargas, 1 like), por lo que hay poca evidencia de uso real y de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/CenterPoint
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/centerpoint
- Libreria Qualcomm AI Hub Models (CenterPoint): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/centerpoint
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.70.0/centerpoint-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.70.0/centerpoint-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/releases/v0.70.0/centerpoint-tflite-float.zip
- Imagen de demostracion: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/centerpoint/web-assets/model_demo.png
- Web de Qualcomm: https://www.qualcomm.com/
- Centro de software de Qualcomm: https://softwarecenter.qualcomm.com/
- Articulo de Wikipedia sobre Qualcomm: https://en.wikipedia.org/wiki/Qualcomm
