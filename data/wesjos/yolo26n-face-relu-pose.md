# wesjos/YOLO26n-face-ReLU-Pose

## Resumen

YOLO26n Face Detector + 5-Point Landmarks es un modelo de deteccion y regresion de puntos faciales desarrollado por el usuario wesjos y publicado en Hugging Face. Se trata de un detector de una sola clase (cara) construido sobre la arquitectura Ultralytics YOLO26n-pose, que en una unica pasada hacia delante devuelve la caja del rostro junto con cinco puntos faciales: ojo izquierdo, ojo derecho, punta de la nariz y las dos comisuras de la boca. El modelo emplea activaciones ReLU en lugar de SiLU, lo que lo hace compatible con despliegue en NPU y cuantizacion INT8.

El modelo se ha entrenado a resolucion 640x640 sobre el conjunto de datos WIDER FACE y esta pensado para aplicaciones de tiempo real donde se necesita tanto localizacion facial como landmarks basicos sin encadenar dos modelos. Su principal compromiso es explicito: la deteccion de cajas es 3,8 puntos porcentuales inferior en mAP50 respecto a su hermano de solo deteccion, un coste atribuido a la competicion de gradientes multitarea y concentrado casi por completo en el bucket de caras muy pequenas.

Es relevante ahora porque ofrece una alternativa ligera y de una sola etapa para pipelines de analitica facial, seguimiento de mirada o preprocesado de reconocimiento facial, con un formato de pesos directamente consumible por la libreria Ultralytics y con pesos optimizados para aceleradores de bajo consumo. El repositorio no incluye aun descargas ni interacciones, y la model card advierte de que las metricas de error de keypoints corresponden a un fine-tune con todos los datos, por lo que el split de validacion de WIDER queda dentro del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-pose (Ultralytics), detector de una etapa con cabeza de pose, activaciones ReLU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | INT8 (mencionado como objetivo de diseno por el uso de ReLU); no se detallan otros formatos |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible en la model card; libreria `ultralytics`, pesos `.pt` mencionados en los ejemplos (`yolo26n_face_wider_pose_ft_kpt.pt`) |
| Pipeline | keypoint-detection |
| Resolucion de entrenamiento | 640x640 |
| Numero de clases | 1 (face) |
| Numero de keypoints | 5 (ojo izq., ojo der., nariz, comisura izq., comisura der.), kpt_shape [5, 3] |
| Dataset de entrenamiento | WIDER FACE |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26n-pose de Ultralytics, una red de deteccion de una etapa con una cabeza multitarea que predice simultaneamente cajas delimitadoras y coordenadas de keypoints. La variante `n` corresponde al tamano nano de la familia YOLO26. La innovacion principal respecto a la version estandar es el uso de activaciones ReLU en lugar de SiLU, decision orientada a la compatibilidad con NPU y cuantizacion INT8, donde ReLU suele presentar un comportamiento mas predecible. La cabeza de keypoints produce 5 puntos con tres valores cada uno (x, y, visibilidad), donde la visibilidad se comprime mediante una sigmoide tras la salida del modelo.

El entrenamiento se realizo a 640x640 sobre WIDER FACE, un dataset de referencia para deteccion facial en escenas no controladas. La model card no especifica el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision). Si se documenta que los pesos publicados corresponden a un fine-tune sobre el conjunto completo de datos, lo que implica que el split oficial de validacion de WIDER FACE forma parte del entrenamiento y las metricas de error de keypoints deben interpretarse como referencia in-train y no como medida de generalizacion. No se detalla si hubo aumento de datos, estrategia de muestreo ni hiperparametros de entrenamiento.

## Capacidades

- Deteccion de caras en una sola clase (`face`), con caja que cubre la region facial desde la linea del pelo hasta la barbilla, excluyendo el cuello.
- Regresion de 5 landmarks faciales en la misma pasada: ojo izquierdo, ojo derecho, punta de la nariz, comisura izquierda y comisura derecha.
- Confianza por punto individual (`keypoints.conf`), util para filtrar landmarks en imagenes con oclusion o perfiles extremos.
- Coordenadas de keypoints normalizadas (`keypoints.xyn`), que se multiplican por el ancho y alto originales para obtener pixeles.
- Inferencia en tiempo real gracias al tamano nano del modelo.
- Compatibilidad con cuantizacion INT8 y despliegue en NPU por el uso de ReLU.
- Soporte de escenas densas mediante `max_det=900`.
- No soporta tool calling, agentes, texto, audio ni vision general; es exclusivamente un modelo de vision para caras.

## Casos de uso

- Analitica de audiencia en retail: el modelo detecta caras y estima la orientacion aproximada de la mirada a partir de los cinco landmarks en tiempo real sobre video de camaras, permitiendo medir atencion a escaparates o pantallas sin necesidad de un segundo modelo de landmarks.
- Preprocesado para reconocimiento facial: las cajas y los cinco puntos sirven para alinear y recortar rostros antes de pasarlos a un modelo de embedding facial, reduciendo la variabilidad de pose y mejorando la tasa de acierto del pipeline completo.
- Seguimiento de mirada y head pose en aplicaciones de interaccion: con ojo izquierdo, ojo derecho y nariz se puede calcular el vector de mirada y el angulo de la cabeza en tiempo real para interfaces hombre-maquina o estudios de usabilidad.
- Deteccion de caras en imagenes grupales: la model card demuestra su funcionamiento en fotos con 4 y 6 caras, con cajas separadas limpiamente y confianzas entre 0,80 y 0,97, lo que lo hace adecuado para indexado y etiquetado automatico de fotos en galerias.
- Moderacion y anonimizacion de contenido: deteccion de rostros en imagenes subidas por usuarios para aplicar desenfoque o pixelado antes de su publicacion, usando la caja facial como region de interes.
- Control de calidad en captura de documentos de identidad: verificacion de que el rostro esta centrado, frontal y con los ojos y la boca visibles, comparando la posicion de los cinco landmarks con umbrales predefinidos en aplicaciones de onboarding digital.
- Analisis de videos de videovigilancia: conteo de personas y estimacion de densidad de caras en escenas con `max_det=900`, aprovechando el rendimiento en tiempo real del modelo nano.

