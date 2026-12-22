# pollen-robotics/hand_tracking_mediapipe_lite_int8

## Resumen
`pollen-robotics/hand_tracking_mediapipe_lite_int8` es un paquete de dos modelos ONNX cuantizados a int8 (detector de palma y estimador de 21 landmarks de mano) derivados de las versiones lite de MediaPipe que distribuye OpenCV Zoo. Lo publica Pollen Robotics para ejecutar seguimiento de manos en CPU sin GPU ni NPU, en concreto en la Raspberry Pi CM4 del robot Reachy Mini Wireless, donde la inferencia con float era demasiado lenta.

El repositorio incluye `palm_detection_lite_int8.onnx` (entrada `input_1` float32 `[1, 192, 192, 3]`, RGB en [0, 1]) y `hand_landmark_lite_int8.onnx` (entrada `input_1` float32 `[1, 224, 224, 3]`). Las entradas y salidas son idénticas a las de los modelos float, de modo que el mismo código sirve para ambas variantes. En una Raspberry Pi CM4 con un solo hilo, el detector de palma pasa de 176 ms a 110 ms y el estimador de landmarks de 90 ms a 40 ms.

Su relevancia es práctica: demuestra que una cuantización estática cuidadosa (calibración con percentiles y frames sintéticos) conserva la precisión en manos cercanas o parcialmente fuera de cuadro, algo que las versiones int8 publicadas por OpenCV Zoo pierden de forma notable. La licencia es Apache 2.0, igual que los modelos originales de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales ligeras de MediaPipe (palm detection + hand landmark), exportadas a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Estática int8: activaciones uint8, pesos int8, per-channel, formato QOperator (ONNX Runtime 1.32.0) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`palm_detection_lite_int8.onnx`, `hand_landmark_lite_int8.onnx`) |
| Entradas | `input_1` float32 `[1, 192, 192, 3]` (palma) y `[1, 224, 224, 3]` (landmarks), RGB en [0, 1] |
| Salidas palma | `Identity` `[1, 2016, 18]` (caja + 7 keypoints por ancla), `Identity_1` `[1, 2016, 1]` (logits de score) |
| Salidas landmarks | `Identity` `[1, 63]` (21 × x, y, z en píxeles), `Identity_1` `[1, 1]` presencia, `Identity_2` `[1, 1]` lateralidad, `Identity_3` `[1, 63]` world landmarks |
| Runtime | ONNX Runtime |

## Arquitectura y entrenamiento
Los modelos base son `palm_detection_lite` y `hand_landmark_lite` de Google MediaPipe, en la conversión a ONNX publicada por OpenCV Zoo (`palm_detection_mediapipe_2023feb.onnx` y `handpose_estimation_mediapipe_2023feb.onnx`). El detector de palma produce 2016 anclas con caja y 7 keypoints de palma más un score; el estimador de landmarks devuelve 21 puntos (x, y, z) en píxeles de la entrada, una puntuación de presencia, lateralidad y world landmarks.

La cuantización se hizo con `onnxruntime.quantization.quantize_static` de ONNX Runtime 1.32.0. Para el detector de palma se usaron rangos de activación por percentil 99,999 y calibración con 325 frames sintéticos (la foto de prueba `thumb_up.jpg` de MediaPipe pegada a distintos tamaños, posiciones y ángulos, incluyendo manos mayores que el frame o parcialmente fuera) más 60 frames sin manos (planos, ruido y fotos de muestra de scikit-image). Para los landmarks se usaron rangos min-max y calibración con recortes de mano generados por los modelos float sobre frames sintéticos, más 100 recortes sin mano para mantener baja la puntuación de presencia. No se emplearon grabaciones de cámara ni fotos de personas. El directorio `scripts/` permite reconstruir ambos ficheros bit a bit, descargando los modelos float y la foto con revisión y SHA-256 fijados.

## Capacidades
- Detección de palma con caja delimitadora y 7 keypoints por ancla (2016 anclas).
- Estimación de 21 landmarks de mano en coordenadas de imagen y en world landmarks.
- Puntuación de presencia de mano y clasificación de lateralidad (mano izquierda/derecha).
- Ejecución en CPU sin GPU ni NPU, con latencias de decenas de milisegundos en hardware embebido.
- Compatibilidad de interfaz con los modelos float: mismas entradas y salidas, mismo código de integración.
- Integración con `HandTracker` de `reachy_mini_toolbox`.
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Seguimiento de manos en el robot Reachy Mini Wireless: el par de modelos int8 se ejecuta en la Raspberry Pi CM4 a 110 ms + 40 ms por frame con un hilo, permitiendo detección de gestos en tiempo real sin acelerador.
- Control por gestos en robótica educativa: los 21 landmarks y la lateralidad permiten mapear gestos (pulgar arriba, palma abierta) a comandos del robot dentro de `reachy_mini_toolbox`.
- Interfaces de interacción persona-máquina en dispositivos embebidos: sustituye a los modelos float cuando el presupuesto de cómputo es limitado y no hay GPU.
- Aplicaciones de visión en el borde: detección de manos en cámaras de bajo coste con ONNX Runtime, aprovechando que la interfaz es idéntica a la de los modelos float.
- Prototipado de pipelines de keypoint detection: sirve como referencia de cuantización estática bien calibrada para otros modelos de detección de puntos.
- Validación de calidad de cuantización: los scripts de calibración y los conjuntos de evaluación (HaGRID, sesiones de cámara de Reachy Mini) permiten reproducir y comparar variantes int8 frente a float.

