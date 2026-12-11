# tysirai/YuNet-FaceDet

## Resumen

YuNet-FaceDet es un modelo de deteccion de rostros publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/YuNet-FaceDet`. No se trata de un modelo de lenguaje, sino de un detector facial ligero basado en la arquitectura YuNet descrita por Wu y Yu en el articulo "YuNet: A Tiny Millisecond-level Face Detector" (Machine Intelligence Research, 2023). El modelo devuelve, para cada imagen de entrada, un conjunto de cajas delimitadoras, cinco puntos faciales (landmarks), puntuaciones de confianza y una mascara de validez.

El repositorio actua como una envoltura ("hosted") sobre los pesos originales de YuNet alojados en `opencv/opencv_zoo` en el commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4`. Es decir, no redistribuye los pesos, sino que los carga desde su repositorio de origen y los verifica mediante SHA-256. La interfaz se expone a traves de la libreria propietaria `tysirai`, que permite cargar el modelo con `tysirai.load("hf://tysirai/YuNet-FaceDet@v1")`.

Su relevancia radica en que ofrece una integracion estandarizada (entradas y salidas tipadas, con mascara de validez y padding por lote) de un detector facial milisegundo ya ampliamente utilizado en OpenCV, lo que facilita su uso en pipelines de vision por computador. El modelo esta entrenado sobre WIDER FACE (split de entrenamiento) y evaluado sobre el split de validacion, con resultados declarados de AP@easy 88,44, AP@medium 86,57 y AP@hard 75,04.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet (detector facial CNN ligero, segun paper de Wu y Yu, 2023) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos originales ONNX en opencv_zoo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors en el repo; carga ONNX externo desde opencv_zoo |

## Arquitectura y entrenamiento

YuNet es un detector facial de tipo CNN disenado para inferencia en milisegundos, pensado para ejecutarse en CPU y en dispositivos con recursos limitados. La envoltura de tysirai expone las salidas del modelo original de OpenCV: cajas en formato `x, y, w, h` en pixeles de la imagen de entrada, cinco landmarks faciales por rostro (`Tensor(B, N, 5, 2)`), puntuaciones de confianza (`Tensor(B, N)`) y una mascara booleana de validez (`Tensor(B, N) bool`). Las salidas se rellenan (padding) hasta el maximo numero de rostros del lote y se ordenan por puntuacion.

El entrenamiento se realizo sobre el split de entrenamiento de WIDER FACE (`CUHK-CSE/wider_face`), cuyos datos estan bajo licencia CC-BY-NC-ND-4.0 segun la model card. La evaluacion se realizo con la configuracion de opencv_zoo: imagen a su tamano original, umbral de puntuacion 0,3 y umbral de NMS 0,45. Los pesos no se copian en el repositorio: se cargan desde `opencv/opencv_zoo` en el commit `eb9f4f2d` y se verifica su integridad mediante SHA-256. El autor declara ademas un conjunto de fidelidad con tolerancias `atol`/`rtol` para cada salida (por ejemplo, `boxes` con atol 0,05 y rtol 0; `scores` con atol 0,001 y rtol 0).

## Capacidades

- Deteccion de rostros en imagenes, con cajas delimitadoras en formato `x, y, w, h` en pixeles.
- Localizacion de cinco landmarks faciales por rostro (ojos, nariz y comisuras de la boca, segun el esquema habitual de YuNet).
- Puntuaciones de confianza por deteccion y mascara de validez para filtrar resultados.
- Procesamiento por lotes con padding hasta el maximo numero de rostros del lote.
- Ordenacion de detecciones por puntuacion descendente.
- Inferencia en CPU (los outputs de fidelidad se generaron en CPU).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues, ya que es un modelo puramente de vision.

## Casos de uso

