# PBatch23888/chesscam-mobilenetv4

## Resumen

ChessCam MobileNetV4 es un modelo de vision por computador especializado en la lectura de posiciones de ajedrez a partir de imagenes o video de camara, desarrollado por el usuario PBatch23888 para el proyecto ChessCam. Su tarea principal es convertir una imagen de un tablero en una representacion tipo FEN, prediciendo para cada una de las 64 casillas tanto la pieza presente como su posicion espacial en la imagen, lo que permite al sistema localizar y recortar el tablero de forma automatica.

El modelo parte de un encoder MobileNetV4 Conv-Medium de la libreria timm, podado y combinado con un decoder transformer de 4 capas y 64 consultas aprendidas (una por casilla), siguiendo el enfoque ChessQueries. Se destila de un profesor DINOv3 ViT-B/16 de 512 x 512 y se distribuye en formatos LiteRT/TFLite (INT8 y FP16) y safetensors (FP32), pensados para inferencia en navegador mediante LiteRT.js.

Su relevancia actual radica en que ofrece un modelo compacto (6,2 MB en INT8) capaz de procesar imagenes de 320 x 320 a 51 ms por fotograma en la CPU de un Pixel 7a, lo que habilita aplicaciones de reconocimiento de tableros en tiempo real directamente en el cliente web sin depender de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MobileNetV4 Conv-Medium podado + decoder transformer de 4 capas con 64 consultas de casilla |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 320 x 320) |
| Tipos de cuantizacion | INT8 estatico, FP16, FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto libre) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT) y safetensors |

## Arquitectura y entrenamiento

El encoder es `mobilenetv4_conv_medium` de timm en modo `features_only`, podado: la etapa 3 conserva solo su primer bloque (se eliminan los bloques 3.1 a 3.10) y las capas de expansion de los bloques de la etapa 2 tienen un 25 % menos de canales (por ejemplo, 480 en lugar de 640). Los mapas de caracteristicas de stride 16 y stride 32 se proyectan cada uno a 256 canales y se fusionan mediante FPN (el de stride 32 se reescala 2x por vecino mas cercano y se suma al de stride 16), produciendo una rejilla de 20 x 20 con 400 tokens. Estos tokens reciben codificaciones posicionales senoidales 2D y alimentan un decoder transformer post-norm de 4 capas, 8 cabezas, anchura 256 y FFN de 512, al que asisten 64 consultas aprendidas (una por casilla). Una cabeza de posicion (Linear 256 a 256, GELU, Linear 256 a 3) sobre cada casilla decodificada devuelve su centro y su incertidumbre.

El modelo se destila de un profesor DINOv3 ViT-B/16 (`vit_base_patch16_dinov3.lvd1689m`, 512 x 512) con el mismo decoder basado en ChessQueries, entrenado sobre los 15 conjuntos de datos disponibles (solo `Split.TRAIN`). La entrada es un tensor uint8 RGBA de forma (1, 320, 320, 4). Las salidas son tres tensores: probabilidades de pieza por casilla de forma (1, 64, 13) con clases `. P N B R Q K p n b r q k`, centro e incertidumbre de cada casilla de forma (1, 64, 3) y atencion de cada consulta de forma (1, 64, 2), util para orientar el tablero. ChessCam ajusta una homografia a los centros de las casillas para recortar el tablero de forma robusta frente a oclusiones.

## Capacidades

- Clasificacion de piezas de ajedrez en las 64 casillas, con 13 clases (vacio, peon, caballo, alfil, torre, dama y rey en ambos colores).
- Localizacion espacial de cada casilla en la imagen (coordenadas normalizadas en [0, 1]) con estimacion de incertidumbre.
- Deteccion de la orientacion del tablero a traves de la atencion de las consultas, que permite identificar donde queda la fila 8.
- Inferencia en navegador mediante LiteRT.js sobre CPU (WebAssembly) y en PyTorch con los pesos safetensors.
- Procesamiento de imagen individual y de video (los benchmarks incluyen evaluacion a nivel de video a 4 fps).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.

## Casos de uso