## Benchmarks y rendimiento

Deteccion sobre WIDER FACE val oficial (3.226 imagenes, rama de deteccion exportada, mismo protocolo):

| Metrica | Valor |
|---|---|
| mAP50 | 0,6585 |
| mAP50-95 | 0,3472 |
| Precision @ conf 0,25 | 0,8422 |
| Recall @ conf 0,25 | 0,5843 |

Recall por tamano de cara: caras < 0,4 % del frame 0,521; 0,4-2 % 0,930; 2-10 % 0,956; >= 10 % 0,971. La caida de 3,8 pp en mAP50 frente al modelo hermano de solo deteccion se concentra en el bucket de caras muy pequenas (el hermano alcanza 0,593 alli).

Error de keypoints en pixeles (38.945 puntos, a 640x640 de entrada):

| Metrica | Valor |
|---|---|
| Error medio | 2,25 px |
| Error mediano | 1,57 px |
| Error p90 | 4,34 px |

Error mediano por tamano de cara (lado corto): < 32 px 1,35 px; 32-64 px 1,64 px; 64-128 px 2,49 px; >= 128 px 4,21 px. Medianas por punto: ojos 1,33-1,36 px, nariz 1,70 px, comisuras 1,72-1,78 px.

Advertencia de la model card: estos pesos son el fine-tune con todos los datos, por lo que el split oficial de WIDER val esta dentro del conjunto de entrenamiento; las cifras de error de keypoints son una referencia in-train, no una puntuacion de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano nano de la arquitectura YOLO26n, se espera un consumo del orden de cientos de MB en FP32 y aun menor en INT8, aunque no se aportan cifras oficiales.
- GPU recomendadas: no especificadas en la model card; el modelo se ha validado en CPU con `ultralytics 8.4.234`.
- Compatibilidad con GPU de consumo: altamente probable dado el tamano nano, pero no se documenta una lista concreta de tarjetas.
- Opciones de despliegue: libreria `ultralytics` (inferencia directa en Python), exportacion a formatos compatibles con Ultralytics (TensorRT, ONNX, OpenVINO, etc., no detallados en la model card) y despliegue en NPU gracias a las activaciones ReLU y la orientacion a INT8.
- Latencia y throughput: no disponibles. La model card solo menciona ejecucion en CPU con `imgsz=640, conf=0.25, iou=0.5` y `max_det=900` para escenas densas, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-face-ReLU-Pose (este) | no disponible (nano) | 640x640 | mAP50 0,6585; error mediano kpt 1,57 px (in-train) | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLO26n-face-ReLU (hermano de solo deteccion) | no disponible (nano) | 640x640 | mAP50 ~3,8 pp superior; recall en caras tiny 0,593 | AGPL-3.0 | Referenciado en la model card |
| Otros detectores faciales de una etapa (p. ej. RetinaFace, SCRFD) | no disponible | variable | no disponible en la informacion proporcionada | variable | no disponible |

La model card solo ofrece comparacion directa con el modelo hermano de solo deteccion del mismo autor; no se aportan datos frente a alternativas externas.

## Limitaciones y advertencias

- Compromiso de precision: la deteccion de cajas es 3,8 pp inferior en mAP50 respecto al modelo de solo deteccion, con la perdida concentrada en caras muy pequenas (recall 0,521 en el bucket < 0,4 % del frame).
- Metricas de keypoints no generalizables: los pesos publicados son un fine-tune con todos los datos y el split de validacion de WIDER esta dentro del entrenamiento; el error de 1,57 px mediano es una referencia in-train.
- Rendimiento dependiente del tamano: el error mediano de keypoints crece con el tamano de la cara (1,35 px en caras < 32 px frente a 4,21 px en caras >= 128 px), lo que refleja el protocolo de medida y debe tenerse en cuenta al fijar umbrales.
- Una sola clase: no distingue entre caras reales, dibujos, mascaras u otras representaciones; cualquier rostro se etiqueta como `face`.
- Sin datos de sesgo: la model card no documenta analisis de sesgo por genero, edad, tono de piel ni etnia, a pesar de entrenar sobre WIDER FACE, que tiene una distribucion demografica conocida y limitada.
- Riesgo de falsos positivos y negativos: con conf 0,25 la precision es 0,8422 y el recall 0,5843, es decir, se pierden aproximadamente el 42 % de las caras reales en ese umbral; habra que ajustar `conf` segun la aplicacion.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente del servicio que integre el modelo; es una restriccion relevante para produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Sin informacion sobre el proceso de exportacion a otros formatos ni sobre el rendimiento en INT8 real; la compatibilidad con NPU se infiere del uso de ReLU, no se demuestra con benchmarks.
- La model card no especifica el numero de parametros, el formato exacto de los pesos publicados ni los hiperparametros de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-ReLU-Pose
- Modelo hermano de solo deteccion (referenciado en la model card): `YOLO26n-face-ReLU` (no se proporciona URL directa)
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Dataset WIDER FACE: http://shuoyang1213.me/WIDERFACE/
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
