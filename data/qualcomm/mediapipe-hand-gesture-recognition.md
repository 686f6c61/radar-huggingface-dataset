# qualcomm/MediaPipe-Hand-Gesture-Recognition

## Resumen

MediaPipe-Hand-Gesture-Recognition es un pipeline de vision por computador en tiempo real que detecta manos, predice 21 puntos de referencia (landmarks) por mano, determina la lateralidad (izquierda/derecha) y clasifica gestos a partir de un conjunto predefinido. Qualcomm publica en este repositorio los ficheros del modelo ya exportados y optimizados para sus dispositivos (Snapdragon y Dragonwing), derivados de la implementacion original de Google AI Edge MediaPipe.

El pipeline se compone de tres submodelos: `palm_detector` (1,76 M de parametros), `hand_landmark_detector` (2,72 M) y `canned_gesture_classifier` (143 K), con una resolucion de entrada de 256x256. Qualcomm distribuye variantes en precision float y cuantizadas w8a8 en formatos ONNX, QNN_DLC y TFLITE, compiladas y perfiladas con Qualcomm AI Hub Workbench para ejecutarse en la NPU de sus chipsets.

Su relevancia radica en que ofrece una implementacion lista para produccion en movil y edge, con latencias inferiores al milisegundo en el clasificador de gestos sobre NPU, lo que permite reconocimiento gestual continuo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de deteccion de objetos y clasificacion (palm_detector, hand_landmark_detector, canned_gesture_classifier) |
| Parametros totales | 4,62 M (suma de los tres submodelos: 1,76 M + 2,72 M + 143 K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float y w8a8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y PyTorch en el repositorio) |

## Arquitectura y entrenamiento

Se trata de un pipeline de vision por computador en cascada, no de un modelo de lenguaje. El `palm_detector` localiza la palma de la mano; a partir de esa region, el `hand_landmark_detector` predice 21 landmarks y la lateralidad; por ultimo, el `canned_gesture_classifier` asigna un gesto de un conjunto predefinido. La resolucion de entrada es de 256x256 píxeles.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas como RLHF o DPO, ya que el modelo card no detalla el proceso de entrenamiento. La implementacion original proviene de Google AI Edge MediaPipe (referencia arXiv:2006.10214) y Qualcomm la ha reexportado y optimizado para sus aceleradores NPU mediante Qualcomm AI Hub Workbench, con soporte para configuraciones personalizadas (pesos ajustados, formas de entrada y dispositivos objetivo) a traves de la libreria `ai-hub-models`.

## Capacidades

- Deteccion de manos en tiempo real en imagenes o flujo de video.
- Prediccion de 21 puntos de referencia por mano.
- Clasificacion de lateralidad (mano izquierda o derecha).
- Clasificacion de gestos de un conjunto predefinido.
- Ejecucion optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Exportacion a ONNX, QNN_DLC y TFLITE en precision float y w8a8.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Control gestual en aplicaciones moviles: el pipeline detecta la mano y clasifica gestos con latencias inferiores a 0,1 ms en el clasificador sobre NPU, lo que permite interacciones sin contacto en apps Android.
- Realidad aumentada y filtros: los 21 landmarks permiten superponer elementos graficos sobre la mano en tiempo real, adecuado para apps de AR en dispositivos Snapdragon.
- Videollamadas y accesibilidad: reconocimiento de gestos para activar funciones (silenciar, colgar) sin tocar la pantalla, aprovechando la baja latencia del pipeline.
- Automatizacion industrial en edge: control de equipos mediante gestos en dispositivos Dragonwing/IQ, donde la inferencia local evita la dependencia de la nube.
- Sistemas de conduccion o entornos manos libres: deteccion de gestos del conductor para controlar el infoentretenimiento, con inferencia en NPU de bajo consumo.
- Investigacion en vision por computador: punto de partida reproducible (licencia Apache 2.0) para experimentar con deteccion de manos y landmarks, con opcion de reexportar configuraciones personalizadas.

## Benchmarks y rendimiento

Los datos publicados corresponden a tiempos de inferencia del `canned_gesture_classifier` en NPU (no se han publicado resultados de benchmarks de precision como MMLU o HumanEval, que no aplican a este tipo de modelo).

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,061 | 0 - 24 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 0,056 | 0 - 27 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,047 | 1 - 1 | NPU |
| ONNX | float | Snapdragon X Elite | 0,053 | 1 - 1 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 0,102 | 0 - 39 | NPU |
| ONNX | float | Dragonwing IQ-8275 | 0,084 | 0 - 4 | NPU |
| ONNX | float | Dragonwing QCS8550 (Proxy) | 0,082 | 0 - 2 | NPU |
| ONNX | float | QCS8450 | 0,102 | 0 - 39 | NPU |
| ONNX | float | Dragonwing IQ-9075 | 0,087 | 0 - 4 | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 0,053 | 1 - 1 | NPU |
| ONNX | float | Dragonwing Q-8750 | 0,056 | 0 - 27 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,047 | 0 - 24 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,049 | 0 - 24 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,058 | 0 - 27 | NPU |

No se han publicado en la informacion disponible resultados de inferencia para `palm_detector` ni `hand_landmark_detector`, ni metricas de precision (mAP, accuracy) sobre conjuntos de validacion.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para ejecutarse en NPU de dispositivos moviles y edge. El tamano de los ficheros es reducido: `palm_detector` 6,75 MB (float) / 2,05 MB (w8a8); `hand_landmark_detector` 10,4 MB (float) / 3,12 MB (w8a8); `canned_gesture_classifier` 577 KB (float) / 180 KB (w8a8).
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo son chipsets Qualcomm Snapdragon (8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite) y Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cabe en consumer GPU: si, al tratarse de modelos de pocos megas, aunque la optimizacion oficial es para NPU Qualcomm; en GPU generica se usaria la variante ONNX.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51, TFLITE, QNN_DLC; exportacion personalizada mediante la libreria `ai-hub-models` de Qualcomm.
- Latencia y throughput: el clasificador de gestos ronda 0,047-0,102 ms en NPU segun chipset; no se dispone de datos de latencia para los otros dos submodelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe-Hand-Gesture-Recognition (Qualcomm) | 4,62 M (total) | No aplica | Inferencia <0,11 ms en NPU (clasificador) | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| MediaPipe Hands (Google AI Edge) | No disponible | No aplica | No disponible en la informacion | Apache 2.0 | GitHub google-ai-edge/mediapipe |
| Otros detectores de manos genericos | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa se limita a la implementacion original de Google AI Edge MediaPipe, de la que deriva este repositorio; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en condiciones de iluminacion, oclusion o diversidad de tonos de piel.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de falsos positivos en la deteccion de manos y en la clasificacion de gestos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de los assets preexportados y de QAIRT/ONNX Runtime.
- Caveat para produccion: el rendimiento publicado corresponde a NPU de chipsets Qualcomm concretos; en otros hardware el comportamiento puede diferir y requerira reexportacion.
- El modelo esta orientado a dispositivos Qualcomm; el soporte en plataformas no Qualcomm se limita a las variantes ONNX/TFLITE y no esta perfilado oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Hand-Gesture-Recognition
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mediapipe_hand_gesture
- Repositorio GitHub (ai-hub-models): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mediapipe_hand_gesture
- Implementacion original MediaPipe: https://github.com/google-ai-edge/mediapipe
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia: https://arxiv.org/abs/2006.10214
- Web de Qualcomm: https://www.qualcomm.com/
