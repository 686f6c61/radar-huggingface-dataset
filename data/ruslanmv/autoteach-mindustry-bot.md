# ruslanmv/autoteach-mindustry-bot

## Resumen

AutoTeach · Mindustry es un bot ejecutable para el juego de estrategia Mindustry, desarrollado por Ruslan Magana Vsevolodovna (ruslanmv). No es una red neuronal entrenada, sino un bot programado a mano basado en reglas y busqueda que controla una unica unidad constructora, replicando el comportamiento de un jugador novato: mina cobre, coloca cintas transportadoras, construye torretas y lleva municion a las que estan vacias.

El modelo se publica como parte del proyecto AutoTeach y de la infraestructura BOT-MMORPG-AI, orientada a construir bots capaces de jugar de forma autonoma en entornos de videojuego. En la evaluacion final sobre 10 partidas en 5 mapas nuevos, el bot alcanzo una media de ola 15,8 frente a 5,7 de un oponente aleatorio y 3,6 de un oponente inactivo, y supero a ambos en 10 de 10 mapas. La relevancia actual es metodologica: documenta un protocolo reproducible de evaluacion de agentes en juegos con datos abiertos, aunque el propio autor lo etiqueta como mundo de pruebas y no como modelo recomendado.

El repositorio de Hugging Face no contiene pesos de red neuronal ni artefactos de inferencia clasicos; incluye el codigo congelado del bot, manifiestos de partidas y evidencias en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda (no es una red neuronal entrenada) |
| Parametros totales | no disponible (no aplica; no hay pesos de red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el paquete distribuido es `bot.zip` (codigo Python/Java ejecutable) con manifiesto `play_manifest.json` y trazas `final-test/*.jsonl` |

## Arquitectura y entrenamiento

El bot no emplea una arquitectura de transformer, MoE ni SSM. Segun la model card, es un bot escrito a mano con reglas y busqueda, que se ejecuta como script en la consola del servidor oficial de Mindustry (servidor v160.9, Java 21). Controla una unica unidad constructora de bajo nivel y actua sobre el estado del juego leido desde los datos internos del servidor, no desde la imagen renderizada.

No hay datos de entrenamiento, tokens procesados, ajuste por RLHF/DPO ni innovaciones de decodificacion especulativa. El protocolo de evaluacion se define con reglas fijadas antes del test: 10 partidas en 5 mapas nuevos, una ola cada minuto y un maximo de 20 minutos por partida. El criterio de aprobado exige que el bot alcance una ola posterior que el oponente inactivo y que el aleatorio en al menos 8 de 10 partidas, y que su media de ola sea al menos 1,5 veces la del aleatorio. El resultado declarado es PASS, con media de ola 15,8 frente a 5,7 y 3,6. El codigo congelado tiene sha256 `6db08fc43907b85e1f4fcde30a91cbec03eff227c81ed7e05db7c01bb0caad79`.

## Capacidades

- Juego autonomo en Mindustry con una unidad constructora: extraccion de cobre, colocacion de cintas, construccion de torretas y transporte de municion a torretas vacias.
- Toma de decisiones basada en reglas y busqueda sobre el estado del juego leido de los datos del servidor.
- Ejecucion desatendida en partidas de prueba con oleadas periodicas (una ola por minuto, hasta 20 minutos).
- Reproducibilidad: paquete de juego (`play_manifest.json`) y trazas por partida (`final-test/*.jsonl`).
- Capacidad de reejecucion del test con el script `devtools/mindustry/final.sh` sobre servidor Mindustry v160.9 y Java 21.
- Sin capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues: no disponibles en este modelo.

## Casos de uso

- Evaluacion de agentes de juego en entorno abierto: el bot sirve como linea base reproducible frente a oponentes aleatorios e inactivos, con reglas de test fijadas antes de ejecutar las partidas.
- Investigacion en bots de estrategia basados en reglas: el codigo congelado y las trazas permiten estudiar heuristicas de extraccion, construccion y logistica en Mindustry.
- Docencia sobre protocolos de evaluacion: el paquete de juego y el script de test ilustran como definir criterios de aprobado verificables y ejecutables.
- Punto de partida para hibridos reglas-aprendizaje: el bot puede actuar como oponente o politica base al comparar un agente entrenado con refuerzo sobre el mismo entorno.
- Validacion de infraestructura de servidor de juego: comprobar el funcionamiento de la consola de script del servidor oficial v160.9 y del entorno Java 21 en pipelines de CI de investigacion.
- Generacion de evidencias para publicacion: el formato de manifiesto y de trazas por partida facilita anexar resultados y video demostrativo a informes tecnicos.

## Benchmarks y rendimiento

| Regla | Media de ola alcanzada | Mapas en los que el bot fue mejor |
|---|---|---|
| miner (el bot) | 15,8 | — |
| random | 5,7 | 10 / 10 |
| idle | 3,6 | 10 / 10 |

Veredicto declarado: PASS, segun el criterio fijado antes del test (10 partidas en 5 mapas nuevos, una ola cada minuto, 20 minutos como maximo; el bot debe superar a idle y a random en al menos 8 de 10 partidas y obtener una media de ola al menos 1,5 veces la de random). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: no aplica; no hay pesos de red neuronal y el bot se ejecuta como script sobre el servidor del juego.
- Requisitos de ejecucion: el servidor libre Mindustry v160.9 y Java 21 (segun la model card).
- Tamano del repositorio en Hugging Face: 0,0 GB.
- Cabe en cualquier maquina capaz de ejecutar el servidor de Mindustry; no se proporcionan requisitos de VRAM.
- Opciones de despliegue: ejecucion del servidor Mindustry con el script del bot en su consola, mas el script `devtools/mindustry/final.sh` para repetir el test. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- GPU recomendadas: no disponibles (no se requiere GPU).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| miner (aurlanmv/autoteach-mindustry-bot) | Bot de reglas y busqueda | No aplica | no disponible | Media de ola 15,8; 2/10 victorias | Apache-2.0 | Hugging Face y GitHub (BOT-MMORPG-AI) |
| Oponente random del test | Politica aleatoria de referencia | No aplica | no disponible | Media de ola 5,7; 0/10 victorias | No aplica (linea base del test) | Dentro del protocolo de evaluacion |
| Oponente idle del test | Politica inactiva de referencia | No aplica | no disponible | Media de ola 3,6; 0/10 victorias | No aplica (linea base del test) | Dentro del protocolo de evaluacion |

No se proporcionan modelos comparables adicionales en la informacion disponible.

## Limitaciones y advertencias

- El autor lo califica explicitamente como mundo de pruebas y no como modelo recomendado.
- El bot sostuvo los 20 minutos completos en uno de los cinco mapas; en los otros cuatro su nucleo cayo.
- Solo utiliza cobre y la torreta mas pequena, lo que limita su techo de rendimiento.
- Lee los datos del juego, no la imagen: no es un agente visual y no puede generalizar a partir de la representacion grafica.
- El oponente aleatorio es una linea base debil; el resultado PASS no implica rendimiento competitivo frente a jugadores humanos o bots mas avanzados.
- Dependencia de una version concreta del servidor (Mindustry v160.9) y de Java 21, lo que puede romper la reproducibilidad con versiones distintas.
- Idiomas soportados no disponibles; el repositorio no incluye capacidades de lenguaje natural.
- Licencia Apache-2.0 para el codigo del bot; el juego Mindustry es GPL-3.0 y no se distribuye en el repositorio, por lo que debe obtenerse de su pagina oficial respetando su propia licencia.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-mindustry-bot
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Web del autor: https://ruslanmv.com
- Pagina oficial de Mindustry: https://mindustrygame.github.io/