- Digitalizacion de partidas en directo desde camara: el modelo predice pieza y posicion de cada casilla en cada fotograma, y la homografia ajustada a los centros permite recortar el tablero automaticamente aunque haya manos u objetos tapando casillas.
- Aplicaciones web de analisis de ajedrez sin backend: al ejecutarse con LiteRT.js en el navegador (51 ms por fotograma en CPU de Pixel 7a con 4 hilos), permite leer tableros desde la camara del usuario sin enviar imagenes a un servidor.
- Reconstruccion de partidas grabadas en video: con el rastreador BeamTracker de `@chesscam/recorder` a 4 fps, el modelo alcanza 82 de 97 partidas perfectas (84,5 %) y un 90,1 % de prefijo correcto en los benchmarks de video.
- Correccion de posiciones en aplicaciones de entrenamiento: la salida de incertidumbre por casilla permite senalar al usuario las casillas dudosas para revision manual.
- Archivado y busqueda de partidas: al convertir imagenes o video de torneos en FEN, se pueden indexar y buscar partidas por posicion.
- Asistencia a arbitros o jugadores en torneos: lectura rapida de la posicion actual desde una foto para comprobar la notacion o detectar irregularidades.
- Integracion en pipelines de vision con PyTorch: los pesos safetensors en FP32 (22 MB) permiten reentrenamiento o evaluacion offline con TensorRT en GPU.

## Benchmarks y rendimiento

Los resultados corresponden a los checkpoints FP32 ejecutados con TensorRT (FP16). El archivo INT8 de v6 lee 0,4 puntos menos de casillas correctas en ChessQ Test que su checkpoint FP32.

Evaluacion a nivel de imagen (formato Exact Board % / Per-Square %):

| Modelo | Entrada | Test | Video Test |
|---|---:|---:|---:|
| ChessCam MobileNetV4 v6 | 320 x 320 | 36,0 % / 94,16 % | 70,1 % / 99,07 % |
| ChessCam MobileNetV4 v5 | 320 x 320 | 36,0 % / 95,03 % | 71,3 % / 99,11 % |
| ChessQ Lite V6 | 644 x 644 | 62,0 % / 98,66 % | 64,4 % / 97,87 % |

Desglose por conjunto de datos (v6 / v5 / ChessQ Lite V6):

| Dataset (test) | v6 | v5 | ChessQ Lite V6 |
|---|---:|---:|---:|
| ChessQ Test (crop) | 36,0 % / 94,16 % | 36,0 % / 95,03 % | 62,0 % / 98,66 % |
| ChessQ Test (whole) | 18,0 % / 91,97 % | 20,0 % / 92,31 % | 62,0 % / 98,81 % |
| ChessReD | 88,7 % / 99,77 % | 87,5 % / 99,75 % | 98,9 % / 99,98 % |
| ChessCog | 87,7 % / 99,79 % | 84,5 % / 99,72 % | 98,0 % / 99,97 % |
| ChessCam | 51,6 % / 98,71 % | 54,5 % / 98,84 % | 33,4 % / 97,11 % |
| SLCC | 76,7 % / 98,88 % | 73,7 % / 98,81 % | 84,7 % / 99,49 % |
| CVChess | 98,4 % / 99,98 % | 96,9 % / 99,95 % | 100,0 % / 100,00 % |
| Synthetic | 46,8 % / 98,21 % | 37,8 % / 97,92 % | 41,7 % / 96,80 % |
| Digitizer | 78,2 % / 99,48 % | 75,0 % / 99,46 % | 94,1 % / 99,91 % |
| Fenit | 72,4 % / 99,35 % | 72,4 % / 99,22 % | 81,0 % / 99,14 % |
| Samryan | 23,9 % / 96,50 % | 17,4 % / 97,08 % | 37,0 % / 95,21 % |
| YunkerChess | 77,8 % / 99,32 % | 76,6 % / 99,28 % | 81,5 % / 99,35 % |
| ChessFlow | 71,1 % / 99,14 % | 74,7 % / 99,29 % | 73,0 % / 98,78 % |
| Anna Cramling | 55,0 % / 97,83 % | 55,9 % / 98,09 % | 47,7 % / 95,93 % |
| Charlotte | 89,2 % / 99,72 % | 89,2 % / 99,73 % | 91,7 % / 99,76 % |
| ChessBase India | 82,7 % / 99,55 % | 81,8 % / 99,51 % | 77,1 % / 99,20 % |
| MaDD | 44,7 % / 98,86 % | 50,0 % / 98,77 % | 15,3 % / 94,21 % |

