# pollen-robotics/pose_landmarker_lite_noseg

## Resumen

Pose landmarker lite (noseg) es una versión podada del modelo de estimación de puntos de referencia corporal BlazePose GHUM Lite de MediaPipe, publicada por Pollen Robotics. Se trata de un modelo de detección de keypoints que identifica 33 puntos clave del cuerpo humano (más 6 puntos auxiliares) y sus coordenadas 3D en metros, además de la presencia de pose y un mapa de calor de refinamiento. La modificación consiste en eliminar la rama de segmentación de silueta del modelo original para reducir el coste computacional en dispositivos sin GPU ni NPU.

El modelo está pensado para CPUs de recursos limitados, concretamente la Raspberry Pi CM4 del robot Reachy Mini Wireless, donde la máscara de segmentación decodificada a resolución completa de 256×256 representaba la mayor parte del tiempo de inferencia. Con la rama eliminada, el tiempo por frame baja de más de 100 ms a 71 ms con un hilo, y de 78 ms a 49 ms con dos hilos, en una reproducción de 10 fps de frames de 1280×720.

La relevancia actual reside en que permite ejecutar estimación de pose corporal en tiempo casi real sobre hardware embebido de bajo coste, sin cambios en los pesos ni en las salidas restantes, y bajo licencia Apache 2.0. El repositorio incluye además el detector de personas original (`pose_detector.tflite`) en un único archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlazePose GHUM Lite (MediaPipe), red convolucional en formato TFLite/LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float32 en la entrada; el modelo original se publica en float16 dentro de `pose_landmarker_lite.task`; no se especifican cuantizaciones adicionales |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), compatible con MediaPipe y LiteRT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BlazePose GHUM Lite de Google para MediaPipe: un detector de personas (`pose_detector.tflite`, entrada float32 `[1, 224, 224, 3]` en RGB con rango [-1, 1], salidas `[1, 2254, 12]` y `[1, 2254, 1]`) que localiza personas en la imagen, seguido del modelo de landmarks (`pose_landmarks_detector_lite_noseg.tflite`, entrada float32 `[1, 256, 256, 3]` en RGB con rango [0, 1]) que se ejecuta sobre cada persona detectada.

El modelo de landmarks produce cuatro salidas: `Identity` `[1, 195]` con 39 puntos × (x, y, z, logit de visibilidad, logit de presencia) en píxeles de la entrada (33 puntos corporales y 6 auxiliares, de los cuales los puntos 33 y 34 definen el recorte del siguiente frame), `Identity_1` `[1, 1]` con la presencia de pose, `Identity_3` `[1, 64, 64, 39]` con logits de mapa de calor para refinar los landmarks, e `Identity_4` `[1, 117]` con 39 coordenadas 3D en metros. La única salida eliminada respecto al original es `Identity_2` `[1, 256, 256, 1]`, la máscara de segmentación.

La modificación se realizó con el script `build_noseg.py`, que elimina la rama de segmentación y todos los operadores que solo la calculaban: de 305 operadores se pasa a 258. No se modificaron pesos ni se usaron datos adicionales. En entradas aleatorias, las cuatro salidas restantes son idénticas a las del modelo original. El detector de personas se incluye sin cambios.

## Capacidades

- Estimación de pose corporal con 33 keypoints y 6 puntos auxiliares por persona detectada.
- Coordenadas 3D de los landmarks en metros (salida `Identity_4`), además de coordenadas 2D en píxeles de la entrada.
- Detección de presencia de pose (salida `Identity_1`).
- Mapa de calor de refinamiento de landmarks (salida `Identity_3`, 64×64×39).
- Seguimiento multipersona mediante el detector de personas y el pipeline `PoseLandmarker`, que ejecuta el modelo de landmarks sobre cada detección.
- No incluye segmentación de silueta (rama eliminada).
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Robótica social embebida: el robot Reachy Mini Wireless (Raspberry Pi CM4) usa el modelo a través de `PoseLandmarker` de `reachy_mini_toolbox` para detectar la postura de las personas que tiene delante y reaccionar en tiempo casi real a 49-71 ms por frame.
- Seguimiento de personas en tiempo real en CPUs sin aceleración: el detector de personas y el modelo de landmarks encadenados permiten rastrear una persona en vídeo de 1280×720 a 10 fps en hardware de bajo consumo.
- Análisis de postura en aplicaciones de bienestar o ergonomía: las coordenadas 3D en metros de los 33 puntos corporales permiten calcular ángulos articulares y detectar posturas incorrectas en una aplicación de escritorio.
- Control gestual y corporal en interfaces interactivas: los keypoints de brazos y manos (puntos de la mano incluidos en los 33 landmarks) alimentan gestos para controlar aplicaciones o presentaciones.
- Estimación de pose en dispositivos IoT o edge computing: al ser un `.tflite` con licencia Apache 2.0 y sin dependencia de GPU, puede desplegarse en placas como Raspberry Pi, Jetson Nano o similares usando LiteRT.
- Seguimiento deportivo o de rehabilitación: el modelo ejecutado sobre cada frame de una grabación permite comparar la trayectoria articular con patrones de referencia sin necesidad de servidor.
- Detección de presencia y orientación de personas en sistemas de videovigilancia o aforo: la salida de presencia de pose y los puntos auxiliares de recorte facilitan el seguimiento entre frames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. El autor sí publica mediciones de latencia del pipeline `PoseLandmarker` completo con una persona rastreada, en reproducción de 10 fps de frames de 1280×720 con LiteRT sobre Raspberry Pi CM4:

