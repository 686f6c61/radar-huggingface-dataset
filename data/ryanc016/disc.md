# ryanc016/disc

## Resumen

Disc es un transformer de 0,8 millones de parámetros entrenado para jugar a Conecta 4 sin búsqueda: realiza una única pasada hacia delante por movimiento, sin lookahead. Lo desarrolla ryanc016 (Ryan Curry) y se publica bajo licencia MIT en Hugging Face, con pesos en safetensors y código en PyTorch. Su relevancia radica en que demuestra que un modelo diminuto, entrenado desde cero en un MacBook Air (M5, 16 GB) en unas dos horas, puede alcanzar un rendimiento competitivo en un juego resuelto.

El modelo se entrenó sobre posiciones etiquetadas por un solucionador perfecto del conjunto de datos público Parsenal/c4_v2. Elige un movimiento perfecto en el 92,0% de 76.145 posiciones resueltas no vistas durante el entrenamiento y gana el 96% de las partidas contra una búsqueda de 6 movimientos. Frente a un jugador perfecto, mantiene una posición ganada o empatada en el 42,6% de las partidas.

Se inspira en pawn, un modelo de ajedrez de menos de 1 millón de parámetros que juega sin búsqueda. El modelo está pensado como caso de estudio de eficiencia y de aprendizaje de juegos de tablero con modelos pequeños, no como un sistema de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 bloques, anchura 128) |
| Parametros totales | 798.856 (aproximadamente 0,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de juego, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Disc es un transformer de 8 bloques y anchura 128, con 798.856 parámetros totales. Según la model card, el entrenamiento partió de un modelo de 104K parámetros que leía la lista de movimientos y copiaba un jugador de "ganar o bloquear", y evolucionó mediante cambios sucesivos en etiquetas (copiar una búsqueda de 6 movimientos), entrada (ver el tablero), profundidad (4 y luego 8 bloques), anchura (128), etiquetas del solucionador perfecto, una penalización por movimientos perdedores y, finalmente, triplicar los pasos de entrenamiento de 3.000 a 9.000.

El entrenamiento se realizó desde cero en un MacBook Air (M5, 16 GB) en aproximadamente dos horas, sobre posiciones puntuadas por un solucionador perfecto del conjunto de datos público Parsenal/c4_v2. No se mencionan RLHF ni DPO. La model card indica que solo la última fila de la tabla de evolución puede reproducirse desde el repositorio; las filas anteriores provienen de experimentos cuyo código no se incluye.

## Capacidades

- Juego de Conecta 4 sin búsqueda: una pasada hacia delante por movimiento, sin lookahead.
- Predicción de la mejor columna y de porcentajes por columna (la model card muestra porcentajes propios para cada columna).
- Toma decisiones en posiciones resueltas con alta precisión: 92,0% de movimientos perfectos en 76.145 posiciones de test.
- Detecta y ejecuta victorias en un movimiento en el 97,9% de los casos evaluados.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión ni tool calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso más allá de la inferencia directa sobre el estado del tablero.
- Capacidades multilingües: no aplica.

## Casos de uso

- Motor de juego en el navegador: el modelo se ejecuta en el dispositivo del usuario, como demuestra la demo pública en ryancurry.ca/disc, lo que permite jugar contra él sin servidor ni backend.
- Evaluación de algoritmos de búsqueda: sirve como oponente de referencia sin búsqueda para comparar con búsquedas de N movimientos (por ejemplo, la búsqueda de 6 movimientos contra la que gana el 96% de las partidas).
- Investigación en aprendizaje de juegos de tablero: caso de estudio reproducible de cómo un transformer de menos de 1M de parámetros aprende un juego resuelto a partir de etiquetas de un solucionador perfecto.
- Benchmark de eficiencia en hardware modesto: permite medir latencia y throughput de inferencia en portátiles o GPUs de consumo, dado su tamaño de 0,8M de parámetros.
- Generación de datos de entrenamiento: puede usarse para etiquetar posiciones o generar partidas que alimenten otros modelos o análisis de aperturas.
- Educación y divulgación: ejemplo didáctico de arquitectura transformer aplicada a un dominio acotado, con código abierto en GitHub y pesos en Hugging Face.

## Benchmarks y rendimiento

| Medida | Disc (0,8M) | Seed 0 | Seed 2 |
|---|---|---|---|
| Elige movimiento perfecto, 76.145 posiciones de test | 92,0% | 92,0% | 92,3% |
| Mantiene el resultado resuelto en 45.422 posiciones no perdidas | 96,3% | 96,1% | 96,5% |
| Gana en un movimiento, 7.417 posiciones | 97,9% | 98,2% | 98,2% |
| Elige la mejor columna, 5.870 posiciones tardías | 86,8% | 87,2% | 85,9% |
| Gana contra búsqueda de 6 movimientos, 2.000 partidas | 96,05% | 96,5% | 97,0% |
| Contra búsqueda de 6 movimientos, moviendo primero (ganadas, empatadas, perdidas de 1.000) | 966, 9, 25 | 980, 6, 14 | 980, 5, 15 |
| Contra búsqueda de 6 movimientos, moviendo segundo (de 1.000) | 955, 14, 31 | 950, 11, 39 | 960, 10, 30 |
| Gana contra jugador que gana o bloquea, 2.000 partidas | 99,6% | 99,6% | 99,85% |

Frente a un jugador perfecto, Disc mantiene el resultado en 42,6% de 1.000 partidas, mientras que la búsqueda de 6 movimientos lo mantiene en 3,3%. Un movimiento legal aleatorio es perfecto en el 42,2% de las posiciones de test.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 798.856 parámetros; no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en un MacBook Air (M5, 16 GB) y la demo corre en el navegador del usuario.
- Cabe en cualquier GPU de consumo e incluso en CPU, por el tamaño del modelo.
- Opciones de despliegue: inferencia en PyTorch; la model card menciona ejecución en el navegador del dispositivo. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Disc (ryanc016) | 0,8M | no disponible | 92,0% movimientos perfectos; 96,05% victorias vs búsqueda de 6 | MIT | Hugging Face, GitHub, demo web |
| c4-33m (Parsenal) | 33M | no disponible | no disponible (la model card no reporta puntuación contra el solucionador) | no disponible | Hugging Face |
| granite-4-in-a-row (Parsenal) | 350M | no disponible | no disponible (la model card no reporta puntuación contra el solucionador) | no disponible | Hugging Face |
| pawn (d3xvn) | menos de 1M | no disponible | no disponible | no disponible | GitHub (modelo de ajedrez, inspiración de Disc) |

Disc es aproximadamente 40 veces más pequeño que c4-33m. La model card de Disc indica que no existe una tabla comparativa publicada con estos modelos.

## Limitaciones y advertencias

- No es un jugador perfecto: aproximadamente 1 de cada 12 movimientos no es el mejor según el solucionador, y falla una victoria en un movimiento aproximadamente 1 de cada 50 veces.
- La búsqueda de 6 movimientos es un oponente débil: al principio de la partida no encuentra nada y elige entre movimientos equivalentes al azar.
- Contra un jugador perfecto, desperdicia una apertura ganada o empatada en más de la mitad de las partidas.
- Las posiciones de test provienen del mismo conjunto de datos que las de entrenamiento: no están en el conjunto de entrenamiento, pero son del mismo tipo, y el conjunto mezcla posiciones de las mismas partidas antes de dividirlas.
- La tabla de evolución del entrenamiento solo es reproducible en su última fila; las anteriores provienen de experimentos sin código incluido.
- No hay comparación publicada con c4-33m ni con granite-4-in-a-row.
- La licencia MIT permite uso comercial, pero el modelo no es un sistema de propósito general y no tiene capacidades de lenguaje.
- No se dispone de información sobre sesgos, idiomas ni cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryanc016/disc
- Demo para jugar en el navegador: https://ryancurry.ca/disc/
- Explicación de cómo se construyó: https://ryancurry.ca/disc/how/
- Código en GitHub: https://github.com/rcurry16/disc
- Conjunto de datos Parsenal/c4_v2: https://huggingface.co/datasets/Parsenal/c4_v2
- Modelo c4-33m (Parsenal): https://huggingface.co/Parsenal/c4-33m
- Modelo granite-4-in-a-row (Parsenal): https://huggingface.co/Parsenal/granite-4-in-a-row
- Modelo pawn (inspiración): https://github.com/d3xvn/pawn
