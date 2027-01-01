# nirmoh/panelglide

## Resumen

PanelGlide es un modelo de deteccion de objetos especializado en localizar las viñetas (paneles) de paginas de comic y manga. Lo desarrolla el usuario nirmoh como componente del lector de comics autoalojado PanelGlide, y resuelve un problema muy concreto: determinar donde empieza y termina cada viñeta para que el lector pueda avanzar de panel en panel. El modelo no genera ni modifica imagenes; solo devuelve las cajas delimitadoras.

Tecnicamente es un RF-DETR Medium de Roboflow, afinado con una unica clase (`panel`) y exportado a ONNX en un fichero de 126.665.532 bytes. La entrada es una pagina RGB redimensionada a 576 × 576 (sin recorte, se deforma la relacion de aspecto) y normalizada con la media y desviacion de ImageNet; la salida son 300 cajas en formato centro-x, centro-y, ancho y alto expresadas como fracciones de la pagina, junto con sus logits. Segun el autor, procesa una pagina en aproximadamente 0,2 segundos en un procesador de sobremesa.

Su relevancia es practica: los detectores de paneles genericos fallan a menudo con maquetas de manga, comics clasicos o layouts irregulares, y este modelo reporta tasas de acierto pagina completa del 83-88 % en manga y del 80-84 % en comic estadounidense, con una licencia Apache 2.0 permisiva y un formato ONNX ligero que se ejecuta sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector de objetos basado en DETR, de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 576 × 576 px) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`panelglide.onnx`, 126.665.532 bytes, SHA-256 `b8a83c47e22749ddaf9b1f35afc7981751b0df9f76f59ceaffd4ca3025c91eb4`) |

Detalles adicionales de la interfaz:

| Elemento | Valor |
|---|---|
| Entrada | Tensor `input`, una pagina RGB redimensionada a 576 × 576, valores como fracciones de 1, normalizados con media y desviacion de ImageNet |
| Salida `dets` | 300 cajas como centro-x, centro-y, ancho y alto, en fracciones de la pagina |
| Salida `labels` | Puntuaciones antes de la sigmoide; la columna 0 corresponde a la clase `panel` |
| Umbral usado en las pruebas | 0,5 |
| Orden de lectura | No lo proporciona |

## Arquitectura y entrenamiento

El modelo parte de los pesos RF-DETR Medium de Roboflow (Apache 2.0), un detector de la familia DETR que predice un conjunto fijo de cajas sin necesidad de anclas ni de supresion de no maximos clasica. Se afino con una sola clase, `panel`, y se exporto a ONNX, de modo que la inferencia se hace con `onnxruntime` sin dependencias de frameworks de entrenamiento. El autor no publica el numero de parametros, la resolucion de entrenamiento interna ni detalles de la funcion de perdida.

