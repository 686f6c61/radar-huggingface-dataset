# qualcomm/YoloV5-Face

## Resumen

YoloV5-Face es un detector facial de una sola clase basado en la arquitectura YOLOv5, en su variante ligera denominada YoloV5-Face-Nano. Lo publica Qualcomm en su repositorio de Hugging Face como parte del ecosistema Qualcomm AI Hub Models, orientado a la compilación, perfilado y despliegue de modelos en dispositivos con chipsets Snapdragon y Dragonwing. El modelo no es un modelo de lenguaje, sino un detector de objetos especializado en rostros que, además de la caja delimitadora, predice cinco puntos clave faciales (ojo izquierdo, ojo derecho, nariz, comisura izquierda y comisura derecha de la boca).

Su relevancia radica en su extrema ligereza: 1,87 millones de parámetros y un tamaño de checkpoint de 7,21 MB en precisión flotante, que se reduce a 3,68 MB en cuantización w8a16. Está entrenado sobre el conjunto de datos WiderFace y pensado para inferencia en tiempo real sobre la NPU de dispositivos móviles y de borde, con tiempos de inferencia que van de los 2,9 ms a los 39,5 ms según el chipset y el runtime empleado. La licencia GPL-3.0 y las restricciones de distribución de Qualcomm condicionan su uso comercial y su empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (backbone con StemBlock + ShuffleV2Block), detector de una sola etapa |
| Parametros totales | 1,87 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (.pt, checkpoint yolov5n-face.pt); exportaciones a ONNX y QNN_DLC para dispositivos Qualcomm |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa derivado de YOLOv5, en concreto la variante YoloV5-Face-Nano. El backbone combina bloques StemBlock y ShuffleV2Block, una eleccion tipica de las variantes "nano" que reduce el coste computacional manteniendo la capacidad de deteccion. La cabeza de prediccion detecta una unica clase (rostro) y, por cada instancia, regresa la caja delimitadora junto con cinco puntos clave faciales: ojo izquierdo, ojo derecho, nariz y las dos comisuras de la boca. La resolucion de entrada es de 640x640 píxeles.

El modelo se entrena sobre WiderFace, un conjunto de datos de referencia para deteccion de rostros en escenas no controladas. La implementacion original procede del repositorio deepcam-cn/yolov5-face, sobre el que Qualcomm construye las variantes optimizadas para sus chipsets. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino adicional como RLHF o DPO, que por otra parte no aplican a un modelo de vision. La innovacion principal del paquete publicado por Qualcomm no esta en la arquitectura, sino en el flujo de compilacion y perfilado con Qualcomm AI Hub Workbench para ejecutar en la NPU de los chipsets Snapdragon y Dragonwing.

## Capacidades

- Deteccion de rostros en imagenes a resolucion de entrada 640x640.
- Prediccion de cinco puntos clave faciales por rostro detectado (ojos, nariz y comisuras de la boca).
- Detector de una sola clase: solo reconoce la categoria "rostro".
- Inferencia en tiempo real sobre NPU de chipsets Qualcomm, con latencias inferiores a 5 ms en los modelos de gama alta.
- Exportacion y compilacion a ONNX y QNN_DLC mediante la libreria Qualcomm AI Hub Models.
- Soporte de cuantizacion w8a16 para reducir el tamanio del modelo y el consumo de memoria.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Desbloqueo facial en dispositivos moviles: el modelo detecta el rostro y localiza los cinco puntos clave necesarios para alinear y verificar la cara en el flujo de autenticacion, con latencias de 3 a 12 ms en NPU que permiten un desbloqueo casi instantaneo.
- Seguimiento de rostros en videollamadas y camaras: la deteccion por fotograma con prediccion de landmarks permite encuadrar y seguir al hablante en tiempo real en aplicaciones de videoconferencia o grabacion sobre movil.
- Efectos y filtros de realidad aumentada: los cinco puntos clave faciales (ojos, nariz y boca) sirven para anclar filtros, gafas virtuales o maquillaje digital sobre el rostro en aplicaciones de camara.
- Analisis de atencion y presencia en entornos de borde: en pantallas interactivas o quioscos con chipset Qualcomm, el modelo detecta si hay personas delante y donde miran, sin enviar imagenes a la nube.
- Control de aforo y conteo de personas en espacios: al ser un detector de rostros ligero, puede ejecutarse de forma continua en camaras de vigilancia o de acceso para estimar ocupacion en tiempo real.
- Automatizacion de recorte y clasificacion de fotografias: en aplicaciones de galeria o gestion documental, el modelo localiza rostros para recortar retratos, agrupar fotos por persona o anonimizar caras antes de compartir imagenes.
- Verificacion de presencia en sistemas de control de acceso: combinado con un modulo de reconocimiento facial, la deteccion y los landmarks permiten alinear la cara antes de comparar con una plantilla almacenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (por ejemplo, mAP sobre WiderFace) en la informacion disponible. Si se incluyen mediciones de rendimiento en dispositivos Qualcomm, con tiempos de inferencia y rango de memoria pico:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| QNN_DLC | float | Snapdragon 8 Gen 3 Mobile | 2,888 | 5 - 82 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 3,261 | 0 - 61 | NPU |
| QNN_DLC | float | Snapdragon X2 Elite | 3,888 | 0 - 0 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite For Galaxy | 4,174 | 18 - 78 | NPU |
| QNN_DLC | float | Snapdragon X Elite | 8,069 | 0 - 0 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 4,92 | 8 - 182 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 4,72 | 3 - 190 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 7,294 | 9 - 214 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 6 Mobile | 4,723 | 4 - 214 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 Mobile | 7,755 | 4 - 257 | NPU |
| ONNX | w8a16 | Dragonwing Q-6690 | 39,526 | 4 - 234 | NPU |
| ONNX | w8a16 | Dragonwing QCS6490 | 26,33 | 5 - 10 | NPU |

