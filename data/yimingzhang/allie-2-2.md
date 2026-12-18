# yimingzhang/allie-2.2

## Resumen

Allie 2.2 es un modelo de inteligencia artificial desarrollado por yimingzhang (con codigo en github.com/y0mingzhang/allie) que predice el movimiento que hara un jugador humano de ajedrez a partir de la partida hasta ese momento, los ratings de ambos jugadores, el control de tiempo y los relojes. Ademas, predice cuanto tiempo pensara el jugador y como terminara la partida. La variante Allie 2.2S anade una busqueda delante de la respuesta, ajustada para jugar con la misma precision y la misma tasa de errores graves que los humanos de su rating.

El modelo es una version reducida de Allie 2.1: cuenta con 694M parametros totales (688.523.648 segun los metadatos del Hub) de los cuales 140M se usan por movimiento, y fue entrenado desde cero con una catorceava parte del computo de Allie 2.1, obteniendo mejores predicciones. Se entrenó sobre 60.000 millones de tokens de partidas de Lichess, partidas presenciales (TWIC, PGN Mentor, retransmisiones de Lichess) y menos del 1% de partidas de motor (CCRL, TCEC), en 22 horas sobre 8 GPU NVIDIA L40S.

Es relevante porque aborda un problema distinto al de los motores de ajedrez tradicionales: no busca jugar lo mejor posible, sino modelar el comportamiento humano, incluyendo sus errores. Esto lo hace util para analisis de partidas, entrenamiento adaptado al nivel del jugador, bots que imitan a humanos en Lichess y estudios de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts sobre los movimientos de la partida (8 bloques de anchura 1536; en los bloques 4 a 8 cada posicion usa 4 de 64 expertos y uno compartido), con una red de grafos sobre las 64 casillas del tablero |
| Parametros totales | 694M (688.523.648 segun metadatos del Hub) |
| Parametros activos | 140M por movimiento |
| Longitud de contexto | No disponible (partidas de hasta aproximadamente 1.000 plies) |
| Tipos de cuantizacion | int8 (modelo y redes de busqueda); BF16 en el checkpoint de entrenamiento |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre notacion de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (int8) y PyTorch (.pt, BF16) |

## Arquitectura y entrenamiento

Allie 2.2 es un transformer mixture-of-experts que opera sobre la secuencia de movimientos de la partida. Consta de 8 bloques de anchura 1536; en los bloques 4 a 8 cada posicion activa 4 de 64 expertos mas un experto compartido, lo que da los 140M parametros activos por movimiento frente a los 694M totales. Incorpora ademas una red de grafos sobre las 64 casillas del tablero, disenada para tratar de forma equivalente un tablero reflejado (simetria de espejo).

El entrenamiento uso 60.000 millones de tokens de partidas de Lichess, partidas presenciales (TWIC, PGN Mentor, retransmisiones de Lichess) y menos del 1% de partidas de motor (CCRL, TCEC), con un coste de 5,9x10^19 FLOPs en 22 horas sobre 8 GPU NVIDIA L40S. La busqueda de Allie 2.2S se ajusto unicamente sobre los movimientos que jugaron personas; las evaluaciones de Stockfish solo fijaron ocho constantes de `strength.json` y nada mas. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Prediccion de movimientos: devuelve la probabilidad de cada movimiento legal dada la partida, los ratings de ambos jugadores, el control de tiempo y opcionalmente los relojes.
- Prediccion de tiempo de reflexion: estima cuanto pensara el jugador en cada movimiento.
- Prediccion del resultado: estima probabilidad de victoria, tablas o derrota.
- Busqueda opcional (Allie 2.2S): busqueda configurable (por ejemplo 32, 64 o 128 posiciones) delante de la respuesta, con tamano de busqueda adaptado por movimiento segun `strength.json`.
- Juego como humano: muestreo de movimientos segun el comportamiento de un jugador de un rating dado (por ejemplo 1200).
- Soporte de relojes: acepta relojes como parametro o mediante etiquetas `[%clk]` en el PGN; sin ellos la perdida aumenta aproximadamente 0,02.
- Sin capacidades de lenguaje natural, vision, audio ni tool calling: es un modelo especifico de ajedrez.

## Casos de uso

- Bots de Lichess que imitan a humanos: el modelo puede jugar partidas en Lichess con el estilo, la precision y la tasa de errores graves de un rating concreto, gracias a que `strength.json` ajusta el tamano de busqueda y el peso de sus valores para igualar el comportamiento humano.
- Analisis de partidas por nivel: dado un PGN con ratings y control de tiempo, el modelo estima la probabilidad de cada movimiento jugado y el tiempo de reflexion esperado, lo que permite detectar jugadas atipicas para el nivel del jugador.
- Entrenamiento y estudio de comportamiento: investigadores pueden usar las probabilidades por movimiento para estudiar sesgos, errores tipicos y diferencias por control de tiempo o rating.
- Prediccion de resultado en directo: con el estado de la partida y los relojes, el modelo estima la probabilidad de victoria, tablas o derrota, util para retransmisiones o interfaces de analisis.
- Generacion de partidas sinteticas realistas: muestreando movimientos con `play` para un rating dado se pueden generar partidas que reflejan el comportamiento de jugadores de ese nivel.
- Evaluacion comparativa de modelos de comportamiento: la metrica de perdida (negative log-probability del movimiento jugado) y la tasa de coincidencia permiten comparar modelos de imitacion humana sobre conjuntos de prueba de Lichess.
- Integracion en herramientas de entrenamiento personal: un entrenador puede mostrar al jugador cual seria el movimiento mas probable de alguien de su nivel y cuanto tiempo pensaria, como referencia pedagogica.

