# qualcomm/PPE-Detection

## Resumen

PPE-Detection es un modelo de detección de objetos desarrollado por Qualcomm para identificar en tiempo real si una persona lleva puesto equipo de protección individual (EPI) en una imagen. La arquitectura fue disenada internamente por Qualcomm (denominada internamente "gear_guard_net") y entrenada sobre un dataset propietario, aunque el modelo puede aplicarse a imagenes genericas. El repositorio publicado en Hugging Face contiene los pesos pre-exportados y optimizados para ejecutarse en dispositivos con aceleracion NPU de Qualcomm.

Se trata de un modelo muy compacto, con solo 6,19 millones de parametros y un tamano en coma flotante de 23,6 MB, disenado para inferencia en tiempo real en el borde (edge). Trabaja sobre entradas de 320x192 pixeles y produce detecciones sobre 2 clases de salida. Su relevancia actual radica en que permite desplegar vigilancia de seguridad laboral en moviles, camaras inteligentes y plataformas IoT sin depender de la nube, con latencias inferiores al milisegundo en las NPU de ultima generacion de Qualcomm.

El modelo se distribuye bajo licencia BSD-3-Clause y esta integrado en el ecosistema Qualcomm AI Hub Models, lo que facilita su compilacion y perfilado para distintos chipsets mediante el workbench de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion de objetos (arquitectura propietaria de Qualcomm, "gear_guard_net"); topologia interna no disponible |
| Parametros totales | 6,19 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (float, w8a16, w8a8) |
| Resolucion de entrada | 320x192 |
| Clases de salida | 2 |
| Tamano del modelo (float) | 23,6 MB |
| Tamano del modelo (w8a16) | 6,65 MB |
| Tamano del modelo (w8a8) | 6,23 MB |
| Latencia | tiempo real (sub-milisegundo en NPU de gama alta) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura fue desarrollada por Qualcomm y que el modelo fue entrenado por la propia compania sobre un dataset propietario. No se especifican detalles sobre el tipo de backbone (CNN, transformer de vision o hibrido), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal, al tratarse de un modelo de vision y no de lenguaje.

La informacion disponible se limita a los datos de despliegue: entrada de 320x192 pixeles, 2 clases de salida y 6,19 M de parametros. El modelo se distribuye ya exportado a formatos ONNX, QNN_DLC y TFLITE en precisiones float, w8a16 y w8a8, lo que sugiere un diseno orientado a cuantizacion para NPU. El pipeline de compilacion, perfilado y evaluacion se realiza mediante Qualcomm AI Hub Workbench (QAIRT 2.51 y ONNX Runtime 1.30.0 en las versiones documentadas).

## Capacidades

- Deteccion de objetos en tiempo real sobre imagenes de entrada de 320x192 pixeles.
- Clasificacion en 2 clases de salida (la model card no detalla cuales son; por el nombre del modelo se orienta a presencia/ausencia de EPI).
- Inferencia en el borde (edge) sobre NPU de Qualcomm con latencias sub-milisegundo en chipsets de gama alta.
- Ejecucion en formatos ONNX, QNN_DLC y TFLITE, con soporte de cuantizacion w8a16 y w8a8.
- Capacidad de reexportacion con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime mediante la libreria Qualcomm AI Hub Models.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion de seguridad laboral en obra: el modelo detecta si un trabajador lleva puesto el EPI requerido en cada fotograma capturado por una camara fija, con latencia inferior a 1 ms en NPU, lo que permite alertas en tiempo real sin enviar video a la nube.
- Control de acceso en plantas industriales: integrado en camaras inteligentes con Snapdragon, verifica el cumplimiento de EPI antes de permitir la entrada a zonas de riesgo, procesando localmente para preservar la privacidad.
- Wearables y dispositivos IoT de seguridad: gracias a su tamano de 6,23 MB en w8a8, puede desplegarse en dispositivos con recursos muy limitados y alimentarse por bateria durante jornadas completas.
- Analisis de grabaciones de videovigilancia: procesamiento por lotes de imagenes historicas para auditar el cumplimiento de normativa de seguridad y generar informes de incidentes.
- Robotica movil de inspeccion: un robot equipado con camara y SoC Qualcomm puede recorrer instalaciones y detectar en tiempo real personas sin EPI, tomando decisiones de navegacion o alerta a partir de las detecciones.
- Aplicaciones moviles de auditoria in situ: un inspector usa un telefono Android con Snapdragon para fotografiar areas de trabajo y obtener una verificacion inmediata del cumplimiento de EPI sin conexion a internet.
- Sistemas de videollamada o streaming industrial: filtrado en el propio dispositivo de fotogramas que muestran incumplimientos de EPI para su revision posterior por parte de supervisores.

