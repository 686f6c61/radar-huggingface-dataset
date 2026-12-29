# TavernCompass/TavernCompass-BG1-7M

## Resumen

TavernCompass-BG1-7M es un transformer compacto de 7,2 millones de parámetros (256 de dimensión, 6 capas y 8 cabezas de atención) entrenado con aprendizaje por refuerzo para jugar la fase de reclutamiento de Hearthstone Battlegrounds. Desarrollado por TavernCompass, el modelo recibe el estado visible de un jugador como hasta 50 entidades (jugador, tablero, mano, taberna, elecciones y rivales) junto con el texto de cada carta, y produce una puntuación para cada una de las 245 acciones legales además de una distribución de probabilidad sobre las ocho posiciones finales posibles.

El modelo resuelve la tarea de decidir la mejor jugada en un auto-battler con información parcial y lo hace con un coste computacional mínimo, lo que permite ejecutarlo en una sola GPU de consumo. Es relevante porque demuestra que un entrenamiento PPO con valor distribucional sobre las posiciones finales puede alcanzar el rendimiento de un modelo de 18M (TavernCompass-BG1-18M v1.0) con apenas dos quintas partes del tamaño, y porque forma parte de TavernCompass, una superposición de código abierto que da consejo en tiempo real a jugadores humanos. La versión documentada es v1.0, entrenada durante 960 rondas y ajustada a la versión 26.07.47 del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de dimensión, 6 capas, 8 cabezas de atención) |
| Parametros totales | 7,2M según la model card (19.331.490 según los metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible; la entrada se presenta como hasta 50 entidades (estado de juego) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y chino (texto de cartas del juego) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y PyTorch (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

La red es un transformer pequeño que codifica el estado de juego como un conjunto de hasta 50 entidades y el texto asociado a cada carta, y emite dos cabezas: una puntuación sobre 245 acciones válidas y una distribución sobre las ocho posiciones finales (de la primera a la octava). El entrenamiento se realizó con PPO y un valor distribucional sobre esas ocho posiciones, con el optimizador Muon para las capas ocultas y 524.288 decisiones por ronda durante 960 rondas en la versión v1.0. Todos los hiperparámetros están en `config.json` y cada ronda se registra en `training_log.jsonl`.

El modelo se entrenó íntegramente en un simulador, optimizando únicamente la posición final, sobre una sola GPU de consumo. La composición de oponentes es mixta: la mitad de los asientos juega contra el propio modelo y sus versiones anteriores y la otra mitad entre siete asientos que replican los tableros de jugadores reales, ajustando la dificultad a la fuerza que se encuentra en partidas reales. El motor está validado contra partidas reales y la versión v1.0 se entrenó con texto de cartas y partiendo de los pesos del ablation `lambda-0.9`.

## Capacidades

- Puntuación de acciones legales: asigna un valor a cada una de las 245 acciones disponibles en la fase de reclutamiento.
- Predicción de posición final: genera una distribución sobre las ocho posiciones del lobby.
- Procesamiento de texto de cartas: incluye el texto de cada carta como parte de la entrada, en inglés y en chino.
- Razón de competición (*comp*): es capaz de recibir una composición objetivo al inicio o a mitad de partida (exámenes `guided`, `midway` y `suited`).
- Toma de control en mitad de partida: puede asumir la partida de un jugador real entre los turnos 5 y 10 (examen `start`).
- Juego en modo adulto de dificultad: mantiene rendimiento frente a oponentes más fuertes que los habituales (examen `hard`), aunque con peor posición media.
- Soporte de tool calling y agentes: no disponible; el modelo está especializado en un único juego y no es un modelo de lenguaje conversacional.
- Capacidades de visión, audio o razonamiento general: no disponibles.

## Casos de uso

- Asistente en tiempo real para jugadores humanos: integrado en la superposición TavernCompass, el modelo puntúa las acciones legales del turno y muestra al jugador la mejor opción, con la ventaja de caber en cualquier GPU de consumo.
- Asesor ante tableros de jugadores reales: el examen `fair` (posición media 1,72 sobre 8 lobbys simulados con tableros reales) lo hace adecuado para recomendaciones en partidas del nivel habitual de la cola.
- Ajuste de estrategia según composición objetivo: los exámenes `guided` y `midway` permiten usarlo cuando el jugador quiere forzar un arquetipo concreto y necesita que el modelo optimice dentro de ese plan.
- Toma de control de una partida a mitad de curso: con el examen `start` (turnos 5 a 10) puede dar consejo al jugador cuando la partida ya está avanzada y la trayectoria es más estrecha.
- Análisis de tableros no vistos: el examen `unseen`, con tableros excluidos del entrenamiento, alcanza una posición media de 1,52, lo que sugiere capacidad de generalización frente a composiciones desconocidas.
- Entrenamiento incremental por RL: el repositorio permite continuar el entrenamiento de PPO con `--init runs/start.pt --ref runs/start.pt`, útil para investigación sobre RL y potencia dominada.
- Evaluación de agentes rivales: también sirve como oponente de referencia en simulaciones para medir otros bots de auto-battler, dado su tamaño reducido y su coste de inferencia bajo.
- Comparación entre versiones de políticas: los modelos de esta serie (7M, 18M y ablations) permiten estudiar el efecto del tamaño y de las opciones de ancho y profundidad en la misma tarea.

## Benchmarks y rendimiento

Los resultados proceden del bloque `model-index` de la model card y son referencia media de un asiento sobre ocho en 8192 lobbys simulados por examen (error estándar entre 0,01 y 0,02). Las cifras no están verificadas (`verified: false`) y las publica el propio autor.

| Examen | Qué evalúa | Posición media (1-8, menor es mejor) |
|---|---|---|
| `fair` | Oponentes tan fuertes como los que se encuentran las personas | 1,715 |
| `hard` | Oponentes más fuertes que los habituales | 2,723 |
| `unseen` | Como `fair`, con tableros excluidos del entrenamiento | 1,525 |
| `start` | Asumir la partida real en el turno 5 a 10 | 4,306 |
| `guided` | Composición indicada al inicio | 2,847 |
| `midway` | Composición indicada en el turno 4 a 9 | 2,487 |
| `suited` | Como `start`, indicando la composición más cercana al tablero | 4,617 |

La model card detalla también por frecuencia de primer puesto (57% en `fair`, 67% en `unseen`, 9% en `start` y 5% en `suited`), aunque estos porcentajes no aparecen en el bloque `model-index`. La mejora que obtiene una persona siguiendo los consejos no había sido medida al publicarse la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,2M parámetros de pesos en fp32, alrededor de 30 MB; en fp16, alrededor de 15 MB. Con los metadatos de 19,3M parámetros declarados por el Hub, multiplicar por 3 aproximadamente. A esto se suman las activaciones de las 50 entidades y el texto de cada carta, que no se detallan.
- GPU recomendadas: el modelo se entrenó en una sola GPU de consumo y no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo: sí, con el tamaño indicado. No se especifica cuáles.
- Opciones de despliegue: el proyecto TavernCompass proporciona el pipeline propio (`tcai.hub`, `tcai.exam`, `tcai.ppo`). No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: no se publican en la información disponible.
- Requisitos del entorno: Python con `safetensors`/PyTorch, el repositorio TavernCompass y la carpeta de compilación ARENA en `PYTHONPATH`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrenamiento | Posición en `fair` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-7M v1.0 | 7,2M | PPO con valor distribucional, 960 rondas | 1,715 | Apache-2.0 | Hugging Face |
| TavernCompass-BG1-18M v1.0 | 18M (indicado en la model card) | Mismo método y misma duración en rondas | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| TavernCompass-BG1-Ablations | No disponible | Ablations del proyecto (incluye `lambda-0.9`) | No disponible | Apache-2.0 | Hugging Face |

La model card indica que BG1-7M v1.0 es tan fuerte como BG1-18M v1.0 con dos quintas partes del tamaño, aunque no presenta cifras comparativas propias en este documento. No se conocen bots de dominio público comparables con datos de rendimiento en esta misma compilación.

## Limitaciones y advertencias

- Los resultados son autoinformados por el autor y marcados como no verificados en el `model-index`.
- Solo cubre la fase de reclutamiento; el combate y las fases de emparejamiento no están en la tarea descrita.
- En partidas tomadas a mitad de curso (`start` y `suited`) la posición media empeora claramente (4,31 y 4,62 frente a 1,72 en `fair`) porque la inicialización de tableros de jugadores reales es más difícil que el arranque simulado.
- El aviso de que la ganancia de un humano al seguir los consejos no ha sido medida implica que no se garantiza una mejora en partidas reales.
- La entrada depende de un formato de estado generado por el motor de TavernCompass; no es un modelo de propósito general y no se puede usar directamente con texto libre o con otros juegos.
- El modelo está ligado a la versión 26.07.47 del juego; cambios en cartas o mecánicas pueden degradar su rendimiento.
- Licencia Apache-2.0: uso comercial permitido con las condiciones de la licencia; no obstante, la marca Hearthstone/Battlegrounds pertenece a Blizzard y el uso de la superposición podría estar sujeto a las condiciones del juego. No hay indicaciones sobre esto en la ficha.
- No se reportan sesgos lingüísticos ni de género; el modelo solo maneja inglés y chino en el texto de cartas y no genera texto.
- El desajuste entre los 7,2M de parámetros de la model card y los 19,331,490 de los metadatos del Hub conviene tenerlo en cuenta al dimensionar los recursos; el tamaño del repositorio, 0,1 GB, es coherente con el modelo pequeño.

## Enlaces

- [Hugging Face: TavernCompass-BG1-7M](https://huggingface.co/TavernCompass/TavernCompass-BG1-7M)
- [README en chino de la model card](https://huggingface.co/TavernCompass/TavernCompass-BG1-7M/blob/main/README_zh.md)
- [Modelo hermano TavernCompass-BG1-18M](https://huggingface.co/TavernCompass/TavernCompass-BG1-18M)
- [Repositorio de ablations, incluido `lambda-0.9`](https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations/tree/main/lambda-0.9)
- [Código del proyecto TavernCompass en GitHub](https://github.com/lihan3238/TavernCompass)
