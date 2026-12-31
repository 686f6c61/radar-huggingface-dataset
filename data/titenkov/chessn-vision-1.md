# titenkov/chessn-vision-1

## Resumen

ChessN Vision 1 es un modelo de vision por computador especializado en reconocimiento de tableros de ajedrez a partir de una unica fotografia. Desarrollado por Pavel Titenkov (usuario `titenkov` en Hugging Face), recibe una imagen RGB y devuelve la colocacion completa de las 64 casillas en notacion FEN, una puntuacion de confianza por casilla y las cuatro esquinas del tablero en pixeles. Forma parte del proyecto Boardsight (chessn.org) y esta disenado para ejecutarse en dispositivos con recursos limitados, como un telefono movil.

Tecnicamente es un modelo de aproximadamente 32,4 millones de parametros (129 MB) que combina un codificador ViT-S/14 de DINOv2 (`timm/vit_small_patch14_dinov2.lvd142m`) con un decodificador transformer de 68 consultas (queries). Se entreno exclusivamente con 40.910 imagenes sinteticas del dataset ChessN Vision Train, sin fotografias reales de tableros.

Su relevancia actual radica en que resuelve una tarea concreta de vision (image-to-FEN) con un modelo lo suficientemente pequeno para inferencia on-device, y publica resultados separados sobre fotos reales (75,7 % de tableros completos correctos en 477 imagenes) y tableros renderizados (90,3 % en 300 imagenes), lo que permite evaluar de forma realista su comportamiento fuera del dominio sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador DINOv2 ViT-S/14 + decodificador transformer con 68 consultas |
| Parametros totales | 32.358.927 (~32,4 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 518 × 518 RGB con una vista completa y tres recortes) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (la salida es notacion FEN, independiente del idioma) |
| Licencia | CC BY-SA 4.0 para los pesos; AGPL-3.0 para el codigo |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo usa un codificador ViT-S/14 preentrenado con DINOv2 (`timm/vit_small_patch14_dinov2.lvd142m`) como backbone visual, sobre el que se anade un decodificador transformer con 68 consultas. La entrada se procesa a 518 × 518 pixeles RGB, combinando una vista de la fotografia completa con tres primeros planos del tablero. Las 68 consultas del decodificador producen la colocacion de las piezas, las confianzas por casilla y las coordenadas de las cuatro esquinas del tablero.

El entrenamiento se realizo exclusivamente con 40.910 imagenes sinteticas del dataset `titenkov/chessn-vision-train`, sin fotografias reales. Segun la model card, los errores observados en fotos reales se usaron para decidir que imagenes sinteticas se renderizaban, lo que implica un ajuste iterativo del conjunto de datos sinteticos sin incorporar fotos reales al entrenamiento. No se mencionan tecnicas de RLHF, DPO ni entrenamiento por refuerzo; el objetivo es de vision estructurada (deteccion y clasificacion de casillas), no de generacion de lenguaje.

## Capacidades

- Reconocimiento de tableros de ajedrez en fotografias: devuelve la colocacion de piezas en las 64 casillas como cadena FEN.
- Confianza por casilla: 64 valores entre 0 y 1 en el orden del FEN (a8, b8 ... h1).
- Deteccion de esquinas: devuelve las cuatro esquinas del tablero en pixeles (cercana-izquierda, cercana-derecha, lejana-derecha, lejana-izquierda).
- Orientacion configurable: el parametro `white` indica donde esta el bando blanco visto desde la camara (`near`, `far`, `left`, `right`).
- Procesamiento de una vista completa y tres primeros planos en una sola pasada.
- Inferencia on-device: tamano reducido (129 MB) orientado a moviles.
- No cubre el turno de juego ni los derechos de enroque: esos campos no forman parte de la salida.

## Casos de uso

