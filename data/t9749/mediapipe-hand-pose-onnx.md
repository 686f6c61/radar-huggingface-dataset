# t9749/mediapipe-hand-pose-onnx

## Resumen

`t9749/mediapipe-hand-pose-onnx` es un repositorio de modelos ONNX que recoge las conversiones a ONNX de los cuatro modelos internos de las tareas Hand Landmarker y Pose Landmarker (lite) de Google MediaPipe: `hand_detector.onnx`, `hand_landmarks.onnx`, `pose_detector.onnx` y `pose_lite.onnx`. El objetivo es ofrecer los modelos de detección de palmas, landmarks de mano (21 puntos), detección de personas y landmarks corporales (33 puntos) en un formato ligero que pueda ejecutarse con el runtime de ONNX Runtime sin depender del grafo de MediaPipe.

Los pesos originales son de Google, distribuidos bajo licencia Apache-2.0, y se mantienen a media precisión tal como se publicaron, con entradas y salidas en float32. Cada fichero consume una imagen RGB redimensionada a un tamaño fijo (192, 224 o 256 píxeles de lado) y devuelve cajas, key points o landmarks; el recorte, los anchors y la decodificación de cajas quedan a cargo del usuario, igual que en los grafos originales de MediaPipe.

Es relevante para desarrolladores que quieran integrar estimación de manos y pose en pipelines propios de visión por computador (C++, Python, C#, móvil) con ONNX Runtime, ya que evita llevar el runtime completo de MediaPipe y permite encadenar los cuatro modelos con lógica de recorte propia. La validación declarada por el autor frente a las tareas oficiales de MediaPipe en un pequeño conjunto de fotos reporta una distancia media de 1,3 % del tamaño de la mano en 10 manos y de 1,4 % en 1 cuerpo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales de detección y regresión de landmarks (MediaPipe), exportadas a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, sin contexto textual) |
| Tipos de cuantizacion | Pesos en media precisión (half) tal como se publicaron; entradas y salidas en float32. No se indican otras cuantizaciones |
| Idiomas soportados | no disponibles (modelos de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx) |

Tabla de ficheros incluidos y sus interfaces:

| Fichero | Entrada (RGB) | Salida |
|---|---|---|
| `hand_detector.onnx` | 192 x 192, rango 0..1 | Cajas de palma con 7 key points |
| `hand_landmarks.onnx` | 224 x 224, rango 0..1 | 21 puntos, presencia y lateralidad izquierda/derecha |
| `pose_detector.onnx` | 224 x 224, rango -1..1 | Cajas de persona con 4 key points |
| `pose_lite.onnx` | 256 x 256, rango 0..1 | 33 puntos corporales (más 2 para el siguiente recorte) y presencia |

El nombre de la entrada es `input_1` en los cuatro ficheros.

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna de cada red en la model card. Por los datos disponibles, se trata de las redes de detección y de regresión de landmarks que Google emplea en las tareas Hand Landmarker y Pose Landmarker (variante lite) de MediaPipe, convertidas a ONNX. Cada modelo opera sobre un recorte RGB de tamaño fijo y devuelve, según el caso, cajas con key points de anclaje o coordenadas de landmarks normalizados.

Tampoco se detallan los datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF, DPO u otras técnicas de ajuste), por lo que no se puede describir el proceso de entrenamiento original con cifras. El autor únicamente documenta que los pesos se conservan a media precisión y que las entradas y salidas son float32, y aporta una validación cualitativa frente a las tareas oficiales de MediaPipe: 10 manos con un error medio de 1,3 % del tamaño de la mano y 1 cuerpo con un error medio de 1,4 %.

## Capacidades

- Detección de palmas con 7 key points por mano (`hand_detector.onnx`), entrada 192 x 192 RGB en rango 0..1.
- Estimación de 21 landmarks por mano, con indicador de presencia y de lateralidad izquierda/derecha (`hand_landmarks.onnx`), entrada 224 x 224 RGB en rango 0..1.
- Detección de personas con cajas y 4 key points (`pose_detector.onnx`), entrada 224 x 224 RGB en rango -1..1.
- Estimación de 33 landmarks corporales más 2 puntos adicionales para el siguiente recorte y un indicador de presencia (`pose_lite.onnx`), entrada 256 x 256 RGB en rango 0..1.
- Ejecución multiplataforma mediante ONNX Runtime, sin depender del runtime de MediaPipe.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por tratarse de modelos puramente de visión.
- No se documentan capacidades de audio, vídeo o segmentación en la información disponible.

## Casos de uso

