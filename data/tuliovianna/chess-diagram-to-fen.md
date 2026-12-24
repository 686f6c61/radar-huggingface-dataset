# tuliovianna/chess-diagram-to-fen

## Resumen

ChessTal CNN es una red neuronal convolucional pequena (1,14 M de parametros, 4,6 MB) desarrollada por tuliovianna que clasifica una casilla individual de un tablero de ajedrez en una de 13 clases: las 12 piezas (blancas y negras) mas la casilla vacia. Es el nucleo de la herramienta ChessTal, cuyo pipeline completo (deteccion del tablero, ajuste de la rejilla, troceado y ensamblado del FEN) convierte una imagen de un tablero en una cadena FEN (Forsyth-Edwards Notation), el formato estandar de posiciones de ajedrez.

El modelo esta pensado para diagramas impresos de libros y revistas, diagramas de periodico con casillas oscuras tramadas, capturas de pantalla de plataformas como chess.com o Lichess y publicaciones en redes sociales donde el tablero aparece rodeado de otro contenido. Su entrada en escala de grises es deliberada: elimina la dependencia del tema de color del tablero y mejora la generalizacion a diagramas en blanco y negro y a cualquier esquema de color en pantalla.

Su relevancia practica radica en que se ejecuta en CPU en milisegundos sin necesidad de GPU, se distribuye en ONNX (opset 17, float32) con licencia MIT y dispone de implementaciones abiertas del pipeline completo en Python (ONNX Runtime + OpenCV) y en Rust (un unico binario sobre tract).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques Conv2D + BatchNorm + MaxPool, seguidos de Flatten, Dense 128 con Dropout 0.5 y Dense 13 con softmax) |
| Parametros totales | 1.143.949 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 64x64x1) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma declarada; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, float32, 4,6 MB) |

Detalles adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | Tensor float32 `[batch, 64, 64, 1]` (NHWC), escala de grises, pixeles normalizados a 0..1 |
| Salida | Tensor float32 `[batch, 13]`, probabilidades softmax |
| Clases | `bb bk bn bp bq br empty wb wk wn wp wq wr` |
| Framework de entrenamiento | Keras 3 / TensorFlow, exportado con tf2onnx (diferencia maxima frente a Keras: 2 x 10^-6) |
| Tamano del repositorio | 0,0 GB (solo `modelo_cnn.onnx` y `classes_cnn.json`) |

## Arquitectura y entrenamiento

La red es una CNN secuencial de tres bloques convolucionales: Conv2D de 32 filtros (3x3, ReLU) + BatchNorm + MaxPool 2x2, Conv2D de 64 filtros con la misma estructura y Conv2D de 128 filtros con la misma estructura. A continuacion aplana la salida, aplica una capa densa de 128 neuronas con ReLU y Dropout 0,5, y termina en una capa densa de 13 neuronas con softmax. El total es de 1.143.949 parametros en 4,6 MB.

El entrenamiento se realizo sobre un dataset sintetico de 8.736 recortes de casilla (7.280 de entrenamiento y 1.456 de validacion, perfectamente balanceado entre las 13 clases, 112 por clase en validacion). Cada recorte procede de un tablero renderizado que combina unos 60 temas de tablero y 70 conjuntos de piezas de chess.com y Lichess, un estilo de periodico impreso con tramado diagonal en las casillas oscuras, coordenadas del tablero (a-h, 1-8) dibujadas dentro de las casillas con el color de cada plataforma, resaltados de casilla (amarillo de ultimo movimiento, rojo, azul) y puntos de sugerencia de movimiento. En el 25 % de las imagenes de entrenamiento se simulo baja resolucion (reduccion y ampliacion). Se dio peso extra al aspecto por defecto de chess.com (tablero verde con piezas Neo), el mas frecuente en capturas de pantalla.

La aumentacion en linea aplico pequenas traslaciones y zoom (para simular troceados imperfectos), cambios de brillo y contraste y ruido gaussiano. No se usaron inversion de color ni volteos, ya que cambiarian la etiqueta (blanco por negro, piezas invertidas). El optimizador fue Adam con entropia cruzada categorica dispersa, tamano de lote 32, parada temprana sobre la perdida de validacion (detencion en la epoca 30) y reduccion del learning rate a la mitad en meseta. El dataset no se distribuye.

## Capacidades

- Clasificacion de una casilla de ajedrez en 13 clases (12 piezas mas casilla vacia) a partir de una imagen en escala de grises de 64x64.
- Reconocimiento robusto a temas de color: al operar en escala de grises, funciona con tableros de cualquier esquema cromatico, incluidos diagramas impresos en blanco y negro.
- Reconocimiento de diagramas de periodico con casillas oscuras tramadas.
- Reconocimiento de capturas de pantalla de chess.com, Lichess y otras plataformas y aplicaciones.
- Tolerancia a coordenadas del tablero dibujadas dentro de las casillas, resaltados de ultimo movimiento y puntos de sugerencia.
- Tolerancia a baja resolucion (simulada en el 25 % del entrenamiento).
- Inferencia en CPU en milisegundos, sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagenes de proposito especifico.
- El pipeline completo que la rodea (deteccion del tablero, ajuste de rejilla, troceado y ensamblado del FEN) esta disponible en codigo abierto en Python y Rust.

## Casos de uso

