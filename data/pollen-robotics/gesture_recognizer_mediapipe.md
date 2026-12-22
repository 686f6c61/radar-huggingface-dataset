# pollen-robotics/gesture_recognizer_mediapipe

## Resumen

Repositorio de Pollen Robotics que empaqueta, sin modificaciones, los dos modelos que componen el reconocedor de gestos de manos de MediaPipe: un embedder y un clasificador, ambos en formato TFLite. No es un modelo de lenguaje ni una red neuronal de gran tamano: son dos artefactos pequenos (546 KB y 7,7 KB) que clasifican una mano a partir de sus landmarks, por lo que se ejecutan despues de cualquier modelo de deteccion de landmarks compatible con MediaPipe.

Su relevancia practica es de despliegue en robotica de bajo consumo: forman parte del `GestureRecognizer` de `reachy_mini_toolbox`, ejecutandose con LiteRT (`ai-edge-litert`) sobre el Raspberry Pi CM4 del Reachy Mini Wireless, con un coste de unos 0,2 ms por mano en un solo hilo. El valor del repositorio es la separacion en ficheros individuales y la trazabilidad de las huellas SHA-256 respecto al paquete original de Google.

La licencia es Apache 2.0, Copyright Google LLC, sin modificaciones. El modelo no procesa texto ni imagenes completas: consume tensores de landmarks ya normalizados segun el grafo de gestos de MediaPipe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato TFLite (embedder + clasificador); arquitectura interna no disponible |
| Parametros totales | No disponible (tamanos de fichero: 546 KB el embedder, 7,7 KB el clasificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible; los ficheros distribuidos son los originales de MediaPipe en float16 dentro del `.task` |
| Idiomas soportados | No aplica (tarea de vision); no disponibles |
| Licencia | Apache 2.0, Copyright Google LLC, sin modificar |
| Formato de pesos | TFLite (`.tflite`), ejecutable con LiteRT (`ai-edge-litert`) |

Detalle de entradas y salidas:

| Fichero | Entradas | Salida |
|---|---|---|
| `gesture_embedder.tflite` (546 KB) | `hand` `[1, 21, 3]`, `handedness` `[1, 1]`, `world_hand` `[1, 21, 3]` | embedding `[1, 128]` |
| `canned_gesture_classifier.tflite` (7,7 KB) | `hand_embedding` `[1, 128]` | probabilidades `[1, 8]` |

Etiquetas del clasificador (`labels.txt`): None, Closed_Fist, Open_Palm, Pointing_Up, Thumb_Down, Thumb_Up, Victory, ILoveYou.

## Arquitectura y entrenamiento

El pipeline es de dos etapas. El embedder toma 21 landmarks de la mano en coordenadas de imagen (`hand`), una puntuacion de lateralidad (`handedness`) y los 21 landmarks en coordenadas de mundo (`world_hand`), y produce un vector de 128 dimensiones. El clasificador consume ese embedding y devuelve 8 probabilidades, una por gesto predefinido. La arquitectura interna de cada red no se detalla en la informacion disponible.

El preprocesado debe replicar el del grafo de gestos de MediaPipe: landmarks normalizados a la imagen con correccion de relacion de aspecto, trasladados a la muneca y escalados al tamano de la mano; la puntuacion de mano derecha como `handedness`; y los landmarks de mundo normalizados del mismo modo. La implementacion de referencia esta en `gesture_recognizer.py` de `reachy_mini_toolbox`.

No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni si hubo ajuste fino con RLHF o DPO. El origen es el fichero `hand_gesture_recognizer.task` contenido en `gesture_recognizer.task` de `litert-community/MediaPipe-GestureRecognizer` (revision `cdc67a52ca3c423d75bb32c5e636a94a2163cf73`), byte a byte identico al publicado en `storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task`. Huellas SHA-256 verificadas:

| Fichero | SHA-256 |
|---|---|
| `gesture_recognizer.task` | `97952348cf6a6a4915c2ea1496b4b37ebabc50cbbf80571435643c455f2b0482` |
| `gesture_embedder.tflite` | `54abe78de1d1cd5e3cdaa0dab01db18e3ec7e09a76e7c3b5fa278572f7a60977` |
| `canned_gesture_classifier.tflite` | `62a87ded76da05155f6a59c8babb4c537c138c25138b29450fb030e207a5c0e9` |

## Capacidades

- Clasificacion de gestos de mano en 8 clases: None, Closed_Fist, Open_Palm, Pointing_Up, Thumb_Down, Thumb_Up, Victory, ILoveYou.
- Generacion de un embedding de 128 dimensiones por mano, reutilizable para tareas propias de clasificacion o similitud.
- Requiere un modelo de landmarks de mano compatible con MediaPipe como etapa previa; no detecta manos por si mismo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, audio ni tool calling.
- No dispone de modo de razonamiento ni de capacidades multilingues.
- Ejecucion en CPU de un solo hilo con LiteRT; coste aproximado de 0,2 ms por mano en Raspberry Pi CM4 para ambas redes juntas.

## Casos de uso

- Control gestual de un robot social: en el Reachy Mini Wireless, el `GestureRecognizer` de `reachy_mini_toolbox` alimenta la logica de interaccion para que el robot responda a saludos, pulgares arriba o senales de victoria con 0,2 ms de coste por mano en el CM4.
- Interfaz sin contacto en kioscos o paneles: tras un detector de landmarks, el clasificador traduce gestos de la mano en acciones de navegacion o confirmacion, sin necesidad de GPU.
- Automatizacion de presentaciones y escritorios: reconocimiento de gestos para pasar diapositivas o activar comandos en aplicaciones de escritorio, ejecutando el pipeline en CPU.
- Accesibilidad y control asistido: mapear gestos predefinidos a comandos de entrada para personas con movilidad reducida, aprovechando que la salida es un vector de probabilidades facil de umbralizar.
- Investigacion en reconocimiento de gestos: el embedding de 128 dimensiones sirve como caracteristica para entrenar clasificadores propios o medir similitud entre configuraciones de mano.
- Sistemas embebidos y edge computing: despliegue en Raspberry Pi, placas ARM o dispositivos IoT donde no cabe un modelo de vision completo, gracias a un peso conjunto inferior a 600 KB.
- Verificacion de integridad en pipelines de robotica: los hashes SHA-256 publicados permiten auditar que los ficheros desplegados coinciden con el original de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es el coste de inferencia: aproximadamente 0,2 ms por mano en un Raspberry Pi CM4 con un solo hilo, ejecutando ambas redes.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se realiza en CPU. El peso conjunto de los dos ficheros es de unos 554 KB.
- GPU recomendadas: no disponibles ni necesarias; el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo y en microcontroladores o SBC con LiteRT, incluido el Raspberry Pi CM4.
- Opciones de despliegue: LiteRT (`ai-edge-litert`) es el runtime indicado por el autor; tambien es compatible con el runtime de MediaPipe Tasks al proceder del `.task` original.
- Latencia y throughput: unos 0,2 ms por mano en Raspberry Pi CM4, un hilo, para embedder y clasificador juntos.
- Requisito previo: un modelo de landmarks de mano compatible con MediaPipe, cuyo coste no esta incluido en esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pollen-robotics/gesture_recognizer_mediapipe` (este) | No disponible (546 KB + 7,7 KB) | No aplica | 0,2 ms/mano en Raspberry Pi CM4, 1 hilo | Apache 2.0 | Hugging Face, ficheros TFLite sueltos |
| `litert-community/MediaPipe-GestureRecognizer` | No disponible | No aplica | No disponible | Apache 2.0 (origen Google) | Hugging Face, paquete `.task` |
| `mediapipe-models/gesture_recognizer/float16/latest` | No disponible | No aplica | No disponible | Apache 2.0 (origen Google) | Google Cloud Storage, paquete `.task` |

Las tres opciones contienen los mismos pesos: este repositorio es una extraccion sin modificar del paquete de Google. La diferencia es de empaquetado: ficheros `.tflite` individuales y hashes explicitos frente al `.task` completo.

## Limitaciones y advertencias

- Solo reconoce las 8 clases predefinidas; cualquier otro gesto se clasifica como None o como la clase mas cercana.
- Depende por completo de la calidad de los landmarks de entrada: oclusiones, manos fuera de plano o mala iluminacion degradan el resultado.
- El preprocesado debe replicar exactamente el del grafo de MediaPipe (normalizacion, correccion de relacion de aspecto, traslado a la muneca, escalado y `handedness`); una implementacion distinta produce predicciones incorrectas.
- El modelo original de Google incluye un informe de fairness (`model_card_hand_gesture_classification_with_faireness_2022.pdf`); no se detallan en esta informacion sesgos concretos por tono de piel, lateralidad o condicion fisica.
- No se proporcionan metricas de precision, recall ni matrices de confusion en la informacion disponible.
- Licencia Apache 2.0 con Copyright Google LLC: permite uso comercial con atribucion y sin modificaciones del aviso de licencia; el repositorio no anade restricciones propias.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el campo de idiomas no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/gesture_recognizer_mediapipe
- Repositorio de integracion: https://github.com/pollen-robotics/reachy_mini_toolbox
- Origen de los pesos: https://huggingface.co/litert-community/MediaPipe-GestureRecognizer
- Paquete original de Google: https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task
