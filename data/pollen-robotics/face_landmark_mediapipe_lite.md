# pollen-robotics/face_landmark_mediapipe_lite

## Resumen

`face_landmark_mediapipe_lite` es un repositorio de Pollen Robotics que aloja una copia sin modificar del modelo lite de deteccion de landmarks faciales de MediaPipe (el Face Mesh clasico de 468 puntos). No es un modelo de lenguaje ni una red neuronal generativa: es un detector de keypoints faciales en formato TFLite que se ejecuta con LiteRT (`ai-edge-litert`). Pollen Robotics lo publica en el Hub porque Google distribuye este artefacto solo fuera de Hugging Face, y lo consume su herramienta `reachy_mini_toolbox`, concretamente el componente `HeadTracker` del robot Reachy Mini.

El modelo recibe una imagen RGB de 192x192 pixeles en float32 y devuelve 468 coordenadas (x, y, z) en pixeles de entrada, junto con un logit de presencia de cara. Su relevancia practica radica en su coste computacional minimo: 16 ms por inferencia con un hilo y 11 ms con dos hilos en una Raspberry Pi CM4, lo que permite seguimiento facial en tiempo real en hardware embebido de bajo consumo.

La licencia es Apache 2.0 (Copyright Google LLC) y el archivo es byte a identico al publicado por Google en `storage.googleapis.com/mediapipe-assets/face_landmark.tflite`, con SHA-256 verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de deteccion de keypoints (MediaPipe Face Mesh lite); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es float32 |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 (Copyright Google LLC) |
| Formato de pesos | TFLite (`face_landmark.tflite`), ejecutable con LiteRT (`ai-edge-litert`) |

Especificaciones de entrada y salida:

| Elemento | Valor |
|---|---|
| Entrada | float32 `[1, 192, 192, 3]`, RGB en rango [0, 1] |
| Salida 1 | `[1, 1, 1, 1404]`: 468 puntos x (x, y, z) en pixeles de entrada |
| Salida 2 | `[1, 1, 1, 1]`: logit de presencia de cara |
| Libreria | mediapipe / LiteRT |
| Pipeline en el Hub | keypoint-detection |
| Tamano del repo | 0.0 GB (artefacto de tamano reducido) |
| SHA-256 del archivo | `1055cb9d4a9ca8b8c688902a3a5194311138ba256bcc94e336d8373a5f30c814` |

## Arquitectura y entrenamiento

El modelo corresponde al Face Mesh lite de la solucion legacy de MediaPipe: una red de deteccion de landmarks faciales que predice una malla de 468 puntos sobre la cara, mas un logit de presencia facial. La model card no documenta la arquitectura interna (numero de capas, canales o bloques), ni el dataset de entrenamiento, ni si hubo fases de refinamiento o destilacion. Tampoco se indica el numero de parametros.

El dato tecnico mas relevante es el rendimiento medido en Raspberry Pi CM4: 16 ms por inferencia con un hilo y 11 ms con dos hilos, para una entrada de 192x192. Esto sitúa al modelo en el regimen de tiempo real (mas de 60 FPS con dos hilos) en un SoC ARM de gama embebida. El modelo se distribuye sin modificaciones respecto al artefacto original de Google, por lo que cualquier innovacion tecnica es la del Face Mesh lite de MediaPipe y no una aportacion de Pollen Robotics.

Conviene distinguir este modelo del Face Mesh V2 (478 puntos) de Google, publicado en `litert-community/MediaPipe-FaceLandmarker`, que es un modelo distinto y de mayor tamano.

## Capacidades

- Deteccion de 468 landmarks faciales con coordenadas (x, y, z) en pixeles de la imagen de entrada.
- Estimacion de presencia de cara mediante un logit escalar, util para filtrar fotogramas sin rostro antes de procesar la malla.
- Inferencia en tiempo real en hardware embebido: 11-16 ms por fotograma en Raspberry Pi CM4.
- Ejecucion via LiteRT (`ai-edge-litert`) y compatible con el ecosistema MediaPipe.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general mas alla de la deteccion de landmarks.
- No dispone de tool calling, function calling, modo agente ni capacidades multilingues.
- No incluye modo thinking, audio ni otras modalidades.

## Casos de uso

