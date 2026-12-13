# PBatch23888/chesscam-mobilenetv4

## Resumen

ChessCam MobileNetV4 es un modelo de vision por computador especializado en la lectura de posiciones de ajedrez a partir de imagenes o video de camara. Lo desarrolla PBatch23888 para la aplicacion ChessCam (chesscam.net) y resuelve un problema muy concreto: detectar el tablero en la imagen y predecir la pieza de cada una de las 64 casillas, devolviendo directamente una representacion tipo FEN. A diferencia de los modelos de lenguaje, no genera texto: es un modelo de percepcion visual con salida estructurada.

La arquitectura combina un encoder convolucional MobileNetV4 Conv-Medium (de timm) con un decodificador transformer de 4 capas y 64 consultas aprendidas, una por casilla, siguiendo el diseno ChessQueries. El modelo se ha destilado de un teacher DINOv3 ViT-B/16 de 512 x 512, lo que permite obtener una calidad notable con un coste computacional muy reducido: unos 2,15 GMAC por fotograma a 320 x 320 y alrededor de 100 ms por fotograma en la CPU de un Pixel 7a mediante LiteRT.js.

Su relevancia actual radica en que demuestra que tareas de vision estructurada pueden ejecutarse integramente en el navegador sin GPU, con un modelo de 21,8 MB en FP16. La licencia MIT y la disponibilidad de pesos en LiteRT y safetensors lo hacen directamente utilizable tanto en produccion web como en pipelines de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 Conv-Medium (encoder) + transformer decoder de 4 capas con 64 consultas de casilla |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 320 x 320 RGBA) |
| Tipos de cuantizacion | FP16 (LiteRT) y FP32 (safetensors); calibracion de temperatura T = 1.8160 incluida |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite (`.tflite`) y safetensors (PyTorch) |

## Arquitectura y entrenamiento

El encoder es `mobilenetv4_conv_medium` de timm en modo `features_only`. Los mapas de caracteristicas de stride 16 y stride 32 se proyectan a 256 canales cada uno y se fusionan mediante FPN (el de stride 32 se reescala con nearest-upsampling 2x y se suma al de stride 16), produciendo una rejilla unica de 20 x 20 (400 tokens) con codificacion posicional sinusoidal 2D. Sobre esa rejilla opera un transformer decoder post-norm de 4 capas, 8 cabezas, anchura 256 y FFN de 512, con 64 consultas aprendidas (una por casilla en orden FEN, de a8 a h1). Una cabeza de posicion (Linear 256 a 256, GELU, Linear 256 a 3) devuelve el centro (x, y) de cada casilla y su incertidumbre como desviacion tipica.

El entrenamiento emplea destilacion desde un teacher DINOv3 ViT-B/16 (`vit_base_patch16_dinov3.lvd1689m`, 512 x 512) con el mismo decodificador basado en ChessQueries, usando los 15 conjuntos de datos del split de entrenamiento. El modelo predice, por casilla, la pieza entre 13 clases (`. P N B R Q K p n b r q k`) y su localizacion en la imagen, lo que permite a ChessCam ajustar una homografia robusta (tolerante a casillas tapadas por manos) y recortar el tablero automaticamente. Se considera tablero encontrado cuando al menos 40 de las 64 casillas concuerdan con el ajuste y la incertidumbre mediana no supera 0,6 casillas.

## Capacidades

- Clasificacion de piezas de ajedrez en las 64 casillas de un tablero, con 13 clases (vacio, 6 piezas blancas y 6 negras).
- Localizacion de cada casilla en la imagen mediante coordenadas normalizadas (x, y) y estimacion de incertidumbre por casilla.
- Deteccion y recorte automatico del tablero mediante ajuste de homografia a partir de los centros predichos.
- Orientacion del tablero: la salida de atencion de cada consulta indica hacia donde queda la fila 8.
- Inferencia en navegador sobre CPU via LiteRT.js (WebAssembly), sin necesidad de GPU.
- Entrada RGBA uint8 de 320 x 320, adecuada para fotogramas de video en tiempo real.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Digitalizacion de partidas en directo desde el movil: la aplicacion captura fotogramas de la camara, el modelo predice las 64 casillas y un rastreador (BeamTracker de `@chesscam/recorder`) reconstruye la secuencia de jugadas a partir de los fotogramas sucesivos.
- Analisis posterior de video subido: el modo Record/Upload reprocesa grabaciones de canales de ajedrez a 4 fps y extrae la partida completa; con 83,5% de partidas perfectas en el conjunto de test, es viable para resumenes automaticos.
- Entrenadores y herramientas de estudio: convertir una foto de un tablero fisico en FEN para cargarla en un motor de analisis o en un visor PGN, sin escribir la posicion a mano.
- Aplicaciones educativas de ajedrez: reconocer la posicion en pantalla o en un tablero real para ofrecer pistas o validar movimientos, aprovechando la inferencia local en el navegador y la ausencia de coste de servidor.
- Retransmisiones y streaming: integracion en overlays o herramientas de produccion que detectan el tablero en el video del stream y sincronizan la posicion con un tablero digital.
- Vision embebida y edge: al ejecutarse en CPU movil en torno a 100 ms por fotograma, encaja en apps offline o dispositivos de bajo consumo donde no hay GPU disponible.
- Investigacion en vision estructurada: servir de base para experimentos de deteccion de objetos con consultas fijas (una por casilla) y destilacion desde modelos ViT grandes.