- Control gestual en aplicaciones de escritorio o web: ejecutar `hand_detector.onnx` sobre el fotograma de la cámara, recortar cada palma y pasar el recorte a `hand_landmarks.onnx` para obtener los 21 puntos y traducirlos a eventos de interacción (arrastrar, seleccionar, hacer zoom).
- Seguimiento de manos en tiempo real en móviles o sistemas embebidos: al ser modelos ONNX ligeros, se pueden desplegar con ONNX Runtime para Android, iOS o Linux sin el runtime completo de MediaPipe y con presupuesto de cómputo reducido.
- Análisis ergonómico y de postura en entornos industriales: encadenar `pose_detector.onnx` y `pose_lite.onnx` sobre vídeo de cámara fija para medir ángulos articulares de los trabajadores y detectar posturas de riesgo.
- Rehabilitación y fisioterapia remota: usar los 33 landmarks corporales para cuantificar rangos de movimiento en sesiones guiadas por vídeo, registrando trayectorias y comparándolas entre sesiones.
- Etiquetado automático de datasets de visión: procesar lotes de imágenes para pre-anotar key points de manos y cuerpos antes de la revisión humana, acelerando la creación de conjuntos de datos para entrenar modelos propios.
- Filtrado y preprocesado en pipelines de vídeo: usar `hand_detector.onnx` y `pose_detector.onnx` como etapa de detección barata que decide qué fotogramas o regiones pasan a modelos más costosos de reconocimiento de acciones o gestos.
- Integración en aplicaciones de realidad aumentada o efectos: superponer objetos o efectos visuales anclados a los landmarks de la mano o del cuerpo en tiempo real con las coordenadas que devuelven los modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor únicamente reporta una validación frente a las tareas oficiales de MediaPipe sobre un conjunto pequeño de fotos:

| Prueba | Casos | Error medio |
|---|---|---|
| Hand Landmarker frente a MediaPipe Tasks | 10 manos | 1,3 % del tamaño de la mano |
| Pose Landmarker (lite) frente a MediaPipe Tasks | 1 cuerpo | 1,4 % |

No hay datos de MMLU, HumanEval, GSM8K ni métricas equivalentes, ya que estos modelos no son de lenguaje. Tampoco se reportan métricas de latencia o throughput. El tamaño del repositorio figura como 0.0 GB en la información de Hugging Face, lo que impide estimar el tamaño real de los pesos a partir de ese dato.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Al tratarse de redes de detección y regresión para entradas de 192 a 256 píxeles con pesos en media precisión, el consumo de memoria de inferencia es pequeño y debería caber en GPUs de gama baja y en aceleradores de borde, pero no se publican cifras.
- GPU recomendadas: no se indican en la información disponible. Dado el tamaño reducido de las entradas y la naturaleza de los modelos, cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, TensorRT) debería ser suficiente; no hay recomendaciones específicas del autor.
- Compatibilidad con GPU de consumo: no confirmada con datos. Por el tamaño de entrada (hasta 256 x 256) y el tipo de red, es razonable esperar que quepa en GPUs de consumo e incluso en CPU, pero el autor no aporta mediciones.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT, CoreML, NNAPI), y conversión adicional a otros formatos compatibles con ONNX si se requiere. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `t9749/mediapipe-hand-pose-onnx` | Conversión ONNX de modelos MediaPipe | 192-256 px RGB | Cajas con key points, 21 landmarks de mano, 33 landmarks corporales | Apache-2.0 | Hugging Face, ONNX |
| MediaPipe Hand Landmarker (oficial de Google) | Tarea MediaPipe con modelos TFLite | Variable, gestionada por el grafo de MediaPipe | 21 landmarks de mano, lateralidad, presencia | Apache-2.0 | Google AI Edge |
| MediaPipe Pose Landmarker (lite, oficial de Google) | Tarea MediaPipe con modelos TFLite | Variable, gestionada por el grafo de MediaPipe | 33 landmarks corporales, presencia | Apache-2.0 | Google AI Edge |
| Otros modelos de pose como YOLO-Pose o MoveNet | Redes de detección de key points por imagen | 192-640 px según variante | 17 key points típicos (COCO) u otros esquemas | Variable según modelo | Diversas |

La ventaja del repositorio frente a las tareas oficiales de MediaPipe es que expone los cuatro modelos como ficheros ONNX independientes, lo que permite usar ONNX Runtime y controlar el recorte y la decodificación de cajas. La contrapartida es que el usuario debe replicar esa lógica de recorte y anchors que MediaPipe resuelve internamente.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación sistemática más allá del pequeño conjunto de fotos del autor (10 manos y 1 cuerpo), por lo que la precisión en condiciones reales y diversos dominios no está caracterizada.
- Riesgo de error en manos o cuerpos parcialmente ocluidos, con guantes, en condiciones de poca luz o con ángulos extremos; estos modelos están pensados para recortes concretos y dependen de una etapa de detección y recorte correcta.
- El usuario debe implementar el recorte, la generación de anchors y la decodificación de cajas por su cuenta, siguiendo la lógica de los grafos de MediaPipe; una implementación incorrecta de esa etapa degrada los resultados.
- Los modelos no procesan texto, audio ni vídeo de forma directa ni tienen capacidades multilingües.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, con obligación de mantener avisos de licencia y atribución; los modelos originales son de Google.
- Los pesos se mantienen en media precisión sin documentar un proceso de cuantización adicional; no hay garantías publicadas sobre la estabilidad numérica en todos los runtimes ONNX.
- El repositorio figura con 0 descargas y 0 likes y un tamaño declarado de 0.0 GB, lo que sugiere que la subida puede estar incompleta o que las métricas no están actualizadas; conviene verificar los ficheros antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t9749/mediapipe-hand-pose-onnx
- MediaPipe Hand Landmarker (Google AI Edge): https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- MediaPipe Pose Landmarker (Google AI Edge): https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
