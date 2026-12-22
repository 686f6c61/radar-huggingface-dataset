# pollen-robotics/microduck-hand-detector

## Resumen

Microduck hand detector es un paquete de dos modelos de vision por computador (detector de palma y estimador de 21 puntos clave de la mano) empaquetados en formato RKNN INT8 para ejecutarse en la NPU del SoC Rockchip RK3566 que monta el robot Microduck de Pollen Robotics. El repositorio no contiene pesos nuevos: los pesos son los de MediaPipe `palm_detection_lite.tflite` y `hand_landmark_lite.tflite` de Google, sin modificar, convertidos a RKNN mediante un script del repositorio `pollen-robotics/microduck` (tflite → ONNX con tf2onnx → rknn-toolkit2 2.3.2).

El interes practico esta en la cuantizacion y el despliegue: el detector de palma se cuantiza a INT8 con calibracion por divergencia KL sobre fotogramas de la propia camara del robot, y ambos modelos llevan la normalizacion (media 0, desviacion 255) integrada en el grafo. Sobre hardware del robot se miden 15 ms para el detector de palma y 9 ms por mano para los landmarks, con unos 10 ms adicionales de CPU por iteracion, lo que permite seguimiento de manos en tiempo real en un SoC de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales ligeras de MediaPipe (palm detector y hand landmark), convertidas a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 (calibracion KL-divergence en el detector de palma) |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (`hand_palm.rknn`, `hand_landmarks.rknn`) |

Detalle de entradas y salidas de cada fichero:

| Fichero | Funcion | Entrada | Salidas |
|---|---|---|---|
| `hand_palm.rknn` | Detector de palma, INT8 | 192×192 RGB, bytes | `[2016, 18]` caja + 7 keypoints por ancla, `[2016, 1]` logits de score |
| `hand_landmarks.rknn` | 21 landmarks de mano, INT8 | 224×224 RGB, bytes | `[63]` puntos en pixeles de entrada, `[1]` presencia, `[1]` lateralidad, `[63]` puntos en coordenadas de mundo |

## Arquitectura y entrenamiento

Ambos modelos son las redes ligeras de MediaPipe para deteccion de palma y regresion de 21 landmarks de mano, distribuidas por Google bajo Apache 2.0 desde `storage.googleapis.com/mediapipe-assets`. Pollen Robotics no ha reentrenado ni modificado los pesos: la aportacion es la cadena de conversion a RKNN (tflite → ONNX con tf2onnx, anadiendo una entrada en formato NCHW al principio, y compilacion con rknn-toolkit2 2.3.2 para el objetivo `rk3566`), con la normalizacion media 0 / desviacion 255 horneada en el grafo.

La unica adaptacion especifica del dominio es la cuantizacion INT8 del detector de palma mediante calibracion por divergencia KL sobre fotogramas capturados con la camara del propio robot, lo que ajusta los rangos de activacion a la distribucion real de imagenes que vera el dispositivo. No se dispone de informacion sobre el dataset original de entrenamiento de MediaPipe ni sobre el numero de tokens o imagenes empleados.

## Capacidades

- Deteccion de palma de mano en imagenes RGB de 192×192, con caja delimitadora, 7 keypoints por ancla y puntuacion por ancla (2016 anclas).
- Regresion de 21 landmarks de mano sobre recortes de 224×224, en coordenadas de pixel y en coordenadas de mundo.
- Estimacion de presencia de mano y de lateralidad (mano izquierda o derecha).
- Inferencia acelerada por NPU en Rockchip RK3566 en formato RKNN INT8.
- Soporte de multiples manos por fotograma (el coste de landmarks se mide por mano).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para seguimiento de manos.

## Casos de uso

