# yimingzhang/allie-2.1

## Resumen

Allie 2.1 es un modelo de extraccion de caracteristicas basado en una arquitectura transformer de mezcla de expertos (MoE), desarrollado por Yiming Zhang, que predice el comportamiento humano en partidas de ajedrez. A partir del historial de movimientos (PGN o listas UCI/SAN), las valoraciones Elo de ambos jugadores, el control de tiempo y los relojes, el modelo estima la distribucion de probabilidad sobre el siguiente movimiento, el tiempo de reflexion esperado (63 bins) y el resultado final de la partida (victoria, tablas o derrota para el jugador que mueve).

Con 9.186.664.608 parametros totales y 1.23B activos, Allie 2.1 es una version ampliada de Allie 2.0, entrenada sobre 1.5 veces mas tokens y con una entropia cruzada inferior en todos los controles de tiempo y bandas de Elo evaluadas. Su relevancia actual radica en que modela el comportamiento humano real (no el juego optimo de un motor) y se ha desplegado como bot en Lichess (AllieTheChessBot) entre el 30 de octubre y el 17 de diciembre de 2026, ofreciendo prediccion calibrada de movimientos, tiempos de pensamiento y reglas de abandono y tablas.

La model card advierte explicitamente de que la investigacion, el codigo y la propia ficha fueron producidos por agentes de IA (Claude Code y OpenAI Codex) dirigidos por Yiming Zhang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 bloques de ancho 2048, 32 cabezas de 64; primeros 3 bloques con MLP denso, 21 bloques con routing a 16 de 256 expertos pequenos + 1 experto compartido; atencion exclusiva XSA) |
| Parametros totales | 9.186.664.608 |
| Parametros activos | 1.23B |
| Longitud de contexto | No disponible (la entrada es un header de 11 tokens + un token por movimiento; no se especifica ventana maxima) |
| Tipos de cuantizacion | int8 (por defecto en CPU, 9.8 GB) y BF16 (18.3 GB) |
| Idiomas soportados | No disponibles (dominio especifico de ajedrez; la notacion de movimientos es PGN/UCI/SAN) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Allie 2.1 es un transformer de mezcla de expertos derivado del track "medium" de modded-nanoGPT. Consta de 24 bloques de anchura 2048 con 32 cabezas de 64 dimensiones. Los tres primeros bloques usan MLP densos; los 21 restantes enrutan cada token a 16 de 256 expertos pequenos, ademas de un experto compartido, y los cuatro primeros bloques con routing centran la entrada del router. La atencion es exclusive self-attention (XSA): la salida de cada cabeza pierde una fraccion aprendida de su proyeccion sobre el value del propio token.

La entrada combina un header de 11 tokens (control de tiempo y ambas valoraciones Elo) seguido de un token por movimiento. En cada posicion el modelo recibe ademas tres caracteristicas de reloj (tiempo restante del que mueve, del oponente y tiempo de reflexion previo del que mueve) y la lectura de un pequeno CNN sobre el tablero. La salida es una sola cabeza que predice el siguiente movimiento, su tiempo de reflexion (63 bins) y el resultado de la partida para el jugador que mueve. El coste computacional es de 2.45 GFLOPs por movimiento con la partida en cache (frente a 1.39 en Allie 2.0).

El entrenamiento utilizo todos los meses de Lichess con relojes desde mayo de 2017 hasta agosto de 2026, excluyendo julio de 2026 como mes de test (igual que Allie 2.0), anadiendo partidas presenciales y de motor. El sampler duplica el peso de una partida por cada 200 puntos de Elo del jugador mas fuerte. La ejecucion consumio 112B tokens en 213.623 pasos de 524.288 tokens, sobre 8 GPU NVIDIA L40S durante 14.9 dias, con un warmup de 2.013 pasos hasta una tasa de aprendizaje de 0.35 veces la tasa maxima (el resto del dato queda truncado en la informacion disponible).

## Capacidades

