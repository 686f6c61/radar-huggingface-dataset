# openEuler/hand_mediapipe_310p

## Resumen

`openEuler/hand_mediapipe_310p` es un paquete de inferencia (bundle) para el framework robótico IB-Robot de openEuler que agrupa tres modelos de visión de manos de MediaPipe convertidos al formato `.om` de Ascend (ATC) y orientados al SoC Ascend 310P1. No es un modelo de lenguaje: es un pipeline de detección de keypoints y reconocimiento de gestos de mano pensado para robótica de manos diestras (X2 dexterous-hand mirror) en despliegue edge sobre NPU Ascend.

El bundle contiene un detector de palma (`det`), un detector de 21 keypoints (`lm`), un embedder de gesto (`embedder`) que produce un vector de 128 dimensiones y una cabeza clasificadora numpy de 8 clases (`canned_gesture_classifier.npz`). Se integra en IB-Robot mediante `manipulation_execution.hand_perception.npu_hands`, con dos backends intercambiables (`inference_service` y `ais_bench`) sobre sesión ACL con CANN 8.3.RC1.

Su relevancia es de nicho pero concreta: ofrece un pipeline de percepción de manos reproducible, con ABI de tensores documentada, hashes SHA-256 por fichero y una verificación de paridad entre backends sobre hardware real (258 arrays de salida idénticos, diferencia máxima absoluta 0, 22/22 etiquetas de gesto coincidentes). Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 redes neuronales (detector de palma, detector de landmarks, embedder) convertidas de ONNX a `.om` con ATC; cabeza clasificadora numpy de 8 clases |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; todos los tensores de entrada/salida son float32 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 (código y empaquetado; los `.om` derivan de MediaPipe, también Apache-2.0) |
| Formato de pesos | `.om` (Ascend ATC, `--framework=5` ONNX, `--soc_version=Ascend310P1`), `.npz` (numpy) y JSON de manifiesto |
| SoC objetivo | Ascend310P1 |
| Runtime | ACL, `runtime_abi: cann-8.3.RC1` |
| Pipeline HF | keypoint-detection |
| Librería | mediapipe |

## Arquitectura y entrenamiento

El bundle no entrena modelos propios: empaqueta conversiones de los modelos de mano de MediaPipe. Cada rol tiene una entrada y salidas documentadas en el ABI de tensores:

| Rol | Entradas | Salidas |
|---|---|---|
| `det` | `host.hand.det.image` [1,192,192,3] NHWC | `boxes` [1,2016,18], `scores` [1,2016,1] |
| `lm` | `host.hand.lm.image` [1,224,224,3] NHWC | `keypoints` [1,63], `presence` [1,1], `handedness` [1,1], `world_keypoints` [1,63] |
| `embedder` | `hand` [1,21,3], `handedness` [1,1], `world_hand` [1,21,3] | `embedding` [1,128] |

Los tres `.om` se generaron con `atc.bin` de `ascend-toolkit/8.3.RC1` (aarch64) a partir de `hand_detector.npu.onnx`, `hand_landmarks_detector.atc.onnx` y `gesture_embedder.atc.onnx`, que no se incluyen en el bundle. La cabeza clasificadora de 8 clases es una capa numpy aplicada tras el embedder y no se ejecuta en la NPU.

No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF/DPO), al tratarse de modelos de visión preentrenados por MediaPipe y redistribuidos.

## Capacidades

