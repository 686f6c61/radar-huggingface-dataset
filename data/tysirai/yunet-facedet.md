# tysirai/YuNet-FaceDet

## Resumen
YuNet-FaceDet v2 es un modelo de deteccion de rostros publicado por tysirai, que empaqueta como modulo "hosted" los pesos del detector YuNet de OpenCV Zoo y su grafo de inferencia. Resuelve la deteccion de caras con localizacion de bounding boxes, cinco puntos de referencia faciales (landmarks) y puntuaciones de confianza, todo en una unica pasada y en tiempo de milisegundos, lo que lo hace adecuado para pipelines de vision en tiempo real.

El detector original proviene del articulo de Wu y Yu "YuNet: A Tiny Millisecond-level Face Detector" (Machine Intelligence Research, 2023) y fue entrenado sobre el conjunto WIDER FACE. La version v2 de este repositorio no copia los pesos, sino que los carga desde el repositorio `opencv/opencv_zoo` en un commit fijado, verificando el SHA-256 del archivo ONNX. Es relevante ahora como ejemplo de empaquetado reproducible de modelos hosted: interfaz tipada, parametros de umbral ajustables y conjunto de fidelidad documentado, sobre un detector ligeramente dimensionado y con licencia MIT en los pesos.

El modelo no es un transformer ni un modelo de lenguaje: es un detector convolutional orientado a imagenes, sin soporte de texto ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector convolutional tipo YuNet (red ligera con prediccion de boxes y landmarks; detalles finos no disponibles) |
| Parametros totales | no disponible (no se reporta el conteo; el ONNX externo es de tamano reducido al tratarse de un detector "tiny") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada `image` con parametro `max_size`) |
| Tipos de cuantizacion | no disponible (se distribuye un ONNX FP32 cargado desde OpenCV Zoo) |
| Idiomas soportados | no disponible (no es un modelo de texto; la salida no depende del idioma de la imagen) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors en el repo (0.0 GB) con pesos externos ONNX servidos desde `opencv/opencv_zoo` en el commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4` |

## Arquitectura y entrenamiento
YuNet es un detector de caras convolutional disenado para ser minilimo en computo y latencia (de ahi "tiny millisecond-level"), siguiendo la linea de detectores ancla libres de tipo single-stage: produce simultaneamente cajas, puntuaciones y cinco landmarks faciales por rostro. En esta ficha no se detalla el numero de capas, canales ni resolucion de entrada; la model card solo remite al articulo original y al codigo de entrenamiento en `ShiqiYu/libfacedetection.train`.

El entrenamiento se realizo sobre la particion train de WIDER FACE (`CUHK-CSE/wider_face`). No se documentan datos de RLHF, DPO ni tecnicas de ajuste por preferencias; tampoco se reportan numero de tokens ni epocas, al no ser un modelo de lenguaje. La innovacion practica de esta v2 es de empaquetado: la interfaz expone `score_threshold`, `nms_threshold` y `max_size` como parametros configurables, los resultados se rellenan hasta el maximo de caras del lote y se ordenan por puntuacion con una mascara `valid`, y se publica un conjunto de fidelidad con tolerancias (`atol`/`rtol`) para comparar boxes, landmarks, scores y la mascara.

## Capacidades
- Deteccion de rostros en imagenes: devuelve cajas en pixeles de la imagen de entrada con formato x, y, w, h.
- Localizacion de cinco landmarks faciales por rostro, con tensor de forma `(B, N, 5, 2)`.
- Puntuacion de confianza por deteccion y mascara booleana `valid` para indicar detecciones reales frente al relleno.
- Procesamiento por lotes de imagenes mediante el slot de entrada `images`, con relleno al maximo de caras del lote y ordenacion por score.
- Control de posprocesado mediante umbral de puntuacion, umbral de NMS y tamano maximo de imagen.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, multilingue ni audio.
- La inferencia puede ejecutarse en CPU, segun indica la propia model card al referirse a la generacion de salidas de fidelidad.

## Casos de uso
- Control de acceso y biometria en puerta: el detector localiza caras y sus cinco landmarks con latencia de milisegundos, lo que permite alimentar un pipeline de reconocimiento facial o de estimacion de pose antes de comparar plantillas.
- Desenfoque automatico de rostros en video: ejecutando el modelo por fotograma con `score_threshold` bajo se obtienen cajas para aplicar un blur posterior, util en cumplimiento de privacidad sobre material grabado.
- Analisis de aforo y conteo de personas: el grafo devuelve un tensor de detecciones ya ordenado por score y con mascara `valid`, de modo que la cuenta de caras validas por fotograma sirve directamente como metrica de ocupacion.
- Recortes automaticos para avatares y redes sociales: a partir de las cajas y landmarks se centra el recorte y se alinea la cara, algo habitual en flujos de subida de perfil.
- Preprocesado para modelos de vision de mayor coste: funciona como etapa de cribado que reduce la region de interes de un detector o clasificador facial mas pesado, evitando procesar la imagen completa.
- Efectos y filtros en tiempo real: en un navegador o en un cliente de escritorio, los landmarks permiten anclar filtros de realidad aumentada sin cargar un detector grande.
- Datasets y anotacion semi-automatica: generar cajas y landmarks preliminares sobre imagenes para revision humana, ajustando umbrales para priorizar cobertura o precision.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la configuracion de evaluacion de `opencv_zoo` (imagen a su tamano original, `score_threshold` 0.3 y `nms_threshold` 0.45), pero no incluye metricas de precision ni de exactitud.

## Requisitos de hardware
- VRAM estimada: no se reporta; por el tipo de modelo (detector "tiny" en ONNX) es muy reducida y la inferencia puede hacerse en CPU, segun la model card.
- GPU recomendadas: no disponibles; el modelo no exige aceleracion por GPU y puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, una RTX 4090) lo ejecutaria con holgura, aunque no hay dado publicado sobre ello.
- Cabe en GPU consumer: si, previsiblemente en cualquier tarjeta con soporte de ejecucion de ONNX/PyTorch, tambien en CPU y en dispositivos de borde; no hay datos cuantitativos.
- Opciones de despliegue: el runtime `tysirai` con `tysirai.load("hf://tysirai/YuNet-FaceDet@v2")`, o el propio ONNX de `opencv/opencv_zoo` mediante OpenCV DNN y otros ejecutores ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: no disponibles en cifras; el articulo original describe el detector como de latencia de nivel de milisegundos, pero la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/YuNet-FaceDet v2 | no disponible | imagen con parametro `max_size` | no disponible | MIT (pesos), Apache-2.0 (codigo), datos CC-BY-NC-ND-4.0 | Hugging Face, 1608 descargas |
| YuNet (opencv_zoo, original) | no disponible | imagen | no disponible en esta informacion | MIT | GitHub `opencv/opencv_zoo` y OpenCV |
| Alternativas de deteccion facial (RetinaFace, MTCNN, BlazeFace) | no disponible | no aplica | no disponible en esta informacion | distintas, no verificadas | publicas, no verificadas aquí |

No se han encontrado datos comparativos de rendimiento en la informacion disponible, por lo que la comparativa se limita a empaquetado y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan. Los datos de entrenamiento son WIDER FACE, que involucra distribucion de escenas reales no descrita aqui; no hay analisis de sesgos publicado en la informacion disponible.
- Riesgo de falsos positivos y negativos: la detectabilidad depende de `score_threshold`, `nms_threshold` y `max_size`; los umbrales por defecto no se detallan en la ficha, salvo la configuracion de evaluacion de `opencv_zoo` (0.3 y 0.45).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene capacidades multilingues. El rendimiento en imagenes de baja resolucion, rostros ocluidos o angulos extremos no se documenta.
- Licencias: los pesos se declaran MIT y el codigo Apache-2.0, pero los datos de entrenamiento (WIDER FACE) son CC-BY-NC-ND-4.0, es decir, no comercial y sin derivadas. Si se planea un uso comercial conviene revisar la cadena de licencias, ya que los datos pueden condicionar el uso comercial de los pesos derivados.
- Dependencia externa: los pesos no se copian en el repositorio; el grafo los descarga desde `huggingface.co/opencv/opencv_zoo` en el commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4` y verifica el SHA-256. En despliegues sin red, reproduce y fija ese archivo ONNX.
- El repositorio ocupa 0.0 GB, por lo que su descarga no incluye el onnx; no lo interpretes como un error ni como ausencia de pesos.
- Fidelidad: las tolerancias publicadas (`atol` 0.05 para boxes y landmarks, 0.001 en scores, 0 en `valid`) corresponden a escenas dibujadas procesadas en CPU, no a un banco de pruebas sobre imagenes reales de WIDER FACE.
- Caveat de produccion: no hay informacion sobre versiones de runtime, latencia P99, ni rendimiento bajo lotes grandes; las salidas estan rellenadas al maximo de caras del lote, asi que consume siempre la mascara `valid` y no asumas que N es constante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/YuNet-FaceDet
- Repositorio de pesos originales (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet
- Repositorio de pesos en Hugging Face: https://huggingface.co/opencv/opencv_zoo
- Codigo de entrenamiento: https://github.com/ShiqiYu/libfacedetection.train
- Ejemplos y ficheros de muestra: https://github.com/tysirai/examples
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Articulo: Wu, Peng y Yu, YuNet: A Tiny Millisecond-level Face Detector, Machine Intelligence Research 20(5), 2023 (sin URL directa en la informacion disponible)
