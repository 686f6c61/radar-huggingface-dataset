# unionpan/jaxchess-teacher-r10x128

## Resumen

jaxchess-teacher-r10x128 es una red neuronal de política y valor para ajedrez desarrollada por el usuario unionpan dentro del proyecto JAX Chess. Se trata de un modelo de 3.403.302 parámetros con arquitectura residual de 10 bloques y 128 canales, entrenado mediante aprendizaje supervisado sobre 7,0 millones de posiciones etiquetadas por Stockfish 19. Su función principal es servir como profesor para experimentos posteriores de autoaprendizaje por juego propio del proyecto.

El modelo predice, dada una posición de ajedrez, la probabilidad de cada movimiento legal (4.168 acciones posibles) y las probabilidades de victoria, tablas o derrota. Se distribuye como un archivo NumPy (`model.npz`, 13,6 MB en float32) junto con `chessnet.py`, que implementa la inferencia y una búsqueda PUCT opcional, de modo que puede ejecutarse de forma autónoma con NumPy y python-chess sin necesidad de JAX ni de GPU.

Es relevante ahora porque documenta de forma reproducible y con detalle inusual todo el proceso de entrenamiento (datos, etiquetado, hiperparámetros y coste computacional) en un modelo pequeño de ajedrez: 1,13 horas de GPU para el entrenamiento y unas 7 horas de etiquetado con 12 procesos de Stockfish. Con una búsqueda de 64 nodos puntúa aproximadamente 160 Elo por debajo de Stockfish 19 limitado a 1.000 nodos por jugada en el grupo de motores de referencia, lo que corresponde al nivel de un motor débil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional con 10 bloques, 128 canales, convoluciones 3x3, normalización por capas y squeeze-and-excitation |
| Parametros totales | 3.403.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo evalúa posiciones individuales de tablero) |
| Tipos de cuantizacion | no disponible (pesos en float32; la evaluación del proyecto usó inferencia float16) |
| Idiomas soportados | no disponible (dominio específico de ajedrez) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (archivo `model.npz`, 13,6 MB, float32) |

## Arquitectura y entrenamiento

La red es un policy-value network de ajedrez con un tronco de 10 bloques residuales de 128 canales, convoluciones 3x3, normalización por capas y módulos squeeze-and-excitation. La entrada son 21 planos de 8x8 (piezas, repetición, derechos de enroque, captura al paso, reloj de medio movimiento y un plano constante), siempre con el tablero visto desde el lado que mueve y con las filas invertidas cuando juegan las negras. La cabeza de política calcula productos escalares entre embeddings de 64 dimensiones de casilla de origen y destino, con una capa lineal separada para las subpromociones (72 acciones), produciendo logits sobre 4.168 acciones enmascarados a los movimientos legales. La cabeza de valor tiene 128 unidades ocultas y una softmax sobre victoria, tablas y derrota; el valor escalar es `p(win) - p(loss)` y se convierte a centipeones con `cp = ln((1+v)/(1-v))/0.00368208`.

El entrenamiento fue supervisado sobre 7.027.303 posiciones de entrenamiento, con 140.235 de validación y 139.874 de test. Las fuentes son partidas de Lichess de enero de 2014 (33%), partidas exploratorias guiadas por motor (32%), finales aleatorios (14%), desequilibrios materiales (13%) y aperturas aleatorias (8%). Las etiquetas provienen de Stockfish 19 con 20.000 nodos y 5 variantes principales por posición, a un hilo; el objetivo de política es la softmax sobre las evaluaciones de los 5 movimientos candidatos con temperatura de 50 centipeones, y el objetivo de valor es la estimación propia de victoria/tablas/derrota de Stockfish. La optimización usó AdamW, tasa de aprendizaje 0,001 con 1.000 pasos de calentamiento y decaimiento coseno, weight decay 0,0001, recorte de gradiente de norma 1, lote de 1.024 y 40.000 pasos, con un coste de 1,13 horas de GPU en una Quadro RTX 6000. Los splits se hacen por partida de origen para evitar fugas entre conjuntos.

## Capacidades

- Evaluación de posiciones de ajedrez: predice probabilidades de cada movimiento legal (4.168 acciones) y probabilidades de victoria, tablas y derrota.
- Búsqueda PUCT opcional integrada en `chessnet.py`, con número de nodos configurable (`--nodes 1` devuelve solo la evaluación de la red).
- Análisis de partidas completas: la opción `--pgn game.pgn` recorre la línea principal y emite un objeto JSON por posición.
- Detección de mate inmediato durante la búsqueda, informando `search_mate_in` en lugar de `search_cp`.
- Interfaz de Python (`Network.evaluate`, `Network.forward`, `Search.run`) con entrada por lotes de forma `[batch, 8, 8, 21]`.
- Inferencia autónoma con NumPy y python-chess, sin dependencias de JAX ni de GPU.
- No dispone de generación de texto, tool calling, capacidades multilingües, visión ni audio: es un modelo específico de ajedrez.

## Casos de uso

