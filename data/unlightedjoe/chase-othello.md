# unlightedjoe/chase-othello

## Resumen

Chase (gen3) es un conjunto de tres redes de política y valor (policy-value networks) para el motor de Othello/Reversi del mismo nombre, desarrollado por el autor unlightedjoe y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje: es un componente especializado de un motor de juego de tablero que combina estas redes con búsqueda PUCT (variante de MCTS con red de política) y un solucionador exacto de final de partida. El repositorio ocupa 0,1 GB e incluye pesos en safetensors y exportaciones ONNX.

La particularidad del diseño es que la partida se divide por número de fichas en tres etapas (early, mid, late), y cada etapa tiene su propia red residual de 8 bloques. Las redes early y mid usan 128 canales y tienen 2.616.409 parámetros cada una; la red late usa 96 canales y tiene 1.581.593 parámetros. La entrada es un tensor de forma (B, 4, 8, 8) con cuatro planos: fichas del jugador en turno, fichas del rival, casillas vacías y movimientos legales.

El modelo es relevante para quienes construyen motores de Othello o investigan aprendizaje supervisado aplicado a juegos de tablero: demuestra que un entrenamiento puramente supervisado (sin self-play) con etiquetas de un motor fuerte (Edax nivel 21) produce redes que, combinadas con búsqueda, alcanzan un nivel competitivo. Su rendimiento depende críticamente de la búsqueda: sin ella es débil, y con 10.000 simulaciones por jugada logra un 42,2% de puntuación frente a Edax nivel 21.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual de 8 bloques con cabeza de política (64 logits) y cabeza de valor (1 salida tanh) |
| Parametros totales | 2.616.409 (early), 2.616.409 (mid), 1.581.593 (late) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada fija de tablero 4x8x8) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en float y exportaciones ONNX) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Cada red es una red residual convolucional de 8 bloques. La cabeza de política emite 64 logits, uno por casilla, sin movimiento de pase; para obtener la distribución de probabilidad se aplica softmax únicamente sobre los movimientos legales. La cabeza de valor produce un único escalar con activación tanh que representa el resultado esperado para el jugador en turno, de −1 (derrota) a +1 (victoria). La indexación de casillas es índice = 8 × (fila − 1) + columna, de modo que a1 = 0, h1 = 7 y h8 = 63. La definición de la red está en `net.py` del repositorio del motor.

El entrenamiento es supervisado, no por self-play. Se usaron aproximadamente 39 millones de posiciones procedentes de partidas generadas para el proyecto, la base de datos WTHOR de partidas humanas de torneo, partidas de self-play de Egaroucid, el libro de aperturas de Logistello y partidas evaluadas con Othello Sensei. Cada posición se etiquetó con Edax nivel 21 (mejor movimiento y resultado victoria/empate/derrota); las posiciones de final se etiquetaron con un solucionador exacto. Se aplicó aumento de datos con las 4 simetrías de la posición inicial (identidad, dos reflexiones diagonales y rotación de 180°). La pérdida combina entropía cruzada en la política (enmascarada a movimientos legales) y error cuadrático medio en el valor, con optimizador AdamW, tamaño de lote 4.096, schedule de learning rate coseno y hasta 36 épocas con parada temprana.

## Capacidades

- Evaluación de posiciones de Othello: dada una posición, devuelve una distribución de probabilidad sobre los movimientos legales y un valor esperado de resultado para el jugador en turno.
- Soporte de búsqueda PUCT: las redes están diseñadas para integrarse en un motor MCTS con c_puct configurable (2,0 en la evaluación publicada).
- Integración con solucionador exacto de final: las posiciones con 16 o menos casillas vacías se delegan a un solucionador exacto.
- Exportación ONNX: inferencia portable con onnxruntime, entrada `board` de forma (batch, 4, 8, 8) y salidas `policy` (batch, 64) y `value` (batch, 1).
- Segmentación por etapas: tres redes especializadas según el número de fichas (early 12–25, mid 26–39, late 40–53).
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Motor de Othello para análisis de partidas: integrar las tres redes con búsqueda PUCT para evaluar posiciones y sugerir movimientos en herramientas de análisis post-partida.
- Entrenamiento de jugadores humanos: usar el motor como sparring o como analizador que explica el valor esperado de cada jugada legal.
- Investigación en aprendizaje supervisado para juegos: el modelo sirve como caso de estudio de entrenamiento con etiquetas de un motor fuerte (Edax) frente a enfoques de self-play.
- Benchmark de motores de Othello: comparar el rendimiento de Chase con Edax u otros motores bajo condiciones controladas de simulaciones y profundidad.
- Despliegue ligero en entornos con recursos limitados: los pesos de 1,5–2,6 millones de parámetros y las exportaciones ONNX permiten inferencia en CPU o GPU modesta.
- Componente de un pipeline de generación de datos: usar las redes para etiquetar o filtrar posiciones en la construcción de datasets de Othello.
- Desarrollo de agentes de juego en producción: integrar el motor en aplicaciones de tablero (web o móvil) mediante ONNX Runtime.

