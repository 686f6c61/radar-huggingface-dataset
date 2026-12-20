# ryanc016/disc

## Resumen

Disc es un transformer de 0,8 millones de parámetros (799K) desarrollado por ryanc016 (Ryan Curry) que juega a Conecta 4 sin búsqueda: realiza una única pasada hacia adelante por movimiento, sin lookahead ni árbol de búsqueda. El modelo fue entrenado desde cero en un MacBook Air (M5, 16 GB) en aproximadamente 2 horas, utilizando posiciones etiquetadas por un solver perfecto del dataset público Parsenal/c4_v2.

Su relevancia radica en que demuestra que un modelo de menos de 1 millón de parámetros puede alcanzar un 92,0% de movimientos perfectos en 76.145 posiciones resueltas no vistas durante el entrenamiento, y un 96,05% de victorias contra una búsqueda de 6 movimientos en 2.000 partidas. Está inspirado en pawn, un modelo de ajedrez de menos de 1M de parámetros que también juega sin búsqueda.

El modelo se distribuye con licencia MIT, en formato safetensors y PyTorch, y puede ejecutarse en el navegador del usuario. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 bloques, anchura 128) |
| Parametros totales | 799K (aproximadamente 0,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de tablero, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

Disc es un transformer de 8 bloques con anchura 128 y 799K parámetros. A diferencia de los modelos de lenguaje, su entrada es el estado del tablero de Conecta 4 (no una lista de movimientos), y produce como salida una distribución de probabilidad sobre las columnas legales. El modelo realiza una única pasada hacia adelante por movimiento, sin búsqueda ni lookahead.

El entrenamiento se realizó desde cero en un MacBook Air (M5, 16 GB) durante aproximadamente 2 horas, con 9.000 pasos de entrenamiento. Las etiquetas provienen de un solver perfecto aplicado al dataset público Parsenal/c4_v2. El proceso evolucionó desde un modelo inicial de 104K parámetros que leía la lista de movimientos (6,0% de victorias contra búsqueda de 6 movimientos) hasta el modelo final de 799K parámetros (96,5% de victorias). Se introdujo una penalización para movimientos perdedores en la función de pérdida, y se aumentó la profundidad a 8 bloques y la anchura a 128. El modelo liberado corresponde a la segunda semilla de la configuración final, entrenada tres veces con semillas aleatorias distintas.

## Capacidades

- Juego de Conecta 4 sin búsqueda: selecciona una columna legal por movimiento mediante una única pasada hacia adelante.
- Evaluación de posiciones: asigna probabilidades a cada columna legal, lo que permite visualizar la confianza del modelo por movimiento.
- Toma de decisiones en un solo paso: no requiere árbol de búsqueda ni simulación de futuros estados.
- Ejecución en dispositivo: el modelo puede correr en el navegador del usuario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión. Es un modelo específico de tablero.

## Casos de uso

- Motor de juego en navegador: el modelo puede integrarse en una aplicación web para jugar contra un oponente de nivel competitivo (96,05% de victorias contra búsqueda de 6 movimientos) sin necesidad de servidor, ya que se ejecuta en el dispositivo del usuario.
- Análisis de posiciones de Conecta 4: al asignar probabilidades a cada columna legal, puede utilizarse como herramienta educativa para estudiar qué movimientos son mejores en posiciones concretas, comparando la elección del modelo con la del solver perfecto.
- Generación de datos de entrenamiento para otros modelos: un jugador de 0,8M de parámetros que acierta el 92% de movimientos perfectos puede servir como fuente de etiquetas o como oponente de referencia en pipelines de aprendizaje por refuerzo.
- Benchmark de eficiencia en IA de juegos: su reducido tamaño (799K parámetros) y su entrenamiento en 2 horas en un portátil lo convierten en un caso de estudio reproducible para investigar cuánta capacidad de juego se puede comprimir en un modelo mínimo.
- Oponente en torneos o competiciones de bots: al ejecutarse localmente y sin búsqueda, puede integrarse en entornos de competición de agentes de juego con requisitos de latencia muy bajos.
- Validación de técnicas de destilación de solvers: el modelo demuestra que etiquetas de un solver perfecto pueden destilarse en una red pequeña; puede usarse como referencia para evaluar nuevas técnicas de destilación en juegos resueltos.

## Benchmarks y rendimiento

| Medida | Disc (0,8M) | Semilla 0 | Semilla 2 |
|---|---|---|---|
| Elige un movimiento perfecto, 76.145 posiciones resueltas de test | 92,0% | 92,0% | 92,3% |
| Mantiene el resultado resuelto, en las 45.422 posiciones no perdidas | 96,3% | 96,1% | 96,5% |
| Gana en un movimiento, 7.417 de esas posiciones | 97,9% | 98,2% | 98,2% |
| Elige la mejor columna, 5.870 posiciones tardías de partidas propias | 86,8% | 87,2% | 85,9% |
| Gana contra búsqueda de 6 movimientos, 2.000 partidas, mitad moviendo primero | 96,05% | 96,5% | 97,0% |
| Igual, moviendo primero: ganadas, empatadas, perdidas de 1.000 | 966, 9, 25 | 980, 6, 14 | 980, 5, 15 |
| Igual, moviendo segundo: ganadas, empatadas, perdidas de 1.000 | 955, 14, 31 | 950, 11, 39 | 960, 10, 30 |
| Gana contra un jugador que gana o bloquea, 2.000 partidas | 99,6% | 99,6% | 99,85% |

Como referencia, un movimiento legal aleatorio es perfecto en el 42,2% de las posiciones de test. Cuando la búsqueda de 6 movimientos juega contra sí misma, el lado que mueve primero gana el 38,6% de 500 partidas, el segundo el 42,6%, y el 18,8% son tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 799K parámetros en fp32 el modelo ocupa aproximadamente 3,2 MB, y en fp16 unos 1,6 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entrenó en un MacBook Air (M5, 16 GB) y se ejecuta en navegador.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, así como en CPU y en dispositivos móviles.
- Opciones de despliegue: PyTorch nativo, exportación a safetensors, ejecución en navegador (según la demo del autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser una única pasada hacia adelante por movimiento, la latencia esperada es muy baja.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Disc (ryanc016) | 799K (0,8M) | No disponible | 92,0% movimientos perfectos; 96,05% victorias vs búsqueda 6 | MIT | Hugging Face, GitHub, demo en navegador |
| c4-33m (Parsenal) | 33M | No disponible | No reporta puntuación contra el solver | No disponible | Hugging Face |
| granite-4-in-a-row (Parsenal) | 350M | No disponible | No reporta puntuación contra el solver | No disponible | Hugging Face |

Disc es aproximadamente 40 veces más pequeño que c4-33m. La model card indica explícitamente que no existe tabla comparativa de rendimiento frente a estos modelos, ya que ninguno de sus cards reporta puntuación contra el solver perfecto.

## Limitaciones y advertencias

- No es un jugador perfecto: aproximadamente 1 de cada 12 movimientos no es el mejor según el solver, y falla una victoria en un movimiento aproximadamente 1 de cada 50 veces.
- El oponente de referencia (búsqueda de 6 movimientos) es débil: al inicio de la partida no encuentra nada y elige al azar entre movimientos equivalentes.
- No se ha enfrentado a un jugador perfecto; la prueba justa requeriría aperturas variadas, que no están implementadas.
- Las posiciones de test provienen del mismo dataset que las de entrenamiento: no están en el conjunto de entrenamiento, pero son del mismo tipo. El dataset mezcla posiciones de las mismas partidas antes de dividirlas, por lo que las posiciones de test son vecinas cercanas de las de entrenamiento. En un conjunto separado (posiciones tardías de partidas propias), Disc elige la mejor columna en el 86,8%.
- Los empates y derrotas solo se registraron para el modelo final; las filas anteriores de la tabla de evolución cuentan solo victorias.
- Disc siempre juega su primera opción, por lo que la variedad en una partida proviene del oponente.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no se documentan garantías de rendimiento en producción.
- No se dispone de información sobre sesgos, idiomas ni contexto, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryanc016/disc
- Demo en navegador: https://ryancurry.ca/disc/
- Explicación de cómo se construyó: https://ryancurry.ca/disc/how/
- Código en GitHub: https://github.com/rcurry16/disc
- Dataset Parsenal/c4_v2: https://huggingface.co/datasets/Parsenal/c4_v2
- Modelo c4-33m: https://huggingface.co/Parsenal/c4-33m
- Modelo granite-4-in-a-row: https://huggingface.co/Parsenal/granite-4-in-a-row
- Proyecto inspirador pawn: https://github.com/d3xvn/pawn
