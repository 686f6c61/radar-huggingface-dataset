# qualcomm/MediaPipe-Hand-Gesture-Recognition

## Resumen

MediaPipe-Hand-Gesture-Recognition es un pipeline de vision por computador en tiempo real que detecta manos, predice 21 puntos clave (landmarks) por mano, determina la lateralidad (izquierda/derecha) y clasifica gestos de un conjunto predefinido. El modelo original es un desarrollo de Google dentro de MediaPipe, y esta ficha corresponde a la version reempaquetada y optimizada por Qualcomm para ejecutarse en dispositivos con SoC Snapdragon y otros aceleradores de la compania.

El pipeline se compone de tres submodelos: un detector de palmas (palm_detector, 1,76 M de parametros), un detector de landmarks de mano (hand_landmark_detector, 2,72 M de parametros) y un clasificador de gestos predefinidos (canned_gesture_classifier, 143 K de parametros). La entrada se resuelve a 256x256 y los pesos se distribuyen en formato ONNX, QNN_DLC y TFLite, tanto en precision float como cuantizados w8a8.

Es relevante para desarrolladores que necesitan inferencia de gestos de mano de baja latencia en el propio dispositivo (on-device), sin enviar video a la nube. Las latencias publicadas en NPU son del orden de decimas de milisegundo para el clasificador y de pocos milisegundos para el detector de landmarks, lo que permite procesar video en tiempo real en movil, XR o IoT industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline MediaPipe con tres submodelos (palm_detector, hand_landmark_detector, canned_gesture_classifier); arquitectura interna de cada submodelo no detallada en la informacion disponible |
| Parametros totales | 4,62 M (suma de los tres submodelos: 1,76 M + 2,72 M + 143 K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, QNN_DLC y TFLite (float y w8a8) |
| Resolucion de entrada | 256x256 |
| Tamano en disco (float) | palm_detector 6,75 MB; hand_landmark_detector 10,4 MB; canned_gesture_classifier 577 KB |
| Tamano en disco (w8a8) | palm_detector 2,05 MB; hand_landmark_detector 3,12 MB; canned_gesture_classifier 180 KB |
| Pipeline | object-detection |
| Libreria | pytorch (exportado a ONNX, QNN_DLC y TFLite) |

## Arquitectura y entrenamiento

El modelo es un pipeline de vision en cascada. Primero, un detector de palmas localiza la mano en la imagen de entrada (256x256). A continuacion, el detector de landmarks predice 21 puntos clave sobre la region recortada de la mano, lo que permite estimar la pose y la lateralidad. Finalmente, el clasificador de gestos predefinidos asigna una etiqueta de gesto a partir de los landmarks. Los tres submodelos suman 4,62 M de parametros y estan pensados para ejecutarse en NPU de Qualcomm mediante el runtime QAIRT (Qualcomm AI Runtime).

La informacion proporcionada no detalla el dataset de entrenamiento, el numero de tokens (no aplica) ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se especifica la composicion del conjunto de gestos predefinidos ni el numero exacto de clases. La innovacion principal de este reempaquetado es la exportacion a multiples runtimes (ONNX, QNN_DLC, TFLite) con cuantizacion w8a8, lo que reduce el tamano de los pesos entre 3 y 4 veces y habilita la ejecucion en NPU con latencias sub-milisegundo para el clasificador.

## Capacidades

- Deteccion de manos en imagenes y video en tiempo real.
- Prediccion de 21 landmarks por mano (pose de la mano).
- Determinacion de lateralidad (mano izquierda o derecha).
- Clasificacion de gestos de un conjunto predefinido (canned gestures); el listado exacto de gestos no esta disponible en la informacion proporcionada.
- Inferencia on-device en NPU de Qualcomm (Snapdragon y Dragonwing) y en CPU/GPU via ONNX Runtime y TFLite.
- Soporte de cuantizacion w8a8 para despliegue con bajo consumo de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Control por gestos en movil y XR: el pipeline procesa fotogramas de camara a 256x256 y clasifica gestos en menos de 0,1 ms en NPU, lo que permite interacciones sin contacto en gafas de realidad aumentada o cascos de realidad virtual.
- Automocion y HMI en vehiculo: deteccion de gestos del conductor o pasajeros para controlar funciones del salpicadero sin tocar pantallas, aprovechando la latencia de decimas de milisegundo del clasificador.
- Domotica sin contacto: activacion de luces, persianas o electrodomesticos mediante gestos predefinidos capturados por una camara integrada en un dispositivo IoT con SoC Qualcomm.
- Rehabilitacion y seguimiento clinico: extraccion de los 21 landmarks para medir rangos de movimiento de la mano y los dedos en sesiones de fisioterapia, con procesamiento local que evita enviar video del paciente a la nube.
- Robotica colaborativa: interpretacion de gestos humanos para dar ordenes simples (parar, avanzar, senalar) a brazos robotizados en lineas de fabricacion, con inferencia en el propio controlador.
- Sistemas de accesibilidad: traduccion de gestos a comandos de interfaz para personas con movilidad reducida, ejecutandose en dispositivos de bajo consumo sin conexion.
- Analisis de interaccion en retail: conteo y clasificacion de gestos de clientes frente a expositores o pantallas interactivas, con procesamiento on-device que reduce costes de ancho de banda y mejora la privacidad.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento por dispositivo para el submodelo `canned_gesture_classifier` en runtime ONNX. No se han publicado resultados de benchmarks de precision (accuracy, mAP) en la informacion disponible. Los datos de latencia y memoria son los siguientes:

| Modelo | Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|---|
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Elite Gen 5 for Galaxy | 0,061 | 0-24 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Elite for Galaxy | 0,056 | 0-27 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon X2 Elite | 0,047 | 1-1 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon X Elite | 0,053 | 1-1 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Gen 3 Mobile | 0,069 | 0-32 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Gen 1 Mobile | 0,102 | 0-39 | NPU |
| canned_gesture_classifier | ONNX | float | Dragonwing IQ-8275 | 0,084 | 0-4 | NPU |
| canned_gesture_classifier | ONNX | float | Dragonwing QCS8550 (proxy) | 0,082 | 0-2 | NPU |
| canned_gesture_classifier | ONNX | float | QCS8450 | 0,102 | 0-39 | NPU |
| canned_gesture_classifier | ONNX | float | Dragonwing IQ-9075 | 0,087 | 0-4 | NPU |
| canned_gesture_classifier | ONNX | float | Dragonwing IQ-X7181 | 0,053 | 1-1 | NPU |
| canned_gesture_classifier | ONNX | float | Dragonwing Q-8750 | 0,056 | 0-27 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,047 | 0-24 | NPU |
| canned_gesture_classifier | ONNX | float | Snapdragon 8 Elite Gen 6 | 0,049 | 0-24 | NPU |
| canned_gesture_classifier | ONNX | w8a8 | Snapdragon 8 Elite Gen 5 for Galaxy | 0,058 | no disponible | NPU |

No se han publicado resultados de benchmarks de precision ni de latencia para `palm_detector` y `hand_landmark_detector` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para memoria unificada de SoC. Los pesos ocupan entre 2,8 MB (w8a8, suma de los tres submodelos) y 17,7 MB (float, suma de los tres submodelos).
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en NPU Hexagon de Qualcomm, CPU o GPU integrada del SoC. Para escritorio, puede ejecutarse via ONNX Runtime en CPU o GPU.
- Cabe en cualquier dispositivo movil moderno: el submodelo mas grande en float ocupa 10,4 MB y en w8a8 3,12 MB.
- Opciones de despliegue: QAIRT (Qualcomm AI Runtime) con QNN_DLC, ONNX Runtime 1.30.0, TFLite; exportacion personalizada mediante la libreria `qai-hub-models` v0.68.0.
- Latencia: 0,047-0,102 ms para `canned_gesture_classifier` en NPU segun chipset (precision float); latencia de los otros dos submodelos no disponible en la informacion proporcionada.
- Throughput: no disponible de forma explicita; a partir de las latencias del clasificador se puede inferir un throughput muy alto en NPU, pero el cuello de botella real sera el detector de palmas y el de landmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formatos | Licencia | Enfoque |
|---|---|---|---|---|---|
| MediaPipe-Hand-Gesture-Recognition (Qualcomm) | 4,62 M (pipeline) | 256x256 | ONNX, QNN_DLC, TFLite | Apache-2.0 | Deteccion de manos + landmarks + gestos, optimizado para NPU Qualcomm |
| MediaPipe Hands (Google, original) | No disponible | No disponible | TFLite | Apache-2.0 | Deteccion de manos y landmarks, sin clasificador de gestos integrado |
| MediaPipe Gesture Recognizer (Google, original) | No disponible | No disponible | TFLite | Apache-2.0 | Pipeline completo equivalente, sin optimizacion especifica para Qualcomm |

La comparativa con modelos de terceros (por ejemplo, detectores de manos genericos tipo YOLO-hand o BlazePalm) no esta disponible en la informacion proporcionada. La diferencia principal frente al MediaPipe original de Google es la exportacion a QNN_DLC y la cuantizacion w8a8 optimizada para NPU de Qualcomm, con latencias documentadas por chipset.

## Limitaciones y advertencias

- Solo clasifica gestos de un conjunto predefinido; el listado exacto de clases no esta disponible en la informacion proporcionada, por lo que no se puede garantizar cobertura de gestos personalizados sin reentrenamiento.
- No se han publicado metricas de precision (accuracy, mAP, F1) en la informacion disponible; no es posible evaluar la calidad de la clasificacion sin pruebas propias.
- Dependencia de la iluminacion y de la oclusion: al ser un pipeline de vision clasico, el rendimiento puede degradarse con manos parcialmente ocultas, guantes o condiciones de luz adversas.
- Resolucion de entrada fija de 256x256: manos muy pequenas o muy lejanas pueden no detectarse.
- La latencia publicada corresponde solo al clasificador de gestos; el rendimiento end-to-end del pipeline dependera de los otros dos submodelos, cuyas latencias no se detallan.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se debe conservar el aviso de licencia y el aviso de copyright.
- El modelo esta optimizado para hardware Qualcomm; en otras plataformas se puede usar la version ONNX o TFLite, pero sin las optimizaciones de NPU.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos en la clasificacion de gestos, especialmente con manos en movimiento o fuera de encuadre.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Hand-Gesture-Recognition
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mediapipe_hand_gesture
- Repositorio GitHub de ai-hub-models (MediaPipe Hand Gesture): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mediapipe_hand_gesture
- Implementacion original de MediaPipe (Google): https://github.com/google-ai-edge/mediapipe
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia citado en los tags (arXiv:2006.10214): https://arxiv.org/abs/2006.10214
- Web de Qualcomm: https://www.qualcomm.com/
- Catalogo de productos Qualcomm: https://www.qualcomm.com/products