## Benchmarks y rendimiento

Evaluacion a nivel de imagen (tablero exacto % / acierto por casilla %):

| Modelo | Entrada | Test | Video Test |
|---|---:|---:|---:|
| ChessCam MobileNetV4 v5 (teacher DINOv3-B) | 320 x 320 | 36,0% / 95,03% | 71,3% / 99,11% |
| ChessCam MobileNetV4 v4 | 320 x 320 | 36,0% / 95,09% | 68,2% / 98,83% |
| ChessCam MobileNetV4 v3 | 320 x 320 | 32,0% / 94,28% | 57,9% / 98,06% |
| ChessQ Lite V6 | 644 x 644 | 62,0% / 98,66% | 64,4% / 97,87% |

Evaluacion a nivel de video (modo Record/Upload, 97 partidas de test, 6 canales, 4 fps):

| Modelo | Partidas perfectas | Prefijo correcto | Correcciones | Casillas mal leidas/fotograma |
|---|---:|---:|---:|---:|
| ChessCam MobileNetV4 v5 | 81/97 (83,5%) | 91,7% | 338 (3,48/partida) | 0,48 |
| ChessCam MobileNetV4 v4 | 80/97 (82,5%) | 91,2% | 239 (2,46/partida) | 0,55 |
| ChessCam MobileNetV4 v3 | 73/97 (75,3%) | 87,4% | 577 (5,95/partida) | 0,93 |

Por conjunto de datos, el modelo v5 destaca en ChessReD (87,5% / 99,75%), ChessCog (84,5% / 99,72%), CVChess (96,9% / 99,95%) y Charlotte (89,2% / 99,73%), y rinde peor en ChessQ Test whole (20,0% / 92,31%) y Samryan (17,4% / 97,08%).

## Requisitos de hardware

- Inferencia en navegador sobre CPU con LiteRT.js (WebAssembly): el modelo FP16 ocupa 21,8 MB y tarda unos 100 ms por fotograma en un Pixel 7a.
- No requiere GPU para el caso de uso principal; el coste por fotograma es de aproximadamente 2,15 GMAC a 320 x 320.
- En GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) sobra para procesar video en tiempo real; no se han publicado cifras de throughput en GPU.
- En PyTorch (safetensors FP32, 43,3 MB) el modelo cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM; la VRAM real depende del tamano de lote.
- Despliegue recomendado: LiteRT.js en web; PyTorch nativo para entrenamiento o evaluacion; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo visual de este tipo).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tablero exacto (test) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| ChessCam MobileNetV4 v5 | no disponible | 320 x 320 | 36,0% | MIT | LiteRT, safetensors |
| ChessQ Lite V6 | no disponible | 644 x 644 | 62,0% | no disponible | no disponible |
| ChessCam MobileNetV4 v4 | no disponible | 320 x 320 | 36,0% | MIT | LiteRT, safetensors |
| ChessCam MobileNetV4 v3 | no disponible | 320 x 320 | 32,0% | MIT | LiteRT, safetensors |

Frente a ChessQ Lite V6, el modelo de ChessCam es menos preciso en tableros exactos sobre imagen estatica (36,0% frente a 62,0%), pero rinde mejor en el conjunto de video (71,3% frente a 64,4%) y esta optimizado para ejecucion en CPU movil con una entrada cuatro veces menor. No se dispone de datos de parametros ni licencia de ChessQ Lite V6 en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada en tableros completos: el acierto de tablero exacto en el split de test es del 36,0%, aunque el acierto por casilla supera el 95%; los errores se concentran en posiciones dificiles o recortes incompletos.
- Dependencia de la deteccion del tablero: si menos de 40 casillas concuerdan con la homografia o la incertidumbre mediana supera 0,6 casillas, el tablero se considera no encontrado y se reintenta sobre un recorte alternativo.
- Rendimiento desigual por dominio: cae notablemente en Samryan (17,4% de tablero exacto) y en ChessQ whole (20,0%), por lo que conviene validar sobre el estilo de imagen concreto de la aplicacion.
- Modelo puramente visual: no procesa lenguaje, no admite prompts ni tool calling, y no debe usarse para tareas fuera del reconocimiento de tableros de ajedrez.
- Riesgo de confusion con tableros fisicos atipicos, piezas no estandar, iluminacion adversa u oclusiones prolongadas; el sistema mitiga oclusiones parciales por manos, pero no las elimina.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base de timm y del teacher DINOv3 por si imponen restricciones adicionales.
- No se han documentado sesgos de genero, raza u otros atributos sociales; el riesgo relevante es el error de clasificacion de piezas, no el sesgo social.
- La fecha de creacion del repositorio (2026-10-25) y la referencia arXiv 2608.30762 deben verificarse antes de citarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/chesscam-mobilenetv4
- Aplicacion ChessCam: https://www.chesscam.net
- Repositorio ChessQueries: https://github.com/JSeytre/chessqueries
- Paper ChessQueries: https://arxiv.org/abs/2608.30762
- LiteRT.js (documentacion de Google): https://ai.google.dev/edge/litert/web
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