- Detección de palma de mano en imagen (192x192, hasta 2016 candidatos con cajas y puntuaciones).
- Regresión de 21 keypoints de mano en imagen (224x224), con puntuación de presencia, clasificación de lateralidad (izquierda/derecha) y keypoints en coordenadas de mundo (63 valores).
- Generación de un embedding de 128 dimensiones por mano, condicionado por lateralidad y keypoints de mundo.
- Clasificación de gestos en 8 clases mediante cabeza numpy post-embedder.
- Integración con el framework robótico IB-Robot (`manipulation_execution.hand_perception.npu_hands`).
- Dos backends de ejecución: `inference_service` (roles `det`, `lm`, `embedder` en orden de ejecución sobre sesión ACL) y `ais_bench` (por defecto en el nodo, usando los mismos `.om` en `artifacts/ascend_310p/`).
- Enrutado de despliegue mediante `inference_manifest.json` (schema v3, deployment `ascend_310p`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Control de mano diestra robótica (X2 dexterous-hand mirror): el pipeline `det` → `lm` → `embedder` → clasificador proporciona pose de 21 keypoints y gesto reconocido en tiempo de ejecución sobre NPU Ascend 310P1, que es exactamente el escenario para el que se empaquetó el bundle.
- Teleoperación de manos robóticas: los keypoints en imagen y en coordenadas de mundo (`world_keypoints`) permiten mapear la configuración de la mano humana a las articulaciones de la mano robótica.
- Reconocimiento de gestos en robótica colaborativa: la cabeza de 8 clases permite disparar comandos discretos (por ejemplo, abrir/cerrar pinza) a partir de gestos predefinidos.
- Percepción edge en entornos con NPU Ascend: al ejecutarse sobre Ascend310P1 con CANN 8.3.RC1, es adecuado para nodos robóticos con presupuesto de cómputo limitado y sin GPU.
- Integración en pipelines IB-Robot existentes: el manifiesto schema v3 y la ruta `models/hand_mediapipe_310p` bajo `$WORKSPACE` permiten sustituir o añadir el módulo de percepción de manos sin cambiar el código de orquestación.
- Validación y reproducción de despliegues: los hashes SHA-256 por fichero y la prueba de paridad entre backends (`inference_service` frente a `ais_bench`, 258 arrays idénticos) sirven como base para pruebas de regresión en CI de despliegues robóticos.
- Investigación en detección de keypoints de mano: el ABI de tensores documentado permite reutilizar los `.om` como referencia para comparar precisiones de detección/landmarks en hardware Ascend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado es una verificación de paridad funcional, no una métrica de precisión: sobre un Ascend 310P1 real (2026-11-06), con 5 tensores de semilla fija por modelo y 22 recortes de mano pegados sobre un fotograma gris de 480x360, los dos backends produjeron 258 arrays de salida idénticos (diferencia máxima absoluta 0) y 22/22 etiquetas de gesto iguales.

## Requisitos de hardware

- NPU objetivo: Ascend 310P1 (SoC `Ascend310P1`), runtime ACL, CANN 8.3.RC1.
- VRAM/memoria: no disponible; no se publican cifras de memoria del dispositivo para los `.om`.
- GPU: no aplica; el bundle está construido para NPU Ascend, no para CUDA.
- Cabe en GPU consumer: no, el formato `.om` y el runtime ACL son específicos de Ascend.
- Despliegue: mediante `inference_service` (sesión ACL) o `ais_bench`, con el manifiesto `inference_manifest.json` (schema v3) y la ruta `models/hand_mediapipe_310p` bajo `$WORKSPACE`.
- Latencia y throughput: no disponibles.
- Descarga: `hf download openEuler/hand_mediapipe_310p --local-dir models/hand_mediapipe_310p`.
- Carga en Python: `load_inference_manifest("models/hand_mediapipe_310p", "ascend_310p")` desde el paquete `inference_manifest`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parámetros de este bundle, por lo que la comparación se limita a aspectos estructurales y de licencia.

| Modelo | Tipo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openEuler/hand_mediapipe_310p | Pipeline de percepción de manos (det + landmarks + embedder + clasificador) | `.om` (Ascend ATC) + `.npz` | Ascend 310P1, CANN 8.3.RC1 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| MediaPipe Hand Landmarker (Google) | Detector de palma + 21 landmarks | TFLite / Task API | CPU, GPU, Android, iOS | Apache-2.0 | Repositorio google-ai-edge/mediapipe |
| Modelos de keypoints de mano en ONNX Runtime | Detección de keypoints | ONNX | CPU, GPU, NPU según proveedor | Variable | Repositorios de terceros |

La diferencia principal frente a MediaPipe Hand Landmarker es el empaquetado para NPU Ascend con ABI de tensores fijada y verificación de paridad entre backends; frente a alternativas ONNX genéricas, la ventaja es la integración directa con IB-Robot y el manifiesto de despliegue.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto.
- Los `.om` están construidos específicamente para `Ascend310P1` con CANN 8.3.RC1; no son portables a otras NPU Ascend ni a GPU sin reconversión.
- Los ficheros ONNX de origen (`hand_detector.npu.onnx`, `hand_landmarks_detector.atc.onnx`, `gesture_embedder.atc.onnx`) no forman parte del bundle, por lo que no se puede reconstruir ni reentrenar el pipeline solo con este repositorio.
- La cabeza clasificadora de gestos es una capa numpy aplicada tras el embedder y no se ejecuta en la NPU; su coste y comportamiento dependen del host.
- No se publican métricas de precisión (mAP, error de keypoints, exactitud de gestos) ni datos de entrenamiento o sesgos; no hay evidencia de rendimiento más allá de la prueba de paridad entre backends.
- El repositorio tiene 0 descargas y 0 likes y tamaño 0.0 GB declarado, lo que sugiere un paquete de nicho con poca validación externa.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las obligaciones de atribución de MediaPipe al redistribuir los `.om`.
- Depende de la versión del manifiesto (schema v3) y de la ruta relativa `models/hand_mediapipe_310p` bajo `$WORKSPACE`; cambios en el layout pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/hand_mediapipe_310p
- IB-Robot (openEuler): https://atomgit.com/openeuler/IB_Robot
- MediaPipe (licencia y modelos de origen): https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
