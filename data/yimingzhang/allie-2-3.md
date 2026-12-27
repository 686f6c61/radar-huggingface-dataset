# yimingzhang/allie-2.3

## Resumen

Allie 2.3 es un modelo de aprendizaje automatico desarrollado por yimingzhang (investigador vinculado a la Universidad Carnegie Mellon, segun el repositorio original del proyecto) que predice el movimiento que hara un jugador humano de ajedrez dado el estado de la partida, los ratings de ambos jugadores, el control de tiempo y los relojes. Ademas de la jugada, estima el tiempo de reflexion y el resultado final de la partida. La variante Allie 2.3S incorpora una busqueda delante de la respuesta, ajustada para jugar al nivel de humanos con un rating determinado.

El modelo es la iteracion 2.3 de la familia Allie, sucesora de Allie 2.2 y del Allie original (paper arXiv:2410.03893). Mantiene la receta de la version 2.2 sobre un modelo mayor: 2.072 millones de parametros totales, de los cuales 340 millones se activan por jugada, con 4,0 veces el computo de la version anterior. Se entreno sobre 133.000 millones de tokens de partidas de Lichess, torneos presenciales y una fraccion inferior al 1 % de partidas de motor.

Es relevante porque combina dos lineas de trabajo poco habituales en modelos de ajedrez: por un lado, la prediccion de comportamiento humano (no de la jugada optima) incluyendo el reloj y el tiempo de reflexion; por otro, una arquitectura MoE con red de grafos sobre el tablero para tratar de forma simetrica el tablero reflejado, con un coste de inferencia muy bajo (0,89 GFLOPs por jugada) frente a alternativas como Maia-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sobre los movimientos de la partida (12 bloques de anchura 2048; en los bloques 4 a 12 cada posicion usa 4 de 64 expertos mas uno compartido) con red de grafos sobre las 64 casillas del tablero |
| Parametros totales | 2.065.628.608 (2.072M segun la model card) |
| Parametros activos | 340M por jugada |
| Longitud de contexto | Partidas de hasta aproximadamente 1.000 plies |
| Tipos de cuantizacion | int8 (pesos publicados en int8 para motor CPU y bot); checkpoint de entrenamiento en BF16 (`model.pt`) |
| Idiomas soportados | no disponible (dominio especifico de ajedrez; sin capacidades linguisticas documentadas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, `look.safetensors`, `told.safetensors`, `ending.safetensors`, `tables.safetensors`) y PyTorch `.pt` (BF16) |

## Arquitectura y entrenamiento

Allie 2.3 es un transformer de mezcla de expertos que opera sobre la secuencia de jugadas de la partida. Consta de 12 bloques de anchura 2048; en los bloques 4 a 12 cada posicion activa 4 de 64 expertos mas un experto compartido, lo que supone 340M parametros activos por jugada sobre un total de 2.072M. Ademas incluye una red de grafos sobre las 64 casillas del tablero, construida para tratar de forma equivalente el tablero reflejado. El modelo recibe el historial de jugadas, los ratings de ambos jugadores, el control de tiempo y los relojes.

El entrenamiento se realizo sobre 133.000 millones de tokens procedentes de partidas de Lichess, partidas presenciales (TWIC, PGN Mentor, retransmisiones de Lichess) y menos del 1 % de partidas de motor (CCRL, TCEC), en 4,3 dias sobre 8 GPU NVIDIA L40S (2,3e20 FLOPs). La busqueda de la variante 2.3S se ajusto unicamente sobre los movimientos que juegan las personas. El archivo `strength.json` se ajusto sobre como terminan las partidas humanas, usando evaluaciones de Stockfish para estabilizar la estimacion; para ritmos rapido y clasico por encima de 2400 se parte de la fuerza de Allie 2.2S. No se documenta RLHF ni DPO. Un segundo conjunto de pesos en el directorio `anywhere/` cubre Chess960 y partidas desde cualquier posicion.

## Capacidades