- Seguimiento de manos en tiempo real en el robot Microduck: el par de modelos se ejecuta en el bucle de percepcion del robot (`mediad` y `duck-detect/src/hands.rs`) con 15 ms de deteccion de palma y 9 ms por mano de landmarks, lo que permite reaccionar a gestos dentro del presupuesto de tiempo de un SoC RK3566.
- Interaccion gestual con robots de bajo coste: la salida de 21 landmarks y la lateralidad permiten clasificar gestos (mano abierta, puno, senalar) con reglas geometricas simples, sin necesidad de un segundo modelo de clasificacion.
- Control de interfaz por gestos en dispositivos empotrados: al estar cuantizado a INT8 y con la normalizacion integrada, se puede desplegar en placas RK3566 sin GPU y con consumo reducido para prototipos de HMI.
- Prototipado de manos en robots humanoides o brazos: los 21 landmarks en coordenadas de mundo (`[63]` world points) sirven como entrada a cinematica inversa o retargeting de manos en tiempo real.
- Investigacion en robotica social: la deteccion de presencia y lateralidad permite registrar si el usuario esta saludando o senalando, util en estudios de interaccion persona-robot con hardware barato.
- Reutilizacion de la cadena de conversion: el script `scripts/hands-to-rknn.py` documenta un flujo reproducible tflite → ONNX → RKNN con calibracion KL sobre imagenes del propio dispositivo, aplicable a otros modelos de vision de MediaPipe en el mismo SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor son latencias medidas en un Microduck el 2026-12-18:

| Componente | Latencia medida |
|---|---|
| Detector de palma (`hand_palm.rknn`) | 15 ms |
| Landmarks (`hand_landmarks.rknn`) | 9 ms por mano |
| Coste de CPU por iteracion | ~10 ms |

## Requisitos de hardware

- Inferencia pensada para la NPU del Rockchip RK3566, con los modelos en formato RKNN INT8; no se proporcionan pesos en safetensors, GGUF ni ONNX en este repositorio.
- VRAM estimada: no disponible (no se publican tamanos de los ficheros ni consumo de memoria; el repositorio figura con 0.0 GB).
- GPU recomendadas: no aplica; el objetivo es NPU RK3566. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en hardware consumer de gama baja: es precisamente el caso de uso (SoC RK3566), pero no se documenta compatibilidad con GPU consumer.
- Opciones de despliegue: runtime RKNN en el dispositivo (rknn-toolkit2 2.3.2 para la conversion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput: 15 ms de palma y 9 ms por mano de landmarks en RK3566, con ~10 ms de CPU adicional por iteracion; no se reporta throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Microduck hand detector (este) | Detector de palma + 21 landmarks | 192×192 y 224×224 RGB | Cajas, 7 keypoints por ancla, 21 landmarks, lateralidad | Apache 2.0 | RKNN INT8 | Pesos de MediaPipe convertidos para NPU RK3566 |
| MediaPipe `palm_detection_lite.tflite` | Detector de palma | 192×192 RGB | Cajas + keypoints + scores | Apache 2.0 | TFLite | Modelo original de Google, sin cuantizar para NPU |
| MediaPipe `hand_landmark_lite.tflite` | 21 landmarks | 224×224 RGB | 21 landmarks, presencia, lateralidad, world points | Apache 2.0 | TFLite | Modelo original de Google |
| MediaPipe Hands (pipeline completo) | Pipeline de deteccion + landmarks | Variable | 21 landmarks por mano | Apache 2.0 | TFLite / framework | Incluye logica de recorte y seguimiento; no optimizado para RK3566 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son de terceros (Google MediaPipe) y no han sido reentrenados; cualquier sesgo o limitacion de los modelos originales se hereda sin cambios.
- La cuantizacion INT8 del detector de palma se calibro con fotogramas de la camara de un Microduck concreto; el rendimiento puede degradarse con otras camaras, iluminaciones o resoluciones.
- No se publican metricas de precision, recall ni error de landmarks, por lo que no hay evidencia cuantitativa de calidad mas alla de las latencias.
- El formato RKNN ata el despliegue al ecosistema Rockchip (rk3566 y versiones compatibles de rknn-toolkit2); no es portable directamente a GPU o CPU sin reconvertir.
- No hay informacion sobre condiciones de uso comercial mas alla de la licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias.
- El repositorio aparece con 0 descargas y 0 likes y sin pipeline declarado, lo que sugiere un artefacto interno del proyecto Microduck mas que un modelo distribuido de forma general.
- No se documenta el comportamiento con manos ocluidas, guantes, movimiento rapido ni con mas de dos manos en escena.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/microduck-hand-detector
- Repositorio Microduck (script de conversion `scripts/hands-to-rknn.py` y `duck-detect/src/hands.rs`): https://github.com/pollen-robotics/microduck
- Pesos originales de MediaPipe (Apache 2.0): https://storage.googleapis.com/mediapipe-assets/palm_detection_lite.tflite
- Pesos originales de MediaPipe (Apache 2.0): https://storage.googleapis.com/mediapipe-assets/hand_landmark_lite.tflite
