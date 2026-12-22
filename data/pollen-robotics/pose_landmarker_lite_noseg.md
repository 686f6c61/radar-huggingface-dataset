# pollen-robotics/pose_landmarker_lite_noseg

## Resumen

`pose_landmarker_lite_noseg` es una version modificada del modelo de deteccion de landmarks corporales BlazePose GHUM Lite de MediaPipe (Google), distribuida por Pollen Robotics. Se trata de un modelo de estimacion de pose que predice 33 puntos clave del cuerpo mas 6 puntos auxiliares, junto con landmarks 3D en metros y un heatmap de refinamiento, pero con la rama de segmentacion de silueta eliminada.

El objetivo es reducir la carga computacional en dispositivos sin GPU ni NPU, concretamente en la Raspberry Pi CM4 del robot Reachy Mini Wireless. Al eliminar la mascara de segmentacion (que se decodificaba a la resolucion completa de 256x256), el pipeline pasa de mas de 100 ms a 71 ms por fotograma con un hilo, y de 78 ms a 49 ms con dos hilos.

Es relevante porque demuestra una optimizacion quirurgica: se eliminan 47 operadores (de 305 a 258) sin modificar ningun peso, de modo que las cuatro salidas restantes son identicas a las del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlazePose GHUM Lite (red neuronal ligera de estimacion de pose, formato TFLite/LiteRT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float32 en la entrada; el modelo original se distribuye en float16 dentro del `.task`; no disponible el detalle de cuantizacion interna |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 (Copyright Google LLC, modificado por Pollen Robotics) |
| Formato de pesos | TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es un detector de landmarks corporales basado en BlazePose GHUM Lite, la variante ligera del estimador de pose de MediaPipe. La entrada es un tensor float32 de forma `[1, 256, 256, 3]` con valores RGB en el rango [0, 1]. Las salidas son: `Identity` `[1, 195]` con 39 puntos (x, y, z, logit de visibilidad y logit de presencia), `Identity_1` `[1, 1]` de presencia de pose, `Identity_3` `[1, 64, 64, 39]` de heatmap logits para refinar los landmarks, e `Identity_4` `[1, 117]` con 39 landmarks 3D en metros. Los primeros 33 puntos son los landmarks corporales y los 6 restantes son puntos auxiliares (los puntos 33 y 34 colocan el recorte del siguiente fotograma).

La modificacion consiste en eliminar la salida `Identity_2` `[1, 256, 256, 1]` (mascara de segmentacion) y todos los operadores que solo la calculaban, pasando de 305 a 258 operadores. No se modifico ningun peso ni se uso ningun dato adicional: el script `build_noseg.py` reconstruye el archivo byte a byte a partir de `pose_landmarks_detector.tflite` del `pose_landmarker_lite.task` de Google. Sobre entradas aleatorias, las cuatro salidas restantes son identicas a las del original. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Estimacion de pose corporal con 33 landmarks (puntos clave del cuerpo) mas 6 puntos auxiliares.
- Prediccion de coordenadas 2D en pixeles de entrada y coordenadas 3D en metros (world landmarks).
- Logits de visibilidad y presencia por punto, y un logit global de presencia de pose.
- Heatmap de 64x64 por punto para refinamiento de los landmarks.
- Seguimiento de una persona por fotograma en el pipeline `PoseLandmarker`.
- No incluye segmentacion de silueta (rama eliminada deliberadamente).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingues.

## Casos de uso

- Robotica social embebida: integracion en el `PoseLandmarker` del `reachy_mini_toolbox` para que el robot Reachy Mini Wireless detecte la pose de la persona que tiene delante en tiempo real (49 ms por fotograma a 10 fps con dos hilos en una Raspberry Pi CM4).
- Seguimiento de personas en dispositivos de bajo consumo: el modelo permite estimar la postura en CPUs sin GPU ni NPU, donde el modelo original con segmentacion superaba los 100 ms por fotograma.
- Control por gestos y postura en aplicaciones de escritorio: los 33 landmarks permiten mapear movimientos de brazos y cabeza a eventos de interfaz sin necesidad de acelerador grafico.
- Analisis de ergonomia y postura en grabaciones: al procesar fotogramas de video se pueden extraer angulos articulares a partir de los landmarks 3D en metros para evaluar posturas.
- Reconstruccion de esqueleto para animacion o avatares: los world landmarks en metros y el heatmap de refinamiento permiten generar un esqueleto articulado utilizable en pipelines de animacion.
- Deteccion de presencia y encuadre automatico: el logit `Identity_1` y los puntos auxiliares 33 y 34 permiten decidir si hay una persona y calcular el recorte del siguiente fotograma para el seguimiento.
- Prototipado en edge computing: el archivo TFLite unico y ligero facilita desplegar estimacion de pose en placas como Raspberry Pi, moviles o microcontroladores con LiteRT.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los tiempos de inferencia del pipeline completo `PoseLandmarker` con LiteRT, en una Raspberry Pi CM4 con reproduccion a 10 fps de fotogramas de 1280x720:

| Configuracion | Modelo original | `pose_landmarker_lite_noseg` |
|---|---|---|
| 1 hilo | mas de 100 ms por fotograma | 71 ms por fotograma |
| 2 hilos | 78 ms por fotograma | 49 ms por fotograma |

No se han publicado resultados de benchmarks de precision (PCK, mAP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en CPU (LiteRT/TFLite), sin requisito de GPU.
- GPU recomendadas: no aplica; el caso de uso objetivo es CPU sin GPU ni NPU (Raspberry Pi CM4).
- Cabe en hardware consumer de muy baja gama: Raspberry Pi CM4 con 1 o 2 hilos, con 71 ms y 49 ms por fotograma respectivamente.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite) y el pipeline `PoseLandmarker` de MediaPipe; el archivo `.tflite` tambien puede cargarse directamente con el interprete TFLite.
- Latencia y throughput estimados: 71 ms por fotograma con 1 hilo y 49 ms con 2 hilos en Raspberry Pi CM4, para el pipeline completo a 10 fps con una persona seguida.

## Comparativa con modelos similares

| Modelo | Tipo | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pose_landmarker_lite_noseg` (este) | BlazePose GHUM Lite sin segmentacion | 33+6 landmarks, presencia, heatmap, world landmarks | Apache 2.0 | Hugging Face (pollen-robotics) |
| `pose_landmarker_lite` de Google (`litert-community/MediaPipe-PoseLandmarker-Lite`) | BlazePose GHUM Lite completo | Las anteriores mas mascara de segmentacion 256x256 | Apache 2.0 | Hugging Face / Google Storage |
| BlazePose GHUM Full / Heavy de MediaPipe | Variantes de mayor tamano | Landmarks y segmentacion | Apache 2.0 | Google Storage |

La diferencia clave frente al modelo original de Google es la ausencia de la mascara de segmentacion y la reduccion de operadores (305 a 258), lo que se traduce en los tiempos de inferencia indicados. No se dispone de datos comparativos de precision frente a otras variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No produce mascara de segmentacion: cualquier caso de uso que la necesite debe usar el modelo original de Google.
- El modelo esta disenado para seguir a una sola persona por fotograma; no se documenta soporte multi-persona.
- La entrada debe ser un recorte de 256x256 en RGB normalizado a [0, 1]; el pipeline `PoseLandmarker` gestiona el recorte y el seguimiento entre fotogramas.
- No se han publicado metricas de precision en la informacion disponible; la equivalencia con el original se ha verificado sobre entradas aleatorias, no sobre un conjunto de evaluacion.
- Riesgo de sesgo y de fallos en poses oclusionadas o fuera del encuadre: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion; el modelo deriva de codigo de Google LLC y ha sido modificado por Pollen Robotics.
- El archivo se distribuye como TFLite, por lo que requiere LiteRT/TFLite o MediaPipe para su ejecucion; no es directamente compatible con runtimes de PyTorch u ONNX sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/pose_landmarker_lite_noseg
- Repositorio de herramientas del robot: https://github.com/pollen-robotics/reachy_mini_toolbox
- Modelo original en Hugging Face: https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite
- Modelo original en Google Storage: https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task
