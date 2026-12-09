# pshetye/opencv-face_detection_yunet

## Resumen

`pshetye/opencv-face_detection_yunet` es un espejo (mirror) sin modificaciones del modelo de deteccion de rostros YuNet distribuido originalmente por el equipo de OpenCV en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un detector de caras especializado en formato ONNX, pensado para integrarse en el modulo `cv2.FaceDetectorYN` de OpenCV. El repositorio lo mantiene el usuario `pshetye` con el unico proposito de garantizar la disponibilidad y la integridad de los ficheros para la plataforma TinyBench.Tools, que verifica cada fichero mediante SHA-256 antes de usarlo.

El modelo resuelve una tarea acotada y bien definida: localizar rostros humanos en imagenes y devolver, para cada deteccion, la caja delimitadora, cinco puntos clave faciales (ojos, nariz y comisuras de la boca) y una puntuacion de confianza. Su relevancia practica reside en que es un detector ligero (232.589 bytes, aproximadamente 0,23 MB) que funciona en tiempo real incluso en CPU, lo que lo convierte en una pieza habitual en pipelines de vision por computador para preprocesado facial, control de acceso, analitica de video o sistemas de seguimiento.

La informacion disponible es muy limitada: el repositorio no incluye model card tecnica propia, no declara idiomas, no expone pipeline en Hugging Face y no publica resultados de benchmarks. Todo lo que se puede afirmar con rigor procede del nombre del fichero (`face_detection_yunet_2023mar.onnx`), de la licencia MIT y de la referencia al proyecto OpenCV original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de rostros (YuNet, segun la nomenclatura del fichero); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye un unico fichero ONNX de 232.589 bytes |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`face_detection_yunet_2023mar.onnx`) |

## Arquitectura y entrenamiento

El fichero distribuido es `face_detection_yunet_2023mar.onnx`, un grafo ONNX de 232.589 bytes. Por el nombre y por el ecosistema en el que se integra, corresponde al detector YuNet que OpenCV incorpora a traves de `cv2.FaceDetectorYN`, orientado a deteccion de caras con regresion de cajas y de cinco puntos clave faciales. La informacion proporcionada no detalla la topologia interna (numero de capas, canales, funcion de perdida), el volumen de datos de entrenamiento ni si se aplicaron tecnicas de aumento de datos o destilacion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes utilizadas, la composicion demografica del corpus ni posibles fases de ajuste fino. El repositorio es un espejo byte a byte del original en la revision `3cc26e7f1014a5ee5d74a42acee58bafc9d0a310`, por lo que cualquier detalle de entrenamiento habria que consultarlo en el repositorio original de OpenCV, no incluido en esta ficha.

## Capacidades

- Deteccion de rostros en imagenes: devuelve cajas delimitadoras con puntuacion de confianza por cada cara detectada.
- Localizacion de cinco puntos clave faciales por rostro (ojos, nariz y comisuras de la boca), segun la convencion habitual de YuNet en OpenCV.
- Inferencia en CPU y en GPU mediante el runtime ONNX y la API `cv2.FaceDetectorYN` de OpenCV.
- Modelo de un solo fichero, sin dependencias de tokenizador ni de configuracion adicional.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general (captioning, VQA), tool calling ni agentes multi-paso.
- No dispone de capacidades multilingues ni de modo de razonamiento (thinking mode).
- No se documentan capacidades de reconocimiento de identidad, emociones, edad o genero; solo deteccion y puntos clave.

## Casos de uso

