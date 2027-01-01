# TavernCompass/TavernCompass-BG1-7M

## Resumen

TavernCompass-BG1-7M es una red neuronal transformer pequena (7,2 millones de parametros) desarrollada por TavernCompass que juega la fase de reclutamiento de Hearthstone Battlegrounds. Dado el estado observable por un jugador, puntua cada accion legal y predice la posicion final en la partida. Se entrena mediante aprendizaje por refuerzo (PPO) en un simulador, optimizando unicamente la posicion final, y es la red que alimenta el asistente del overlay de codigo abierto TavernCompass.

El modelo es relevante porque demuestra que un transformer de 7,2 M de parametros, entrenado en una unica GPU de consumo durante 960 rondas, alcanza un rendimiento comparable a la variante de 18 M del mismo autor (indice Top4Bench de 80,5 frente a 81,0 en la version 18M v1.0). Su arquitectura es de 256 dimensiones, 6 capas y 8 cabezas de atencion, con entrada estructurada en hasta 50 entidades (jugador, tablero, mano, taberna, opciones, rivales) mas el texto de cada carta, y salida de 245 acciones con distribucion sobre las ocho posiciones posibles.

La ficha corresponde a la version v1.0, alineada con la version del juego 26.07.47. Se distribuye bajo licencia AGPL-3.0 y el proyecto publica tambien una variante de 18M y un repositorio de ablaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 dimensiones, 6 capas, 8 cabezas) |
| Parametros totales | 7,2 M segun la model card (19.331.490 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta 50 entidades con texto de cartas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`.pt` tras la conversion con `tcai.hub`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 6 capas con anchura de 256 y 8 cabezas de atencion. La entrada se codifica como hasta 50 entidades del estado de juego: el jugador, el tablero, la mano, la taberna, las opciones y los oponentes, junto con el texto de cada carta. La salida consiste en una puntuacion para cada una de las 245 acciones legales y una distribucion de probabilidad sobre las ocho posiciones finales de la partida.

El entrenamiento se realiza mediante aprendizaje por refuerzo con PPO en un simulador del juego, con la posicion final como unica senal de recompensa. La version v1.0 parte de la ablacion `lambda-0.9`, incluye texto de cartas como entrada y se entreno durante 960 rondas en una unica GPU de consumo. Segun el autor, esta duracion de entrenamiento es la misma empleada por TavernCompass-BG1-18M v1.0, pero con un 40 % de los parametros, y obtiene un rendimiento equivalente. El proyecto tambien publica un repositorio de ablaciones (`TavernCompass-BG1-Ablations`) y una variante mayor de 18 M.

## Capacidades

- Evaluacion de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntua las 245 acciones legales del estado observable.
- Prediccion de posicion final: distribucion de probabilidad sobre los ocho puestos posibles.
- Procesamiento de estado estructurado en hasta 50 entidades con texto de cartas.
- Aprendizaje por refuerzo entrenable posteriormente con los scripts del proyecto (`tcai.ppo`).
- Soporte bilingue de ficha y documentacion en ingles y chino.
- No soporta generacion de texto abierta, tool calling ni agentes conversacionales: su unica salida es la puntuacion de acciones y la distribucion de posiciones.

## Casos de uso

- Overlay recomendador para jugadores de Battlegrounds: integrado en TavernCompass (https://github.com/lihan3238/TavernCompass), el modelo puntua las acciones legales en tiempo real y sugiere la mejor compra, congelado o refresco de taberna.
- Analisis de partidas y coaching: dado un estado concreto, el modelo permite revisar que accion habria priorizado y comparar la decision humana con la recomendada.
- Benchmarking de agentes en auto-battlers: al ser comparado en Top4Bench frente al bot scripted (Elo 1000) y frente a la accion aleatoria, sirve como referencia reproducible para evaluar politicas alternativas.
- Simulacion y generacion de datos de entrenamiento: el modelo puede actuar como oponente o politica base en el simulador para entrenar variantes propias con `tcai.ppo`.
- Investigacion en RL con entradas estructuradas y texto: un transformer de 7,2 M con entrada de entidades y cartas constituye un caso de estudio compacto para probar tecnicas de PPO, ablaciones o transferencia entre parches del juego.
- Automatizacion de pruebas del simulador: al disponer de una politica fuerte en un checkpoint pequeno (repositorio de 0,1 GB), se puede ejecutar en CI o en local para validar reglas y cambios de simulador.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados en el Hub, `verified: false`). La metrica es la posicion media entre ocho (1 a 8, menor es mejor) en la fase de reclutamiento:

| Conjunto de evaluacion | Posicion media |
|---|---:|
| TavernCompass exam: fair | 1,715 |
| TavernCompass exam: hard | 2,723 |
| TavernCompass exam: unseen | 1,525 |
| TavernCompass exam: start | 4,306 |
| TavernCompass exam: guided | 2,847 |
| TavernCompass exam: midway | 2,487 |
| TavernCompass exam: suited | 4,617 |

Ademas, la model card publica resultados en Top4Bench (indice de 0 a 100, donde 100 equivale a primer puesto en todas las partidas; Elo referido al bot scripted en 1000):

| Jugador | Indice | Elo | Standard | Elite | Strangers | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BG1-18M v1.1 | 83,0 | 1732 | 91,7 | 77,8 | 94,6 | 53,9 | 89,8 | 90,9 | 81,9 |
| BG2-7M preview (en entrenamiento) | 82,9 | 1716 | 91,7 | 77,8 | 94,4 | 52,6 | 91,7 | 90,4 | 81,8 |
| BG1-18M v1.0 | 81,0 | 1701 | 90,2 | 75,3 | 93,0 | 52,9 | 87,1 | 89,0 | 79,5 |
| **BG1-7M v1.0** | **80,5** | **1696** | 89,9 | 74,2 | 92,9 | 52,9 | 86,4 | 88,2 | 78,6 |
| lambda-0.9 | 77,3 | 1669 | 88,1 | 72,0 | 90,0 | 51,3 | 77,5 | 85,9 | 76,6 |
| mixed-opponents | 75,3 | 1654 | 85,5 | 70,6 | 87,7 | 50,2 | 76,0 | 83,1 | 74,2 |
| Bot scripted del motor | 31,0 | 1000 | 35,4 | 15,3 | 36,7 | 34,3 | 35,4 | 35,4 | 24,5 |
| Cualquier accion legal | 4,7 | no disponible | 1,4 | 0,2 | 1,0 | 27,2 | 1,2 | 1,3 | 0,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,2 M de parametros en safetensors y un repositorio de 0,1 GB, la huella de pesos en precision completa ronda decenas de MB, apta para cualquier GPU de consumo.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en una unica GPU de consumo. A100 u H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, con toda probabilidad en cualquier GPU moderna con al menos unos cientos de MB de VRAM libres; no se especifica un minimo exacto.
- Opciones de despliegue: el proyecto proporciona scripts propios (`tcai.hub`, `tcai.exam`, `tcai.ppo`) bajo el repositorio TavernCompass; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito adicional: el modelo depende del motor del proyecto para construir la entrada, por lo que no se ejecuta de forma aislada sin el codigo de TavernCompass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Top4Bench indice / Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-7M v1.0 | 7,2 M | no disponible | 80,5 / 1696 | AGPL-3.0 | Hugging Face |
| TavernCompass-BG1-18M v1.0 | 18 M (segun nombre) | no disponible | 81,0 / 1701 | AGPL-3.0 | Hugging Face |
| TavernCompass-BG1-18M v1.1 | 18 M (segun nombre) | no disponible | 83,0 / 1732 | AGPL-3.0 | Hugging Face |
| Bot scripted del motor | no disponible | no disponible | 31,0 / 1000 | proyecto TavernCompass | Repositorio del proyecto |

## Limitaciones y advertencias

- Alcance limitado: solo cubre la fase de reclutamiento de Hearthstone Battlegrounds en la version del juego 26.07.47; cambios de parche pueden degradar el rendimiento (la columna "New patch" de Top4Bench muestra 86,4 para esta variante).
- Dependencia del motor: la entrada debe construirse con el codigo de TavernCompass; no es un modelo de proposito general ni admite uso independiente.
- Rendimiento inferior en pistas dificiles: el puesto medio empeora en "start" (4,306) y "suited" (4,617), lo que indica que esos contextos siguen siendo debiles.
- Riesgo de sobreajuste al simulador: no hay informacion sobre sesgos ni sobre comportamiento en partidas reales fuera del simulador.
- Resultados no verificados: los valores del model-index estan marcados como `verified: false`, por lo que conviene tratarlos como declaraciones del autor.
- Licencia AGPL-3.0: impone obligaciones copyleft que condicionan la distribucion de derivados y su uso en servicios en red; hay que revisarla antes de uso comercial.
- Idiomas de la documentacion: ingles y chino; no se documenta soporte en castellano.
- No se han publicado datos de cuantizacion, huella de VRAM minima ni latencias, por lo que deben medirse en el entorno de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Variante de 18M: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- Ablaciones: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- Leaderboard Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
- Repositorio del proyecto: https://github.com/lihan3238/TavernCompass
