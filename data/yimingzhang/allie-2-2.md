# yimingzhang/allie-2.2

## Resumen

Allie 2.2 es un modelo de predicción de comportamiento humano en ajedrez desarrollado por Yiming Zhang (afiliación CMU en la línea de investigación original de Allie). Dado el estado de una partida (movimientos previos, Elo de ambos jugadores, control de tiempo y relojes), predice la probabilidad de cada movimiento legal, además del tiempo de reflexión esperado y el resultado final de la partida. La variante Allie 2.2S añade una búsqueda delante de la respuesta, calibrada para jugar con la precisión y la tasa de errores propios de humanos con ese rating.

El modelo es un transformer de mezcla de expertos (MoE) sobre la secuencia de movimientos, con una red de grafos sobre las 64 casillas para respetar la simetría del tablero. Tiene 688,5 millones de parámetros totales, de los que unos 140 millones se activan por movimiento, y se entrenó desde cero con 60.000 millones de tokens de partidas de Lichess, partidas presenciales (TWIC, PGN Mentor, retransmisiones de Lichess) y menos del 1 % de partidas de motor (CCRL, TCEC), en 22 horas sobre 8 NVIDIA L40S.

Es relevante porque mejora a Allie 2.1 en pérdida de probabilidad del movimiento jugado (1,168 frente a 1,178 nats) y a Maia-3 79M (1,227), con un coste computacional por movimiento de 0,50 GFLOPs (2,45 en Allie 2.1 y 9,23 en Maia-3), lo que lo hace viable en CPU (1,8 ms por movimiento con 12 hilos) y apto para bots en Lichess.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts transformer sobre movimientos del juego, 8 bloques de anchura 1536, con red de grafos sobre las 64 casillas; en bloques 4 a 8 cada posicion usa 4 de 64 expertos mas uno compartido |
| Parametros totales | 688.523.648 (688,5 M) |
| Parametros activos | 140 M por movimiento |
| Longitud de contexto | Partidas de hasta unas 1.000 plies (según model card); contexto en tokens no disponible |
| Tipos de cuantizacion | int8 para inferencia (model.safetensors); BF16 para el checkpoint de entrenamiento (model.pt) |
| Idiomas soportados | No aplica (modelo especifico de ajedrez); no disponible en metadatos Hub |
| Licencia | MIT |
| Formato de pesos | safetensors (int8) y PyTorch .pt (BF16); ejecuta con el paquete `allie`, no con `transformers` |

Otros ficheros del repositorio: `look.safetensors` (redes de la busqueda en int8), `strength.json` (tamano de busqueda y peso de sus valores), `model.pt` (checkpoint BF16), `look.pt`, `rule.pt`, `first.rule.pt` y `SHA256SUMS`. Tamano del repositorio: 2,3 GB.

## Arquitectura y entrenamiento

El modelo pasa los movimientos de la partida por 8 bloques de anchura 1536. En los bloques 4 a 8 funciona como MoE: cada posición activa 4 de 64 expertos más un experto compartido, lo que da 140 M parámetros activos de los 688,5 M totales. La entrada se procesa también con una red de grafos sobre las 64 casillas, diseñada para tratar de forma equivalente un tablero reflejado (simetría). Las características de entrada incluyen el estado de la partida, el Elo de ambos jugadores, el control de tiempo y los relojes.

El entrenamiento se realizó desde cero con 60.000 millones de tokens de partidas de Lichess (bullet, blitz, rapid y classical hasta agosto de 2026), partidas presenciales (TWIC, PGN Mentor, retransmisiones de Lichess) y menos del 1 % de partidas de motor (CCRL, TCEC). Consumió 5,9×10^19 FLOPs en 22 horas sobre 8 NVIDIA L40S y una catorceava parte del cómputo de Allie 2.1. La búsqueda de Allie 2.2S se ajustó únicamente con los movimientos que jugaron personas; ocho constantes de `strength.json` se fijaron con evaluaciones de Stockfish y nada más. No se menciona RLHF ni DPO.

## Capacidades

- Predicción de la probabilidad de cada movimiento legal dado el historial de la partida, los Elo, el control de tiempo y los relojes.
- Predicción del tiempo de reflexión esperado para el movimiento.
- Predicción del resultado final de la partida (victoria, tablas o derrota) mediante `analyze`.
- Generación de movimientos muestreados según el estilo de un jugador de un Elo determinado (`play`), incluyendo errores propios de ese nivel.
- Búsqueda opcional delante de la respuesta (Allie 2.2S) con tamaño de búsqueda adaptativo por movimiento (`strength.json`), en configuraciones ligeras (3,7 GFLOPs) o completas (38,8 GFLOPs).
- Integración como bot en Lichess mediante el módulo `allie.lichess.api`.
- Sin soporte de tool calling, visión, audio ni capacidades multilingues: el uso es exclusivamente ajedrecístico.

## Casos de uso

- Modelado de jugadores humanos para investigación: entrenamiento y validación de politicas que imitan el comportamiento de ajedrecistas por rango de Elo, con probabilidades por movimiento y distribucion de tiempos de reflexión.
- Análisis de partidas con interpretacion humana: estimar que movimiento era mas plausible para un jugador de ese nivel y cuanto tiempo era esperable que tardase, util en herramientas de analisis pedagogico.
- Bots de Lichess realistas: desplegar un bot con `allie.play` que juegue con la precision y la tasa de errores de un rating concreto, ajustando el parametro `elo`.
- Simulacion de torneos y generacion de datos sinteticos: muestrear partidas a distintos niveles con control de tiempo, usando las distribuciones de tiempo de reflexión para simular consumo de reloj.
- Evaluacion comparativa de motores frente a comportamiento humano: medir si un motor juega como humanos de un rating dado en lugar de frente a Stockfish, comparando pérdidas y tasas de blunder.
- Investigacion en teoria de juegos y economia del tiempo: estudiar como los relojes y el control de tiempo influyen en la eleccion de movimientos con modelos calibrados a datos reales.
- Predicción de resultados para apuestas o análisis probabilístico: `analyze` devuelve probabilidades de victoria, tablas y derrota condicionadas al estado, ratings y relojes.