- Seguimiento de cabeza en robots sociales: el `HeadTracker` de `reachy_mini_toolbox` usa los 468 puntos para estimar la pose de la cabeza del interlocutor y orientar la cabeza del robot Reachy Mini hacia la persona, con latencia de 11-16 ms en Raspberry Pi CM4.
- Interaccion humano-robot en tiempo real: el logit de presencia de cara permite activar o desactivar el seguimiento sin ejecutar etapas adicionales, reduciendo el coste computacional en el bucle de control.
- Animacion de avatares y filtros faciales en aplicaciones moviles o web: la malla de 468 puntos es suficiente para rigging facial basico y efectos de superposicion en tiempo real.
- Analisis de expresiones y atencion en entornos educativos o de investigacion HRI: los landmarks permiten derivar metricas de orientacion de la mirada y apertura de ojos sin modelos adicionales.
- Sistemas de accesibilidad basados en gestos faciales: seguimiento de puntos de ojos y boca para control por parpadeo o apertura bucal en dispositivos de bajo consumo.
- Prototipado en embebido con LiteRT: validacion de pipelines de vision en Raspberry Pi u otros SoC ARM antes de migrar a modelos mayores como Face Mesh V2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la latencia de inferencia:

| Plataforma | Hilos | Latencia |
|---|---|---|
| Raspberry Pi CM4 | 1 | 16 ms |
| Raspberry Pi CM4 | 2 | 11 ms |

No se proporcionan metricas de precision (NME, tasa de deteccion, etc.) ni comparativas con otros detectores de landmarks.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU embebida. El tamano del repositorio figura como 0.0 GB, lo que indica un artefacto de pocos megabytes.
- GPU recomendadas: no se requieren; el caso de uso de referencia es CPU ARM (Raspberry Pi CM4). No hay datos de rendimiento en GPU.
- Cabe en hardware consumer y embebido: si, incluida Raspberry Pi CM4 con 11-16 ms por inferencia.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), ecosistema MediaPipe; no se documentan otros runtimes.
- Latencia y throughput: 16 ms (1 hilo) y 11 ms (2 hilos) en Raspberry Pi CM4, equivalentes a unos 62 y 91 FPS respectivamente.

## Comparativa con modelos similares

| Modelo | Puntos | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `pollen-robotics/face_landmark_mediapipe_lite` | 468 | 192x192, float32 | Apache 2.0 | Hugging Face (copia de Google) | Face Mesh lite legacy, 11-16 ms en RPi CM4 |
| `litert-community/MediaPipe-FaceLandmarker` (Face Mesh V2) | 478 | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo distinto y de mayor tamano segun la model card |
| Face Mesh original de Google (mediapipe-assets) | 468 | 192x192, float32 | Apache 2.0 | `storage.googleapis.com/mediapipe-assets` | Mismo artefacto, byte a identico; fuera del Hub |

No se dispone de datos de precision ni de latencia de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a puntos, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo de vision de proposito especifico: no genera texto ni responde a instrucciones; no debe evaluarse como modelo de lenguaje.
- La model card no documenta sesgos, precision por demografia ni comportamiento ante oclusiones, iluminacion adversa o caras parcialmente visibles.
- El logit de presencia de cara es la unica senal de confianza; no se documenta umbral recomendado ni calibracion.
- La salida z de los landmarks esta en pixeles de entrada y no se documenta su escala ni su fiabilidad relativa frente a x e y.
- El modelo es una copia sin modificar de un artefacto de Google; cualquier actualizacion o correccion depende del original, no de Pollen Robotics.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la atribucion a Google LLC y el aviso de licencia.
- No se documenta soporte para otros formatos de peso (GGUF, ONNX, safetensors) ni para cuantizacion int8, lo que limita su despliegue fuera de LiteRT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de soporte para un proyecto concreto, no un modelo con comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/face_landmark_mediapipe_lite
- Repositorio `reachy_mini_toolbox`: https://github.com/pollen-robotics/reachy_mini_toolbox
- Face Mesh V2 (modelo distinto, mayor): https://huggingface.co/litert-community/MediaPipe-FaceLandmarker
- Origen del artefacto: https://storage.googleapis.com/mediapipe-assets/face_landmark.tflite
- Licencia de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
