# nxp/fastestdet-imx

## Resumen

FastestDet Person Detection (persondetect) es un detector de objetos ancorless de muy bajo coste computacional, desarrollado originalmente por xuehao.ma (dog-qiuqiu) y adaptado, cuantizado y empaquetado por NXP para su despliegue en microcontroladores de la familia i.MX RT y MCX. El modelo parte de un backbone ShuffleNetV2 y una cabeza de deteccion totalmente convolucional, y ha sido reentrenado especificamente para la clase persona sobre el conjunto de datos PASCAL-VOC. Su relevancia actual reside en que demuestra que la deteccion de personas en tiempo real es viable en hardware embebido sin acelerador grafico dedicado, usando unicamente CPU Cortex-M o las NPU Neutron integradas en los SoC de NXP.

El artefacto distribuido no es un fichero de pesos convencional, sino cabeceras C con arrays de bytes que se compilan directamente en el firmware de TensorFlow Lite Micro. Esto responde a una restriccion practica de los MCU objetivo, que carecen de sistema de ficheros para cargar un `.tflite` en tiempo de ejecucion. Se ofrecen dos resoluciones de entrada, 160x128 y 220x220, con un modelo base por resolucion, y variantes compiladas para las NPU Neutron-16 (MCX-N947) y Neutron-64 (i.MX RT700), ademas de la version que corre en la CPU Cortex-M7 del i.MX RT1170.

Con apenas 152,9K parametros y un peso int8 de entre 309 KB y 461 KB, el modelo ocupa un nicho muy concreto: vision por computador de bajo consumo en el borde, donde el presupuesto de memoria y energia es el factor limitante y no la precision absoluta. La licencia BSD-3-Clause facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastestDet: backbone ShuffleNetV2 + cabeza de deteccion totalmente convolucional, ancorless |
| Parametros totales | 152,9K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | int8 post-training (entrada int8, salida int8) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | cabeceras C con arrays de bytes (generadas con `xxd -i`) para TensorFlow Lite Micro; modelos base `.tflite` en `assets/quantized_tflite_model_mcu/` |
| Resoluciones de entrada | 160x128 y 220x220 (RGB, int8) |
| Forma de salida | tensor de rejilla (GRID_H, GRID_W, 6): score, x, y, w, h, clase. 160x128 -> (8, 10, 6); 220x220 -> (14, 14, 6) |
| Tamano del fichero int8 | 461 KB (160x128), 309 KB (220x220) |
| FLOPs | no disponible |
| Hardware objetivo | i.MX RT1170 (Cortex-M7), i.MX RT700 (Neutron-64), MCX-N947 (Neutron-16) |
| Runtime | TensorFlow Lite Micro a traves de eIQ Media Processing Pipeline (MPP) |
| Versiones de SDK | MCUXpresso SDK 26.09.00; eIQ Neutron SDK 3.2.2 y 3.2.3 |

## Arquitectura y entrenamiento

FastestDet es un detector ancorless de una sola etapa disenado para minimizar el coste computacional. El backbone es ShuffleNetV2, una red convolucional ligera que emplea convoluciones separables en profundidad y operaciones de channel shuffle para reducir el numero de operaciones manteniendo una capacidad de representacion razonable. Sobre ese backbone se monta una cabeza de deteccion totalmente convolucional que produce un tensor de rejilla; cada celda de la rejilla codifica una puntuacion de objectness, las coordenadas del cuadro delimitador (x, y, w, h) y la puntuacion de clase. El modelo es ancorless, lo que elimina la necesidad de definir cajas de referencia y simplifica el post-procesado.