| Modelo | Hilos | Tiempo por frame | Original con segmentación |
|---|---|---|---|
| `pose_landmarks_detector_lite_noseg.tflite` | 1 | 71 ms | más de 100 ms |
| `pose_landmarks_detector_lite_noseg.tflite` | 2 | 49 ms | 78 ms |

La mayor parte del tiempo del modelo original se dedicaba a la máscara de segmentación, decodificada a la resolución completa de 256×256.

## Requisitos de hardware

- CPU: el modelo está optimizado para CPUs de bajo consumo sin GPU ni NPU; se ha medido en Raspberry Pi CM4 con LiteRT.
- VRAM estimada: no aplica (inferencia en CPU); el tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, lo que indica que los archivos son muy pequeños.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU y no requiere GPU dedicada.
- Compatibilidad con consumer GPU: no disponible, aunque TFLite/LiteRT permite delegación a GPU en Android y dispositivos compatibles.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite), runtime de MediaPipe mediante `PoseLandmarker`, y cualquier runtime compatible con `.tflite`.
- Latencia medida: 71 ms por frame con 1 hilo y 49 ms con 2 hilos en Raspberry Pi CM4, en el pipeline completo con una persona.
- Throughput estimado: aproximadamente 14 fps con 1 hilo y 20 fps con 2 hilos en dichas condiciones (10 fps de reproducción en el test).

## Comparativa con modelos similares

| Modelo | Tamaño de entrada | Salidas | Segmentación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pose_landmarker_lite_noseg (este) | 256×256×3 | 33+6 landmarks, presencia, heatmap, world landmarks | No | Apache 2.0 | Hugging Face (pollen-robotics) |
| pose_landmarker_lite original (Google) | 256×256×3 | Las anteriores más máscara 256×256 | Sí | Apache 2.0 | Hugging Face (`litert-community/MediaPipe-PoseLandmarker-Lite`) y almacenamiento de Google |
| pose_landmarker (variantes full/heavy de MediaPipe) | no disponible | 33 landmarks y segmentación | Sí | Apache 2.0 | almacenamiento de Google (MediaPipe Models) |

La diferencia clave con el original es la ausencia de la máscara de segmentación y la reducción de 305 a 258 operadores, con latencias menores en CPU. Frente a las variantes full y heavy de MediaPipe, la lite es la más ligera y la única aquí adaptada para Raspberry Pi CM4.

## Limitaciones y advertencias

- No proporciona máscara de segmentación; las aplicaciones que la necesiten deben usar el modelo original.
- La precisión de los landmarks no se ha medido de forma independiente en la información disponible; el autor solo verifica que las salidas coinciden con el original en entradas aleatorias.
- La latencia publicada corresponde a Raspberry Pi CM4 con LiteRT y una persona rastreada; no hay datos para otros hardware, tamaños de frame o número de personas.
- No hay información sobre rendimiento en personas parcialmente ocluidas, con ropa voluminosa o en ángulos extremos.
- El modelo original es de Google LLC; las modificaciones son de Pollen Robotics. La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución y el archivo de licencia.
- Al ser un modelo de visión, no tiene contexto lingüístico ni sesgos de idioma; los sesgos de rendimiento pueden derivar de la distribución de datos de entrenamiento de BlazePose, no disponible en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/pose_landmarker_lite_noseg
- Repositorio de `reachy_mini_toolbox`: https://github.com/pollen-robotics/reachy_mini_toolbox
- Modelo original en Hugging Face: https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite
- Modelo original en Google Storage: https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task
