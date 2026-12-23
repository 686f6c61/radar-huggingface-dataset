# unionpan/jaxchess-teacher-r10x128

## Resumen

`unionpan/jaxchess-teacher-r10x128` es una red neuronal convolucional residual de 3,4 millones de parámetros desarrollada por el usuario unionpan dentro del proyecto JAX Chess. No es un modelo de lenguaje: es una red policy-value para ajedrez que predice, dada una posición, la probabilidad de cada jugada legal y la distribución de resultado (victoria, tablas, derrota).

La red tiene 10 bloques residuales de 128 canales con normalización por capas y squeeze-and-excitation, y se entrenó por aprendizaje supervisado sobre 7,0 millones de posiciones etiquetadas con Stockfish 19 (20.000 nodos y 5 variantes principales por posición). Su función dentro del proyecto es servir de profesor para experimentos posteriores de autoaprendizaje, y se distribuye con inferencia autónoma en NumPy más python-chess.

Su relevancia es práctica: el repositorio incluye `chessnet.py`, que implementa la codificación de observaciones, el forward pass y una búsqueda PUCT opcional, de modo que puede ejecutarse sin frameworks de deep learning. El propio autor advierte de que juega a nivel de motor débil: con búsqueda de 64 nodos queda unos 160 Elo por debajo de Stockfish 19 limitado a 1.000 nodos por jugada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional (10 bloques, 128 canales, convoluciones 3x3, layer normalisation, squeeze-and-excitation) con cabezas policy y value |
| Parametros totales | 3.403.302 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una posición de ajedrez de 8x8x21 planos) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 (13,6 MB) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.npz` (archivo NumPy con cabecera JSON de arquitectura) |

## Arquitectura y entrenamiento

El tronco consta de 10 bloques residuales de 128 canales con convoluciones 3x3, normalización por capas y módulos squeeze-and-excitation. La cabeza de política calcula productos escalares entre embeddings de 64 dimensiones de casilla de origen y destino, con una capa lineal separada para las subpromociones; produce logits sobre 4.168 acciones, enmascarados a las jugadas legales. La cabeza de valor tiene 128 unidades ocultas y una softmax sobre victoria, tablas y derrota. La entrada son 21 planos de 8x8 (piezas, repetición, derechos de enroque, al paso, contador de medio movimiento y una constante), siempre desde el punto de vista del bando al que le toca mover, con los rangos reflejados cuando juegan las negras. El valor es `p(win) - p(loss)` y se convierte a centipeones mediante `cp = ln((1 + v) / (1 - v)) / 0.00368208`.

El entrenamiento usó 7.027.303 posiciones de entrenamiento, 140.235 de validación y 139.874 de test, con partición por partida de origen para evitar fugas. Las fuentes fueron partidas de Lichess de enero de 2014 (33%), partidas exploratorias guiadas por motor (32%), finales aleatorios (14%), desequilibrios materiales (13%) y aperturas aleatorias (8%). Las etiquetas provienen de Stockfish 19 con 20.000 nodos y 5 variantes principales por posición, un hilo; el objetivo de política es la softmax sobre las evaluaciones de las 5 jugadas candidatas con temperatura de 50 centipeones, y el objetivo de valor es la estimación win/draw/loss del propio Stockfish. La optimización empleó AdamW con tasa 0,001, 1.000 pasos de warm-up y decaimiento coseno, weight decay 0,0001, recorte de gradiente a norma 1, lote de 1.024 y 40.000 pasos. El coste fue de 1,13 horas de GPU en una Quadro RTX 6000, más unas 7 horas de etiquetado con 12 procesos de Stockfish.

## Capacidades

- Evaluación de posiciones de ajedrez: probabilidades por jugada legal (4.168 acciones enmascaradas) y distribución win/draw/loss.
- Búsqueda PUCT opcional implementada en `chessnet.py`, con número de nodos configurable (`--nodes 1` devuelve solo la red).
- Análisis de partidas completas: `--pgn` recorre la línea principal y emite un objeto JSON por posición.
- Detección de mate inmediato en la búsqueda, informando `search_mate_in` en lugar de `search_cp`.
- Inferencia por lotes: `Network.forward` acepta observaciones de forma `[batch, 8, 8, 21]` y devuelve logits de política, valor y probabilidades win/draw/loss.
- Integración con python-chess mediante `Network.evaluate(board)`, usando la pila de jugadas para el plano de repetición.
- Ejecución en navegador mediante la demo pública en Pyodide y TensorFlow.js.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso fuera del árbol de búsqueda.

## Casos de uso

- Análisis de partidas en lote: procesar ficheros PGN con `--pgn` para obtener, posición a posición, jugada preferida, valor en centipeones, distribución win/draw/loss y variante principal, útil para construir bases de anotaciones automáticas.
- Etiquetado de posiciones para entrenamiento: la red actúa como profesor en el proyecto JAX Chess para generar objetivos de política y valor en experimentos de autoaprendizaje posteriores, reduciendo el coste frente a etiquetar todo con Stockfish.
- Motor de ajedrez embebido en aplicaciones: al depender solo de NumPy y python-chess y pesar 13,6 MB, puede integrarse en herramientas de escritorio o scripts sin GPU ni frameworks de deep learning.
- Búsqueda de jugadas en entorno de navegador: la demo pública ejecuta `chessnet.py` en Pyodide con el forward pass en TensorFlow.js, lo que permite ofrecer análisis de posiciones sin instalación en el cliente.
- Evaluación de posiciones para estudios y puzzles: el autor reporta que la búsqueda de `chessnet.py` coincide con la búsqueda en dispositivo en el 98,5% de 260 puzzles a 64 nodos, y en todos los 520 puzzles comprobados con la política sola.
- Banco de pruebas para investigación en MCTS: la búsqueda PUCT configurable por nodos y la salida de visitas y valores q permiten comparar variantes de búsqueda sobre una política fija.
- Filtrado y priorización de posiciones: usar el valor en centipeones y la distribución win/draw/loss para seleccionar posiciones críticas o desequilibradas en un conjunto de datos antes de un análisis más costoso.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Elo relativo frente a Stockfish 19 (1.000 nodos) | Aproximadamente 160 Elo por debajo, con búsqueda de 64 nodos, en un grupo de motores de referencia |
| Concordancia con la búsqueda en dispositivo (puzzles) | 98,5% de 260 puzzles a 64 nodos; 100% de 520 puzzles con la política sola |
| Posiciones de entrenamiento / validación / test | 7.027.303 / 140.235 / 139.874 |
| Coste de entrenamiento | 1,13 horas de GPU (Quadro RTX 6000) más ~7 horas de etiquetado |

El autor indica explícitamente que las cifras son ratings relativos de motores y que no se reclama comparación con ratings humanos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable, ya que la red tiene 3,4 millones de parámetros en float32 y el repositorio ocupa 0,0 GB según Hugging Face (el archivo de pesos son 13,6 MB).
- VRAM estimada: no disponible; por el tamaño de los pesos, el uso de memoria es mínimo y no requiere GPU.
- GPU recomendadas: no aplica; el entrenamiento se realizó en una Quadro RTX 6000, pero la inferencia distribuida es en NumPy.
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración, dado el tamaño del modelo.
- Opciones de despliegue: ejecución directa con `python chessnet.py`, uso como biblioteca desde Python (`Network`, `Search`) y ejecución en navegador vía Pyodide y TensorFlow.js. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo reporta el acuerdo de veredictos entre la búsqueda local y la búsqueda en dispositivo, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaxchess-teacher-r10x128 | 3.403.302 | Posición 8x8x21 planos | ~160 Elo por debajo de Stockfish 19 a 1.000 nodos (búsqueda de 64 nodos) | MIT | Hugging Face, demo en navegador |
| Stockfish 19 (referencia de etiquetado) | No disponible | Motor clásico con búsqueda | Referencia del proyecto; 20.000 nodos para etiquetar | No disponible en la información | No disponible en la información |
| Checkpoints iniciales de JAX Chess | No disponible | Posición | Comparados en torneos de 128 partidas con 64 nodos; resultados no detallados en la información | No disponible | Repositorio del proyecto |

No se dispone de datos suficientes en la información proporcionada para comparar con otras redes policy-value de ajedrez de terceros.

## Limitaciones y advertencias

- Nivel de juego débil: con búsqueda de 64 nodos queda unos 160 Elo por debajo de Stockfish 19 limitado a 1.000 nodos; no es un sustituto de un motor de análisis fuerte.
- Las cifras de Elo son relativas a un grupo de motores de referencia y no equivalen a ratings humanos.
- Sesgos de datos: el entrenamiento depende de partidas de Lichess de enero de 2014, partidas exploratorias guiadas por motor y posiciones sintéticas; la distribución de posiciones no representa el ajedrez de alto nivel ni todos los estilos.
- Riesgo de evaluación inexacta en posiciones fuera de la distribución de entrenamiento, especialmente aperturas poco frecuentes o finales atípicos.
- El valor se calibra en la escala de centipeones usada durante el entrenamiento; comparaciones directas con evaluaciones de otros motores requieren conversión.
- La búsqueda PUCT implementada en `chessnet.py` puede diferir de la búsqueda en dispositivo del repositorio de entrenamiento en un pequeño porcentaje de casos (98,5% de acuerdo en 260 puzzles a 64 nodos).
- Licencia MIT: permite uso comercial y modificación, pero no incluye garantía alguna ni soporte del autor.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tareas de texto, visión o audio.
- El repositorio se creó en diciembre de 2026 y tiene 38 descargas y 0 likes; no hay evidencia de validación por terceros en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionpan/jaxchess-teacher-r10x128
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/unionpan/jaxchess-lab
- Demo alternativa: https://yunianpan.com/chess-lab/
