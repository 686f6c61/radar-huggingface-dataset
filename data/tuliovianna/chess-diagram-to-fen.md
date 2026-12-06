# tuliovianna/chess-diagram-to-fen

## Resumen

ChessTal CNN es una red neuronal convolucional de tamano reducido (1.143.949 parametros, 4,6 MB en formato ONNX) desarrollada por tuliovianna para una tarea muy concreta dentro de la vision por computador aplicada al ajedrez: clasificar una unica casilla de un tablero en una de 13 clases (las 12 piezas mas la casilla vacia). Es la pieza central de un pipeline mas amplio, ChessTal, que convierte la imagen de un diagrama o captura de pantalla de un tablero en una cadena FEN (Forsyth-Edwards Notation), el formato estandar de representacion de posiciones de ajedrez.

El modelo resuelve un problema practico y acotado: extraer posiciones de diagramas impresos en libros y periodicos, capturas de plataformas como chess.com o Lichess, y publicaciones en redes sociales donde el tablero aparece rodeado de otro contenido. Al operar sobre entrada en escala de grises de 64x64 pixeles, se vuelve independiente de los temas de color del tablero, lo que le permite generalizar a diagramas en blanco y negro y a cualquier esquema cromatico en pantalla.

Es relevante por su eficiencia: funciona en cualquier CPU en milisegundos, sin necesidad de GPU, y se distribuye con licencia MIT. El pipeline completo (deteccion de tablero, ajuste de rejilla, recorte y ensamblado del FEN) es de codigo abierto, con implementaciones en Python (ONNX Runtime + OpenCV) y en Rust (motor tract, binario unico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques Conv2D + BatchNorm + MaxPool, Flatten, Dense 128, Dropout 0.5, Dense 13 softmax) |
| Parametros totales | 1.143.949 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 64x64x1) |
| Tipos de cuantizacion | no disponible (el autor distribuye float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, float32, 4,6 MB); entrenado con Keras 3 / TensorFlow y exportado con tf2onnx |

## Arquitectura y entrenamiento

La red es una CNN secuencial sencilla pensada para clasificacion de imagenes pequenas. La entrada es un tensor float32 de forma `[batch, 64, 64, 1]` en formato NHWC, en escala de grises con valores normalizados a `0..1`. La salida es un tensor `[batch, 13]` con probabilidades softmax sobre las clases `bb bk bn bp bq br empty wb wk wn wp wq wr`. La arquitectura concreta es: Conv2D 32 (3x3, ReLU) + BatchNorm + MaxPool 2x2, Conv2D 64 (3x3, ReLU) + BatchNorm + MaxPool 2x2, Conv2D 128 (3x3, ReLU) + BatchNorm + MaxPool 2x2, Flatten, Dense 128 (ReLU), Dropout 0.5 y Dense 13 con softmax. La eleccion de entrada en grises es deliberada para independizar el modelo del tema de color del tablero.

El entrenamiento uso un dataset sintetico de 8.736 casillas (7.280 de entrenamiento y 1.456 de validacion, equilibrado entre las 13 clases). Cada casilla se recorta de tableros renderizados que combinan alrededor de 60 temas de tablero y 70 conjuntos de piezas de chess.com y Lichess, un estilo de periodico impreso con tramado diagonal en las casillas oscuras, coordenadas de tablero (a-h, 1-8) dibujadas dentro de las casillas, resaltados de ultima jugada y puntos de sugerencia, y una simulacion de baja resolucion (reduccion y ampliacion) en el 25 % de las imagenes de entrenamiento. Se dio peso extra al aspecto por defecto de chess.com (tablero verde y piezas Neo). Como aumentacion en tiempo de ejecucion se aplicaron pequenas traslaciones y zoom, cambios de brillo y contraste y ruido gaussiano; no se usaron inversion de color ni volteos porque alterarian la etiqueta. El optimizador fue Adam con entropia cruzada categorica dispersa, tamano de lote 32, parada temprana sobre la perdida de validacion (detenida en la epoca 30) y reduccion de la tasa de aprendizaje al estancarse. El dataset no se distribuye.

## Capacidades

- Clasificacion de una casilla de ajedrez en 13 clases (12 piezas mas vacia), con entrada en escala de grises de 64x64.
- Reconocimiento robusto a temas de color, ya que opera en grises e ignora el esquema cromatico del tablero.
- Funcionamiento sobre diagramas impresos en blanco y negro con tramado diagonal en casillas oscuras.
- Funcionamiento sobre capturas de pantalla de plataformas web y de aplicaciones (chess.com, Lichess y otras).
- Tolerancia a coordenadas de tablero dibujadas dentro de las casillas y a resaltados de ultima jugada y puntos de sugerencia.
- Inferencia en CPU en milisegundos, sin GPU.
- Integracion como componente de un pipeline mayor que detecta el tablero, ajusta la rejilla, recorta las casillas y ensambla el FEN.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multilingues: es un clasificador de imagenes de proposito especifico.

## Casos de uso