El entrenamiento uso 38.240 paginas: 12.706 paginas de manga del conjunto Manga109-s con sus cajas oficiales, y 25.534 paginas de comics de una coleccion privada, mayoritariamente estadounidenses. En ese segundo bloque la mayoria de las cajas provienen de versiones anteriores del propio modelo (entrenadas solo con esas mismas fuentes) y del detector de calles o gutters de PanelGlide, mientras que unas 1.450 paginas tienen cajas marcadas o revisadas a mano por un modelo de IA (Claude). El autor advierte que buena parte de los comics de la coleccion privada son obras comerciales sin permiso de sus editoriales, que no se incluye ninguna pagina en el repositorio y que las paginas de entrenamiento no se compartiran. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de viñetas en paginas de comic y manga: devuelve hasta 300 cajas con su puntuacion para la clase `panel`.
- Inferencia en CPU: aproximadamente 0,2 segundos por pagina en un procesador de sobremesa, sin necesidad de GPU.
- Ejecucion via `onnxruntime`: el script `example.py` del repositorio imprime la puntuacion y las coordenadas izquierda, superior, derecha e inferior de cada panel.
- Robustez comprobada en varios dominios: manga japones (Manga109-s y series en ingles), comic estadounidense, comic estadounidense de los anos 40, comic en hindi y comic coreano y chino.
- Discriminacion de portadas: de 260 portadas, solo 1 se dividio erroneamente en paneles.
- Procesamiento por lotes no documentado; no se indica soporte explicito de lotes en la interfaz ONNX descrita.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Lector de comics panel a panel: es el caso para el que se diseno. El lector usa las cajas devueltas para mover la vista de una viñeta a la siguiente; con ~0,2 s por pagina en CPU, la precarga de un capitulo completo es viable sin GPU.
- Servidores autoalojados sin GPU: al ser ONNX y funcionar en CPU, encaja en un contenedor modesto (por ejemplo, un VPS o una Raspberry Pi de gama alta si el tiempo por pagina es aceptable) donde no hay presupuesto para acelerador.
- Digitalizacion y catalogacion de archivos de manga y comic: permite extraer las coordenadas de cada viñeta para indexar paginas, generar miniaturas por panel o alimentar buscadores visuales, aprovechando las tasas del 83-88 % en manga y del 80-84 % en comic estadounidense.
- Analisis de layouts para investigacion en humanidades digitales: medir densidad de viñetas, tamano medio o numero de paneles por pagina en corpus de Manga109-s o de comic historico (incluido el comic de los anos 40, con un 80 % de paginas correctas).
- Preprocesado para OCR o traduccion de comics: dividir la pagina en viñetas antes de pasar cada recorte por un motor de reconocimiento de texto o de traduccion, de modo que el texto se procese en orden y sin mezclar globos de paneles distintos.
- Control de calidad con doble inferencia: el autor documenta que repetir la inferencia con la pagina reflejada y quedarse solo con los paneles en los que ambas respuestas coinciden reduce los errores en el conjunto estadounidense de 69 a 44 paginas fallidas sobre 459, un patron aplicable en pipelines donde el coste de un fallo es alto.
- Filtrado de portadas: con 1 portada mal segmentada de 260, sirve para separar automaticamente portadas y paginas de interior en una biblioteca y aplicarles tratamientos distintos.

## Benchmarks y rendimiento

Una pagina se considera correcta solo si se encuentran **todas** las viñetas, sin ninguna de mas, y cada caja solapa con la verdadera por encima de 0,75 de interseccion sobre union (IoU). Ninguna pagina de prueba se uso en entrenamiento.

| Conjunto de prueba | Paginas | Paginas con todos los paneles correctos |
|---|---|---|
| Manga: 17 volumenes de Manga109-s | 2.877 | 2.379 (83 %) |
| Manga: cinco series en ingles | 117 | 103 (88 %) |
| Manga: dos series mas | 52 | 45 (87 %) |
| Comic estadounidense | 459 | 384 (84 %) |
| Comic de Batman y Superman | 128 | 108 (84 %) |
| Comic estadounidense de los anos 40 (Planet Comics) | 51 | 41 (80 %) |
| Comic en hindi | 76 | 64 (84 %) |
| Comic coreano y chino | 205 | 158 (77 %) |
| Un comic con maquetas dificiles | 46 | 27 (59 %) |
| Un comic con paginas oscuras | 20 | 16 (80 %) |

Dato adicional: de 260 portadas, 1 se dividio erroneamente en paneles.

Advertencia sobre la metodologia: salvo en Manga109-s y en los comics coreano y chino, las cajas de referencia fueron marcadas a ojo por un modelo de IA (Claude), no por un equipo humano, y los conjuntos pequenos tienen margenes de error amplios. No se publican metricas como mAP, precision o recall, ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye como ONNX y el autor lo evaluo en CPU, no se indica consumo de GPU.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte de `onnxruntime` (por ejemplo, un backend CUDA o TensorRT) podria ejecutarlo, pero no hay datos publicados.
- Cabe en GPU de consumo: si, en principio cualquier GPU consumer, dado que el fichero pesa 126,7 MB en ONNX y la entrada es de 576 × 576; no obstante, no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: `onnxruntime` (probado por el autor con `onnxruntime`, `opencv-python` y `numpy`). No se documentan exportaciones a otros runtimes ni integracion con servidores de inferencia.
- Latencia y throughput estimados: aproximadamente 0,2 segundos por pagina en un procesador de sobremesa (unos 5 paginas por segundo por nucleo efectivo, sin datos de paralelismo). No hay datos de latencia en GPU.
- Integracion: el repositorio incluye `example.py`, que lee una imagen, ejecuta el modelo e imprime puntuacion y coordenadas de cada panel con umbral 0,5.

