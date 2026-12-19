# tuliovianna/chess-book-ocr

## Resumen

chess-book-ocr es un modelo de reconocimiento de texto especializado en notación de ajedrez impresa en libros. Lo desarrolla tuliovianna y parte de PaddlePaddle/PP-OCRv6_medium_rec_safetensors, sobre el que se ha hecho un ajuste fino (finetune) para cubrir lo que un OCR genérico suele fallar: figurinas de piezas (♘f6), marcas de anotación (! ? !? ??) y signos de evaluación (⩲ ⩱ ± ∓ ∞). Adicionalmente incluye una segunda red pequeña que lee diagramas de tablero y los convierte a FEN.

El modelo se distribuye en formato ONNX y se compone de dos redes: `chess-text.onnx` (31 MB) para líneas de texto y `chess-squares.onnx` (3 MB) para diagramas. La red de texto reconoce un alfabeto de 225 caracteres y emplea decodificación CTC; la red de diagramas clasifica cada una de las 64 casillas en 13 clases (vacía o una de las 12 piezas). Es relevante ahora porque permite digitalizar libros de ajedrez impresos a PGN/FEN con alta precisión (99,8-99,99 % de caracteres correctos en los conjuntos medidos), una tarea donde los OCR generalistas fallan sistemáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto (base PP-OCRv6 medium) + red clasificadora de casillas; inferencia en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: líneas de 48 px de alto y ancho múltiplo de 8; diagramas de 64 casillas de 64×64 px) |
| Tipos de cuantizacion | no disponible (se ofrecen versiones ONNX a precisión completa y un `.pt` de PyTorch) |
| Idiomas soportados | inglés (texto latino con figurinas); cirílico no soportado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chess-text.onnx`, `chess-squares.onnx`, `chess-text-full.onnx`) y PyTorch (`chess-book-ocr-v7.pt`, `chess-book-ocr-squares-v2.pt`) |

## Arquitectura y entrenamiento

La red de texto es PP-OCRv6 medium de PaddlePaddle, reentrenada sobre imágenes de líneas de notación de ajedrez generadas por programa con múltiples fuentes, diseños de figurinas y defectos de impresión y escaneo. La entrada es una imagen en escala de grises (de -1 a 1) de forma `[lines, 1, 48, width]` con ancho múltiplo de 8; la salida es `[lines, width/8, 226]` con puntuaciones antes de softmax, donde la clase 0 significa "nada" y las 225 restantes corresponden a `characters.json`. La decodificación es CTC (las respuestas repetidas en una fila cuentan una vez).

La red de diagramas se entrenó desde cero sobre casillas de diagramas de libros impresos. Su entrada es `[64, 2, 64, 64]`: un canal con la casilla y otro con la mediana de las 32 casillas de su mismo color en el diagrama (para representar cómo se ve una casilla vacía). La salida son 13 puntuaciones por casilla en el orden ` KQRBNPkqrbnp`. Los datos de entrenamiento no se distribuyen.

## Capacidades

- Reconocimiento de líneas de notación de ajedrez impresa: movimientos, figurinas de piezas, marcas de anotación y signos de evaluación.
- Reconocimiento de diagramas de tablero a FEN (clasificación de las 64 casillas en 13 clases).
- Alfabeto de 225 caracteres con figurinas y signos de ajedrez.
- Decodificación CTC para secuencias de texto variable.
- Inferencia en CPU y GPU mediante ONNX Runtime; también hay pesos en PyTorch para reentrenamiento.
- No genera texto ni dibuja nada: solo reconoce caracteres y piezas en una imagen.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo).

## Casos de uso

- Digitalización de libros de ajedrez a PGN: el programa `chess-pdf-pgn` usa `chess-text.onnx` (que ya incluye la red de diagramas) para convertir líneas de notación y diagramas en partidas y posiciones, aprovechando la precisión medida del 99,8-99,99 % en caracteres.
- Extracción de posiciones de diagramas para bases de datos: `chess-squares.onnx` lee las 64 casillas y devuelve un FEN utilizable para indexar ejercicios o estudios de libros impresos.
- Procesamiento de colecciones escaneadas: las pruebas sobre libros escaneados (293 y 102 líneas) muestran reconocimiento correcto de movimientos, figurinas y signos, adecuado para lotes de digitalización con revisión posterior.
- Integración en pipelines de OCR de documentos: al ser ONNX, se puede incrustar en aplicaciones Python con `onnxruntime`, `numpy` y `pillow` sin GPU obligatoria.
- Reentrenamiento o ajuste: los pesos PyTorch (`chess-book-ocr-v7.pt`, `chess-book-ocr-squares-v2.pt`) permiten adaptar el modelo a otros formatos de libro o fuentes tipográficas.
- Extracción de anotaciones y evaluaciones: los signos `! ? !? ?? ± ∓ ⩲ ⩱ ∞` se reconocen como caracteres del alfabeto, útil para analizar comentarios de libros de ajedrez.
- Captura de diagramas desde capturas de pantalla: para una sola imagen, el autor remite a ChessTal, que además localiza el tablero en la imagen.

## Benchmarks y rendimiento

Resultados medidos sobre líneas de libros reales con el programa alrededor de las redes:

| Conjunto | Líneas | Caracteres correctos | Movimientos, figurinas y signos |
|---|---|---|---|
| Libros nativos digitales, primer conjunto | 1.582 | 99,99 % | todos correctos |
| Libros nativos digitales, segundo conjunto | 1.725 | 99,99 % | todos correctos |
| Libros escaneados | 293 | 99,81 % | todos correctos |
| Otro libro escaneado | 102 | 99,96 % | todos correctos |

Además, de 4.452 diagramas leídos, el 98,2 % da una posición que podría provenir de una partida. No hay verdad de referencia manual para los diagramas. Los dos conjuntos escaneados fueron transcritos por un modelo de IA y no han sido revisados por una persona; los conjuntos son pequeños y cabe esperar algunos errores en un libro completo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa unos 0,2 GB en el repositorio; `chess-text.onnx` pesa 31 MB y `chess-squares.onnx` 3 MB, por lo que la inferencia cabe en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. En CPU se recomienda `chess-text-full.onnx` (62 MB, precisión completa), que según el autor es más rápido en procesador.
- Cabe en GPU consumer: sí, con margen amplio (RTX 4090, GTX 1660, etc.).
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime numpy pillow`), con el script `example.py`; los pesos PyTorch permiten uso desde Python o reentrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| chess-book-ocr (este) | OCR especializado en ajedrez + lector de diagramas | 31 MB + 3 MB (ONNX) | Líneas de 48 px de alto; diagramas 64×64 px por casilla | 99,8-99,99 % caracteres correctos; 98,2 % diagramas válidos | Apache 2.0 |
| PaddlePaddle/PP-OCRv6_medium_rec_safetensors | OCR genérico (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada |
| ChessTal (tuliovianna/chess-diagram-to-fen) | Diagrama a FEN con localización del tablero | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés con figurinas; otros idiomas europeos comparten alfabeto pero no se han medido; el cirílico no está soportado.
- Los espacios junto a una figurina no son fiables: hay que ignorarlos al buscar movimientos.
- Las figurinas con fuentes inusuales pueden leerse como otra pieza; la confianza del peor carácter ayuda a detectarlas.
- Los diagramas con casillas negras sólidas o impresos como fotografías se leen mal.
- No soporta escritura manuscrita.
- Los conjuntos de evaluación escaneados no fueron revisados por una persona y son pequeños: cabe esperar errores en libros completos.
- Las redes solo reconocen una línea o un diagrama ya recortado; localizar líneas, columnas y diagramas en la página es trabajo del programa que las rodea.
- Licencia Apache 2.0 permite uso comercial; el proyecto no está afiliado a PaddlePaddle y es una versión modificada de PP-OCRv6 medium.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuliovianna/chess-book-ocr
- ChessTal (diagrama a FEN): https://huggingface.co/tuliovianna/chess-diagram-to-fen
- Modelo base PP-OCRv6 medium: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- PaddleOCR (repositorio): https://github.com/PaddlePaddle/PaddleOCR
- Licencia Apache 2.0: https://huggingface.co/tuliovianna/chess-book-ocr/blob/main/LICENSE
