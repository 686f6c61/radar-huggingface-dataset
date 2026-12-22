# Phundir/snakebrain-v5-universal

## Resumen

SnakeBrain V5 Universal es un agente de refuerzo (reinforcement learning) entrenado con PPO para jugar al juego de la serpiente (Snake) sobre tableros de tamaño arbitrario. Lo desarrolla el usuario Phundir y se publica en Hugging Face bajo licencia MIT con el identificador `Phundir/snakebrain-v5-universal`. A diferencia de aproximaciones basadas en busqueda o heuristicas, todas las decisiones en inferencia provienen directamente de una red neuronal, sin BFS ni ciclos hamiltonianos.

El modelo emplea una arquitectura `resnet_ac_v2` (actor-critico con bloques residuales) de aproximadamente 2,38 millones de parametros y un codificador `board_v2` disenado para generalizar a rejillas rectangulares y cuadradas de cualquier tamano a partir de 5x5, con o sin mecanica de hambre y con longitudes iniciales aleatorias de 1 a 5. Se distribuye en un formato propio `.snk` que empaqueta pesos, manifiesto y metadatos de entrenamiento en un unico archivo portable.

Su relevancia radica en que demuestra generalizacion fuera de distribucion (OOD) a tableros de 28x28 y 30x20 con una tasa de exito del 100% en modo greedy, algo poco frecuente en agentes de RL para juegos con espacio de estados variable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico con bloques residuales (`resnet_ac_v2`) y codificador `board_v2` |
| Parametros totales | ~2,38 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en estado del tablero) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.snk` (archivo contenedor propio con pesos, manifiesto y metadatos) |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-critico con backbone residual (`resnet_ac_v2`) y un codificador de tablero (`board_v2`) que procesa el estado del juego de forma independiente del tamano de la rejilla. El entrenamiento se realizo integramente con reinforcement learning puro: PPO como algoritmo principal, GAE para estimacion de ventajas, replay de fallos con hard negatives y un pulido de politica anclado por divergencia KL. No se emplean heuristicas de busqueda ni componentes supervisados en ninguna fase.

El modelo se evalua en dos variantes: `snakebrain-v5-universal.snk` (campeon global) y `snakebrain-v5-streak200.snk` (validada con 200 victorias consecutivas sobre rejillas aleatorias de 5 a 24). El entrenamiento cubre tableros con y sin hambre y con longitud inicial aleatoria entre 1 y 5, lo que explica su capacidad de generalizacion a configuraciones no vistas durante el entrenamiento.

## Capacidades

- Control de politica en el juego Snake sobre rejillas rectangulares y cuadradas arbitrarias de 5x5 en adelante.
- Generalizacion fuera de distribucion a tableros mayores que los de entrenamiento (28x28 y 30x20).
- Soporte de mecanica de hambre (starvation) y modo sin hambre con inicio aleatorio.
- Politica estocastica con control de temperatura (`T=0.0` greedy, `T=0.15` exploracion ligera).
- Inferencia completamente neuronal, sin busqueda, BFS ni ciclos hamiltonianos.
- API de sesion con `init(width, height)` y `act(state, greedy, temperature)`.
- Ejecucion en CPU con latencias de milisegundos.
- No dispone de capacidades de lenguaje, vision, audio ni tool calling.

## Casos de uso

- Evaluacion de algoritmos de RL: el modelo sirve como agente de referencia para comparar nuevas tecnicas de PPO, GAE o replay de fallos sobre un entorno con espacio de estados variable.
- Investigacion en generalizacion OOD: permite estudiar como una red de 2,38M de parametros transfiere politica a rejillas de 28x28 y 30x20 sin reentrenamiento.
- Benchmarking de inferencia en CPU: con latencias de 2,02 ms en 10x9 y 3,79 ms en 30x20, es util para medir coste de inferencia en entornos sin GPU.
- Ensenanza de reinforcement learning: el formato `.snk` autocontenido y la API minima facilitan demostraciones practicas en cursos y talleres.
- Desarrollo de entornos de juego personalizados: el codificador `board_v2` permite integrar el agente en simuladores propios de Snake con distintas reglas de hambre y longitudes iniciales.
- Comparacion de politicas greedy frente a estocasticas: las dos variantes publicadas permiten analizar el compromiso entre consistencia (streak200) y tasa de exito global (universal).

## Benchmarks y rendimiento

Evaluacion sobre 1.400 partidas por modo (100 episodios x 14 tamanos de rejilla de 5x5 a 24x24):

| Modelo | Modo | T=0.0 | T=0.15 |
|---|---|---|---|
| `snakebrain-v5-universal.snk` | Standard (con hambre) | 96,71% | 97,14% |
| `snakebrain-v5-universal.snk` | Universal API (`--no-starve --random-start`) | 97,43% | 97,57% |
| `snakebrain-v5-universal.snk` | OOD 28x28 y 30x20 (20 eps/tamano) | 100,00% | 95,00% |
| `snakebrain-v5-streak200.snk` | Standard (con hambre) | 96,79% | 97,14% |
| `snakebrain-v5-streak200.snk` | Universal API (`--no-starve --random-start`) | 97,50% | 97,07% |
| `snakebrain-v5-streak200.snk` | OOD 28x28 y 30x20 (20 eps/tamano) | 92,50% | no disponible |

Validacion adicional de `snakebrain-v5-streak200.snk`: 200/200 victorias consecutivas en rejillas aleatorias de 5 a 24.

Latencia de inferencia en CPU (`snakebrain-v5-universal.snk`):

| Tamano de tablero | Latencia |
|---|---|
| 10x9 | 2,02 ms |
| 17x15 | 2,91 ms |
| 24x21 | 3,38 ms |
| 30x20 | 3,79 ms |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para los ~2,38M de parametros en precision completa; el modelo esta pensado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Despliegue: inferencia directa con PyTorch mediante la API `SnakeBrain.load(...)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: entre 2,02 ms y 3,79 ms por accion en CPU segun el tamano del tablero.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre agentes de RL comparables en la documentacion proporcionada. La comparativa entre las dos variantes publicadas del propio modelo es la siguiente:

| Variante | Parametros | Standard T=0.0 | Universal T=0.0 | OOD T=0.0 | Licencia |
|---|---|---|---|---|---|
| `snakebrain-v5-universal.snk` | ~2,38M | 96,71% | 97,43% | 100,00% | MIT |
| `snakebrain-v5-streak200.snk` | ~2,38M | 96,79% | 97,50% | 92,50% | MIT |

## Limitaciones y advertencias

- Dominio restringido: el modelo solo resuelve el juego Snake; no es un modelo de lenguaje ni tiene capacidades generales.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al ser un agente de RL su comportamiento depende del entorno de entrenamiento.
- Riesgo de fallo en configuraciones no cubiertas: la generalizacion se valida hasta 30x20; no hay evidencia de rendimiento en tableros mas grandes o con reglas distintas.
- Dependencia del codificador `board_v2`: cambiar la representacion del estado o las reglas del juego puede invalidar la politica aprendida.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia ni soporte.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento activo.
- No se publican datos sobre cuantizacion, throughput ni requisitos de memoria detallados.

## Enlaces

- Hugging Face: https://huggingface.co/Phundir/snakebrain-v5-universal
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