- Prediccion del movimiento humano mas probable dado el estado de la partida, con distribucion de probabilidad sobre todas las jugadas legales.
- Estimacion del tiempo de reflexion que empleara el jugador.
- Estimacion del resultado final de la partida (victoria, tablas o derrota).
- Prediccion condicionada por ratings Lichess de ambos jugadores y por control de tiempo.
- Incorporacion de los relojes de ambos jugadores (via parametro `clocks` o marcas `[%clk]` en el PGN); si se omite, el modelo asume la duracion esperada por jugada, con un incremento de perdida de aproximadamente 0,02.
- Modo de juego como bot humano (`allie.play`) con muestreo de jugadas al estilo de un jugador de un rating dado.
- Busqueda opcional delante de la respuesta (variante 2.3S) ajustada para igualar la fuerza de humanos del rating objetivo.
- Soporte de Chess960 y partidas desde posiciones arbitrarias mediante los pesos de `anywhere/`.
- Gestion de comportamiento de bot en Lichess: ofrecimiento y aceptacion de tablas (`behaviour.json`), lectura de ritmos UltraBullet, correspondencia y partidas lentas (`tables.safetensors`).

## Casos de uso

- Analisis de partidas de ajedrez asistido por ordenador: el modelo estima la probabilidad de cada jugada legal condicionada por el rating de los jugadores, lo que permite identificar errores humanos y jugadas improbables en un contexto de nivel concreto.
- Simulacion de oponentes humanos para entrenamiento y estudio: `allie.play` muestrea jugadas como las haria un jugador de un rating dado, util para preparar aperturas contra perfiles de nivel 1200, 1800 o 2200.
- Creacion de bots en Lichess: el paquete `allie` incluye guia para desplegar el modelo como bot con comportamiento coherente de reloj, tiempo de reflexion, ofrecimiento de tablas y gestion de ritmos UltraBullet y correspondencia.
- Investigacion sobre comportamiento humano: prediccion conjunta de jugada, tiempo de reflexion y resultado final para modelar decisiones humanas bajo restricciones de tiempo.
- Analisis de gestion del reloj: la prediccion del tiempo de reflexion y el uso de `tables.safetensors` permiten estudiar como distintos perfiles de rating distribuyen su tiempo en funcion del control de tiempo.
- Evaluacion comparativa de modelos de prediccion de jugadas: el formato de salida (distribucion sobre jugadas legales, perdida de log-probabilidad y tasa de acierto) facilita la comparacion con Maia-3 u otros modelos en conjuntos de prueba propios.
- Aplicaciones en variantes: los pesos de `anywhere/` habilitan el uso en Chess960 y en partidas reconstruidas desde posiciones arbitrarias.
- Herramientas de estudio personal: generar un adversario de nivel ajustable y obtener estimaciones del resultado esperado de una partida en curso.

## Benchmarks y rendimiento

Los resultados publicados se evaluan sobre 80.000 posiciones de blitz de Lichess de julio de 2026, un mes excluido del entrenamiento. La perdida es la log-probabilidad negativa de la jugada efectivamente jugada, en nats, y "match" es la frecuencia con la que la jugada mas probable coincide con la jugada real.

| Modelo | Perdida (nats) | Match | GFLOPs por jugada |
|---|---:|---:|---:|
| Allie 2.3S, comportamiento de bot | 1.154 | 60,8 % | 16,8 |
| Allie 2.3S, busqueda reducida | 1.154 | 60,8 % | 7,0 |
| Allie 2.3 | 1.160 | 60,6 % | 0,89 |
| Allie 2.2S | 1.162 | 60,5 % | 38,8 |
| Allie 2.2 | 1.168 | 60,4 % | 0,50 |
| Allie 2.1 | 1.178 | 60,1 % | 2,45 |
| Maia-3 (79M) | 1.227 | 58,8 % | 9,23 |

En el conjunto principal de evaluacion (16 grupos por control de tiempo y rating), Allie 2.3 obtiene una perdida de 1.2027 frente a 1.2124 de Allie 2.2. Conviene senalar que Maia-3 no observa el reloj y solo se entreno en blitz hasta julio de 2025, mientras que Allie 2.3 se entreno en todos los ritmos salvo UltraBullet y correspondencia hasta agosto de 2026.

## Requisitos de hardware