## Benchmarks y rendimiento
Datos publicados en la model card (imágenes no usadas en calibración):

Detección de palma (imágenes donde se encuentra mano, con presencia ≥ 0,5 del modelo float de landmarks):

| Conjunto | Float | Este int8 | OpenCV Zoo int8 |
|---|---|---|---|
| HaGRID test: 480 personas, 20 por gesto | 450 | 447 | 414 |
| Reachy Mini, mano cercana o parcialmente fuera | 14 / 23 | 14 / 23 | 2 / 23 |
| Reachy Mini, sesión completa | 132 / 174 | 136 / 174 | 104 / 174 |
| Sin mano | 0 / 60 | 0 / 60 | 0 / 60 |

Landmarks de mano sobre las 535 manos de HaGRID detectadas por los modelos float:
- Error mediano de 0,76 px en el recorte de 224 × 224 (2,5 px en el peor 5 %).
- Presencia de mano coincidente con el modelo float en el 99,8 % de los recortes (534 frente a 535).
- En recortes sin mano, informa de ausencia en 80 de 80; el int8 de OpenCV Zoo tiene unos 8 px de error y detecta mano en 79 de esos 80.

Latencia en Raspberry Pi CM4, 1 hilo:

| Modelo | Float | int8 |
|---|---|---|
| Palm detector | 176 ms | 110 ms |
| Hand landmarks | 90 ms | 40 ms |

En el `HandTracker` de `reachy_mini_toolbox`, ambos int8 frente a ambos float: los landmarks en una foto de prueba quedan dentro del 0,2 % del ancho de imagen respecto a los float, y coinciden con el `HandLandmarker` de MediaPipe con 0,6 % frente a 0,7 %.

## Requisitos de hardware
- VRAM: no aplica; son modelos ONNX int8 pensados para CPU, sin requisito de GPU.
- GPU recomendadas: no aplica; el caso objetivo es CPU (Raspberry Pi CM4 con un hilo).
- Cabe en cualquier CPU moderna y en hardware embebido; no requiere acelerador.
- Despliegue: ONNX Runtime (probado con 1.32.0 para la cuantización), integrable en Python mediante `reachy_mini_toolbox`.
- Latencia medida: 110 ms (palma) y 40 ms (landmarks) en Raspberry Pi CM4 con un hilo; throughput no publicado para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este int8 (Pollen Robotics) | ONNX int8 estático | 192×192 y 224×224 | 447/480 en HaGRID; 14/23 en manos cercanas | Apache 2.0 | Hugging Face |
| MediaPipe lite float (OpenCV Zoo) | ONNX float | 192×192 y 224×224 | 450/480 en HaGRID; 14/23 en manos cercanas | Apache 2.0 | Hugging Face / OpenCV Zoo |
| OpenCV Zoo int8 | ONNX int8 | 192×192 y 224×224 | 414/480 en HaGRID; 2/23 en manos cercanas | Apache 2.0 | Hugging Face / OpenCV Zoo |

Frente a los modelos float, este int8 reduce la latencia un 37 % en el detector de palma y un 56 % en los landmarks a cambio de una pérdida mínima de detección (447 frente a 450 en HaGRID). Frente al int8 de OpenCV Zoo, mantiene el rendimiento en manos cercanas o parcialmente fuera de cuadro (14/23 frente a 2/23) y reduce el error de landmarks de unos 8 px a 0,76 px.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no hay soporte de texto, tool calling ni capacidades multilingües.
- La calibración se hizo con una sola foto de prueba y frames sintéticos; el rendimiento en condiciones de iluminación, fondos o cámaras muy distintas a las evaluadas no está documentado.
- La lateralidad y la presencia dependen de umbrales; en recortes sin mano el modelo float y el int8 pueden discrepar en casos límite (1 de 535 en la evaluación).
- El detector de palma puede encontrar más manos que el float en sesiones completas (136 frente a 132), lo que indica falsos positivos adicionales en algunos frames.
- Licencia Apache 2.0 con atribución a Google LLC por los modelos MediaPipe originales; la cuantización solo cambia el formato numérico de los pesos.
- Uso comercial permitido por la licencia, pero el autor no publica garantías de precisión ni soporte para producción fuera del contexto de Reachy Mini.

## Enlaces
- Hugging Face: https://huggingface.co/pollen-robotics/hand_tracking_mediapipe_lite_int8
- Repositorio `reachy_mini_toolbox`: https://github.com/pollen-robotics/reachy_mini_toolbox
- Modelo base de palma (OpenCV Zoo): https://huggingface.co/opencv/palm_detection_mediapipe
- Modelo base de landmarks (OpenCV Zoo): https://huggingface.co/opencv/handpose_estimation_mediapipe
- Dataset HaGRID: https://github.com/hukenovs/hagrid
- Subconjunto HaGRID usado en la evaluación: https://huggingface.co/datasets/zh19990906/hagrid-subset
- Foto de prueba de MediaPipe: https://storage.googleapis.com/mediapipe-assets/thumb_up.jpg
- Licencia de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