## Benchmarks y rendimiento

La evaluación publicada enfrenta el motor completo contra Edax 4.6 (un hilo, sin libro de aperturas), con c_puct = 2,0 y un número fijo de simulaciones por jugada. Cada celda son 200 partidas desde 100 aperturas XOT equilibradas, jugadas una vez con cada color. El árbitro decide la partida mediante solución exacta a 16 casillas vacías. La puntuación es (victorias + ½ × empates) / partidas.

| Chase | Edax L1 | L5 | L10 | L15 | L21 |
|---|---|---|---|---|---|
| solo red | 95,8% | 31,2% | 5,2% | 1,2% | 0,0% |
| 100 simulaciones | 99,5% | 79,5% | 31,5% | 15,2% | 3,2% |
| 400 simulaciones | 100,0% | 95,5% | 58,5% | 25,8% | 14,5% |
| 1.000 simulaciones | 99,8% | 97,8% | 71,0% | 35,5% | 24,0% |
| 2.500 simulaciones | 100,0% | 99,2% | 81,0% | 48,2% | 30,5% |
| 10.000 simulaciones | — | — | 88,8% | 64,2% | 42,2% |

Intervalos de Wilson al 95% para la configuración más fuerte (10.000 simulaciones):

| 10.000 simulaciones vs | Intervalo | Victorias–empates–derrotas |
|---|---|---|
| L10 | [83,6; 92,4] | 166-23-11 |
| L15 | [57,4; 70,6] | 113-31-56 |
| L21 | [35,6; 49,2] | 63-43-94 |

Además, la concordancia top-1 de la política sobre 20.969 posiciones de 500 partidas reservadas es del 71,3% (early), 64,2% (mid) y 68,5% (late).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos de 1,5–2,6 millones de parámetros ocupan del orden de decenas de MB en float32, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; una RTX 4090, A100 o H100 son sobredimensionadas para la red, aunque la búsqueda PUCT con miles de simulaciones por jugada es lo que domina el coste computacional.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch con safetensors, ONNX Runtime (exportaciones incluidas) y el motor Chase del repositorio del autor.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chase (gen3) | 2,6 M (early/mid), 1,6 M (late) | No aplica | 42,2% vs Edax L21 con 10.000 simulaciones | Apache-2.0 | Hugging Face |
| Egaroucid | No disponible | No disponible | No disponible | No disponible | No disponible |
| Edax 4.6 | No disponible | No disponible | Referencia de comparación (motor clásico) | No disponible | No disponible |

No se dispone de datos detallados de arquitectura, parámetros ni licencia de Egaroucid o Edax en la información proporcionada; la comparación se limita a la referencia de que Chase se evaluó contra Edax 4.6.

## Limitaciones y advertencias

- La comparación no es a tiempo igual: fija simulaciones para Chase y profundidad para Edax; a tiempo igual, Edax es mucho más fuerte.
- Cada red solo ha visto posiciones de su propio rango de fichas (early 12–25, mid 26–39, late 40–53); las posiciones con menos de 12 fichas quedan fuera de todas las etapas.
- La red sola es débil: sin búsqueda pierde contra Edax nivel 5 (31,2% de puntuación).
- Las posiciones con 16 o menos casillas vacías están pensadas para un solucionador exacto, no para las redes.
- El entrenamiento es supervisado con etiquetas de Edax; el modelo hereda los sesgos y errores del etiquetador.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de generación.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo es de evaluación incorrecta de posiciones fuera de la distribución de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de las fuentes de datos de entrenamiento (WTHOR, Egaroucid, Logistello, Othello Sensei) si se redistribuyen derivados.

## Enlaces

- Hugging Face: https://huggingface.co/unlightedjoe/chase-othello
- Repositorio del motor: https://github.com/joewang0430/chase-the-othello
- Edax (motor de referencia): no disponible en la información proporcionada
- Egaroucid: no disponible en la información proporcionada
- WTHOR: no disponible en la información proporcionada