## Benchmarks y rendimiento

Resultados sobre 80.000 posiciones de blitz de Lichess de julio de 2026 (un mes excluido del entrenamiento; la fuerza de Allie 2.2S se ajusto sobre sus partidas). La perdida es la log-probabilidad negativa del movimiento jugado, en nats; "match" es la frecuencia con que el movimiento mas probable es el jugado.

| Modelo | Loss | Match | GFLOPs por movimiento |
|---|---:|---:|---:|
| Allie 2.2S, tal como juega el bot | 1.162 | 60,5% | 38,8 |
| Allie 2.2S, con busqueda mas ligera | 1.162 | 60,5% | 3,7 |
| Allie 2.2 | 1.168 | 60,4% | 0,50 |
| Allie 2.1 | 1.178 | 60,1% | 2,45 |
| Maia-3 (79M) | 1.227 | 58,8% | 9,23 |

En el conjunto de prueba principal (16 grupos por control de tiempo y rating), la perdida es 1,2124 frente a 1,2240 de Allie 2.1. Nota del autor: Maia-3 no ve reloj y se entreno solo con blitz hasta julio de 2025, mientras que Allie 2.2 se entreno con todos los controles de tiempo hasta agosto de 2026.

## Requisitos de hardware

- Inferencia en CPU: el modelo en int8 ocupa 0,8 GB y funciona en CPU Linux x86-64. En un AMD EPYC 7763 con 12 hilos, un movimiento tarda 1,8 ms; una busqueda de 32 posiciones unos 28 ms y una de 128 unos 95 ms, en 1 GB de memoria.
- GPU: no se indican requisitos de GPU para inferencia; el entrenamiento uso 8 NVIDIA L40S. No hay datos publicados sobre rendimiento en GPU consumer.
- Despliegue: el modelo no funciona con `transformers`; se ejecuta con el paquete `allie` (Python, con motor en Rust), instalable con `uv sync --extra bot --extra fast`. Incluye CLI (`allie-predict`), API Python (`Allie.from_pretrained`, `predict`, `analyze`, `play`) y guia para bot de Lichess.
- Latencia y throughput: los tiempos citados arriba son para CPU; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Loss (test blitz jul. 2026) | Match | GFLOPs/mov. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Allie 2.2 | 694M (140M activos) | No disponible (hasta ~1.000 plies) | 1,168 | 60,4% | 0,50 | MIT | Hugging Face (yimingzhang/allie-2.2) |
| Allie 2.1 | No disponible | No disponible | 1,178 | 60,1% | 2,45 | No disponible | Hugging Face (yimingzhang/allie-2.1) |
| Maia-3 | 79M | No disponible | 1,227 | 58,8% | 9,23 | No disponible | Paper arxiv:2605.19091 |

Allie 2.2 mejora a Allie 2.1 en perdida y coincidencia con un coste computacional por movimiento cinco veces menor, y supera a Maia-3 en el test citado, aunque con la salvedad de que Maia-3 no usa reloj y se entreno con un rango temporal y de controles de tiempo mas limitado.

## Limitaciones y advertencias

- Imita a personas, incluidos sus errores: no es un motor de ajedrez fuerte y no debe usarse para jugar al maximo nivel.
- Los ratings son los de Lichess; por encima de 2800 y por debajo de 800 hay pocas partidas para aprender y evaluar.
- Solo ajedrez estandar, en partidas de hasta aproximadamente 1.000 plies.
- Sin relojes, la perdida empeora aproximadamente 0,02.
- No es compatible con `transformers`: requiere el paquete `allie` y, para el bot, Rust y uv.
- Licencia MIT: permite uso comercial, pero el modelo no es un motor de analisis tactico fiable.
- Riesgo de alucinacion en el sentido de que el modelo puede asignar probabilidad a movimientos humanos plausibles pero malos; no debe interpretarse su salida como evaluacion objetiva de la posicion.
- No se han publicado datos sobre sesgos demograficos ni sobre idiomas, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yimingzhang/allie-2.2
- Allie 2.1: https://huggingface.co/yimingzhang/allie-2.1
- Paper original de Allie: https://arxiv.org/abs/2410.03893
- Paper de Maia-3: https://arxiv.org/abs/2605.19091
- Codigo original (CMU): https://github.com/ippolito-cmu/allie
- Codigo de Allie 2.2: https://github.com/y0mingzhang/allie
- Detalles y reproduccion: https://github.com/y0mingzhang/allie/blob/main/docs/DETAILS.md
- Guia del bot de Lichess: https://github.com/y0mingzhang/allie/blob/main/src/allie/lichess/README.md
- Datos y conjuntos de prueba: https://huggingface.co/datasets/yimingzhang/allie-2.2-data
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/standard-chess-games