## Benchmarks y rendimiento

Test: 80.000 posiciones de Lichess blitz de julio de 2026, un mes excluido del entrenamiento. La pérdida es la log-probabilidad negativa del movimiento jugado, en nats; "match" es la frecuencia con la que el movimiento mas probable es el jugado.

| Modelo | Loss | Match | GFLOPs por movimiento |
|---|---:|---:|---:|
| Allie 2.2S, como juega el bot | 1,162 | 60,5 % | 38,8 |
| Allie 2.2S, con busqueda ligera | 1,162 | 60,5 % | 3,7 |
| Allie 2.2 | 1,168 | 60,4 % | 0,50 |
| Allie 2.1 | 1,178 | 60,1 % | 2,45 |
| Maia-3 79M | 1,227 | 58,8 % | 9,23 |

En el test principal del autor (16 grupos por control de tiempo y rating), la pérdida es 1,2124 frente a 1,2240 de Allie 2.1. Nota del autor: Maia-3 no ve reloj y solo se entrenó con blitz hasta julio de 2025, mientras que Allie 2.2 usó bullet, blitz, rapid y classical hasta agosto de 2026.

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 1 GB de memoria; 1,8 ms por movimiento en un AMD EPYC 7763 con 12 hilos. La carga de `Allie.from_pretrained` ocupa unos 0,8 GB.
- Búsqueda de Allie 2.2S: unos 28 ms para 32 posiciones y unos 95 ms para 128 posiciones en CPU de 12 hilos.
- GPU: no requerida para inferencia; el entrenamiento se realizó en 8 NVIDIA L40S. No se publican requisitos de VRAM específicos para inferencia en GPU.
- Cabe en cualquier CPU x86-64 Linux moderna; el despliegue recomendado es el paquete `allie` (Linux x86-64, Python con uv, motor en Rust). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ni backend CUDA documentado.
- Latencia y throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Loss en el test | Match | GFLOPs por movimiento | Licencia |
|---|---|---|---|---|---|---|
| Allie 2.2 | 688,5 M totales, 140 M activos | ~1.000 plies | 1,168 | 60,4 % | 0,50 | MIT |
| Allie 2.1 | No disponible | No disponible | 1,178 | 60,1 % | 2,45 | No disponible en la informacion |
| Maia-3 79M | 79 M | No disponible | 1,227 | 58,8 % | 9,23 | No disponible |
| Stockfish (motor) | No comparable | No comparable | No aplica (no modela humanos) | No aplica | No disponible | GPL-3.0 (tipica; no confirmado aqui) |

Caveat del autor: Maia-3 no usa reloj y su entrenamiento solo cubre blitz hasta julio de 2025; los tests del autor están sesgados a su mezcla de datos y condiciones. Allie 2.2 no es un motor fuerte y no se compara en strength de ajedrez puro con Stockfish o Leela.

## Limitaciones y advertencias

- Imita a personas, errores incluidos: no es un motor fuerte y no debe usarse para ajedrez de maxima fuerza.
- Los ratings son los de Lichess; por encima de 2800 y por debajo de 800 hay pocos datos para aprender y evaluar.
- Solo ajedrez estandar y partidas de hasta aproximadamente 1.000 plies.
- Si no se proporcionan relojes, cada movimiento asume la duración esperada y la pérdida sube unos 0,02.
- Especifico de ajedrez: no sirve para generación de texto general, código ni otras tareas.
- Riesgo de sobreajuste al test del autor: pérdida calculada con datos de Lichess de julio de 2026 y particiones propias; no hay terceros independientes.
- Depende de un paquete propio (`allie`) y de compilación Rust en Linux x86-64; no hay integración con `transformers` ni soporte documentado de otros sistemas operativos.
- Licencia MIT permite uso comercial sin restricciones significativas, pero el autor no ofrece soporte ni garantías.
- La predicción de resultados de partida y tiempos asume el estilo de juego en los datos de entrenamiento y puede no generalizar a formatos o ligas no cubiertos.

## Enlaces

- [Hugging Face: yimingzhang/allie-2.2](https://huggingface.co/yimingzhang/allie-2.2)
- [Repositorio de Allie 2.2](https://github.com/y0mingzhang/allie)
- [Repositorio original de Allie](https://github.com/ippolito-cmu/allie)
- [Paper original de Allie (arXiv:2410.03893)](https://arxiv.org/abs/2410.03893)
- [Paper de Maia-3 (arXiv:2605.19091)](https://arxiv.org/abs/2605.19091)
- [Allie 2.1 en Hugging Face](https://huggingface.co/yimingzhang/allie-2.1)
- [Dataset allie-2.2-data](https://huggingface.co/datasets/yimingzhang/allie-2.2-data)
- [Guia del bot de Lichess](https://github.com/y0mingzhang/allie/blob/main/src/allie/lichess/README.md)
- [Detalles y reproduccion de Allie 2.2](https://github.com/y0mingzhang/allie/blob/main/docs/DETAILS.md)
