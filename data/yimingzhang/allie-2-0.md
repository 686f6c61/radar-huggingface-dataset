# yimingzhang/allie-2.0

## Resumen

Allie 2.0 es un modelo de prediccion de comportamiento humano en ajedrez desarrollado por Yiming Zhang (CMU), que predice el movimiento que realizara un jugador humano dado el historial de la partida, los ratings de ambos jugadores, el control de tiempo y el reloj. A diferencia de los motores de ajedrez clasicos orientados a jugar de forma optima, Allie modela la distribucion de jugadas humanas, incluyendo el tiempo de reflexion esperado y el resultado probable de la partida.

El modelo es un transformer de mezcla de expertos (MoE) con 5,6 mil millones de parametros totales y 0,69 mil millones activos, derivado de la pista "medium" de modded-nanoGPT. Se entrena sobre 7,9 mil millones de partidas de Lichess con reloj entre mayo de 2017 y agosto de 2026, mas partidas presenciales y de motor. La version 2.0 corresponde al checkpoint tras una fase de annealing sobre 1.000 millones de tokens de partidas recientes.

Su relevancia radica en que permite simular rivales humanos realistas por nivel de rating, lo que resulta util para entrenamiento de jugadores, analisis de partidas, investigacion sobre toma de decisiones humana y bots de Lichess que juegan de forma creible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 bloques, ancho 1536, primer bloque MLP denso, 23 bloques con routing a 16 de 256 expertos pequenos + 1 experto compartido) |
| Parametros totales | 5.603.225.760 (5,6B) |
| Parametros activos | 0,69B |
| Longitud de contexto | No disponible (entrada: cabecera de 11 tokens + 1 token por jugada) |
| Tipos de cuantizacion | BF16, int8 (por defecto en CPU) |
| Idiomas soportados | No aplica (dominio ajedrez; entrada en PGN/UCI/SAN) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 22,4 GB) |

## Arquitectura y entrenamiento

Allie 2.0 es un transformer MoE de 24 bloques y ancho 1536, basado en el track medium de modded-nanoGPT. El primer bloque usa un MLP denso; los 23 restantes enrutan cada token a 16 de 256 expertos pequenos mas un experto compartido. La entrada combina una cabecera de 11 tokens con control de tiempo y ratings, un token por jugada, tres caracteristicas de reloj (tiempo restante del jugador, del rival y tiempo de reflexion previo) y una lectura del tablero mediante una CNN pequena. La salida tiene una cabeza que predice la siguiente jugada, el tiempo de reflexion (63 bins) y el resultado de la partida.

El entrenamiento principal consumio 75.000 millones de tokens (143.051 pasos de 524.288 tokens) en 8 GPU NVIDIA L40S durante 6,6 dias. Posteriormente se aplico una fase de annealing sobre 1.000 millones de tokens (1.907 pasos) de partidas de Lichess de enero de 2024 a agosto de 2026, con un pico de learning rate de 0,05. El coste total de computo fue de 3,2e20 FLOPs. Los datos provienen de todos los meses de Lichess con reloj entre mayo de 2017 y agosto de 2026 (7,9 mil millones de partidas), excluyendo julio de 2026 como conjunto de test, mas partidas presenciales y de motor. El muestreo duplica el peso de una partida por cada 200 puntos de rating del jugador mas fuerte. El coste de inferencia es de 1,39 GFLOPs por jugada con la partida cacheada.

## Capacidades

- Prediccion de la distribucion de movimientos humanos dado el contexto de la partida (PGN, UCI o SAN).
- Prediccion del tiempo de reflexion del jugador (63 bins).
- Prediccion del resultado esperado de la partida (victoria, tablas, derrota) para el jugador que mueve.
- Simulacion de movimientos muestreados segun el rating del oponente (`model.play`).
- Aceptacion de control de tiempo y relojes por jugada (`clocks`).
- Reutilizacion de cache key-value entre llamadas que extienden la misma partida (coste de un token por jugada nueva).
- Routing configurable de expertos (`active_experts=8` de 16 para mayor velocidad).
- Ejecucion en CPU (int8 por defecto, 6,4 GB) y GPU (BF16, 11 GB).
- Integracion como bot de Lichess con manejo de desafios, tablas, abandono y reconexiones.

## Casos de uso

- Entrenamiento de jugadores de ajedrez: el modelo predice las jugadas mas probables de un rival de rating concreto, permitiendo preparar repertorios y estudiar errores tipicos por nivel.
- Bots de Lichess con comportamiento humano: el paquete `allie` permite desplegar una cuenta BOT que muestrea jugadas al rating del oponente y respeta tiempos de reflexion humanos.
- Analisis post-partida: `model.analyze(...)` devuelve probabilidades de resultado y tiempo de reflexion esperado, util para identificar momentos criticos.
- Investigacion sobre toma de decisiones humana: el modelo cuantifica como varian las distribuciones de jugadas segun rating, control de tiempo y presion de reloj.
- Simulacion de partidas para generacion de datos: se pueden generar partidas realistas por nivel para entrenar otros sistemas o para estudios estadisticos.
- Evaluacion de motores de ajedrez frente a humanos: comparar la distribucion de jugadas de un motor con la humana predicha por Allie para medir "humanidad".
- Integracion en plataformas de analisis: via transformers con `trust_remote_code=True` y cache key-value para seguir partidas en tiempo real.

