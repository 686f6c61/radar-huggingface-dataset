# qualcomm/Facial-Attribute-Detection

## Resumen

Facial-Attribute-Detection es un modelo de vision por computador desarrollado por Qualcomm que detecta atributos faciales concretos (ojos cerrados, presencia de mascarilla, gafas y gafas de sol) sobre una cara dada. A diferencia de los modelos generativos o de lenguaje, se trata de una red multitarea de deteccion de objetos orientada a inferencia en tiempo real en dispositivos con aceleracion NPU de Qualcomm.

El modelo fue entrenado por Qualcomm sobre un dataset propietario de rostros y su arquitectura fue disenada internamente por la compania. El repositorio de Hugging Face no distribuye los pesos originales en formato PyTorch estandar, sino artefactos pre-exportados y optimizados para chipsets Qualcomm (Snapdragon y Dragonwing) en formatos ONNX, QNN_DLC y TFLITE, con precisiones float y w8a8.

Su relevancia actual radica en que cubre un caso de uso muy especifico de IA en el borde (edge AI): clasificacion de atributos faciales con latencias por debajo del milisegundo en NPU, con un modelo de solo 12,1 millones de parametros y 46,3 MB en float (12,3 MB en w8a8). Es una pieza util para pipelines de vision en movil, IoT y Android donde el coste computacional y la privacidad (procesamiento local) son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multitarea para deteccion de atributos faciales (arquitectura propia de Qualcomm; no se detalla la topologia interna) |
| Parametros totales | 12,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (cuantizacion de 8 bits en pesos y activaciones) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); checkpoint original citado como `multitask_FR_state_dict.pt` |
| Resolucion de entrada | 128x128 |
| Tamano del modelo | 46,3 MB (float) / 12,3 MB (w8a8) |
| Tamano del repositorio | 3,7 GB |
| Unidad de computo principal | NPU (Qualcomm) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura fue desarrollada por Qualcomm y que el modelo fue entrenado por Qualcomm sobre un dataset propietario de rostros, aunque puede aplicarse a cualquier imagen. No se especifica en la informacion disponible el tipo exacto de backbone (CNN, transformer de vision u otro), el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en un modelo discriminativo de vision).

El modelo es multitarea: sobre una misma cara predice simultaneamente varios atributos (cierre de ojos, mascarilla, gafas, gafas de sol). La innovacion tecnica destacable no esta en la arquitectura en si, sino en el pipeline de optimizacion y despliegue: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para distintos chipsets, generando artefactos QNN_DLC (runtime nativo de Qualcomm), ONNX y TFLITE con cuantizacion w8a8 que reduce el tamano a 12,3 MB y practicamente duplica la velocidad de inferencia frente a float.

## Capacidades

- Deteccion de atributos faciales: ojos cerrados, presencia de mascarilla, presencia de gafas y presencia de gafas de sol.
- Clasificacion multitarea sobre una misma region facial en una unica pasada.
- Inferencia en tiempo real en NPU de Qualcomm con latencias sub-milisegundo en chipsets de gama alta.
- Ejecucion en el dispositivo (on-device), sin necesidad de enviar imagenes a la nube.
- Compatibilidad con multiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente discriminativo de vision.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Desbloqueo y autenticacion en movil: el modelo puede comprobar en menos de 1 ms si el usuario lleva gafas de sol o mascarilla y adaptar el flujo de reconocimiento facial, ejecutandose en la NPU del propio telefono sin salida de datos.
- Control de acceso con normativa de mascarilla: en entornos industriales o sanitarios, un pipeline de camara puede verificar si una persona lleva mascarilla antes de permitir el paso, con inferencia local en dispositivos Snapdragon.
- Analisis de atencion del conductor: la deteccion de ojos cerrados permite construir sistemas de alerta de somnolencia en cabinas conectadas, aprovechando la latencia sub-milisegundo para procesar video a alta frecuencia de fotogramas.
- Verificacion de equipos de proteccion en fabrica: combinando la deteccion de gafas y mascarilla, se puede auditar el cumplimiento de EPI en lineas de produccion con camaras IoT basadas en chipsets Dragonwing o QCS.
- Analitica de aforo y experiencia en retail: un dispositivo de borde puede contar cuantas personas llevan gafas de sol o mascarilla para estudios de comportamiento, sin almacenar imagenes identificables.
- Filtros y efectos en camaras de aplicaciones Android: el modelo permite activar automaticamente efectos o avisos segun los atributos detectados (por ejemplo, sugerir quitarse las gafas de sol para una foto), integrándose en el pipeline de camara del sistema.
- Telemedicina y triaje visual: en consultas remotas o quioscos de salud, la deteccion de mascarilla y gafas ayuda a validar la preparacion del paciente antes de una videollamada.