- Preprocesado en pipelines de reconocimiento facial: el modelo detecta rostros y devuelve landmarks que se pueden usar para alinear las caras antes de pasarlas a un modelo de embedding facial, mejorando la precision del reconocimiento.
- Anonimizacion automatica de imagenes: deteccion de rostros en lotes de fotografias para aplicar desenfoque o pixelado antes de publicar contenido, aprovechando la salida `boxes` y la mascara `valid`.
- Analisis de aforo y presencia en imagenes: conteo de rostros detectados por fotograma en sistemas de vision para retail o seguridad, gracias a la inferencia en CPU y a la baja latencia propia del diseno YuNet.
- Etiquetado y curacion de datasets: generacion automatica de cajas y landmarks sobre imagenes nuevas para acelerar el etiquetado humano en proyectos de vision por computador.
- Control de calidad en captura de documentos de identidad: verificacion de que existe exactamente un rostro valido y que sus landmarks estan dentro de margenes aceptables antes de aceptar una foto.
- Filtrado previo en sistemas de videovigilancia: descarte rapido de fotogramas sin rostros antes de invocar modelos mas costosos (reconocimiento, analisis de emociones), reduciendo el coste computacional global.
- Integracion en aplicaciones de escritorio o moviles mediante OpenCV: al cargar los pesos originales de `opencv_zoo`, el modelo puede desplegarse con el modulo `cv2.FaceDetectorYN` en entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre WIDER FACE (split de validacion, revision v1), fuente "TysirAI face-detection board 2026.1, run 3816dc43e196fb84". No estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| AP@easy | 88,44 |
| AP@medium | 86,57 |
| AP@hard | 75,04 |

Los mismos valores se repiten en la entrada "face/wider@v1 average" del leaderboard interno del autor. No se han publicado en la informacion disponible resultados comparativos con otros detectores faciales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser un detector ligero tipo YuNet, es compatible con ejecucion en CPU y consume muy poca memoria en GPU.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU y no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque no se aportan cifras oficiales.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/YuNet-FaceDet@v1")`); los pesos originales pueden usarse con OpenCV mediante `cv2.FaceDetectorYN` cargando el ONNX de `opencv_zoo` en el commit indicado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el paper de YuNet describe latencias del orden de milisegundos, pero no se aportan cifras concretas para esta envoltura.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de deteccion facial, marcando como "no disponible" los datos que no se pueden contrastar.

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/YuNet-FaceDet | Detector facial CNN (YuNet) | Imagenes; salida cajas + 5 landmarks | MIT (pesos), Apache-2.0 (codigo) | Hugging Face + opencv_zoo |
| OpenCV YuNet (original) | Detector facial CNN (YuNet) | Imagenes; salida cajas + 5 landmarks | MIT | opencv_zoo |
| MTCNN | Detector facial multi-etapa | Imagenes; cajas + 5 landmarks | MIT (implementaciones) | Multiples repositorios |
| RetinaFace | Detector facial con landmarks | Imagenes; cajas + 5 landmarks | MIT (implementaciones) | Multiples repositorios |

No se aportan cifras comparativas de AP entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados (`verified: false`); deben tomarse como orientativos.
- El modelo esta entrenado sobre WIDER FACE, cuyo split de entrenamiento tiene licencia CC-BY-NC-ND-4.0; esto puede condicionar el uso comercial de los pesos derivados, aunque los pesos publicados se declaren bajo MIT.
- La licencia de los pesos es MIT, pero el codigo de la envoltura es Apache-2.0 y los datos de entrenamiento son CC-BY-NC-ND-4.0; conviene revisar cada componente por separado antes de un uso en produccion.
- Es un detector facial puramente de vision: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- No se documentan sesgos demograficos, de iluminacion o de pose; al entrenarse sobre WIDER FACE, puede heredar los sesgos de ese conjunto (por ejemplo, menor rendimiento en rostros pequenos u ocluidos, reflejado en el AP@hard de 75,04).
- El modelo devuelve salidas con padding y mascara de validez; es responsabilidad del usuario filtrar por `valid` y por umbral de puntuacion.
- La dependencia de la libreria `tysirai` para cargar el modelo limita la portabilidad frente a usar directamente el ONNX de `opencv_zoo`.
- No se dispone de informacion sobre latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/YuNet-FaceDet
- Dataset de evaluacion (leaderboard): https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
- Dataset de entrenamiento: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Paper YuNet: Wu, Peng and Yu, YuNet: A Tiny Millisecond-level Face Detector, Machine Intelligence Research 20(5), 2023
- Codigo original de entrenamiento: https://github.com/ShiqiYu/libfacedetection.train
- Pesos originales en opencv_zoo: https://github.com/opencv/opencv_zoo/tree/eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet
- Repositorio opencv_zoo en Hugging Face: https://huggingface.co/opencv/opencv_zoo