- Análisis de partidas propias: procesar un PGN con `--pgn` para obtener, posición a posición, el movimiento preferido por la red, su valor en centipeones y la distribución de victoria/tablas/derrota, útil para revisar errores en partidas de club.
- Entrenamiento de un modelo de autoaprendizaje: usar esta red como profesor inicial en un bucle de juego propio, tal como plantea el proyecto JAX Chess, aprovechando que ya está entrenada sobre etiquetas de Stockfish 19.
- Generación de datos etiquetados a bajo coste: sustituir parte del etiquetado con Stockfish por inferencias de la red en posiciones donde solo se necesita una política aproximada, dado que la red ocupa 13,6 MB y corre en CPU.
- Práctica de ajedrez con búsqueda configurable: ajustar el número de nodos PUCT (por ejemplo 64 o 256) para obtener un rival de fuerza intermedia-baja, con nivel calibrado por los resultados de torneo del proyecto.
- Resolución de problemas tácticos: la suite de 260 puzzles del proyecto muestra que la búsqueda de 64 nodos reproduce el veredicto de la búsqueda de dispositivo en el 98,5% de los casos, lo que permite usar la versión autónoma para cribar ejercicios.
- Investigación en arquitecturas de policy-value networks: el código `chessnet.py` y `config.json` documentan cada plano de entrada y cada índice de acción, lo que facilita reproducir o modificar la arquitectura en experimentos académicos.
- Integración en herramientas de análisis ligero: al no requerir GPU ni JAX, puede incrustarse en scripts de Python o servicios pequeños que evalúen posiciones concretas con latencia baja.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Torneo de 128 partidas, búsqueda de 64 nodos, frente a red bootstrap original con 64 nodos | 128 victorias, 0 tablas, 0 derrotas |
| Fuerza relativa | Aproximadamente 160 Elo por debajo de Stockfish 19 limitado a 1.000 nodos por jugada, con búsqueda de 64 nodos |
| Suite de puzzles, 64 nodos | El veredicto coincide con la búsqueda de dispositivo en el 98,5% de 260 puzzles |
| Suite de puzzles, solo política | Coincidencia en los 520 puzzles comprobados |

Los datos de torneo se obtuvieron con la búsqueda de dispositivo del repositorio de entrenamiento en float16, sobre 64 aperturas jugadas con ambos colores, extraídas de partidas de Lichess no vistas y filtradas para que Stockfish 19 a 200.000 nodos las evaluara a menos de 60 centipeones de la igualdad, con partidas limitadas a 400 plies. La model card indica que las puntuaciones son relativas entre motores y no reclama comparación con Elo humano. La información disponible está truncada en la segunda fila de la tabla de torneos, por lo que no se dispone del resto de resultados.

## Requisitos de hardware

- Inferencia en CPU: el modelo ocupa 13,6 MB en float32 y funciona con NumPy y python-chess, sin GPU.
- VRAM: no aplica en la versión autónoma; la evaluación del proyecto usó inferencia float16 en GPU dentro del repositorio de entrenamiento.
- GPU recomendadas: no hay requisitos específicos; el entrenamiento se realizó en una Quadro RTX 6000, y cualquier GPU con soporte de JAX sirve para la búsqueda de dispositivo.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada, dado el tamaño reducido de los pesos.
- Opciones de despliegue: `chessnet.py` como script de línea de comandos o módulo de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este modelo.
- Latencia y throughput: no disponible; no se publican cifras de latencia ni de posiciones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaxchess-teacher-r10x128 | 3.403.302 | no aplica | ~160 Elo por debajo de Stockfish 19 a 1.000 nodos (búsqueda de 64 nodos) | MIT | Hugging Face, 0 descargas |
| Red bootstrap original de JAX Chess | no disponible | no aplica | Derrotada 128-0 por este modelo en 128 partidas | no disponible | proyecto JAX Chess |
| Stockfish 19 (referencia de etiquetado) | no disponible (motor clásico) | no aplica | Referencia de fuerza; 20.000 nodos por etiqueta | GPL | distribución pública del motor |

No se dispone de datos de otros modelos de ajedrez comparables en la información proporcionada.

## Limitaciones y advertencias

- Fuerza limitada: el modelo juega al nivel de un motor débil, aproximadamente 160 Elo por debajo de Stockfish 19 a 1.000 nodos con búsqueda de 64 nodos; no es adecuado como referencia de análisis de alto nivel.
- Sesgos de entrenamiento: los datos mezclan partidas humanas de Lichess, partidas exploratorias, finales aleatorios y aperturas aleatorias; el rendimiento puede degradarse en posiciones fuera de esa distribución.
- Riesgo de alucinación en el sentido de evaluaciones erróneas: la política y el valor son aproximaciones supervisadas a Stockfish 19 y pueden fallar en posiciones tácticas complejas o con material inusual.
- La model card no reclama comparación con Elo humano; las cifras de torneo son relativas entre motores.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia de python-chess y de cualquier dataset derivado de Lichess si se redistribuyen datos.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño declarado es 0,0 GB pese a que el archivo de pesos pesa 13,6 MB; verificar la integridad con los checksums SHA-256 de `config.json`.
- La información de benchmarks está parcialmente truncada en la model card, por lo que faltan resultados de torneos adicionales.
- No hay soporte multilingüe ni de texto: el modelo solo procesa posiciones de ajedrez.

## Enlaces

- Hugging Face: https://huggingface.co/unionpan/jaxchess-teacher-r10x128
- Repositorio de pesos y código: https://huggingface.co/unionpan/jaxchess-teacher-r10x128/tree/main
- Archivo de configuración: https://huggingface.co/unionpan/jaxchess-teacher-r10x128/blob/main/config.json
- Script de inferencia: https://huggingface.co/unionpan/jaxchess-teacher-r10x128/blob/main/chessnet.py
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