## Benchmarks y rendimiento

La model card no publica metricas de precision (accuracy, mAP, F1) sobre datasets de evaluacion. Lo que si publica es una tabla de rendimiento de inferencia por chipset y runtime. Se reproduce un extracto representativo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,391 | 0 - 59 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,414 | 0 - 59 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,442 | 0 - 59 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,217 | 0 - 58 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,18 | 1 - 1 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,626 | 0 - 89 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,294 | 0 - 87 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,166 | 0 - 83 | NPU |
| Snapdragon X Elite | ONNX | float | 0,841 | 23 - 23 | NPU |

La cuantizacion w8a8 reduce aproximadamente a la mitad el tiempo de inferencia respecto a float en los chipsets donde se reportan ambos datos. No hay datos de precision del modelo en la informacion disponible, por lo que no se puede evaluar el impacto de la cuantizacion en la calidad de las predicciones.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo float ocupa 46,3 MB y la version w8a8 12,3 MB; el rango de memoria pico reportado en inferencia va de 1 MB a 89 MB segun chipset.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite y variantes Gen 5/Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750 y QCS8450/QCS8550).
- Cabe en GPU consumer: si, al ser un modelo de 12,1 M de parametros es trivial en cualquier GPU moderna, aunque los artefactos publicados estan pensados para NPU; para ejecucion en GPU convencional habria que usar el checkpoint PyTorch original o el ONNX con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (1.30.0 en los artefactos reportados), QAIRT 2.51 (Qualcomm AI Runtime), TFLite, y la libreria `ai-hub-models` de Qualcomm para exportar configuraciones personalizadas.
- Latencia estimada: entre 0,18 ms y 1,23 ms por inferencia en NPU segun chipset y precision (ver tabla de rendimiento).
- Throughput: no disponible de forma explicita; con latencias sub-milisegundo se pueden procesar cientos o miles de fotogramas por segundo en chipsets de gama alta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa de categoria, este modelo compite con detectores de atributos faciales ligeros tipo clasificadores multitarea (por ejemplo, redes tipo MobileNet o variantes de deteccion facial de borde), pero no se han encontrado en la busqueda datos concretos de parametros, contexto ni rendimiento de esos alternativos que permitan una comparacion rigurosa.

| Aspecto | Facial-Attribute-Detection | Alternativas de la categoria |
|---|---|---|
| Parametros | 12,1 M | No disponible |
| Resolucion de entrada | 128x128 | No disponible |
| Licencia | BSD-3-Clause | No disponible |
| Optimizacion para NPU Qualcomm | Si (ONNX, QNN_DLC, TFLITE) | No disponible |
| Rendimiento publicado | Si (latencias por chipset) | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno sobre un dataset propietario de rostros de Qualcomm cuya composicion demografica no se detalla; es probable que existan sesgos de rendimiento segun edad, tono de piel, genero o condiciones de iluminacion, pero no hay datos publicados al respecto.
- Riesgo de alucinacion: al ser un modelo discriminativo de vision, no genera texto ni contenido; el riesgo se limita a falsos positivos y falsos negativos en la deteccion de atributos.
- Limitaciones de contexto e idioma: no aplica en terminos linguisticos; la limitacion principal es la resolucion fija de 128x128, que puede degradar la deteccion en caras pequenas, lejanas o con oclusiones.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; es una licencia permisiva, pero conviene revisar los terminos de los artefactos QNN_DLC y del runtime QAIRT de Qualcomm, que pueden tener condiciones adicionales.
- Caveats para produccion: los pesos originales no se distribuyen en el repo (solo artefactos exportados); para fine-tuning o cambios de forma de entrada hay que usar la libreria `ai-hub-models`. La evaluacion de precision del modelo no esta publicada, por lo que antes de desplegar en produccion conviene validar con un conjunto propio. El modelo esta claramente orientado a hardware Qualcomm; en otros aceleradores el rendimiento puede no ser representativo. Ademas, el tratamiento de atributos faciales implica datos biometricos y requiere cumplimiento normativo (RGPD, consentimiento, minimizacion de datos) si se usa en la Union Europea.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Facial-Attribute-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/face_attrib_net
- Repositorio GitHub de Qualcomm AI Hub Models (face_attrib_net): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/face_attrib_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Informacion corporativa de Qualcomm: https://www.qualcomm.com/company
- Cuenta Qualcomm ID: https://myaccount.qualcomm.com/login
