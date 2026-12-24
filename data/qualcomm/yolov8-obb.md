# qualcomm/YOLOv8-OBB

## Resumen

YOLOv8-OBB es una variante de Ultralytics YOLOv8 especializada en deteccion de objetos con cajas delimitadoras orientadas (Oriented Bounding Boxes, OBB), es decir, cajas rotadas que se ajustan a objetos que no estan alineados con los ejes de la imagen. Esta pensada para escenarios como imagen aerea o satelital, deteccion de texto inclinado y barcos o vehiculos con orientacion arbitraria, donde una caja axis-aligned desaprovecha mucha informacion de localizacion.

Qualcomm distribuye esta ficha en su Hugging Face como artefacto optimizado para dispositivos Qualcomm (Snapdragon y Dragonwing), compilado, perfilado y evaluado mediante Qualcomm AI Hub Workbench. El checkpoint de referencia es YOLOv8-N-OBB (variante nano), con resolucion de entrada de 640x640 y un tamano en float de 12,1 MB, que baja a unos 3,5 MB en cuantizaciones w8a16, w8a8 y w8a8_mixed_int16.

Su relevancia practica reside en que ofrece un detector de objetos orientados en tiempo real ejecutado sobre NPU de Qualcomm: los tiempos de inferencia van de 0,65 ms a 27,7 ms segun chipset y precision, con picos de memoria desde 1 MB hasta unos 202 MB. Es un modelo de vision por computador, no un LLM: la ficha cubre su arquitectura detectora y sus metricas de despliegue en el borde, no capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-OBB (detector convolucional de una etapa con cabeza de cajas orientadas), implementacion de Ultralytics |
| Parametros totales | no disponible (checkpoint YOLOv8-N-OBB; tamano float 12,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada 640x640 |
| Tipos de cuantizacion | float, w8a16, w8a8, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de vision; las clases detectadas dependen del dataset de entrenamiento) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (libreria pytorch) y exportacion a ONNX para runtime optimizado en dispositivos Qualcomm; los assets pre-exportados no se distribuyen por restricciones de licencia |

## Arquitectura y entrenamiento

YOLOv8-OBB es un detector de una etapa basado en la familia YOLOv8 de Ultralytics. La cabeza de deteccion se adapta a cajas orientadas: en lugar de predecir solo centro, ancho y alto, incorpora un angulo de rotacion junto con la clase del objeto, de modo que cada deteccion se representa como un poligono rotado. El backbone y el cuello siguen el diseno estandar de YOLOv8 con modulos convolucionales y conexiones multi-escala; la resolucion de entrada configurada en esta ficha es 640x640.

El checkpoint de referencia es la variante nano (YOLOv8-N-OBB), orientada a dispositivos de bajo consumo. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un detector). La innovacion practica de esta publicacion es de despliegue: exportacion a ONNX y compilacion para NPU de Qualcomm con distintas precisiones (w8a8, w8a16, w8a8_mixed_int16), permitiendo al usuario recompilar con pesos finos propios, formas de entrada personalizadas y configuracion de dispositivo y runtime.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) y clasificacion por clase en una sola pasada.
- Localizacion de objetos no alineados con los ejes: imagen aerea/satelital, texto inclinado, embarcaciones, vehiculos con orientacion arbitraria.
- Inferencia en tiempo real en NPU de Qualcomm, con tiempos por debajo de 5 ms en varios chipsets en precision w8a8.
- Exportacion configurable a ONNX y a formatos compilados para el hardware objetivo.
- Entrenamiento o ajuste fino permitido por el usuario para incorporar pesos propios (la ficha enlaza al repositorio de AI Hub Models).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Analisis de imagen aerea y satelital: detectar barcos, aviones, edificios o parcelas con orientacion; la cabeza OBB evita cajas axis-aligned que se solapan entre objetos cercanos.
- Deteccion de texto inclinado en documentos: localizar lineas o bloques de texto rotados antes de pasar a OCR, mejorando la precision en lectoras de documentos escaneados.
- Inspeccion industrial en el borde: ejecutar el detector en una camara con NPU Qualcomm para localizar piezas orientadas en cinta transportadora a 0,65-1,85 ms por inferencia (w8a8), suficiente para tiempo real de alta frecuencia.
- Logistica y conteo en almacen: detectar vehiculos, palets o contenedores en vistas elevadas con orientacion variable desde un dispositivo empotrado.
- Agricultura de precision con drones: identificar cultivos, maquinaria o parcelas en imagenes aereas con cajas rotadas para estimar superficies y orientacion.
- Sistemas de aforo y trafico en entornos moviles: integracion en Android o IoT (etiquetas bu_iot, android) para detectar vehiculos u objetos con orientacion en camaras fijas o moviles.
- Recompilacion y ajuste fino en pipeline propio: usando la libreria AI Hub Models, exportar pesos propios del dataset de dominio y perfilado en dispositivo Qualcomm antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (mAP sobre DOTA u otros datasets) en la informacion disponible. Lo que si se publica es la tabla de rendimiento de inferencia por chipset, runtime y precision. Extracto representativo:

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 0,65 | 5-60 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 1,219 | 2-78 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | w8a8 | no disponible en extracto | no disponible | NPU |
| Snapdragon X2 Elite | w8a8 | 0,683 | 1-1 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 1,846 | 1-80 | NPU |
| Dragonwing IQ-8275 | w8a8 | 1,457 | 1-6 | NPU |
| Dragonwing QCS6490 | w8a8 | 4,851 | 5-9 | NPU |
| Dragonwing Q-6690 | w8a8 | 9,097 (parcial) | no disponible | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 3,233 | 0-172 | NPU |
| Snapdragon X2 Elite | float | 3,438 | 5-5 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 10,457 | 5-202 | NPU |
| Dragonwing QCS6490 | w8a16 | 19,632 | 5-10 | NPU |

