# openEuler/hand_mediapipe_310p

## Resumen

`hand_mediapipe_310p` es un paquete de inferencia publicado por el proyecto openEuler dentro del marco IB-Robot, que agrupa los modelos de detección de manos y reconocimiento de gestos de MediaPipe ya convertidos al formato `.om` de Ascend (CANN) para ejecutarse en el SoC Ascend 310P1. Resuelve un problema muy concreto: llevar la percepción de manos de MediaPipe (detector de palma, estimador de 21 puntos clave y extractor de embeddings de gesto) a placas NPU Ascend de borde, donde no se puede ejecutar TFLite directamente, y hacerlo con una estructura reproducible verificable mediante manifiesto.

El paquete no contiene pesos de un LLM ni un transformer generativo, sino tres grafos ONNX preconvertidos con ATC a `.om` y una pequeña cabeza clasificadora de 8 clases en NumPy. Está pensado para integrarse en el pipeline `manipulation_execution.hand_perception.npu_hands` del framework IB-Robot, con dos rutas de ejecución: `inference_service` (sesión ACL) o `ais_bench` (el backend por defecto del nodo).

Su relevancia actual es de infraestructura: documenta de forma exacta el ABI de tensores, la versión de CANN verificada y las sumas SHA-256 de cada artefacto, lo que convierte el repositorio en un bundle reproducible y auditable para robótica de manipulación en borde. La licencia es Apache-2.0, heredada de MediaPipe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres grafos ONNX/OM (detector de palma, estimador de puntos clave, embedder) más cabeza clasificadora NumPy |
| Parametros totales | No disponible (los artefactos son binarios compilados `.om`; no se publican recuentos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (tensores de E/S en float32; dentro del grafo no se documenta cuantización) |
| Idiomas soportados | No disponibles (no procede: salida numérica de landmarks y etiquetas de gesto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.om` (Ascend offline model, CANN/ACL) y `.npz` (cabeza clasificadora NumPy); los ONNX de origen no están incluidos |

## Arquitectura y entrenamiento

La arquitectura corresponde al pipeline clásico de mano de MediaPipe, empaquetado en tres etapas encadenadas. El rol `det` (`hd_npu.om`) recibe una imagen NHWC de 192x192x3 y devuelve `boxes` [1, 2016, 18] y `scores` [1, 2016, 1], actuando como detector de palma. El rol `lm` (`hand_landmarks_detector.om`) toma el recorte NHWC de 224x224x3 y emite `keypoints` [1, 63] (21 puntos clave en 3 coordenadas), `presence`, `handedness` y `world_keypoints` [1, 63] en coordenadas 3D normalizadas. El rol `embedder` (`gesture_embedder.om`) recibe los 21 puntos, la lateralidad y los world keypoints, y produce un vector `embedding` de 128 dimensiones. Sobre ese embedding se aplica `canned_gesture_classifier.npz`, una capa NumPy de 8 clases que no se ejecuta en la NPU.

Todos los tensores de entrada y salida son float32 y siguen un ABI fijado en el propio artefacto, que el cargador compara contra los descriptores de ACL en tiempo de carga. Los `.om` se generaron con `ascend-toolkit/8.3.RC1` para aarch64 mediante `atc.bin` con `--framework=5` (entrada ONNX) y `--soc_version=Ascend310P1`; cada `.om` incorpora embebido el comando ATC con el que se construyó. No se documenta el entrenamiento de los modelos base: se trata de conversiones de los TFLite de `gesture_recognizer.task` de MediaPipe (`hand_detector.tflite`, `hand_landmarks_detector.tflite`, `gesture_embedder.tflite` y `canned_gesture_classifier.tflite`), convertidos primero a ONNX y después a `.om`. No hay información sobre datos de entrenamiento, número de tokens, RLHF ni DPO, porque el dominio es visión por computador.

## Capacidades

- Detección de palma en imágenes con hasta 2016 cajas candidatas y puntuaciones asociadas.
- Estimación de 21 puntos clave por mano, en coordenadas de imagen y en coordenadas de mundo, más puntuación de presencia y lateralidad.
- Extracción de un embedding de gesto de 128 dimensiones a partir de los landmarks.
- Clasificación de gestos en 8 clases mediante la cabeza `canned_gesture_classifier.npz` (ejecutada en CPU, no en NPU).
- Ejecución verificada en Ascend 310P1 con CANN 8.3.RC1 bajo el runtime ACL.
- Doble ruta de integración: `inference_service` (roles `det`, `lm`, `embedder` en ese orden sobre una sesión ACL) y `ais_bench`.
- Carga con validación de manifiesto mediante `inference_manifest.load_inference_manifest(..., "ascend_310p")`.
- Verificación documentada de equivalencia: en pruebas con 5 tensores de semilla fija por modelo y 22 recortes de mano sobre un fotograma gris de 480x360, los 258 arrays de salida fueron idénticos entre backends (diferencia máxima absoluta 0) y las 22 etiquetas de gesto coincidieron.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni multimodalidad de texto.

## Casos de uso

- Espejo de mano diestra en el robot X2 dentro de IB-Robot: el paquete está empaquetado específicamente para `manipulation_execution.hand_perception.npu_hands`, de modo que el sistema lee la pose de la mano humana y la replica sobre la mano robótica.
- Clasificación de gestos en borde sobre Ascend 310P1: con `det`, `lm` y `embedder` en la NPU y la cabeza de 8 clases en CPU, se obtiene una etiqueta de gesto por fotograma sin salir del nodo, lo que evita enviar vídeo a la nube.
- Teleoperación de manos robóticas: los 21 landmarks y los `world_keypoints` proporcionan la cinemática necesaria para mapear la pose humana a articulaciones de una mano diestra; el embedding de 128 dimensiones permite filtrar gestos estables antes de ejecutar comandos.
- Control por gestos en robótica de laboratorio: integrando la clasificación de 8 clases con el framework IB-Robot, se pueden asignar comandos discretos (abrir, cerrar, señalar) a gestos reconocidos por el pipeline.
- Interfaz hombre-máquina en dispositivos empotrados: el bundle se instala en `<tree>/models/hand_mediapipe_310p` y se consume como servicio de inferencia, útil para estaciones de trabajo con NPU Ascend que necesitan percepción de manos sin dependencias de escritorio.
- Auditoría y reproducción de despliegues: al publicar SHA-256 de cada artefacto, el comando ATC embebido y la versión exacta de CANN, el paquete sirve como base reproducible para validar que un modelo convertido en planta coincide bit a bit con el evaluado.
- Selección de backend en pipelines existentes: los dos backends (`inference_service` y `ais_bench`) permiten cambiar el modo de ejecución sin modificar la lógica de percepción, útil para depurar en CPU/bench y ejecutar en nodo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es la prueba de equivalencia funcional del 2026-11-06 en una Ascend 310P1 real: 258 arrays de salida idénticos (diferencia máxima absoluta 0) entre los dos backends y 22/22 etiquetas de gesto iguales. No se publican latencias, throughput ni métricas de precisión (mAP, error de landmarks en píxeles, exactitud de gestos).

## Requisitos de hardware

- Acelerador obligatorio: Ascend 310P1 (`soc: Ascend310P1`), con runtime `acl` y ABI `cann-8.3.RC1`.
- Toolchain para reconstruir los `.om`: `ascend-toolkit/8.3.RC1` sobre aarch64 (`atc.bin`).
- VRAM/HBM: no disponible en la documentación; el tamaño del repositorio se declara como 0.0 GB, pero no se indican huellas de memoria de los `.om` en ejecución.
- GPU convencionales (A100, H100, RTX 4090): no aplicables; los artefactos son modelos offline de Ascend y no se distribuyen los ONNX de origen para ejecutarlos en otra plataforma.
- Cabeza clasificadora: `canned_gesture_classifier.npz` se ejecuta en CPU con NumPy, no en la NPU.
- Opciones de despliegue: `inference_service` con sesión ACL (roles `det`, `lm`, `embedder` en orden de ejecución) o `ais_bench`; el manifiesto `inference_manifest.json` (esquema v3) enruta la ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Plataforma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openEuler/hand_mediapipe_310p` | `.om` (Ascend) + `.npz` | Ascend 310P1, CANN 8.3.RC1 | No aplica | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| MediaPipe `gesture_recognizer.task` (modelo original) | `.tflite` | CPU/móvil con TFLite | No aplica | Apache-2.0 | google-ai-edge/mediapipe |
| Conversiones ONNX de referencia de MediaPipe Hand | `.onnx` | ONNX Runtime, CPU/GPU | No aplica | Apache-2.0 | Repositorios comunitarios; los usados aquí no se incluyen en el bundle |

No se dispone de datos comparativos de precisión ni de latencia entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye los ONNX de origen (`hand_detector.npu.onnx`, `hand_landmarks_detector.atc.onnx`, `gesture_embedder.atc.onnx`); sin ellos no se puede recompilar ni ejecutar fuera de Ascend 310P1.
- El ABI de tensores está verificado solo contra `cann-8.3.RC1` y `Ascend310P1`; usar otra versión de CANN u otro SoC no está soportado por la documentación.
- La cabeza clasificadora de 8 clases es una capa NumPy que no se ejecuta en la NPU: hay una parte del pipeline en CPU que debe considerarse en el despliegue.
- La validación funcional se basa en 5 tensores de semilla fija por modelo y 22 recortes de mano sobre fondo gris; no hay evaluación sobre conjuntos públicos ni métricas de precisión, por lo que no se puede asumir robustez en condiciones reales de iluminación, oclusión o manos parciales.
- El modelo base procede de MediaPipe y hereda sus sesgos de dominio (manos humanas en imagen RGB, gestos del conjunto "canned" de 8 clases); no hay información sobre sesgos demográficos evaluados.
- Riesgo de falsos positivos y de alucinación de landmarks en manos ocluidas: el campo `presence` ayuda a filtrar, pero no se documentan umbrales recomendados.
- No hay soporte multilingüe ni de texto; no es un modelo de lenguaje.
- El uso comercial está permitido por Apache-2.0, incluidos el empaquetado y los ficheros convertidos, pero conviene conservar atribución a MediaPipe y revisar las condiciones de los modelos TFLite originales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 2026-12-16: es un artefacto muy reciente y sin validación externa publicada.
- La ruta de integración depende de `inference_manifest` (esquema v3) y del framework IB-Robot; no hay API alternativa documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/openEuler/hand_mediapipe_310p
- Framework IB-Robot (AtomGit): https://atomgit.com/openeuler/IB_Robot
- MediaPipe (Google AI Edge): https://github.com/google-ai-edge/mediapipe
- Licencia de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