## Comparativa con modelos similares

El autor no publica comparativas con otros detectores de paneles, y no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La unica referencia tecnica es el modelo base.

| Modelo | Tipo | Clases | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| PanelGlide (nirmoh/panelglide) | RF-DETR Medium afinado, ONNX | 1 (`panel`) | Apache 2.0 | Hugging Face, 0 descargas, 1 like | 83 % en Manga109-s; 84 % en comic estadounidense (pagina completa correcta) |
| RF-DETR Medium (Roboflow) | Detector de objetos generico, base de PanelGlide | Genericas (COCO y otras) | Apache 2.0 | Repositorio `roboflow/rf-detr` | No disponible para deteccion de paneles |
| Otros detectores de paneles de comic | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Paneles que se tocan o estan separados por una linea fina se fusionan a veces en una sola caja.
- Las ilustraciones sin borde o marco se pierden con cierta frecuencia.
- Un panel puede dividirse incorrectamente en un bocadillo de texto o en una forma interior.
- Los paneles inclinados solo reciben una caja recta que los envuelve, con la perdida de precision que ello implica.
- No devuelve orden de lectura; cualquier funcionalidad que dependa de el debe implementarse por separado.
- Cuando falla, suele hacerlo con confianza alta: en el conjunto estadounidense dio paneles erroneos en 69 de 459 paginas. El autor recomienda ofrecer al lector una forma de ver la pagina completa y, opcionalmente, repetir la inferencia con la pagina reflejada y aceptar solo los paneles en los que ambas respuestas coinciden, lo que bajo el fallo a 44 paginas.
- La entrada se deforma a 576 × 576 sin recorte, por lo que paginas con relaciones de aspecto muy extremas pueden degradar la deteccion; no se documenta el efecto.
- Idiomas: el modelo no procesa texto; no aplica el soporte multilingue. En cambio, los conjuntos de prueba incluyen comic en hindi, coreano y chino, con un 77 % en el caso coreano y chino, el mas bajo de los grupos grandes.
- Licencia: el fichero del modelo y el ejemplo estan bajo Apache 2.0, pero la licencia cubre solo esos artefactos y no otorga derechos sobre ningun comic. El modelo se entreno con el conjunto Manga109-s, cuyos terminos exigen dar credito; el dataset no puede redistribuirse.
- Riesgo legal en el entrenamiento: buena parte de los comics de la coleccion privada son obras comerciales sin permiso de sus editoriales. No se incluyen paginas en el repositorio ni se compartiran, pero cualquier uso en produccion deberia valorar las implicaciones de un modelo derivado de datos obtenidos sin autorizacion expresa.
- Metodologia de evaluacion discutible: salvo en Manga109-s y en los comics coreano y chino, las cajas de referencia las marco un modelo de IA (Claude), no anotadores humanos, y las muestras pequenas tienen margenes de error amplios.
- Traccion nula: el repositorio tiene 0 descargas y 1 like, con creacion el 28 de diciembre de 2026 y ultima actualizacion el 29 de diciembre de 2026; no hay evidencia de uso en produccion ni historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirmoh/panelglide
- Repositorio del lector PanelGlide: https://github.com/rgathub/panelglide
- RF-DETR (Roboflow, Apache 2.0): https://github.com/roboflow/rf-detr
- Conjunto de datos Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Referencia: J. Baek, A. Miyai, S. Onohara, H. Ikuta, K. Aizawa. "Manga109-v2026: Revisiting Manga109 Annotations for Modern Manga Understanding." Culture × AI Workshop at ICML 2026.
- Referencia: K. Aizawa et al. "Building a Manga Dataset 'Manga109' with Annotations for Multimedia Applications." IEEE MultiMedia 27(2), 2020.
- Referencia: Y. Matsui et al. "Sketch-based Manga Retrieval using Manga109 Dataset." Multimedia Tools and Applications 76(20), 2017.
