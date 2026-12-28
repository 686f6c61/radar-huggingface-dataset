# sayakaaiart/gnm-v4-lite

## Resumen
`gnm-v4-lite` (ID de repositorio `sayakaaiart/gnm-v4-lite`) es un estimador ligero de parametros para la malla facial GNM Head v4 de Google, desarrollado por el usuario independiente sayakaaiart. A partir de una imagen o un video, devuelve los mismos cuatro arrays de parametros que la pipeline completa de Google (GMR v4 + GLR v4): coeficientes de expresion (383), coeficientes de identidad o forma de cabeza (253), matrices de rotacion (cuello, cabeza y ambos ojos) y traslacion de la raiz en camara, ademas de 729 landmarks 2D con su incertidumbre.

El modelo es relevante por su relacion tamano/rendimiento: resuelve la reestimacion de parametros 3DMM en CPU a unos 30 fps (34 ms por frame en un Ryzen 9 9900X con 4 hilos) con una descarga total de 38 MB frente a 1,87 GB de la pipeline de referencia. Todo el pipeline se distribuye en ONNX FP32 (con una variante FP16 para GPU), lo que permite ejecutarlo en entornos sin GPU y sin dependencias de frameworks pesados.

Es un proyecto independiente, no un lanzamiento de Google, creado para la aplicacion GNM Tracker. Se apoya en la malla y el modelo GNM v4 de Google (bajo licencia Apache-2.0) y anade un pequeno modelo neuronal (`params.onnx`, 1,9 MB) que convierte landmarks faciales en parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal de rango 64 para expresion + red neuronal pequena (capas ocultas de 192 y 128 unidades) para pose, distancia, mirada y forma de cabeza; pipeline ONNX con YuNet (deteccion), GLR v4 pequeno (landmarks, 729 puntos) y refinamiento geometrico |
| Parametros totales | No disponible (modelo principal de 1,9 MB en FP32; red neuronal pequena + regresion lineal de rango 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por frame, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP32 (landmarks, params y detector), FP16 (variante `landmarks_fp16.onnx` para GPU) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`landmarks.onnx`, `landmarks_fp16.onnx`, `params.onnx`, `face_detector.onnx`) y `geometry.npz` (malla reducida a 729 vertices) |

## Arquitectura y entrenamiento
El pipeline consta de cuatro etapas: `face_detector.onnx` (YuNet 2023mar, 0,2 MB) localiza la cara en el primer frame; `landmarks.onnx` (GLR v4 pequeno de Google, 33 MB en FP32 con tolerancia de 0,001 px frente al modelo LiteRT original) detecta 729 landmarks; `params.onnx` (1,9 MB) convierte esos landmarks en los parametros GNM; y `refine.py` corrige los parametros para ajustar la malla a los landmarks usando `geometry.npz` (2,5 MB). El unico requisito para usar `params.onnx` desde otro lenguaje es recibir `points` (N x 729 x 2, pixel de imagen completa, float32) y `camera_to_image` (N x 3 x 3, float32), devolviendo los cuatro arrays anteriores mas `valid`.

`params.onnx` combina un modelo lineal de rango 64 para los coeficientes de expresion y una pequena red neuronal (192 y 128 unidades ocultas) para pose, distancia, mirada y forma de cabeza. Ambas partes se entrenaron solo con landmarks: por un lado, landmarks sinteticos proyectados desde GNM Head v4 con formas, expresiones y poses aleatorias; por otro, los cuatro videos sinteticos de muestra de GNM de Google (400 frames y sus espejos), etiquetados por la pipeline completa. Los pesos no contienen imagenes y el entrenamiento no anadio grabaciones de personas reales. No se reporta uso de RLHF, DPO ni datos reales adicionales.