- Preprocesado en pipelines de reconocimiento facial: el detector localiza y recorta el rostro y sus cinco puntos clave antes de pasarlo a un modelo de embeddings faciales, lo que permite alinear la cara y mejorar la precision del reconocimiento posterior.
- Analitica de video en tiempo real: al ser un modelo de ~0,23 MB ejecutable en CPU, puede procesar fotogramas de camaras de vigilancia o de aforo para contar personas o medir presencia sin necesidad de GPU.
- Control de acceso y verificacion de presencia: integrado en aplicaciones de escritorio o web (via OpenCV.js), permite comprobar que hay un rostro real frente a la camara antes de iniciar un proceso de autenticacion.
- Moderacion y anonimizacion de imagenes: deteccion de caras para aplicar desenfoque automatico en fotos subidas por usuarios, cumpliendo requisitos de privacidad (por ejemplo, RGPD) antes de almacenar o publicar el contenido.
- Automatizacion de fotografia y edicion: encuadre automatico, recorte inteligente y correccion de orientacion en aplicaciones de retoque fotografico, usando los cinco puntos clave para alinear los ojos y la boca.
- Sistemas de seguimiento (tracking) multi-camara: el detector actua como etapa de propuesta inicial de rostros que alimenta un tracker (por ejemplo, SORT o ByteTrack) en aplicaciones de videovigilancia o analisis de flujo de personas.
- Prototipado rapido en investigacion: al ser un unico fichero ONNX con licencia MIT, se puede integrar en cuadernos y experimentos de vision por computador sin coste de licencia ni infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo sin model card tecnica y no incluye metricas de precision (por ejemplo, WIDER Face), latencia ni throughput. Cualquier cifra de rendimiento habria que obtenerla experimentalmente o consultando la documentacion del proyecto OpenCV original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero ONNX ocupa 232.589 bytes y el grafo es muy pequeno, por lo que la huella de memoria es minima.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta con soporte CUDA o DirectML es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100), pero el cuello de botella no sera el modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde (Raspberry Pi, moviles con OpenCV.js), dada su naturaleza ligera.
- Opciones de despliegue: OpenCV (`cv2.FaceDetectorYN`), ONNX Runtime (CPU, CUDA, DirectML, TensorRT), OpenCV.js en navegador, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la resolucion de entrada. Por el tamano del modelo, se espera inferencia en tiempo real en CPU para resoluciones moderadas, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Puntos clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opencv/face_detection_yunet (original) | Detector CNN ONNX | ~0,23 MB | Si (5 puntos) | MIT | Hugging Face (OpenCV) |
| pshetye/opencv-face_detection_yunet (este repo) | Espejo del anterior | ~0,23 MB | Si (5 puntos) | MIT | Hugging Face (pshetye) |
| Detectores Haar cascade de OpenCV | Clasificador en cascada | Unos pocos cientos de KB | No | BSD (OpenCV) | Incluido en OpenCV |
| MediaPipe Face Detection | Detector ligero (BlazeFace) | Unos pocos MB | Si (6 puntos) | Apache 2.0 | Google MediaPipe |

La comparativa se limita a alternativas del mismo dominio (deteccion de rostros ligera). No se dispone de datos de precision ni de latencia para establecer una comparacion cuantitativa fiable; las diferencias indicadas se basan en caracteristicas publicas de cada proyecto, no en mediciones verificadas en esta ficha.

## Limitaciones y advertencias

- Es un espejo, no el repositorio oficial: la autoridad tecnica y el mantenimiento corresponden a OpenCV. Cualquier correccion o actualizacion debe buscarse en el repositorio original.
- No hay model card tecnica: se desconoce la composicion del dataset de entrenamiento y, por tanto, el posible sesgo demografico (iluminacion, tono de piel, genero, edad, accesorios) del detector.
- Riesgo de falsos positivos y falsos negativos en condiciones adversas: oclusiones, rostros de perfil, baja resolucion, desenfoque de movimiento o iluminacion extrema.
- Solo detecta rostros y cinco puntos clave; no identifica personas, no estima edad, genero ni emociones, y no realiza reconocimiento facial por si mismo.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el repositorio incluye la licencia, el aviso y el README originales en la carpeta `original/`.
- Para produccion, conviene validar el modelo con un conjunto de imagenes representativo del dominio de despliegue y fijar la revision concreta (`3cc26e7f1014a5ee5d74a42acee58bafc9d0a310`) para garantizar reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/opencv-face_detection_yunet
- Repositorio original en Hugging Face: https://huggingface.co/opencv/face_detection_yunet/tree/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310
- Plataforma TinyBench.Tools: https://tinybench.tools
- Documentacion de OpenCV FaceDetectorYN: no disponible en la informacion proporcionada
- Paper de YuNet: no disponible en la informacion proporcionada