- Prediccion de la distribucion de probabilidad sobre el siguiente movimiento dado el historial, Elo de ambos jugadores, control de tiempo y relojes.
- Prediccion del tiempo de reflexion del jugador que mueve, discretizado en 63 bins.
- Prediccion del resultado de la partida para el jugador que mueve (probabilidades de victoria, tablas y derrota).
- Muestreo de movimientos condicionado a un Elo objetivo (`model.play(..., elo=1200)`), simulando el estilo de un jugador de esa fuerza.
- Procesamiento de partidas en formato PGN (con comentarios `[%clk]`) o como lista de movimientos UCI/SAN.
- Reutilizacion de la cache key-value entre llamadas que extienden la misma partida, con coste de un token nuevo por llamada.
- Modo `calibrated` para el bot de Lichess: busca y luego muestrea para jugar cerca de la fuerza de humanos del rating, con reglas de calibracion por control de tiempo y reglas de comportamiento (tiempos, abandono y tablas) en `behaviour.json`.
- Routing configurable de expertos (`active_experts=8` de 16) para acelerar la inferencia a costa de una ligera perdida de precision.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision ni tool calling; el modelo es de extraccion de caracteristicas especifico de ajedrez.

## Casos de uso

- Prediccion de movimientos humanos en analisis de partidas: dado un PGN con Elo y control de tiempo, `model.predict` devuelve los movimientos mas probables (UCI) para el jugador que mueve, util para estudiar decisiones humanas frente a las de un motor.
- Bot de Lichess con fuerza calibrada: el paquete `allie` incluye `allie-bot`, que juega como cuenta BOT muestreando movimientos al rating del oponente o a uno fijado, espera tiempos de reflexion humanos y gestiona desafios, tablas, abandono y reconexiones.
- Simulacion de jugadores por Elo: `model.play(..., elo=N)` genera movimientos muestreados como los de un jugador de rating N, util para generar datasets sinteticos de partidas o para entrenar y evaluar otros sistemas.
- Prediccion de tiempos de reflexion y gestion de reloj: el modelo estima el tiempo de pensamiento esperado por movimiento, lo que permite modelar el consumo de reloj en partidas rapidas o clasicas (por ejemplo, control `180+2`).
- Estimacion de resultado de partida en tiempo real: `model.analyze` devuelve probabilidades de victoria, tablas y derrota para el jugador que mueve, aplicable a paneles de analisis o a la deteccion de momentos criticos.
- Evaluacion de motores y entrenadores: comparar las probabilidades del modelo con las jugadas elegidas por un jugador real permite medir desviaciones respecto al comportamiento esperado para su Elo y control de tiempo.
- Investigacion sobre comportamiento humano en ajedrez: el modelo sirve como banco de pruebas para estudiar sesgos, tiempos de decision y errores por banda de rating, con datos de Lichess de 2017 a 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de eficiencia de inferencia:

| Dispositivo | Pesos | ms por movimiento | Memoria |
|---|---|---:|---:|
| CPU, 12 hilos (AMD EPYC 7763) | int8 (por defecto en CPU) | 14.3 | 9.8 GB |
| CPU, 12 hilos (AMD EPYC 7763) | BF16 | 25.4 | 18.3 GB |
| CPU, 12 hilos, 16 partidas en un paso | int8 | 80.2 por paso | 9.8 GB |