Los datos completos abarcan mas de una treintena de combinaciones de chipset, runtime y precision; los valores anteriores son una seleccion representativa. En general, QNN_DLC ofrece las latencias mas bajas en los chipsets de gama alta, mientras que ONNX con cuantizacion w8a16 reduce el tamanio del modelo a 3,68 MB a costa de una latencia ligeramente superior.

## Requisitos de hardware

- El modelo es muy ligero: 1,87 M de parametros y 7,21 MB en float, 3,68 MB en w8a16. Cabe holgadamente en cualquier GPU de consumo, aunque su diseno apunta a NPU de dispositivos moviles y de borde.
- GPU recomendadas: no se especifican GPU de escritorio en la informacion disponible. El perfilado oficial se realiza sobre chipsets Qualcomm Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite) y Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750, Q-6690, Q-7790).
- Cabe en GPU de consumo: si, por su reducido tamanio, aunque no hay datos de rendimiento publicados para GPU NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: Qualcomm AI Hub Models para compilar y exportar a ONNX y QNN_DLC; el checkpoint original es PyTorch (.pt) y puede ejecutarse con PyTorch o exportarse a ONNX para otros runtimes.
- Latencia y throughput estimados: entre 2,888 ms (QNN_DLC float en Snapdragon 8 Gen 3) y 39,526 ms (ONNX w8a16 en Dragonwing Q-6690) por inferencia a 640x640, segun chipset y runtime. No se proporciona throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoloV5-Face (Qualcomm) | 1,87 M | 640x640 | Deteccion de rostros + 5 landmarks | GPL-3.0 | Hugging Face (sin pesos pre-exportados por restricciones) |
| YOLOv5n-face (deepcam-cn) | No disponible | Configurable | Deteccion de rostros + 5 landmarks | GPL-3.0 (segun repositorio original) | GitHub |
| Otros detectores de rostros ligeros | No disponible | No disponible | Deteccion de rostros | No disponible | No disponible |

La comparativa con alternativas concretas (por ejemplo, RetinaFace, SCRFD o BlazeFace) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier distribucion de software que integre el modelo o derivados debe liberarse bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- Qualcomm indica explicitamente que, por restricciones de licencia, no puede distribuir los assets pre-exportados del modelo; el usuario debe compilar y exportar los pesos por su cuenta con la libreria Qualcomm AI Hub Models.
- Al ser un detector de una sola clase, no distingue entre personas ni aporta atributos como edad, genero o emociones.
- No hay datos publicados de precision (mAP) en la informacion disponible, por lo que no se puede evaluar su rendimiento frente a otros detectores sin medirlo en el propio conjunto de validacion.
- El entrenamiento sobre WiderFace puede introducir sesgos de dominio: rostros en condiciones de iluminacion, resolucion o angulos poco representados en ese dataset pueden detectarse peor.
- La deteccion de rostros y landmarks tiene implicaciones de privacidad y proteccion de datos; su uso en produccion debe cumplir la normativa aplicable (por ejemplo, RGPD).
- Los tiempos de inferencia publicados corresponden a chipsets Qualcomm concretos y a configuraciones especificas de runtime; no son extrapolables a otras plataformas.
- El modelo no procesa lenguaje ni texto, por lo que no aplican consideraciones de alucinacion o de ventana de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YoloV5-Face
- Repositorio Qualcomm AI Hub Models (YoloV5-Face): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolov5_face
- Qualcomm AI Hub Models (repositorio general): https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original YoloV5-Face: https://github.com/deepcam-cn/yolov5-face
- Paper de referencia (arXiv:2105.12931): https://arxiv.org/abs/2105.12931
- Web de Qualcomm: https://www.qualcomm.com/