## Capacidades
- Estimacion de parametros 3DMM faciales desde imagen o video: expresion (383 valores), identidad/forma (253 valores), rotaciones de cuello, cabeza y ojos (4 matrices 3 x 3) y traslacion de raiz en metros.
- Seguimiento de cabeza y ojos con rotaciones jerarquicas (el cuello en espacio de camara; cabeza y ojos relativos a su articulacion padre).
- Deteccion de 729 landmarks faciales con estimacion de incertidumbre (`sigma`) por punto.
- Funcionamiento en CPU a ~30 fps (34 ms/frame con 4 hilos), apto para flujos en tiempo real sin GPU.
- Interfaz simple en Python (`Estimator`) y en ONNX para integracion en otros lenguajes.
- Soporte de FOV configurable (por defecto 60 grados diagonales) mediante `--fov` o matriz de camara personalizada.
- No es un modelo de texto ni admite tool calling, function calling ni agentes; no tiene modo de razonamiento think ni capacidades multilingues.

## Casos de uso
- Captura de animacion facial en tiempo real sin GPU: procesar la camara web a 30 fps en un portatil CPU-only, obteniendo rotaciones de cabeza y ojos para conducir un avatar 3D en una aplicacion de videollamada o streaming.
- Post-procesado de videos grabados: extraer curvas de expresion y pose (`--output clip.npz`) para retargeting de personajes en motores como Unity o Unreal, con un coste de almacenamiento y computo minimo (menos de 40 MB de dependencias frente a 1,87 GB).
- Aplicaciones moviles o edge: al ser ONNX de 0,1 GB de repositorio y funcionar en FP32 en CPU, es viable integrarlo en dispositivos con recursos limitados para filtros o efectos AR faciales.
- Gestion de avatares en entornos privados: el modelo no transmite datos fuera del dispositivo y no contiene imagenes de entrenamiento, por lo que encaja en flujos de privacidad estricta donde no se puede subir video a la nube.
- Analisis de expresiones en investigacion de interaccion humana: obtener 383 coeficientes de expresion y rotaciones para estudios de microexpresiones con datos etiquetados de forma reproducible, aceptando los sesgos documentados frente a sistemas ARKit.
- Conduccion de gestos faciales en videojuegos independientes: usar `ESTIMATOR` en un bucle de captura con un FOV configurable para mapear mirada y cabeceo a controles o dialogos.
- Prototipado rapido de herramientas de animacion: servir `params.onnx` desde otro lenguaje (C++, Rust o JavaScript con ONNX Runtime) recibiendo los landmarks de GLR v4, y validar resultados con el campo `valid` para descartar caras implausibles antes de integrarlos en produccion.

## Benchmarks y rendimiento
Los datos de la model card no son comparativas contra otros modelos 3DMM externos en metricas estandar, sino diferencias frente a la pipeline completa de Google (GMR + GLR grande + mismo refinamiento) sobre 31 clips generados por IA (8.282 frames no usados en entrenamiento). Menor es mejor:

| Diferencia media frente a pipeline completa | Solo `params.onnx` | Con `refine.py` |
|---|---:|---:|
| Expresiones (44 canales, escala 0-100) | 6,3 | 3,0 |
| Rotacion de cabeza | 0,8 grados | 0,6 grados |
| Mirada | 4,9 grados | 2,1 grados |
| Malla a landmarks (% tamano de cara) | 0,61 | 0,27 |
| Malla a landmarks en labios (% tamano de cara) | 0,57 | 0,10 |

Correlacion de movimiento frente a otros rastreadores:

| Correlacion del movimiento | Solo `params.onnx` | Con `refine.py` | Pipeline completa |
|---|---:|---:|---:|
| MediaPipe (mismos 31 clips) | 0,70 | 0,67 | 0,64 |
| iPhone ARKit (9 tomas webcam, una persona) | 0,50 | 0,53 | no medido |

Velocidad: mediana de 34 ms por frame en Ryzen 9 9900X con 4 hilos, incluyendo ~2 ms de refinamiento y sin decodificacion de video. No se aportan resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo; no se han publicado otros datos de rendimiento.