Evaluacion a nivel de video (modo grabacion/subida, 97 partidas de test en 6 canales a 4 fps con BeamTracker):

| Modelo | Partidas perfectas | Prefijo correcto | Correcciones | Casillas mal leidas/fotograma |
|---|---:|---:|---:|---:|
| ChessCam MobileNetV4 v6 | 82/97 (84,5 %) | 90,1 % | 285 (2,94/partida) | 0,50 |
| ChessCam MobileNetV4 v5 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo INT8 ocupa 6,2 MB y el safetensors FP32 22 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible (el modelo esta disenado para CPU y navegador; los benchmarks usan TensorRT en GPU para los checkpoints FP32).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU de movil; en Pixel 7a con CPU y LiteRT.js a 4 hilos procesa 51 ms por fotograma (18 % mas rapido que v5; 45 % mas rapido en CPU de escritorio).
- Opciones de despliegue: LiteRT.js en navegador (WebAssembly, CPU), LiteRT/TFLite nativo, PyTorch con safetensors y TensorRT para GPU.
- Latencia y throughput: 51 ms por fotograma en Pixel 7a con CPU; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Entrada | Exact Board % (Test) | Per-Square % (Test) | Exact Board % (Video Test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ChessCam MobileNetV4 v6 | 320 x 320 | 36,0 % | 94,16 % | 70,1 % | MIT | Hugging Face (este repo) |
| ChessCam MobileNetV4 v5 | 320 x 320 | 36,0 % | 95,03 % | 71,3 % | MIT | Hugging Face (mismo repo) |
| ChessQ Lite V6 | 644 x 644 | 62,0 % | 98,66 % | 64,4 % | no disponible | no disponible |

ChessCam MobileNetV4 prioriza velocidad y tamano (320 x 320, 6,2 MB en INT8) frente a ChessQ Lite V6, que obtiene mejor exactitud en imagen (62,0 % frente a 36,0 % de tablero exacto en ChessQ Test) a costa de una entrada de 644 x 644 y mayor coste computacional. En video, ChessCam MobileNetV4 v6 supera a ChessQ Lite V6 (70,1 % frente a 64,4 % de tablero exacto), lo que refleja su orientacion a captura continua desde camara.

## Limitaciones y advertencias

- La exactitud de tablero completo en imagen es baja en ChessQ Test (36,0 %) y especialmente en ChessQ Test (whole) (18,0 %), por lo que el recorte previo del tablero es critico para un uso fiable.
- El archivo INT8 de v6 pierde 0,4 puntos de casillas correctas en ChessQ Test respecto a su checkpoint FP32.
- La salida de atencion de las consultas esta sesgada hacia el centro del tablero y solo debe usarse para orientacion, no para localizacion precisa.
- El modelo esta entrenado exclusivamente para ajedrez sobre tableros 8x8; no generaliza a otras tareas de vision.
- No se dispone de informacion sobre sesgos en la model card; los resultados varian notablemente entre conjuntos de datos (por ejemplo, 23,9 % en Samryan frente a 98,4 % en CVChess), lo que indica sensibilidad a estilos de tablero y condiciones de captura.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos de los conjuntos de datos de entrenamiento (15 datasets) y del modelo base timm/MobileNetV4.
- La model card no documenta el numero de parametros ni el regimen de cuantizacion fuera de los archivos publicados; cualquier integracion en produccion deberia validarse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/chesscam-mobilenetv4
- Proyecto ChessCam: https://www.chesscam.net
- Repositorio ChessQueries: https://github.com/JSeytre/chessqueries
- Paper ChessQueries: https://arxiv.org/abs/2608.30762
- LiteRT.js: https://ai.google.dev/edge/litert/web
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
