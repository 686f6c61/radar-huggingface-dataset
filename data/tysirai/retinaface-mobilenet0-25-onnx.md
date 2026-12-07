# tysirai/RetinaFace-MobileNet0.25-ONNX

## Resumen

RetinaFace-MobileNet0.25-ONNX es un espejo del fichero `retinaface_mv1_0.25.onnx` publicado en la release `weights` del proyecto UniFace, desarrollado originalmente por Yakhyokhuja Valikhujaev. Se trata de un detector facial de una sola etapa basado en la arquitectura RetinaFace (Deng et al., CVPR 2020) con un backbone MobileNet-0.25, exportado a formato ONNX. El repositorio lo mantiene el usuario tysirai con el objetivo de ofrecer un punto de descarga fijo y verificable por hash para el nodo `face.RetinaFace@1`.

El modelo resuelve la deteccion de rostros en imagenes en condiciones no controladas, devolviendo cajas delimitadoras, puntuaciones de confianza y cinco puntos faciales (landmarks) por cada cara detectada. Su interes practico radica en el tamano reducido del fichero (1.736.694 bytes, aproximadamente 1,7 MB), lo que lo hace apto para inferencia en CPU y entornos con recursos limitados.

La relevancia actual es la de un componente ligero de preprocesado para pipelines de vision: deteccion de caras previa a reconocimiento facial, anonimizacion o analisis de imagen. No es un modelo generativo ni de lenguaje, sino un detector convolucional especializado, y su licencia MIT facilita la integracion en productos comerciales, con la salvedad de las condiciones del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace (detector single-shot multi-nivel) con backbone MobileNet-0.25 |
| Parametros totales | no disponible (fichero ONNX de 1.736.694 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX sin cuantizar declarado) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (fichero); dataset WIDER FACE bajo CC BY-NC-ND 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

RetinaFace es un detector facial de una sola etapa que combina un backbone convolucional con cabeceras multi-tarea a multiples escalas. En esta variante el backbone es MobileNet-0.25, una version fuertemente reducida de MobileNet en la que el factor de anchura 0.25 disminuye el numero de canales por capa, lo que explica el tamano compacto del fichero. El modelo produce tres salidas por cada prior box: `loc` (regresion de coordenadas de la caja), `conf` (puntuacion de clasificacion cara/no cara) y `landmarks` (cinco puntos faciales: ojos, nariz y comisuras de la boca).

El entrenamiento se realizo sobre el split de entrenamiento de WIDER FACE, el conjunto de referencia para deteccion de caras en condiciones no controladas. La model card no detalla el numero de iteraciones, la funcion de perdida exacta ni si se aplicaron tecnicas adicionales de aumento de datos o destilacion; esa informacion no esta disponible en el material proporcionado. La entrada esperada es una imagen en orden de canales BGR con la media (104, 117, 123) restada, de cualquier resolucion, lo que refleja la convencion de preprocesado habitual en implementaciones OpenCV.

## Capacidades

- Deteccion de rostros en imagenes en condiciones no controladas (pose, iluminacion, oclusion parcial).
- Regresion de cajas delimitadoras con puntuacion de confianza por deteccion.
- Prediccion de cinco landmarks faciales por cara (dos ojos, nariz, dos comisuras).
- Procesamiento de imagenes de entrada de tamano arbitrario.
- Inferencia via runtime ONNX (ONNX Runtime, OpenCV DNN u otros), sin dependencia de frameworks de deep learning completos.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni generacion de contenido.

## Casos de uso

- Preprocesado en pipelines de reconocimiento facial: el detector localiza y recorta las caras antes de pasarlas a un modelo de embeddings, reduciendo el area de computo y mejorando la alineacion gracias a los landmarks.
- Anonimizacion y desenfoque de caras: en aplicaciones de privacidad (publicacion de imagenes, cumplimiento de RGPD) el modelo identifica rostros para aplicarles difuminado o pixelado en tiempo real sobre CPU.
- Analisis de aforo y presencia: conteo de personas en imagenes o fotogramas de video mediante deteccion de caras, adecuado para entornos con recursos de computo limitados por el reducido tamano del modelo.
- Control de calidad en captura de documentos: verificacion de que existe una cara detectable y correctamente encuadrada en fotografias de carnet o selfies de verificacion.
- Automatizacion de etiquetado de datasets: generacion de cajas y landmarks preliminares sobre grandes volumenes de imagenes para su posterior revision o entrenamiento de modelos mayores.
- Integracion en aplicaciones moviles o embebidas: el fichero de 1,7 MB y el backbone MobileNet-0.25 permiten ejecucion en dispositivos de borde y navegadores mediante ONNX Runtime Web, con latencia baja en CPU.
- Moderacion de contenido visual: deteccion de caras como senal auxiliar en sistemas de clasificacion de imagenes generadas por usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP en WIDER FACE), latencia ni comparaciones cuantitativas con otras variantes de RetinaFace.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el fichero ONNX ocupa aproximadamente 1,7 MB y el grafo de computo es muy reducido, por lo que la inferencia cabe holgadamente en memoria de GPU o incluso en RAM de CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o una GPU integrada pueden ejecutar el modelo con latencia muy baja.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenCV DNN, TensorRT previa conversion, ONNX Runtime Web para navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de pocos milisegundos por imagen en CPU moderna, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano del fichero | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaFace-MobileNet0.25 (este) | MobileNet-0.25 | ~1,7 MB | ONNX | MIT | Hugging Face (espejo) |
| RetinaFace-MobileNet0.25 (original UniFace) | MobileNet-0.25 | ~1,7 MB | ONNX | MIT | GitHub release de UniFace |
| RetinaFace-R50 (variantes habituales) | ResNet-50 | mayor, no disponible | ONNX / otros | variable segun implementacion | Repositorios de terceros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La alternativa mas directa es el fichero original del proyecto UniFace, del que este repositorio es una copia sin modificaciones y verificable por SHA-256.

## Limitaciones y advertencias

- El modelo solo detecta caras; no realiza reconocimiento de identidad, estimacion de edad, genero ni emociones.
- Riesgo de falsos positivos y negativos en condiciones extremas de oclusion, resolucion muy baja, angulos de perfil acentuados o rostros de muy pequeno tamano.
- El backbone MobileNet-0.25 prioriza velocidad y tamano sobre precision; variantes con backbone mayor ofrecen mejor mAP a costa de mas computo.
- El dataset de entrenamiento (WIDER FACE) esta bajo CC BY-NC-ND 4.0 segun su model card, lo que puede condicionar el uso comercial de los pesos derivados; conviene revisar esta circunstancia antes de un despliegue en produccion.
- La licencia MIT del fichero no exime de las obligaciones derivadas de los datos de entrenamiento ni de la normativa de proteccion de datos aplicable al tratamiento de imagenes de personas.
- No se aportan metricas de sesgo por demografia (edad, tono de piel, genero); en aplicaciones sensibles debe evaluarse empiricamente antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un espejo tecnico sin comunidad asociada, por lo que el soporte depende del proyecto original.
- La fecha de creacion indicada (2026-12-07) resulta anomala; conviene verificar la integridad del fichero mediante el SHA-256 declarado antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-ONNX
- Proyecto UniFace (origen del fichero): https://github.com/yakhyo/uniface
- Paper RetinaFace (Deng et al., CVPR 2020): no disponible enlace directo en la informacion proporcionada
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