El entrenamiento original de FastestDet fue realizado por xuehao.ma; NXP lo reentreno para la deteccion exclusiva de personas sobre la clase person de PASCAL-VOC. Posteriormente se aplico cuantizacion post-training a int8, tanto en entrada como en salida, y se generaron dos modelos base, uno por resolucion de entrada. Para el despliegue en MCU, los modelos se compilaron con el compilador eIQ Neutron para los objetivos `mcxn94x` (NPU Neutron-16, solo 160x128) e `imxrt700` (NPU Neutron-64, ambas resoluciones); para el i.MX RT1170 no hay compilacion NPU y el modelo int8 se ejecuta tal cual sobre la CPU Cortex-M7. El post-procesado, que incluye la decodificacion de la rejilla y la supresion de no maximos (NMS), se realiza fuera del grafo del modelo, en el codigo de la aplicacion (ver `dperson.py`). No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de refuerzo como RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Deteccion de personas en imagenes RGB: el modelo localiza y clasifica personas en una unica pasada, devolviendo cuadros delimitadores con puntuacion de confianza.
- Deteccion ancorless: no requiere cajas de referencia predefinidas, lo que simplifica la integracion y el post-procesado.
- Inferencia cuantizada int8: entrada y salida en int8, optimizada para microcontroladores sin unidad de coma flotante potente.
- Dos resoluciones de entrada: 160x128 (baja latencia, menor consumo) y 220x220 (mayor detalle espacial).
- Aceleracion por NPU: variantes compiladas para las NPU Neutron-16 (MCX-N947) y Neutron-64 (i.MX RT700).
- Ejecucion en CPU Cortex-M7: variante para i.MX RT1170 sin NPU.
- Post-procesado externo: decodificacion de rejilla y NMS implementados en la aplicacion, con umbrales configurables (`PERSONDETECT_NMS_THRESHOLD`, `PERSONDETECT_SCORE_THRESHOLD`).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de presencia en camaras de vigilancia de bajo consumo: el modelo puede ejecutarse en un MCU alimentado por bateria para detectar personas en el campo de vision y activar una alarma o un wake-up de un sistema mayor, gracias a su peso int8 de 309-461 KB y a su ejecucion en Cortex-M7 o NPU Neutron.
- Conteo de personas en interiores: integrado en el ejemplo `camera_persondetect_view` de eIQ MPP, permite contar ocupantes en una sala o pasillo con una camara de bajo coste, sin necesidad de un SoC de aplicacion.
- Automatizacion del hogar: deteccion de presencia humana para encender o apagar luces, climatizacion o sistemas de seguridad, ejecutandose localmente en el MCU del dispositivo y evitando enviar video a la nube.
- Wearables y dispositivos portatiles: la variante de 160x128 y 309 KB es adecuada para dispositivos con memoria muy limitada que necesitan saber si hay una persona delante, como gafas inteligentes o camaras corporales.
- Robotica de bajo coste: deteccion de personas para navegacion segura o interaccion basica en robots moviles equipados con MCU, donde el presupuesto de computo impide usar detectores basados en GPU.
- Control de acceso y aforo: deteccion de personas en puertas o tornos para validar presencia humana antes de permitir el paso o registrar el aforo, con inferencia local y sin dependencia de conectividad.
- Trigger de sistemas de vision mayores: usar el detector como etapa de bajo consumo que, al detectar una persona, despierte un SoC de aplicacion o una NPU de mayor capacidad para tareas mas complejas como reconocimiento facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, recall, precision) ni de latencia o throughput para las distintas plataformas, y no se han inventado cifras.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores sin memoria grafica dedicada. El modelo int8 ocupa 461 KB (160x128) o 309 KB (220x220) en flash, mas la memoria de trabajo para activaciones y el tensor de salida.
- GPU recomendadas: no aplica; no se requiere GPU.
- Hardware objetivo: i.MX RT1170 (CPU Cortex-M7, sin NPU), i.MX RT700 (NPU Neutron-64, ambas resoluciones), MCX-N947 (NPU Neutron-16, solo 160x128).
- Compatibilidad con GPU de consumo: no aplica; el modelo esta disenado para MCU, no para GPU de escritorio.
- Opciones de despliegue: TensorFlow Lite Micro a traves de eIQ Media Processing Pipeline (MPP) de NXP; los modelos base `.tflite` pueden ejecutarse en host x86 con el ejemplo `example.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Versiones de SDK requeridas: MCUXpresso SDK 26.09.00; eIQ Neutron SDK 3.2.2 y 3.2.3 para las variantes con NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| nxp/fastestdet-imx (este modelo) | 152,9K | 160x128, 220x220 | int8 | BSD-3-Clause | MCU i.MX RT1170, RT700, MCX-N947 |
| FastestDet original (dog-qiuqiu) | no disponible | no disponible | no disponible (modelo base) | BSD-3-Clause | GPU/CPU de escritorio |
| MobileNet-SSD (referencia generica) | no disponible | 300x300 tipico | no disponible | varía segun implementacion | CPU/GPU/MCU |
| YOLOv5n (referencia generica) | no disponible | 640x640 tipico | no disponible | GPL-3.0 (variantes) | GPU/CPU |

La comparativa se limita a referencias genericas de la categoria de detectores ligeros; no se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa. La diferencia principal de este modelo frente a los detectores de escritorio es su orientacion a MCU, con un peso int8 inferior a 0,5 MB y ejecucion en NPU Neutron o Cortex-M7.

## Limitaciones y advertencias

- El modelo detecta exclusivamente la clase persona; no reconoce otras categorias de objetos.
- Entrenado sobre PASCAL-VOC, un dataset con sesgos demograficos, de iluminacion y de composicion escenica; el rendimiento puede degradarse en dominios muy distintos (vision nocturna, camaras termicas, angulos extremos).
- Riesgo de falsos positivos y falsos negativos inherente a un detector de muy baja capacidad; los umbrales de NMS y de puntuacion deben ajustarse por aplicacion.
- Resolucion de entrada muy baja (160x128 o 220x220), lo que limita la deteccion de personas pequenas o lejanas.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de exencion de responsabilidad; debe verificarse el cumplimiento al redistribuir el firmware.
- El post-procesado (decodificacion de rejilla y NMS) no forma parte del grafo del modelo y debe implementarse correctamente en la aplicacion; errores en esta etapa degradan la precision.
- Dependencia de las versiones concretas de SDK (MCUXpresso SDK 26.09.00, eIQ Neutron SDK 3.2.2/3.2.3) para las variantes compiladas; otras versiones pueden requerir recompilacion.
- No se han publicado metricas de precision ni de latencia, por lo que la evaluacion en produccion debe realizarse empiricamente sobre el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/fastestdet-imx
- Repositorio original de FastestDet: https://github.com/dog-qiuqiu/FastestDet
- Paper de ShuffleNetV2: https://arxiv.org/abs/1807.11164
- Documentacion de TensorFlow Lite Micro: https://www.tensorflow.org/lite/microcontrollers
- Guia de usuario de eIQ Media Processing Pipeline: https://mcuxpresso.nxp.com/mcuxsdk/latest/html/middleware/eiq/mpp/docs/eIQ_Media_Processing_Pipeline_Users_Guide.html
- Ejemplo `camera_persondetect_view`: https://mcuxpresso.nxp.com/mcuxsdk/latest/html/examples/eiq_examples/mpp/camera_persondetect_view/readme.html
- Assets para i.MX RT1170: https://huggingface.co/nxp/fastestdet-imx/tree/main/assets/rt1170
