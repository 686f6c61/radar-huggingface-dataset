# tuliovianna/chess-book-ocr

## Resumen

`tuliovianna/chess-book-ocr` es un conjunto de dos redes neuronales de reconocimiento óptico de caracteres (OCR) especializadas en libros de ajedrez impresos, publicado por el usuario tuliovianna bajo licencia Apache 2.0. Su particularidad es que resuelve los fallos típicos del OCR genérico en este dominio: reconoce figurinas de piezas (♘f6), marcas de anotación (!, ?, !?, ??) y signos de evaluación (⩲, ⩱, ±, ∓, ∞), además de leer diagramas de tablero y convertirlos a notación FEN.

El modelo de texto deriva de PP-OCRv6 medium de PaddlePaddle, reentrenado con un alfabeto de 225 caracteres que incluye símbolos ajedrecísticos, y se distribuye en formato ONNX con versiones de 31 MB (cuantizada) y 62 MB (precisión completa), más pesos PyTorch para reentrenamiento. La red de diagramas es un modelo pequeño de 3 MB entrenado desde cero sobre recortes de casillas de 64×64 píxeles.

Su relevancia radica en que forma parte de un pipeline completo de digitalización de libros de ajedrez a PGN (el proyecto `chess-pdf-pgn`), una tarea donde los OCR generalistas fallan sistemáticamente y donde no existían alternativas abiertas específicas. El repo ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto tipo CRNN/CTC (derivada de PP-OCRv6 medium) para texto; red convolucional de clasificación por casilla para diagramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); entrada de texto `[lines, 1, 48, width]` con width múltiplo de 8 |
| Tipos de cuantizacion | ONNX cuantizado (31 MB) y ONNX a precisión completa (62 MB); pesos PyTorch (63 MB) |
| Idiomas soportados | Inglés (alfabeto latino con figurinas); otros idiomas europeos no medidos; cirílico no soportado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chess-text.onnx`, `chess-squares.onnx`, `chess-text-full.onnx`) y PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El componente de texto es un fine-tuning de PP-OCRv6 medium de PaddlePaddle. Se modificó el alfabeto a 225 caracteres (incluyendo figurinas y signos de ajedrez), se cambió la entrada de color a escala de grises en los ficheros ONNX (rango -1 a 1) y se convirtió a ONNX. La salida es `[lines, width/8, 226]` con scores pre-softmax: la clase 0 significa "nada" y el resto corresponde a `characters.json`, decodificado con CTC. El reentrenamiento se hizo sobre imágenes de líneas generadas por programa con múltiples fuentes, diseños de figurinas y defectos simulados de impresión y escaneo.

La red de diagramas se entrenó desde cero sobre recortes de casillas de 64×64 píxeles. La entrada es `[64, 2, 64, 64]`: un canal con la casilla (0 papel, 1 tinta) y otro con la mediana de las 32 casillas del mismo color en el diagrama, que aporta contexto sobre el aspecto de una casilla vacía. La salida son 13 scores por casilla en el orden ` KQRBNPkqrbnp` (vacía, piezas blancas y negras). Los datos de entrenamiento no se distribuyen.

## Capacidades

- Reconocimiento de líneas de notación ajedrecística impresa, incluidas figurinas de pieza y signos de evaluación.
- Detección de marcas de anotación (!, ?, !?, ??).
- Lectura de diagramas de tablero a FEN, casilla a casilla.
- Decodificación CTC para secuencias de longitud variable.
- Inferencia en CPU mediante ONNX Runtime (versión de precisión completa más rápida en procesador).
- Reentrenamiento posible con los pesos PyTorch incluidos en `extras/`.
- No genera texto ni dibuja: solo reconoce caracteres y piezas en una imagen ya recortada.
- No soporta escritura manual, ni diagramas con casillas negras sólidas o impresos como fotografías, ni alfabeto cirílico.

## Casos de uso

- Digitalización de libros de ajedrez a PGN: integrado en `chess-pdf-pgn`, que localiza líneas y diagramas en la página, pasa cada recorte por estas redes y reconstruye las partidas completas en PGN. Es el caso de uso principal y el que motivó el modelo.
- Extracción de posiciones desde diagramas de libros: la red de casillas convierte un recorte de tablero en FEN, útil para reconstruir estudios, problemas y posiciones comentadas en publicaciones impresas.
- Creación de corpus de ajedrez para entrenamiento o análisis: permite convertir bibliotecas de libros a PGN para alimentar motores, bases de datos o modelos de lenguaje especializados.
- Análisis retrospectivo de partidas históricas: digitalizar colecciones de torneos antiguos para estudiar aperturas y variantes con motores modernos.
- Indexación y búsqueda de contenido en bibliotecas de ajedrez: extraer texto y posiciones para construir índices consultables sobre una colección de PDFs.
- Herramientas de accesibilidad: convertir notación con figurinas a texto plano o PGN para lectores que no interpretan símbolos gráficos.
- Integración en aplicaciones de escritorio o CLI en Rust: el proyecto ofrece una librería en crates.io que descarga el modelo automáticamente, lo que facilita incrustar la conversión en herramientas propias.
- Verificación de calidad en pipelines editoriales: detectar errores de transcripción en libros de ajedrez reeditados comparando el OCR con la notación esperada.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre líneas de libros reales, con el programa completo alrededor de las redes:

| Conjunto | Líneas | Caracteres correctos | Jugadas, figurinas y signos |
|---|---|---|---|
| Libros digitales nativos, primer conjunto | 1.582 | 99,99 % | todos correctos |
| Libros digitales nativos, segundo conjunto | 1.725 | 99,99 % | todos correctos |
| Libros escaneados | 293 | 99,81 % | todos correctos |
| Otro libro escaneado | 102 | 99,96 % | todos correctos |

En diagramas, de 4.452 leídos, el 98,2 % produce una posición que podría provenir de una partida. No hay ground truth manual para diagramas. Los dos conjuntos escaneados fueron transcritos por un modelo de IA y no han sido revisados por una persona; los conjuntos son pequeños, por lo que cabe esperar algún error en un libro completo.

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada para el modelo de texto con `chess-text-full.onnx` (62 MB), ya que a precisión completa es más rápido en procesador que la versión cuantizada.
- Inferencia en GPU: opcional; la versión `chess-text.onnx` (31 MB) está pensada para GPU.
- VRAM estimada: muy baja, del orden de cientos de MB para el modelo de texto y decenas de MB para el de diagramas; no se publican cifras exactas.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada.
- Despliegue: ONNX Runtime (dependencias `onnxruntime`, `numpy`, `pillow`), con ejemplo en `example.py`; también pesos PyTorch para entrenamiento o uso desde Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia contextual, el modelo base PP-OCRv6 medium de PaddlePaddle es un OCR generalista en inglés que no reconoce figurinas ni signos ajedrecísticos, y los OCR comerciales o abiertos generalistas (Tesseract, EasyOCR, PaddleOCR estándar) fallan en esos símbolos. No hay datos de benchmarks comparativos publicados en la ficha.

## Limitaciones y advertencias

- Solo inglés con figurinas; otros idiomas europeos comparten alfabeto pero no se han medido; cirílico no soportado.
- Los espacios junto a una figurina no son fiables: deben ignorarse al buscar jugadas.
- Figurinas con fuentes inusuales pueden leerse como otra pieza; la confianza del peor carácter ayuda a detectarlas.
- Diagramas con casillas negras sólidas o impresos como fotografías se leen mal.
- No soporta escritura manual.
- Los conjuntos de evaluación escaneados no tienen verificación humana y son pequeños.
- No hay ground truth manual para diagramas; el 98,2 % de posiciones plausibles no equivale a corrección exacta.
- Las redes solo reconocen caracteres y piezas en recortes ya localizados; la segmentación de líneas, columnas y diagramas en la página es responsabilidad del programa que las rodea.
- Licencia Apache 2.0 heredada de PP-OCRv6 medium; el proyecto no está afiliado a PaddlePaddle y debe conservarse la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuliovianna/chess-book-ocr
- Programa chess-pdf-pgn (GitHub): https://github.com/tuliovianna-lab/chess-pdf-pgn
- Librería Rust chess-pdf-pgn: https://crates.io/crates/chess-pdf-pgn
- Modelo relacionado chess-diagram-to-fen (ChessTal): https://huggingface.co/tuliovianna/chess-diagram-to-fen
- Modelo base PP-OCRv6 medium: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