## Benchmarks y rendimiento

Evaluacion sobre partidas de Lichess de julio de 2026 (no vistas en entrenamiento). Cross-entropy (CE) en nats de la jugada humana; menor es mejor. Benchmark blitz: 80.000 posiciones, 20.000 por banda de rating del jugador (<1400, 1400-2000, 2000-2400, >=2400), probabilidades renormalizadas sobre jugadas legales.

| Modelo | Parametros | GFLOPs por jugada | CE | Top-1 (%) |
|---|---|---|---|---|
| Maia-3 5M | 5,2M | 0,60 | 1,2955 | 56 |

Los datos de la fila de Allie 2.0 no estan disponibles en la informacion proporcionada (la tabla aparece truncada).

Rendimiento de inferencia medido por el autor:

| Dispositivo | Pesos | ms por jugada | Memoria |
|---|---|---:|---:|
| CPU, 8 hilos (AMD EPYC 9755) | int8 (por defecto en CPU) | 6,3 | 6,4 GB |
| CPU, 32 hilos (AMD EPYC 9755) | int8 | 4,6 | 6,4 GB |
| CPU, 8 hilos, solo AVX2 | int8 | 6,7 | 6,4 GB |
| CPU, 16 hilos (AMD EPYC 9755) | BF16 | 7,8 | 11 GB |
| GPU (NVIDIA RTX A6000), una partida | BF16 | 7,3 | 11 GB |
| GPU, 16 partidas en un paso | BF16 | 1,5 por partida | 11 GB |

## Requisitos de hardware

- VRAM estimada: 11 GB en BF16; 6,4 GB en int8 (por defecto en CPU).
- GPU recomendadas: NVIDIA RTX A6000 (medido por el autor); cualquier GPU con >=11 GB de VRAM para BF16.
- Cabe en GPU de consumo: si, en tarjetas con >=11 GB (por ejemplo RTX 3080 12GB, RTX 4070 Ti, RTX 4090) en BF16; en int8 el requisito baja a ~6,4 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; paquete `allie` (CLI `allie-predict` y bot `allie-bot` para Lichess); en CPU usa kernels C++ compilados en el primer uso (requiere compilador C++), con fallback a PyTorch puro; en GPU usa CUDA graphs replayed.
- Latencia y throughput: 4,6-6,7 ms por jugada en CPU con int8; 7,3 ms en GPU para una partida; 1,5 ms por partida en GPU con 16 partidas en un paso.
- Cache key-value: las llamadas que extienden la partida anterior reutilizan la cache, costando un token nuevo por jugada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Allie 2.0 | 5,6B totales / 0,69B activos | No disponible | No disponible en la info | MIT | Hugging Face |
| Maia-3 5M | 5,2M | No disponible | 1,2955 | No disponible | No disponible |
| Allie (original) | No disponible | No disponible | No disponible | No disponible | GitHub (ippolito-cmu/allie) |
| Allie 2.2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (release actual) |

## Limitaciones y advertencias

- El modelo predice comportamiento humano, no juega de forma optima; no debe usarse como motor de analisis de fuerza.
- Riesgo de alucinacion en el sentido de que puede asignar probabilidad a jugadas improbables para el rating indicado si el contexto es atipico.
- Entrenado principalmente con partidas de Lichess; el comportamiento en otras plataformas o partidas presenciales puede diferir.
- La model card indica que el research, el codigo y la propia card fueron producidos por agentes de IA (Claude Code y OpenAI Codex) dirigidos por Yiming Zhang; conviene revisar el codigo antes de usarlo en produccion.
- Allie 2.2 es la release actual; esta card describe una version anterior y el bot debe ejecutarse desde el commit `cad41559`.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor.
- En CPU, la compilacion de kernels C++ en el primer uso requiere un compilador C++; sin el, se usa PyTorch puro (mas lento).
- Licencia MIT: permite uso comercial, pero sin garantias.
- No se dispone de datos de benchmarks completos de Allie 2.0 en la informacion proporcionada (tabla truncada).

## Enlaces

- Hugging Face: https://huggingface.co/yimingzhang/allie-2.0
- Release actual (Allie 2.2): https://huggingface.co/yimingzhang/allie-2.2
- Repositorio del bot/CLI: https://github.com/y0mingzhang/allie
- Commit para Allie 2.0: https://github.com/y0mingzhang/allie/tree/cad41559
- Paper original de Allie: https://arxiv.org/abs/2410.03893
- Codigo original de Allie: https://github.com/ippolito-cmu/allie
- Paper adicional referenciado (arxiv:2605.19091): https://arxiv.org/abs/2605.19091
