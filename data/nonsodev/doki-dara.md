# nonsodev/doki-dara

## Resumen

Doki v0.1 es una red neuronal convolucional residual entrenada mediante self-play con Gumbel AlphaZero para jugar a Dara, un juego de tablero tradicional de Nigeria. Lo desarrolla el autor independiente nonsodev y se publica bajo licencia MIT en Hugging Face, con un peso de tan solo 148.401 parametros y un fichero de 595 KB en float32. El modelo juega sobre un tablero de 5x6 (30 puntos) y produce una politica sobre 180 acciones (colocar, mover en cuatro direcciones o retirar ficha en cada punto) junto con una estimacion de victoria, empate o derrota.

Su relevancia radica en que demuestra un ciclo completo de entrenamiento por refuerzo en un dominio de juego poco documentado: 94.878 partidas y 7 millones de posiciones generadas en 80 minutos con un motor de busqueda en C y la red en PyTorch. El resultado se ejecuta integramente en el navegador del usuario, sin envio de datos a servidores, lo que lo convierte en un ejemplo practico de inferencia de bajo coste y de aplicacion de AlphaZero a juegos de tablero con reglas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional residual (5x6, 17 planos de entrada, 48 canales, 3 bloques residuales) |
| Parametros totales | 148.401 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de estado de tablero) |
| Tipos de cuantizacion | float32 (fichero de 595 KB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de juego, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.bin` en float32 little-endian, con orden de carga propio del loader de la pagina web; no compatible directamente con PyTorch |

## Arquitectura y entrenamiento

La red es una CNN residual que toma el estado del tablero como 17 planos de entrada y aplica 48 canales con 3 bloques residuales, produciendo dos cabezas: una politica sobre 180 acciones y una estimacion de valor (victoria, empate o derrota). En inferencia se combina con busqueda Gumbel AlphaZero, con distintos niveles de simulaciones segun la dificultad (desde politica pura en Easy hasta 200 simulaciones en Master).

El entrenamiento se realizo por self-play con Gumbel AlphaZero, 32 simulaciones por movimiento, motor de busqueda en C y red en PyTorch sobre un Mac. Se generaron 94.878 partidas y 7 millones de posiciones en 80 minutos. Para evitar el colapso hacia empates, se aplicaron tres ajustes: los empates cuentan como -0,2 (contempt), el ruido Gumbel permanece activo durante toda la partida y se introduce un 25% de movimientos aleatorios al inicio que decae hasta el 2%. Sin estos ajustes, los dos primeros intentos colapsaron en empates.

## Capacidades

- Juego de Dara bajo el conjunto de reglas propio del autor, denominado dara-standard-v1, sobre tablero de 5x6.
- Generacion de politica sobre 180 acciones (colocar, mover arriba, abajo, izquierda o derecha, o retirar en cada uno de los 30 puntos).
- Estimacion de valor del estado (victoria, empate o derrota).
- Integracion con busqueda Gumbel AlphaZero con niveles de dificultad configurables (Easy, Medium, Club, Hard, Master).
- Ejecucion en navegador mediante descarga de `model.bin` y carga en el cliente, sin envio de datos a servidor.
- Visualizacion del funcionamiento interno mediante la vista Network de la pagina del juego.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento multi-paso fuera del arbol de busqueda.

## Casos de uso

- Juego interactivo en navegador contra una persona: el modelo se descarga como fichero de 595 KB y se ejecuta en el cliente con busqueda Gumbel AlphaZero, ofreciendo cinco niveles de dificultad sin servidor intermedio.
- Demostracion didactica de self-play y AlphaZero: sirve para explicar como una red residual pequena aprende un juego de tablero a partir de partidas generadas por si misma, con datos concretos de entrenamiento (80 minutos, 94.878 partidas).
- Investigacion sobre juegos tradicionales poco documentados: el autor documenta las decisiones adoptadas para completar las reglas de Dara, lo que lo convierte en una referencia para estudios de juegos africanos con reglas incompletas.
- Evaluacion de inferencia de bajo coste: al ser un modelo de 148.401 parametros en float32, es util como caso de estudio de despliegue en cliente web y de comparacion con modelos mas grandes.
- Base para entrenamiento de agentes en juegos de tablero propios: la arquitectura y el pipeline (motor C, red PyTorch, Gumbel AlphaZero) son replicables para otros juegos de rejilla con acciones discretas.
- Analisis de estrategia y de fenomenos de empate: el modelo permite estudiar la tasa de empates por triple repeticion (15-25% entre jugadores fuertes) y la saturacion de la escalera minimax alrededor de profundidad 10.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Master vs minimax profundidad 12 | 47 victorias de 48 partidas |
| Master vs minimax profundidad 10 | 99 victorias de 100 partidas |
| Elo (random = 0), Easy | 805 |
| Elo (random = 0), Medium | 1104 |
| Elo (random = 0), Club | 1312 |
| Elo (random = 0), Hard | 1636 |
| Elo (random = 0), Master | 1890 |
| Consistencia navegador vs referencia | mismo movimiento con conteos de visitas identicos en 240 de 240 posiciones de prueba |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (595 KB en float32); el consumo real depende del motor de busqueda y del entorno de ejecucion.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para ejecutarse en CPU dentro del navegador.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con navegador moderno.
- Opciones de despliegue: carga directa de `model.bin` en la pagina web del juego; para entrenamiento o evaluacion, motor de busqueda en C y red en PyTorch.
- Latencia y throughput: no disponibles de forma explicita; el nivel Master usa 200 simulaciones por movimiento, lo que condiciona el tiempo de respuesta en cliente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se situa en la categoria de agentes AlphaZero para juegos de tablero con red pequena y entrenamiento por self-play, pero no se han aportado cifras de alternativas concretas para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las reglas de Dara estan debilmente documentadas y no se encontro video nigeriano del juego; el conjunto dara-standard-v1 rellena los huecos con decisiones propias del autor, marcadas en la documentacion de reglas.
- El nivel Easy sigue siendo demasiado fuerte para un jugador principiante.
- Entre jugadores fuertes, entre el 15% y el 25% de las partidas terminan en triple repeticion; no se ha probado si una persona puede forzar tablas contra Master mediante repeticiones.
- La escalera minimax satura alrededor de profundidad 10, por lo que las valoraciones por encima de Club se miden contra la propia red.
- El fichero `model.bin` esta en float32 little-endian con el orden de carga del loader de la pagina web y no esta pensado para PyTorch; requiere adaptacion para reutilizarlo en otros entornos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial, pero el modelo solo es utilizable en el dominio del juego Dara bajo el conjunto de reglas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/nonsodev/doki-dara
- Pagina del juego: Nonso Dev Labs (enlace no disponible en la informacion proporcionada)
- Documentacion de reglas dara-standard-v1: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