- Digitalizacion de posiciones de libros y revistas de ajedrez: el modelo clasifica cada casilla de un diagrama impreso y el pipeline ensambla la cadena FEN, permitiendo importar posiciones historicas a un tablero digital o a una base de datos de partidas sin transcripcion manual. El entrenamiento con tramado diagonal en casillas oscuras lo hace adecuado para este escenario.
- Extraccion de posiciones desde capturas de pantalla de chess.com o Lichess: el pipeline detecta el tablero dentro de la captura, lo ajusta a la rejilla y clasifica las 64 casillas; el peso extra dado al aspecto por defecto de chess.com reduce los errores en el caso mas frecuente.
- Analisis de publicaciones en redes sociales: permite recuperar la posicion mostrada en una imagen publicada, por ejemplo para analisis automatico de tacticas o para alimentar un motor de ajedrez con la posicion reconstruida.
- Construccion de bases de datos de diagramas: procesado por lotes de imagenes para generar un corpus de posiciones en FEN indexable, aprovechando que la inferencia en CPU es rapida y no requiere GPU.
- Integracion en herramientas de escritorio o moviles: la implementacion en Rust (un unico binario sobre tract) y el tamano de 4,6 MB permiten incrustar el modelo en aplicaciones ligeras sin dependencias pesadas.
- Generacion de etiquetas para entrenar otros modelos: la model card indica que la red de diagramas de chess-book-ocr se entreno con diagramas de libros impresos usando ChessTal para producir las primeras etiquetas.
- Verificacion automatica de diagramas en editoriales o archivistas: comprobar que la posicion impresa coincide con la FEN esperada antes de publicar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de casillas (13 clases) | ChessTal synthetic chess squares (validacion, 1.456 recortes) | Precision de validacion (%) | 99,66 |

Desglose por clase en la misma particion de validacion (112 recortes por clase):

| Clase | Precision | Clase | Precision |
|---|---|---|---|
| Rey blanco `wk` | 100,00 % | Rey negro `bk` | 99,11 % |
| Dama blanca `wq` | 99,11 % | Dama negra `bq` | 98,21 % |
| Torre blanca `wr` | 100,00 % | Torre negra `br` | 100,00 % |
| Alfil blanco `wb` | 100,00 % | Alfil negro `bb` | 100,00 % |
| Caballo blanco `wn` | 100,00 % | Caballo negro `bn` | 99,11 % |
| Peon blanco `wp` | 100,00 % | Peon negro `bp` | 100,00 % |
| Vacia | 100,00 % | Total | 99,66 % |

Ademas, la model card indica que, sobre un conjunto de 12 tableros del mundo real (diagramas de libros, diagramas de periodico, capturas de chess.com y Lichess y publicaciones en redes sociales), el pipeline completo reproduce la posicion exacta en los 12 casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo pesa 4,6 MB en float32 y puede ejecutarse en CPU con ONNX Runtime (`CPUExecutionProvider`), sin memoria de GPU.
- GPU recomendadas: no son necesarias; cualquier GPU compatible con ONNX Runtime serviria, pero no se documenta ningun proveedor distinto de CPU.
- Cabe en cualquier GPU de consumo, y tambien en entornos sin GPU (portatiles, Raspberry Pi, contenedores pequenos).
- Opciones de despliegue: ONNX Runtime en Python (con OpenCV para el pipeline), tract en Rust (binario unico, implementacion `chesstal-rs`). La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador CNN.
- Latencia y throughput: la model card indica que se ejecuta en CPU en milisegundos por casilla, sin dar cifras exactas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia de categoria, la model card menciona `tuliovianna/chess-book-ocr`, otro modelo del mismo autor orientado a leer libros de ajedrez completos (texto y jugadas) y cuyo diagrama de red se entreno con diagramas de libros impresos; la model card remite a ChessTal para capturas de pantalla, publicaciones en redes sociales y fotografias sueltas, y a chess-book-ocr para libros completos. No se detallan parametros, contexto ni resultados de ese modelo en la informacion disponible.

## Limitaciones y advertencias

- El modelo clasifica una casilla individual; por si solo no detecta el tablero, no ajusta la rejilla ni ensambla el FEN. Estas tareas dependen del pipeline externo (Python o Rust).
- El dataset de entrenamiento es sintetico y no se distribuye; el rendimiento en condiciones de imagen muy distintas (fotografias con perspectiva fuerte, iluminacion desigual, piezas fisicas) no esta documentado.
- La precision del 99,66 % y los resultados sobre los 12 tableros reales son datos declarados por el autor y no verificados de forma independiente.
- La clase con menor precision en validacion es la dama negra (98,21 %), seguida de rey negro, dama blanca, caballo negro y caballo blanco (99,11 %); los errores se concentran en esas clases.
- Se entreno sin inversion de color ni volteos, de modo que una imagen invertida o con el tablero orientado al reves respecto a la convencion produciria etiquetas incorrectas si el pipeline no lo corrige.
- No procesa texto ni lenguaje natural: la etiqueta de idioma `en` es informativa y no implica capacidades multilingues.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- La model card no documenta sesgos ni riesgos de alucinacion en el sentido de modelos generativos; el riesgo principal es la clasificacion erronea de casillas en imagenes fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuliovianna/chess-diagram-to-fen
- Implementacion Python del pipeline (ONNX Runtime + OpenCV): https://github.com/tuliovianna-lab/chesstal
- Implementacion Rust del pipeline (tract, binario unico): https://github.com/tuliovianna-lab/chesstal-rs
- Modelo hermano para libros de ajedrez: https://huggingface.co/tuliovianna/chess-book-ocr
- Motor de inferencia en Rust (tract): https://github.com/sonos/tract
