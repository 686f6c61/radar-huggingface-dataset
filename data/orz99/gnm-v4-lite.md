# orz99/gnm-v4-lite

## Resumen

GNM v4 Lite es un estimador ligero de parámetros para GNM Head v4, el modelo de malla facial 3D de Google. Lo publica el usuario independiente `orz99` en Hugging Face, no es un lanzamiento oficial de Google y está pensado para el proyecto GNMTracker. A partir de una imagen o un vídeo con un rostro humano, devuelve los coeficientes de expresión, identidad (forma de la cabeza), rotaciones de cuello, cabeza y ojos, translación de cámara, y 729 puntos de referencia con su incertidumbre.

La pieza central es `params.onnx`, un modelo de apenas 1,9 MB que convierte los 729 puntos de referencia (obtenidos con GLR v4 de Google) en parámetros GNM. Se acompaña de un detector de rostros YuNet (0,2 MB), un extractor de puntos de referencia de 33 MB en FP32 y una tabla de geometría reducida de 2,5 MB, todo empaquetado en ONNX para ejecutarse en CPU a unos 30 fps. La descarga total ronda los 38 MB, frente a los 1,87 GB del pipeline completo con GMR.

Es relevante porque demuestra que el seguimiento facial 3D con espacios de expresiones tipo ARKit puede funcionar en CPU con un modelo mínimo, y porque reporta métricas de fidelidad frente al pipeline completo (diferencia media de 3,0 en expresiones en escala 0-100 con refinamiento). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX: YuNet (detección) + GLR v4 pequeño (729 landmarks) + `params.onnx` (regresión lineal de rango 64 para expresión y red neuronal MLP de 192 y 128 unidades ocultas para pose, distancia, gaze y forma de cabeza); tasa de 30 fps en CPU |
| Parámetros totales | No disponible (el repo completo ocupa 0,1 GB; `params.onnx` pesa 1,9 MB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa fotogramas individuales en secuencia; sin ventana temporal explícita) |
| Tipos de cuantización | FP32 en `params.onnx`, `landmarks.onnx` y `geometry.npz`; FP16 en `landmarks_fp16.onnx` (no usado por defecto) |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`face_detector.onnx`, `landmarks.onnx`, `landmarks_fp16.onnx`, `params.onnx`) y NumPy npz (`geometry.npz`) |

## Arquitectura y entrenamiento

El pipeline encadena cuatro etapas: YuNet (`face_detector.onnx`, 0,2 MB) detecta el rostro en el primer fotograma; el GLR v4 pequeño de Google (`landmarks.onnx`, 33 MB en FP32) extrae 729 puntos de referencia; `params.onnx` transforma esos puntos en el vector de parámetros GNM; y `refine.py` ajusta los parámetros para que la malla encaje con los puntos usando `geometry.npz`. Este último archivo contiene la malla GNM Head reducida a los 729 vértices de referencia.

`params.onnx` combina un modelo lineal de rango 64 para los coeficientes de expresión y una red neuronal pequeña (192 y 128 unidades ocultas) para pose, distancia, gaze y forma de la cabeza. El entrenamiento se hizo solo con puntos de referencia: puntos sintéticos proyectados desde GNM Head v4 con formas, expresiones y poses aleatorias, más los cuatro vídeos sintéticos de muestra de Google (400 fotogramas y sus espejos), etiquetados por el pipeline completo. Los pesos no contienen imágenes ni se añadieron grabaciones de personas reales.

Las cuatro salidas (expresión de 383 coeficientes, identidad de 253, cuatro matrices de rotación 3×3 para cuello, cabeza y ojos, y translación en metros con ejes X derecha, Y abajo, Z adelante) coinciden en formato con las de GMR v4 de Google. La cámara se asume con FOV diagonal de 60°, configurable con `--fov` o una matriz 3×3.

## Capacidades