- Memoria estimada: 2,6 GB en ejecucion para el motor CPU con pesos int8; el paquete `allie` indica 2,3 GB para `Allie.from_pretrained`.
- GPU: no se especifican requisitos de GPU para inferencia; el entrenamiento uso 8 NVIDIA L40S. La inferencia documentada es en CPU x86-64.
- Compatibilidad con GPU de consumo: no disponible (el modelo no usa `transformers` y no se documenta soporte CUDA).
- Latencia medida en CPU Intel Xeon Silver 4314 con 12 hilos: 5,8 ms por jugada, aproximadamente 70 ms para una busqueda de 32 posiciones y 224 ms para una de 128.
- Opciones de despliegue: paquete Python `allie` con motor en Rust (instalable via `uv sync --extra bot --extra fast`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Repositorio de 9,0 GB en el Hub, incluyendo el checkpoint de entrenamiento BF16 (`model.pt`) y los pesos de `anywhere/`; solo `model.safetensors`, `look.safetensors` y los archivos auxiliares son necesarios para la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida / Match (evaluacion Allie 2.3) | Licencia | Entrada de reloj | Disponibilidad |
|---|---|---|---|---|---|---|
| Allie 2.3 | 2.072M (340M activos) | ~1.000 plies | 1.160 / 60,6 % | MIT | Si | Hugging Face y repositorio GitHub |
| Allie 2.3S | 2.072M (340M activos) + busqueda | ~1.000 plies | 1.154 / 60,8 % | MIT | Si | Hugging Face y repositorio GitHub |
| Allie 2.2 | no disponible en la informacion | no disponible | 1.168 / 60,4 % | MIT | Si | Hugging Face |
| Maia-3 | 79M | no disponible | 1.227 / 58,8 % | no disponible | No | Paper arXiv:2605.19091 |

## Limitaciones y advertencias

- El modelo imita comportamiento humano, incluidos los errores; no es un motor fuerte de ajedrez y no debe usarse para juego de fuerza competitiva.
- Sesgos de distribucion: los ratings son de Lichess; por encima de 2800 y por debajo de 800 existen pocos datos de entrenamiento y de evaluacion, por lo que las predicciones en esos rangos son menos fiables.
- Dominio restringido a ajedrez y Chess960, en partidas de hasta aproximadamente 1.000 plies. No tiene capacidades fuera del dominio del ajedrez.
- Riesgo de alucinacion: el modelo devuelve una distribucion sobre jugadas legales, pero las estimaciones de tiempo de reflexion y de resultado final son probabilidades, no garantias. Si faltan los relojes, la perdida aumenta aproximadamente 0,02.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de incluir la nota de copyright y la licencia.
- No ejecutable con `transformers`: requiere el paquete `allie` y el motor en Rust para la parte rapida; la inferencia documentada es solo en CPU Linux x86-64.
- El directorio `anywhere/` referencia por hash checkpoints que no estan en el repositorio (ver paso 7 de DETAILS), lo que puede complicar la reproduccion completa de los pesos de Chess960.
- Comparaciones con Maia-3 no son estrictamente homogeneas: distinto regimen de entrenamiento y ausencia de reloj en Maia-3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yimingzhang/allie-2.3
- Version anterior Allie 2.2: https://huggingface.co/yimingzhang/allie-2.2
- Conjunto de datos: https://huggingface.co/datasets/yimingzhang/allie-2.3-data
- Repositorio principal: https://github.com/y0mingzhang/allie
- Documentacion de reproduccion (DETAILS): https://github.com/y0mingzhang/allie/blob/main/docs/DETAILS.md
- Guia del bot de Lichess: https://github.com/y0mingzhang/allie/blob/main/src/allie/lichess/README.md
- Repositorio del Allie original: https://github.com/ippolito-cmu/allie
- Paper del Allie original: https://arxiv.org/abs/2410.03893
- Paper de Maia-3: https://arxiv.org/abs/2605.19091
- Dataset Lichess standard chess games: https://huggingface.co/datasets/Lichess/standard-chess-games
- Herramienta uv: https://docs.astral.sh/uv/
- Herramienta Rust: https://rustup.rs/