- Digitalizacion de diagramas de libros y revistas de ajedrez: el modelo clasifica cada casilla de un diagrama escaneado en blanco y negro y, junto con el pipeline de deteccion y ajuste de rejilla, reconstruye la posicion en FEN para su carga en un motor o base de datos.
- Conversion de capturas de pantalla de chess.com y Lichess en posiciones analizables: al soportar los temas y conjuntos de piezas por defecto de estas plataformas, permite extraer la posicion de una partida capturada y pasarla a un motor de analisis.
- Extraccion de posiciones de publicaciones en redes sociales: el pipeline localiza el tablero aunque este rodeado de otro contenido y produce el FEN de la posicion mostrada.
- Archivado y catalogacion de colecciones de diagramas de prensa: el modelo, con su tolerancia al tramado diagonal de periodicos, permite procesar lotes de recortes y asociar a cada uno su FEN para indexacion.
- Herramientas de accesibilidad y estudio: conversion automatica de diagramas a notacion textual para su lectura por lectores de pantalla o para su inclusion en apuntes y materiales docentes.
- Componente embebido en aplicaciones de escritorio o moviles: al pesar 4,6 MB y ejecutarse en CPU en milisegundos, puede integrarse en herramientas locales sin dependencia de servicios en la nube, por ejemplo en un editor de posiciones o en un plugin de un visor de libros electronicos.
- Preprocesado para motores de ajedrez y bases de datos: generacion masiva de FEN a partir de imagenes para alimentar analisis por lotes o para reconstruir partidas historicas a partir de diagramas de prensa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (precision sobre la particion de validacion sintetica de 1.456 casillas, 112 por clase):

| Clase | Precision | Clase | Precision |
|---|---|---|---|
| White king `wk` | 100,00 % | Black king `bk` | 99,11 % |
| White queen `wq` | 99,11 % | Black queen `bq` | 98,21 % |
| White rook `wr` | 100,00 % | Black rook `br` | 100,00 % |
| White bishop `wb` | 100,00 % | Black bishop `bb` | 100,00 % |
| White knight `wn` | 100,00 % | Black knight `bn` | 99,11 % |
| White pawn `wp` | 100,00 % | Black pawn `bp` | 100,00 % |
| Empty | 100,00 % | **Global** | **99,66 %** |

El autor informa ademas que, sobre un conjunto de 12 tableros reales (diagramas de libros, diagramas de periodico, capturas de chess.com y Lichess y publicaciones en redes sociales), el pipeline completo reproduce la posicion exacta en los 12 casos. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El fichero ONNX float32 ocupa 4,6 MB y los requisitos de memoria en ejecucion son del orden de decenas de MB.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU moderna en milisegundos por casilla.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla; tambien cabe en dispositivos de bajos recursos.
- Opciones de despliegue: ONNX Runtime (proveedor CPUExecutionProvider), con el pipeline completo en Python (ONNX Runtime + OpenCV) o en Rust mediante el motor tract en un binario unico. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no se publican cifras concretas; el autor indica ejecucion en CPU en milisegundos por casilla.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de reconocimiento de tableros de ajedrez en la informacion proporcionada. Como referencia de categoria, se compara con alternativas genericas de clasificacion de imagenes y con el propio pipeline ChessTal:

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessTal CNN (este modelo) | 1.143.949 | 64x64x1 grises | Clasificacion de casilla (13 clases) | MIT | ONNX en Hugging Face + pipeline en Python y Rust |
| Clasificadores CNN genericos de imagenes | variable | variable | Clasificacion general | variable | variable |
| Otros modelos de tablero a FEN | no disponible | no disponible | Tablero a FEN | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo clasifica una unica casilla; la conversion completa a FEN depende del pipeline externo de deteccion de tablero, ajuste de rejilla y recorte, que no forma parte de este repositorio.
- El dataset de entrenamiento es sintetico y no se distribuye; el rendimiento en dominios muy distintos a los simulados (por ejemplo, tableros 3D, piezas artisticas no incluidas o diagramas con deformaciones severas) no esta documentado.
- La validacion se realizo sobre una particion sintetica; la evaluacion en 12 tableros reales es un indicio positivo pero de tamano reducido y no constituye una validacion estadistica amplia.
- Riesgo de confusion entre piezas de silueta similar (por ejemplo, rey y reina negros, con precisiones del 99,11 % y 98,21 % respectivamente en validacion) y de errores en casillas con resaltados o coordenadas superpuestas.
- No procesa texto ni lenguaje natural: no tiene capacidades multilingues ni de razonamiento; la etiqueta de idioma `en` es meramente declarativa.
- No se documentan sesgos sociales en el sentido habitual de modelos de lenguaje, pero si un sesgo de dominio hacia los estilos de chess.com y Lichess y hacia el aspecto por defecto de chess.com, que recibio peso extra en el entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene revisar las condiciones de las piezas y temas de terceros que inspiraron el dataset sintetico si se redistribuyen derivados.
- Para produccion, es recomendable validar el pipeline completo sobre una muestra representativa del dominio objetivo antes de confiar en la conversion automatica a FEN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuliovianna/chess-diagram-to-fen
- Pipeline en Python: https://github.com/tuliovianna-lab/chesstal
- Pipeline en Rust: https://github.com/tuliovianna-lab/chesstal-rs
- Motor tract (Rust): https://github.com/sonos/tract
