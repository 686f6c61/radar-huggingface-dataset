# tysirai/YuNet-FaceCrop

## Resumen

YuNet-FaceCrop es un nodo alojado (hosted) del ecosistema TysirAI, publicado por el usuario tysirai, que resuelve la tarea de deteccion y alineacion de rostros en imagenes. No se trata de un modelo de lenguaje generativo, sino de un pipeline de vision por computador que, dada una imagen, localiza la cara mas grande detectada, extrae cinco puntos de referencia faciales (landmarks) y devuelve un recorte alineado de 224 x 224 pixeles junto con una bandera de deteccion.

La pieza central del sistema es YuNet, un detector de rostros diminuto de nivel milisegundo descrito por Wu y Yu en *Machine Intelligence Research* (2023), cuyas pesos originales provienen de OpenCV Zoo y se cargan en tiempo de ejecucion desde su repositorio de origen, con verificacion SHA-256, sin copiarse en el repositorio publicado. El pipeline encadena tres pasos: deteccion con `tysirai/YuNet-FaceDet@v2` (umbral de score 0,6, umbral NMS 0,3 y lado mayor limitado a 640 pixeles), seleccion de la cara mas grande y alineacion mediante los cinco landmarks a un recorte de 224 x 224 con un margen de 0,4.

Su relevancia reside en que empaqueta un flujo de preprocesado facial reproducible (deteccion, seleccion, alineacion) tras una interfaz uniforme de TysirAI, con parametros configurables y salidas tipadas (`faces`, `found`, `landmarks`), lo que facilita integrarlo en protocolos de analisis facial posteriores. El repositorio esta vacio (0,0 GB) porque los pesos no se distribuyen en el: se referencian externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: detector facial YuNet (CNN ligera de nivel milisegundo) mas modulo de alineacion por 5 landmarks |
| Parametros totales | no disponible (pesos externos de YuNet en OpenCV Zoo; no se indica el recuento en la informacion disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de tipo `image`) |
| Tipos de cuantizacion | no disponible (los pesos externos se cargan como ONNX) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | Codigo: Apache-2.0; pesos: MIT; datos de entrenamiento: CC-BY-NC-ND-4.0 |
| Formato de pesos | Pesos externos ONNX de OpenCV Zoo (commit `eb9f4f2d`), verificados por SHA-256; el repositorio propio usa safetensors y tamano 0,0 GB |

## Arquitectura y entrenamiento

El componente de deteccion es YuNet, presentado en el articulo de Wu y Yu *YuNet: A Tiny Millisecond-level Face Detector* (Machine Intelligence Research 20(5), 2023). Su codigo original esta en `ShiqiYu/libfacedetection.train` y los pesos en `opencv/opencv_zoo` (licencia MIT). El directorio de la ficha identifica el nodo de deteccion como `tysirai/YuNet-FaceDet@v2`. El pipeline se ejecuta en tres fases: deteccion con score threshold 0,6, NMS threshold 0,3 y lado mayor de la imagen limitado a 640 pixeles; seleccion de la cara de mayor tamano; y alineacion de esa cara a partir de sus cinco landmarks a un recorte de 224 x 224 pixeles con margen 0,4.