Los datos corresponden a runtime ONNX en NPU, tal como reporta Qualcomm AI Hub Workbench; la precision mayor (w8a8) reduce los tiempos de forma notable frente a float, a cambio de una perdida de precision en detecciones que no se documenta en la ficha.

## Requisitos de hardware

- Tamano de modelo: 12,1 MB en float; 3,55 MB (w8a16), 3,53 MB (w8a8) y 3,62 MB (w8a8_mixed_int16), por lo que cabe en practicamente cualquier SoC o GPU consumer.
- Despliegue objetivo en NPU de Qualcomm: Snapdragon 8 Gen 1, 7 Gen 4, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750.
- Memoria pico medida: desde 1 MB (w8a8 en Snapdragon X2 Elite) hasta 202 MB (float en Snapdragon 8 Gen 1 Mobile).
- Latencia: 0,65-27,713 ms segun chipset y precision; en chipsets moviles de gama alta, por debajo de 5 ms en w8a8 y w8a16.
- Ejecucion en GPU consumer: no disponible en la informacion; el fichero no reporta perfiles para CUDA, aunque un checkpoint de 12 MB en float es trivial para cualquier GPU con PyTorch u ONNX Runtime.
- Opciones de despliegue: Qualcomm AI Hub Models para compilar y exportar, ONNX Runtime, y PyTorch para inferencia local; herramientas como vLLM, llama.cpp o Ollama no aplican por ser un modelo de vision.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8-OBB (Qualcomm, YOLOv8-N-OBB) | Detector OBB | 12,1 MB float / 3,5 MB int8 | 640x640 | AGPL-3.0 | Hugging Face, AI Hub Models; exportacion propia requerida |
| Ultralytics YOLOv8-OBB | Detector OBB | Variantes N/S/M/L/X | configurable | AGPL-3.0 | Repositorio Ultralytics |
| YOLOv8 estandar (axis-aligned) | Detector | similar | configurable | AGPL-3.0 | ampliamente disponible |
| Rotated Faster R-CNN / OBB basados en deteccion en dos etapas | Detector OBB | mayor | configurable | segun implementacion | no disponible en la informacion |

La diferencia principal frente a la implementacion original de Ultralytics es el empaquetado y optimizacion para NPU de Qualcomm, no la arquitectura de deteccion. Los datos de rendimiento de otros modelos no estan disponibles en la informacion, por lo que no se ofrece comparativa numerica.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial permitido, pero implica obligaciones de licencia copyleft si se distribuye o se ofrece como servicio en red; revisar con cuidado antes de integrar en producto cerrado.
- Por restricciones de licencia, Qualcomm no distribuye los assets pre-exportados: el usuario debe compilar y exportar el modelo por su cuenta con AI Hub Models.
- No se publican metricas de precision (mAP, recall) en la ficha; los numeros de rendimiento son de latencia y memoria, no de calidad de deteccion.
- El modelo es de vision y no dispone de capacidades linguisticas, agentes ni tool calling; no aplica la evaluacion tipica de LLM.
- La cuantizacion int8 (w8a8) reduce latencia pero puede degradar la precision de cajas y clases; no se cuantifica esa perdida en la informacion.
- Las clases detectables y el dominio estan limitados al dataset con el que se entrenan los pesos, no documentado en la ficha de Qualcomm.
- El modelo asume resolucion de entrada 640x640; cambios de forma requieren reexportacion.
- Riesgo de falsos positivos en imagenes aereas con objetos pequenos o muy superpuestos; no se reportan analisis de error.
- Sesgos desconocidos en los datos de entrenamiento originales de Ultralytics; no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/YOLOv8-OBB
- Implementacion original YOLOv8-OBB de Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/obb
- Libreria Qualcomm AI Hub Models (modelo yolov8_obb, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolov8_obb
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