- Estimación monocular de parámetros faciales 3D desde una foto o un vídeo en CPU a unos 30 fps.
- Separación explícita entre expresión (383 coeficientes ARKit-style reducidos) y forma de la cabeza (253 coeficientes GNM v4).
- Seguimiento de rotación de cuello, cabeza y ambos ojos individualmente, más gaze estimado.
- 729 puntos de referencia en píxeles con mapa de incertidumbre `sigma`.
- Ajuste de distancia y tamaño real en metros mediante la translación de cámara.
- Modo con refinamiento geométrico (`refine.py`) o sin él (`--no-refine`), útil cuando la malla debe ajustarse visualmente al rostro.
- Integración ONNX portable a otros lenguajes: `params.onnx` acepta `points` (N×729×2) y `camera_to_image` (N×3×3) y devuelve las cuatro matrices más una bandera `valid`.
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades lingüísticas (es un modelo de visión).

## Casos de uso

- Seguimiento facial en tiempo real en CPU: aplicaciones de VTuber o avatares en escritorio que no tienen GPU. Con 34 ms por fotograma (Ryzen 9 9900X, 4 hilos), mantiene unos 30 fps sobre un solo rostro.
- Reconstrucción 3D de cabeza para experimentos de visión por computador: extrae coeficientes GNM compatibles con el pipeline GMR completo, permitiendo reutilizar el mismo código de renderizado o análisis al cambiar la huella de memoria de 1,87 GB a 38 MB.
- Anonimización y avatares de vídeo: sobre los 253 coeficientes de identidad se puede retargetear a un personaje virtual sin tocar la expresión, sustituyendo el rostro original en el frame con la malla GNM.
- Análisis de gestos y expresión facial: los 383 coeficientes de expresión con correlación 0,67 frente a MediaPipe permiten monitorizar cambios de expresión en clips de personas en webcam, por ejemplo en estudios de interacción o coaching.
- Prototipado rápido en entornos sin GPU (CI, portátiles, Raspberry Pi con decente CPU): el modelo solo requiere ONNX Runtime y NumPy, sin dependencias de CUDA.
- Integración en pipelines móviles o web mediante ONNX: el archivo `params.onnx` de 1,9 MB puede llamarse desde C#, Java o JavaScript pasando los 729 puntos; la limitación es que los puntos deben provenir de GLR v4, no de MediaPipe u otros detectores.
- Seguimiento de cabezas y mirada en aplicaciones de accesibilidad: la salida de gaze y rotaciones permite controlar el cursor o señalar zonas de pantalla sin hardware dedicado.

## Benchmarks y rendimiento

No hay ground truth 3D. Las tablas siguientes comparan el resultado con otros sistemas y con el pipeline completo (GMR + GLR grande + el mismo refinamiento) sobre 31 clips generados con IA (8.282 fotogramas, ninguno usado en entrenamiento). Menor es mejor.

| Diferencia media | Solo `params.onnx` | Con `refine.py` |
|---|---:|---:|
| 44 expresiones, escala 0–100 | 6,3 | 3,0 |
| Rotación de cabeza | 0,8° | 0,6° |
| Gaze | 4,9° | 2,1° |
| Malla a landmarks, % del tamaño de cara | 0,61 | 0,27 |
| Malla a landmarks en los labios, % del tamaño de cara | 0,57 | 0,10 |

| Correlación del movimiento | Solo `params.onnx` | Con `refine.py` | Pipeline completo |
|---|---:|---:|---:|
| MediaPipe (mismos 31 clips) | 0,70 | 0,67 | 0,64 |
| iPhone ARKit (9 tomas webcam de una persona) | 0,50 | 0,53 | no medido |