## Benchmarks y rendimiento

La model card no publica metricas de precision (mAP, recall, F1) sobre el dataset de validacion. Solo se documentan metricas de latencia y memoria de inferencia por chipset y precision. Se muestran a continuacion los datos disponibles para runtime ONNX:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 0,51 | 1 - 53 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 0,553 | 0 - 54 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 0,653 | 0 - 45 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 0,681 | 0 - 57 | NPU |
| Snapdragon X2 Elite | float | 0,588 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 Mobile | float | 0,863 | 0 - 69 | NPU |
| Snapdragon X Elite | float | 1,274 | 12 - 12 | NPU |
| Dragonwing QCS8550 (Proxy) | float | 1,251 | 0 - 15 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 2,114 | 1 - 60 | NPU |
| Dragonwing IQ-8275 | float | 1,823 | 1 - 5 | NPU |
| Dragonwing IQ-9075 | float | 1,719 | 1 - 4 | NPU |
| Dragonwing IQ-X7181 | float | 1,274 | 12 - 12 | NPU |
| Dragonwing Q-8750 | float | 0,681 | 0 - 57 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 0,367 | 0 - 46 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a16 | 0,455 | 0 - 45 | NPU |
| Snapdragon X2 Elite | w8a16 | 0,395 | 1 - 1 | NPU |
| Snapdragon X Elite | w8a16 | 0,937 | 6 - 6 | NPU |
| Snapdragon 8 Gen 3 Mobile | w8a16 | 0,579 | no disponible | NPU |

No se han publicado resultados de benchmarks de precision (mAP u otras metricas de deteccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para NPU de Qualcomm. En float ocupa 23,6 MB de pesos; en w8a16, 6,65 MB; en w8a8, 6,23 MB. La memoria pico reportada oscila entre 1 MB y 69 MB segun chipset y precision.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el modelo se distribuye optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cabe en GPU consumer: no disponible como dato oficial; por tamano (menos de 25 MB en float) seria tecnicamente viable en cualquier GPU consumer, pero no se ofrecen artefactos ni metricas para ese escenario.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE, y la libreria Qualcomm AI Hub Models para compilacion y exportacion personalizada.
- Latencia y throughput: latencias de 0,367 ms (w8a16, Snapdragon 8 Elite Gen 5 For Galaxy) hasta 2,114 ms (float, Snapdragon 8 Gen 1) en los chipsets documentados. El throughput no se publica de forma explicita, pero a esas latencias equivale a mas de 470 FPS en el chipset mas rapido listado.

## Comparativa con modelos similares

No se dispone de informacion en la model card sobre modelos comparables de deteccion de EPI. Como referencia generica de la categoria de deteccion de objetos en el borde, se podria comparar con detectores ligeros tipo YOLO, pero no se han proporcionado datos de rendimiento de PPE-Detection frente a ellos, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PPE-Detection (Qualcomm) | 6,19 M | 320x192 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| Alternativas tipo YOLO ligero | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al haber sido entrenado sobre un dataset propietario no publico, no es posible evaluar su representatividad demografica ni su comportamiento en condiciones de iluminacion, angulo o indumentaria diversas.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y falsos negativos; no se han publicado metricas de precision que permitan acotar este riesgo.
- Limitacion de idioma: no aplica directamente, pero la model card no detalla las 2 clases de salida, lo que dificulta interpretar las detecciones sin consultar la documentacion adicional del repositorio.
- Limitacion de resolucion: la entrada esta fijada a 320x192 pixeles, lo que puede degradar la deteccion de objetos pequenos o lejanos.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del dataset propietario y del ecosistema Qualcomm AI Hub para despliegues en produccion.
- Dependencia de hardware Qualcomm: los artefactos publicados estan optimizados para NPU de Qualcomm; su uso en otras plataformas requeriria reexportacion y validacion adicional.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PPE-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/gear_guard_net
- Repositorio GitHub Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/gear_guard_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Web corporativa de Qualcomm: https://www.qualcomm.com/
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