## Requisitos de hardware
- CPU: funciona en CPU a ~30 fps con 4 hilos (Ryzen 9 9900X reportado). Consumo de memoria no reportado, pero el tamano total de artefactos ONNX es ~35 MB en FP32.
- GPU: no se indica requisito; existe `landmarks_fp16.onnx` (17 MB) destinada a GPU, aunque `predict.py` no la usa y en CPU es mas lenta.
- No cabe en el paradigma de VRAM de modelos LLM; se ejecuta tanto en equipos consumer con CPU moderna como en GPU modestas mediante ONNX Runtime.
- Despliegue: ONNX Runtime (backend usado por `predict.py`), OpenCV para lectura de imagen/video, NumPy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia: 34 ms/frame (mediana); refinamiento ~2 ms. Throughput aproximado de 29-30 fps en CPU.
- FOV asumido de 60 grados diagonales; un FOV incorrecto afecta principalmente a la distancia y a la forma de la cabeza.

## Comparativa con modelos similares

| Modelo | Tamano descarga | Entrada | Parametros / salida | Licencia | CPU 30 fps |
|---|---|---|---|---|---|
| `gnm-v4-lite` | 38 MB | Imagen/video con rostro | 4 arrays (383 expr., 253 forma, 4 rotaciones, traslacion) + 729 landmarks | Apache-2.0 | Si (34 ms/frame) |
| Pipeline completa GMR v4 + GLR v4 (Google) | 1,87 GB | Imagen/video con rostro | Mismos 4 arrays, sin landmarks de incertidumbre | Apache-2.0 (segun licencia base) | No documentado |
| MediaPipe Face Landmarker | No disponible | Imagen/video | Landmarks faciales y blendshapes ARKit | Apache-2.0 | Si (no cuantificado en la ficha) |
| iPhone ARKit | No aplica (sistema cerrado) | Camara iPhone | Coeficientes ARKit | Propietaria | No aplica |

Frente a MediaPipe, `gnm-v4-lite` se presenta con correlacion de movimiento de 0,70 sobre los mismos 31 clips, y frente a ARKit con 0,50-0,53; frente a la pipeline completa de Google, su ventaja es el tamano (38 MB frente a 1,87 GB) y la ejecucion CPU a 30 fps. Como alternativa solo se dispone de los modelos base de Google (`google/gmr-v4`, `google/glr-v4`), que son el origen de los datos de comparacion anteriores.

## Limitaciones y advertencias
- Expresiones debiles: sonrisas que ARKit mide en 47 se estiman en ~20, y las mejillas hinchadas no se detectan.
- Lengua: la extension se subestima (45 frente a 65 en la pipeline completa en frames con lengua fuera).
- Casos no evaluados: vistas laterales amplias, gafas, manos delante de la cara y poca luz no se han evaluado por separado.
- Sesgos demograficos: solo se probo una persona real; el resto de caras de evaluacion son generadas por IA y no se midieron diferencias por edad, genero o tono de piel.
- Solo sigue una cara a la vez y no suaviza la salida, salvo un amortiguamiento ligero de la expresion en el refinamiento.
- Requiere landmarks producidos por GLR v4; los landmarks de MediaPipe u otros detectores no funcionan.
- No sirve para identificacion, vigilancia ni uso medico (indicado explicitamente por el autor).
- Limitacion de licencia: Apacha-2.0, uso comercial permitido siempre que se respete la atribucion; la malla GNM y los modelos base de Google tienen su propia licencia que debe comprobarse en sus repositorios.
- Sin garantias de produccion: proyecto independiente no oficial de Google y sin plan de mantenimiento declarado; validar con el campo `valid` y monitorizar estabilidad del seguimiento en videos largos.
- El FOV por defecto de 60 grados diagonales debe ajustarse a las caracteristicas reales de la camara para evitar errores de escala y distancia.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/sayakaaiart/gnm-v4-lite
- README en japones: https://huggingface.co/sayakaaiart/gnm-v4-lite/blob/main/README.ja.md
- Repositorio de la aplicacion GNM Tracker: https://github.com/sayaka-aiart/GNMTracker
- Modelo base GNM Head v4 de Google: https://huggingface.co/google/gnm-v4
- Modelo base GMR v4 de Google: https://huggingface.co/google/gmr-v4
- Modelo base GLR v4 de Google: https://huggingface.co/google/glr-v4
- Expression Mapper de Google: https://huggingface.co/google/gnm-expression-mapper-v4