Los pesos externos no se copian en el repositorio: el grafo los carga desde sus propios repositorios en el commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4` y el nodo verifica el fichero ONNX contra su SHA-256. El entrenamiento del detector se realizo sobre la particion de tren de WIDER FACE (`CUHK-CSE/wider_face`), cuyo dataset en Hugging Face se distribuye bajo CC-BY-NC-ND-4.0. No se detalla en la informacion disponible el numero de tokens ni de imagenes, la composicion del dataset, ni si se empleo RLHF, DPO o tecnicas equivalentes (no aplica en un detector). Las salidas de fidelidad (`faces` con atol 8, `found` con atol 0, `landmarks` con atol 0,05) se produjeron en CPU sobre escenas dibujadas.

## Capacidades

- Deteccion de rostros en imagenes, con salida booleana `found` indicando si se ha localizado alguna cara.
- Seleccion de la cara de mayor tamano cuando hay varias personas en la imagen.
- Extraccion de cinco puntos de referencia faciales (`landmarks`) con forma `Tensor(B, 5, 2)`.
- Alineacion de la cara seleccionada y devolucion de un recorte de 224 x 224 pixeles en RGB (`Tensor(B, 3, S, S) uint8`).
- Configuracion de la deteccion mediante parametros expuestos: `det.score_threshold`, `det.nms_threshold` y `det.max_size`.
- Gestion determinista de imagenes sin rostro: devuelve un recorte negro, landmarks a cero y `found` en False.
- Procesamiento por lotes (dimension B en la primera dimension de las salidas).
- No dispone de capacidades linguisticas, tool calling, razonamiento multi-turno ni generacion de texto; no es un modelo de lenguaje.

## Casos de uso

- Preprocesado para reconocimiento facial: el nodo entrega recortes alineados de 224 x 224 con cinco landmarks, formato habitual de entrada para modelos de verificacion o identificacion facial, eliminando la necesidad de implementar deteccion y alineacion por separado.
- Normalizacion de identidades en pipelines de vision: al seleccionar siempre la cara mas grande se obtiene un recorte consistente para galerias de personas en fotos de grupo o de perfil, siempre que se documente la limitacion de que la cara mayor no tiene por que corresponder a la etiqueta objetivo.
- Preparacion de datasets de analisis facial: permite reencuadrar masivamente imagenes (por ejemplo, de WIDER FACE o de fuentes propias) a un tamano fijo y reproducible con unos parametros concretos (umbral 0,6, NMS 0,3, lado mayor 640, margen 0,4).
- Etiquetado de landmarks para datos de entrenamiento: la salida `landmarks` ofrece cinco puntos (tipicamente ojos, nariz y comisuras de la boca en este tipo de detectores) utiles como inicializacion o como etiquetas aproximadas en anotacion asistida.
- Filtrado de imagenes en ingestion de datos: la bandera `found` permite descartar automaticamente imagenes sin rostro de un catalogo antes de pasarlas a etapas costosas (reconocimiento, analisis de emociones, estimacion de edad).
- Deteccion en tiempo real en aplicaciones de camara: por su origen en YuNet, detector de nivel milisegundo, el pipeline es adecuado para fotogramas individuales en flujos donde solo se necesita la cara dominante (control de acceso, kioscos, avatares).
- Prototipado rapido en el ecosistema TysirAI: la API `tysirai.load("hf://tysirai/YuNet-FaceCrop@v1")` devuelve las tres salidas en una sola llamada, lo que simplifica la construccion de demos y tests de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad declarada corresponde a la comprobacion de fidelidad del nodo en CPU sobre escenas dibujadas, con tolerancias de `faces` atol 8, `found` atol 0 y `landmarks` atol 0,05; no es un benchmark de precision sobre WIDER FACE ni comparable con metricas publicas de otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos externos son un ONNX de YuNet, un detector disenado para ejecucion ligera, y la fidelidad se valido en CPU.
- GPU recomendadas: no disponibles; como referencia general del detector original, cualquier GPU consumer moderna (por ejemplo, serie RTX 30/40) es sobrada, y el nodo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con practicamente cualquier GPU consumer y tambien en CPU, segun la naturaleza del componente descrito (YuNet, "tiny millisecond-level"); no hay cifras concretas en la informacion disponible.
- Opciones de despliegue: cargador nativo de la libreria `tysirai` (`tysirai.load("hf://tysirai/YuNet-FaceCrop@v1")`); los pesos subyacentes son ONNX de OpenCV Zoo, lo que permite su ejecucion con OpenCV u otros runtimes ONNX si se reproduces el pipeline manualmente. vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/YuNet-FaceCrop` | no disponible | no aplica (vision, entrada de imagen) | Sin benchmarks publicados en la informacion; fidelidad del nodo: `faces` atol 8, `landmarks` atol 0,05 | Codigo Apache-2.0; pesos MIT; datos CC-BY-NC-ND-4.0 | Hugging Face (repo vacio, pesos externos en `opencv/opencv_zoo` commit `eb9f4f2d`) |
| `tysirai/YuNet-FaceDet@v2` | no disponible | no aplica | No disponible; es el nodo de deteccion que este pipeline invoca (score 0,6, NMS 0,3, lado mayor 640) | No disponible en la informacion | Referenciado en la misma organizacion TysirAI |
| Face detector de OpenCV Zoo (`face_detection_yunet`) | no disponible | no aplica | No disponible; mismo origen (YuNet, Wu y Yu 2023) | MIT | `opencv/opencv_zoo` (commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4`) |
| Otras alternativas (MTCNN, RetinaFace, SCRFD) | no disponible | no aplica | no disponible (no hay datos comparativos en la informacion) | no disponible | no disponible |

## Limitaciones y advertencias

- La cara mas grande no siempre corresponde a la persona a la que se refiere una etiqueta; el propio autor lo advierte. No usar en escenarios donde el sujeto objetivo no sea el rostro dominante.
- Las imagenes sin cara devuelven un recorte negro, landmarks a cero y `found` en False: cualquier consumidor posterior debe comprobar `found` antes de procesar el recorte.
- Licencia de datos: el entrenamiento se realizo sobre WIDER FACE train (CC-BY-NC-ND-4.0), condicion que puede restringir usos comerciales aunque los pesos declaren MIT; conviene revisar la implicacion antes de produccion.
- La ficha acompaña el pipeline con datos derivados de los protocolos de edad (`yunet-align5-v1.json`), por lo que el diseno del recorte esta pensado para ese flujo y no necesariamente para otras tareas.
- La validacion de fidelidad se hizo en CPU sobre escenas dibujadas y no sobre imagenes naturales externas, por lo que la precision real en entradas de produccion no esta cuantificada en la informacion disponible.
- Riesgo de sesgo en deteccion facial: no hay datos en la informacion sobre el reparto demografico, tamaño de caras, iluminacion o angulos del conjunto de evaluacion; WIDER FACE esta dominado por escenas de rostros variadas y el umbral 0,6 puede perder caras pequenas o parcialmente ocluidas.
- Dependencia de red: los pesos no se copian en el repositorio; la carga requiere acceder a `opencv/opencv_zoo` en el commit fijado y verificar el SHA-256, de modo que un fallo de red o un cambio en el repositorio externo bloquea la ejecucion.
- El nodo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,0 GB: es un artefacto muy reciente y sin adopcion publica, por lo que no hay evidencia comunitaria de robustez.
- No hay informacion sobre idiomas ni soporte multilingue; no aplica a esta tarea pero conviene no asumir funcionalidades fuera de la interfaz especificada (`faces`, `found`, `landmarks` y tres parametros de deteccion).

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/YuNet-FaceCrop>
- Paper de YuNet: Wu, Peng and Yu, *YuNet: A Tiny Millisecond-level Face Detector*, Machine Intelligence Research 20(5), 2023
- Codigo original: <https://github.com/ShiqiYu/libfacedetection.train>
- Pesos originales (OpenCV Zoo, commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4`): <https://github.com/opencv/opencv_zoo/tree/eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet>
- Repositorio de pesos en Hugging Face: <https://huggingface.co/opencv/opencv_zoo>
- Dataset de entrenamiento: <https://huggingface.co/datasets/CUHK-CSE/wider_face>
