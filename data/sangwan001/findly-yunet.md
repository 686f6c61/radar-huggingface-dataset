# sangwan001/findly-yunet

## Resumen

Findly YuNet es un detector de rostros basado en la arquitectura YuNet, empaquetado como pesos ONNX sin modificaciones respecto al modelo original publicado por OpenCV. Lo desarrolla el usuario sangwan001 como parte del proyecto Findly, y su proposito es ofrecer un detector facial ligero, rapido y facilmente desplegable en entornos de produccion donde el coste computacional es un factor critico. El modelo resuelve la deteccion de caras en imagenes con un binario de apenas 232.589 bytes, lo que lo hace adecuado para dispositivos de borde y aplicaciones en tiempo real.

La relevancia de esta ficha radica en que se trata de un artefacto de inferencia puro: no es un modelo de lenguaje ni un transformer generativo, sino una red convolucional especializada en localizacion de rostros. El repositorio no incluye pipeline declarado ni idiomas, y su tamano total es practicamente nulo en terminos de almacenamiento. Se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La arquitectura subyacente, YuNet, fue descrita por Wu, Peng y Yu en 2023 como un detector de nivel milisegundo. Este repositorio concreto replica los pesos oficiales de OpenCV en una revision fija, con hash SHA-256 verificable, lo que facilita la reproducibilidad y la auditoria en pipelines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet (red convolucional ligera para deteccion facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precision original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del binario | 232.589 bytes |
| SHA-256 | 8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4 |
| Revision upstream | 3cc26e7f1014a5ee5d74a42acee58bafc9d0a310 |
| Fichero | face_detection_yunet_2023mar.onnx |

## Arquitectura y entrenamiento

YuNet es una red convolucional disenada especificamente para deteccion de rostros con latencia de milisegundos. La publicacion de referencia (Wu, Peng y Yu, Machine Intelligence Research 20, 656-665, 2023) describe un diseno orientado a eficiencia, con un backbone convolucional compacto y cabezas de prediccion para cajas delimitadoras y puntos faciales. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de capas, el numero de parametros ni la composicion del dataset de entrenamiento.

Este repositorio no aporta informacion adicional sobre el proceso de entrenamiento: se limita a redistribuir los pesos oficiales de OpenCV en su revision 3cc26e7f. No se indica si hubo aumentacion de datos, funciones de perdida especificas ni tecnicas de regularizacion. Tampoco se documenta el numero de tokens ni dataset, al tratarse de un modelo de vision y no de lenguaje. La innovacion tecnica destacable es la propia naturaleza del detector: un modelo de tamano reducido que mantiene capacidad de deteccion en tiempo real, pensado para integrarse en frameworks como OpenCV DNN.

## Capacidades

- Deteccion de rostros en imagenes: localiza caras y devuelve cajas delimitadoras.
- Deteccion de puntos faciales clave (landmarks), segun la implementacion estandar de YuNet en OpenCV.
- Inferencia en tiempo real gracias a su tamano reducido (232 KB) y arquitectura convolucional ligera.
- Despliegue via ONNX Runtime y OpenCV DNN sin dependencias de frameworks de deep learning pesados.
- Ejecucion en CPU sin necesidad de GPU, adecuada para dispositivos de borde.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Control de acceso y autenticacion: el detector localiza rostros en tiempo real desde una camara y alimenta un pipeline posterior de reconocimiento facial. Su tamano minimo permite ejecutarlo en el propio dispositivo de captura sin enviar video a la nube.
- Moderacion de contenido visual: integrado en un servicio que procesa imagenes subidas por usuarios para detectar y anonimizar caras antes de su publicacion, reduciendo riesgos de privacidad.
- Analitica de aforo y presencia: conteo de personas en espacios comerciales mediante deteccion de rostros en flujos de video, con inferencia en CPU en equipos de bajo coste.
- Preprocesado en pipelines de vision por computador: como etapa inicial que recorta regiones faciales antes de pasarlas a modelos de reconocimiento de emociones, edad o genero.
- Fotografia y edicion automatica: deteccion de caras para aplicar enfoque selectivo, recorte inteligente o desenfoque de fondo en aplicaciones de retoque fotografico.
- Sistemas de videovigilancia en el borde: despliegue en camaras IP o dispositivos Raspberry Pi que ejecutan el modelo ONNX localmente y solo transmiten eventos de deteccion, minimizando ancho de banda.
- Investigacion en deteccion facial: linea base reproducible con hash verificado para comparar variantes de detectores en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo puede ejecutarse en CPU. En GPU, el consumo es minimo (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una GTX 1050 o superior ya ofrece margen sobrado.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, e incluso en GPU integradas.
- Cabe en CPU: si, es su modo de despliegue tipico. Funciona en procesadores de bajo consumo.
- Opciones de despliegue: ONNX Runtime, OpenCV DNN (cv2.FaceDetectorYN), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la publicacion de referencia sugiere latencias de nivel milisegundo en hardware adecuado, pero no se aportan cifras concretas para este binario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Findly YuNet (este) | no disponible (232 KB) | no aplica | ONNX | MIT | Hugging Face |
| OpenCV YuNet oficial | no disponible | no aplica | ONNX | MIT | Hugging Face (opencv/face_detection_yunet) |
| MTCNN | no disponible | no aplica | varios | MIT | Repositorios publicos |
| RetinaFace | no disponible | no aplica | varios | MIT | Repositorios publicos |

La comparativa se limita a detectores faciales ligeros. Findly YuNet es identico en pesos al modelo oficial de OpenCV, por lo que su rendimiento deberia coincidir con el de este ultimo. MTCNN y RetinaFace son alternativas conocidas con mayor coste computacional y habitualmente mayor precision en rostros pequenos, aunque no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- La deteccion facial puede verse afectada por sesgos de genero, edad, tono de piel y condiciones de iluminacion, tal como ocurre en la mayoria de detectores entrenados con datasets no documentados aqui.
- Riesgo de falsos positivos y falsos negativos en rostros ocluidos, de perfil o de muy baja resolucion.
- No se documenta el dataset de entrenamiento ni la composicion demografica, lo que impide evaluar sesgos de forma rigurosa.
- El modelo detecta caras, no identifica personas; no debe confundirse con un sistema de reconocimiento facial.
- Uso comercial permitido por licencia MIT, pero el despliegue en jurisdicciones con regulacion de biometria (por ejemplo, RGPD en la UE) requiere evaluacion de impacto y base legal adecuada.
- Al ser una redistribucion de pesos de OpenCV, no se ofrecen garantias de mantenimiento ni actualizaciones por parte del autor del repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sangwan001/findly-yunet
- Pesos originales de OpenCV: https://huggingface.co/opencv/face_detection_yunet/tree/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310
- Publicacion de referencia: Wu, Peng, and Yu. YuNet: A Tiny Millisecond-Level Face Detector. Machine Intelligence Research 20, 656-665 (2023).
- Documentacion de OpenCV FaceDetectorYN: https://docs.opencv.org/4.x/d0/dd4/tutorial_dnn_face.html