Velocidad medida: 34 ms por fotograma (mediana) en Ryzen 9 9900X con 4 hilos, de los que unos 2 ms corresponden al refinamiento. La decodificación de vídeo no está incluida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia solo en CPU viable: el pipeline pesa unos 38 MB en disco y no requiere GPU.
- Latencia medida: 34 ms por fotograma (mediana) en Ryzen 9 9900X con 4 hilos; equivale a unos 29–30 fps, sin contar decodificación de vídeo.
- Memoria RAM: no se publica una cifra exacta; con modelos ONNX de 34 MB totales (33 + 1,9 + 0,2) y buffers de fotograma, es esperable por debajo de 1 GB, aunque este dato no está en la información disponible.
- GPU recomendada: no aplica ni la recomienda el autor. Existe `landmarks_fp16.onnx` (17 MB) pensado para GPUs, pero `predict.py` no lo usa y en CPU es más lento.
- Opciones de despliegue: ONNX Runtime (`predict.py`, `Estimator`), uso directo de `params.onnx` desde otros lenguajes con `onnxruntime`; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Encaje en GPU de consumo: no es necesario; el caso de uso declarado es CPU. Tampoco hay información sobre GPUs de consumo concretas.

## Comparativa con modelos similares

| Modelo | Tamaño repositorio | Salidas | Velocidad | Licencia | Notas |
|---|---|---|---|---|---|
| GNM v4 Lite (este modelo) | 0,1 GB (38 MB en runtime) | 383 expresión, 253 identidad, 4 rotaciones, traducción, 729 landmarks | 30 fps en CPU (34 ms/frame) | Apache 2.0 | Entrenado solo con landmarks sintéticos; 729 puntos obligatorios de GLR v4 |
| GMR v4 (Google) | 1,87 GB citado en la model card | Las mismas cuatro matrices | No disponible | No disponible | Pipeline completo de referencia; más grande y dependiente de GLR grande |
| MediaPipe Face Mesh | No disponible | Landmarks faciales | No disponible | No disponible | En la prueba de correlación con GNM v4 Lite obtiene 0,70 (solo `params.onnx`) y 0,64 (pipeline completo) |
| iPhone ARKit | No disponible (integrado en iOS) | Coeficientes ARKit | No disponible | No disponible | En 9 tomas webcam de una persona, correlación 0,50–0,53; las sonrisas de intensidad 47 se estimaron en torno a 20 |

## Limitaciones y advertencias

- Expresiones fuertes se atenúan: en las tomas de iPhone, sonrisas de 47 se estimaron en torno a 20; las mejillas infladas no se detectaron.
- La lengua se extiende menos que en el pipeline completo (45 frente a 65 en fotogramas con lengua fuera).
- No se evaluaron por separado vistas laterales grandes, gafas, manos delante de la cara ni iluminación pobre.
- Solo se ha probado con una persona real; el resto de rostros de evaluación son generados por IA. No se midieron diferencias por edad, género ni tono de piel.
- Sigue un único rostro y no suaviza la salida salvo un ligero amortiguamiento de la expresión durante el refinamiento.
- La cámara se asume con FOV diagonal de 60°; si no se ajusta con `--fov` o matriz, la distancia y la forma de la cabeza son los parámetros más afectados.
- Los landmarks tienen que venir de GLR v4. Usar puntos de MediaPipe u otros detectores no funciona.
- Riesgo de salida inválida en casos implausibles: la salida `valid` devuelve falso, pero no hay descripción de cómo usarlo en producción.
- No está destinado a identificación, vigilancia ni uso médico (explicitado por el autor).
- Licencia Apache 2.0, sin restricciones adicionales para uso comercial según la model card.
- El modelo es un proyecto independiente, no un lanzamiento de Google; la model card original está en inglés y hay una traducción japonesa en `README.ja.md`.

## Enlaces

- Hugging Face: https://huggingface.co/orz99/gnm-v4-lite
- Modelo base GNM Head v4 de Google: https://huggingface.co/google/gnm-v4
- GMR v4 de Google (referencia de salidas): https://huggingface.co/google/gmr-v4
- GLR v4 de Google (modelo base y extractor de puntos): https://huggingface.co/google/glr-v4
- Expression Mapper de Google (evaluación): https://huggingface.co/google/gnm-expression-mapper-v4
- Repositorio GNMTracker: https://github.com/sayaka-aiart/GNMTracker
- README en japonés: https://huggingface.co/orz99/gnm-v4-lite/blob/main/README.ja.md