- Digitalizacion de partidas sobre tablero fisico: a partir de una foto tomada con el movil se obtiene el FEN para importarlo en un visor o motor de analisis (Stockfish, Lichess, Chess.com). El modelo esta pensado para ejecutarse en el propio telefono.
- Aplicaciones moviles de ajedrez (tipo Boardsight): reconocimiento de posicion en tiempo real dentro de una app que muestra evaluacion o sugerencias; el tamano de 129 MB permite el despliegue local sin servidor.
- Archivo y catalogacion de posiciones: procesado por lotes de fotografias de libros, revistas o colecciones para generar un indice en FEN y poder buscar o reproducir posiciones.
- Herramientas para entrenadores y clubes: captura rapida de posiciones de ejercicios o partidas de clase para generar material de estudio y diagramas.
- Asistencia a arbitros o cronistas: transcripcion de la posicion final de una partida a partir de una foto, con confianzas por casilla para revisar manualmente solo las casillas dudosas.
- Integracion en pipelines de vision con deteccion previa: combinado con un detector de tablero o de esquinas, se puede usar para leer posiciones en entornos controlados (torneos, retransmisiones) donde la orientacion del tablero es conocida.
- Generacion de datos etiquetados: util para validar o anotar imagenes de tableros en proyectos de investigacion sobre vision y juegos de mesa, dado que devuelve FEN y confianzas.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion propios, no benchmarks estandar (MMLU, HumanEval, etc.). Se presentan tal cual:

| Conjunto | Metrica | Resultado |
|---|---|---|
| ChessN Vision Test (477 fotos reales) | Tablero completo correcto | 75,7 % |
| ChessN Vision Test (300 tableros renderizados) | Tablero completo correcto | 90,3 % |
| ChessN Vision Test (477 fotos reales) | Casilla individual correcta | 99,2 % |
| ChessN Vision Test (300 tableros renderizados) | Casilla individual correcta | 99,8 % |

Notas de la evaluacion: el modelo no se entreno con ninguno de los dos conjuntos de prueba. Las fotos reales provienen de una fuente publica (github.com/samryan18/chess-dataset) y muestran un unico conjunto de piezas, mayoritariamente visto desde arriba, por lo que otros conjuntos y angulos pueden dar resultados distintos. Los tableros se comparan en la direccion de lectura que mejor encaja. No se han publicado resultados de benchmarks estandar comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; el modelo pesa 129 MB en safetensors y el tamano del repositorio es de 0,1 GB, por lo que la huella de memoria en fp32 ronda los 130 MB de pesos mas las activaciones de ViT-S/14 y el decodificador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para inferencia en precision completa; GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer (RTX 4090, 3090, 3060, etc.) e incluso en CPU o movil, dado el tamano de 32,4 M de parametros.
- Opciones de despliegue: PyTorch + timm + safetensors + pillow + numpy + huggingface_hub, segun el ejemplo de la model card (`predict.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros modelos de reconocimiento de tableros de ajedrez ni a modelos comparables de image-to-FEN.

| Modelo | Parametros | Contexto | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessN Vision 1 | 32,4 M | No aplica (vision) | 75,7 % tablero real / 99,2 % casilla real | CC BY-SA 4.0 (pesos) | Hugging Face |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Una sola pieza de tablero por foto y completamente visible: las fotos con varios tableros, tableros parciales o piezas tapadas quedan fuera del caso de uso valido.
- Confusion entre reyes y reinas del mismo color: es el error mas comun senalado en la model card.
- No devuelve turno de juego ni derechos de enroque; cualquier aplicacion que necesite la posicion completa en FEN debe completar esos campos aparte.
- Sesgo de dominio: el entrenamiento es 100 % sintetico y las fotos reales de evaluacion muestran un unico conjunto de piezas y angulos mayoritariamente cenitales; otros estilos de piezas, iluminaciones o perspectivas pueden degradar el resultado.
- Riesgo de alucinacion estructural: el decodificador asigna piezas a las 64 casillas aunque la imagen no corresponda a un tablero valido; no hay garantia de coherencia con las reglas del ajedrez (numero de piezas, posiciones legales).
- Licencia compartida: los pesos son CC BY-SA 4.0 (uso comercial permitido con atribucion y share-alike de las modificaciones); el codigo es AGPL-3.0, lo que impone obligaciones copyleft si se distribuye como servicio en red.
- No hay datos sobre cuantizacion ni formatos optimizados para edge publicados, por lo que en moviles habria que exportar/conversar los pesos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/titenkov/chessn-vision-1
- Dataset de entrenamiento: https://huggingface.co/datasets/titenkov/chessn-vision-train
- Dataset de evaluacion: https://huggingface.co/datasets/titenkov/chessn-vision-test
- Proyecto Boardsight: https://chessn.org
- Modelo base DINOv2 ViT-S/14: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Fuente de las fotos reales de evaluacion: https://github.com/samryan18/chess-dataset
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