Segun la model card, int8 en CPU es aproximadamente 1.8 veces mas rapido que BF16 para una partida, y el motor Rust (`allie-fast`) es unas tres veces mas rapido que el codigo PyTorch plano cuando esta instalado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 9.8 GB con pesos int8 (por defecto en CPU) y 18.3 GB con BF16.
- GPU: la model card menciona ejecucion en GPU con CUDA graphs reproducidas (`device="cuda"`, valor por defecto si hay GPU visible), pero no especifica modelos de GPU concretos. El entrenamiento se realizo sobre 8 NVIDIA L40S.
- CPU: funciona en CPU con 12 hilos (medido sobre AMD EPYC 7763); no se indica si cabe en GPU de consumo, aunque 9.8 GB en int8 y 18.3 GB en BF16 son tamanos compatibles con GPU de consumo de 12-24 GB, dato no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `transformers` con `trust_remote_code=True`, paquete `allie` (CLI `allie-predict` y bot `allie-bot`), motor Rust `allie-fast` (Linux x86-64) y backend PyTorch de referencia (`backend="torch"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14.3 ms por movimiento en CPU con int8 y 12 hilos; 25.4 ms con BF16; 80.2 ms por paso con 16 partidas en un paso (int8). Con la cache key-value reutilizada, seguir una partida movimiento a movimiento cuesta un token nuevo por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Allie 2.1 | 9.19B totales / 1.23B activos | No disponible | Menor entropia cruzada que Allie 2.0 en todos los controles de tiempo y bandas de Elo probadas | MIT | Hugging Face (`yimingzhang/allie-2.1`) |
| Allie 2.2 | No disponible (la model card indica que es mas pequeno) | No disponible | "Predice mejor" que 2.1 segun la model card | No disponible | Hugging Face (`yimingzhang/allie-2.2`) |
| Allie 2.0 | No disponible | No disponible | 1.39 GFLOPs por movimiento; referencia base de 2.1 | No disponible | Hugging Face (`yimingzhang/allie-2.0`) |
| Allie (original) | No disponible | No disponible | Paper arXiv:2410.03893 | No disponible | Codigo en GitHub (`ippolito-cmu/allie`) |

## Limitaciones y advertencias

- La model card advierte de que la investigacion, el codigo y la ficha fueron producidos por agentes de IA (Claude Code y OpenAI Codex) bajo direccion de Yiming Zhang; conviene revisar el codigo antes de usarlo en produccion.
- Allie 2.1 no es la version actual: la model card recomienda Allie 2.2, mas pequeno y con mejores predicciones. La rama principal del paquete `allie` solo ejecuta 2.2, por lo que para usar 2.1 hay que fijar el commit 53e4de8f.
- El modelo esta especializado exclusivamente en ajedrez; no es un modelo de lenguaje general y no se documentan capacidades de generacion de texto, codigo, matematicas, vision ni tool calling.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni limitaciones de idioma; el dominio esta restringido a notacion de ajedrez (PGN, UCI, SAN).
- La longitud de contexto no esta documentada; la entrada es un header de 11 tokens mas un token por movimiento, sin ventana maxima especificada.
- Sin relojes (`clocks=[...]`), el modelo trata el reloj como desconocido, igual que en sus partidas de entrenamiento sin reloj, lo que puede degradar las predicciones de tiempo de reflexion.
- El uso de `active_experts=8` acelera la inferencia pero reduce ligeramente la precision.
- El motor Rust `allie-fast` solo esta disponible en Linux x86-64 con Rust instalado; sin el, el backend PyTorch es unas tres veces mas lento.
- La licencia MIT permite uso comercial, pero el modelo depende de datos de Lichess y de partidas de motor y presenciales cuya licencia no se detalla en la informacion disponible.
- Las predicciones de resultado y de movimiento son probabilisticas y no deben interpretarse como juicio definitivo sobre una partida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yimingzhang/allie-2.1
- Allie 2.2: https://huggingface.co/yimingzhang/allie-2.2
- Allie 2.0: https://huggingface.co/yimingzhang/allie-2.0
- Paper original de Allie: https://arxiv.org/abs/2410.03893
- Codigo original de Allie: https://github.com/ippolito-cmu/allie
- Paquete `allie` en el commit que ejecuta 2.1: https://github.com/y0mingzhang/allie/tree/53e4de8f
- Paquete `allie` en el commit de Allie 2.0: https://github.com/y0mingzhang/allie/tree/cad41559
- Bot en Lichess: https://lichess.org/@/AllieTheChessBot
- Rust (requisito para `allie-fast`): https://rustup.rs
- Paper adicional referenciado en los tags (arXiv:2605.19091): https://arxiv.org/abs/2605.19091
