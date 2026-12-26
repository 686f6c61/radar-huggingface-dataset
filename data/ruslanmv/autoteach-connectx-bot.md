# ruslanmv/autoteach-connectx-bot

## Resumen

`ruslanmv/autoteach-connectx-bot` es un bot para el juego ConnectX (la variante de Connect Four de Kaggle) publicado en Hugging Face por el autor ruslanmv, vinculado al proyecto BOT-MMORPG-AI. No se trata de una red neuronal entrenada, sino de un bot escrito a mano basado en reglas y busqueda: segun la model card, es un "hand-written bot" que aplica busqueda alpha-beta y no un modelo con pesos.

El bot resuelve el problema de jugar ConnectX de forma competitiva dentro de un presupuesto de tiempo muy corto: explora tanta profundidad como puede en 0,8 segundos, siempre aprovecha una victoria inmediata y bloquea lineas de cuatro. Es relevante como ejemplo reproducible de un bot "runnable" para el ecosistema `kaggle-environments`, con pruebas finales documentadas y evidencia de partidas.

El repositorio no contiene un modelo de lenguaje ni artefactos de pesos clasicos: el tamano publicado del repo es de 0,0 GB y no se declara pipeline, tamano de parametros ni contexto. La entrega consiste en codigo empaquetado (`bot.zip`), manifiestos de partidas y un video de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda alpha-beta (no es una red neuronal entrenada) |
| Parametros totales | no disponible (no aplica: bot sin pesos neurales publicados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el "contexto" es el estado del tablero) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el artefacto publicado es codigo en `bot.zip` (sha256 `0d8d30eed1fa4f1c373d1519078275fd0c58aa281dd02fb79d21b7d93aaec097`) |

## Arquitectura y entrenamiento

La model card indica explicitamente que se trata de un bot escrito a mano ("hand-written bot (rules and search), not a trained network"), por lo que no hay entrenamiento con datos, fases de preentrenamiento, RLHF ni DPO. La mecanica de decision combina reglas del juego y una busqueda alpha-beta que agota el presupuesto de 0,8 segundos de calculo por jugada, explorando tanta profundidad como permite ese tiempo.

No se declara arquitectura neuronal, numero de tokens de entrenamiento, composicion de dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El marco de ejecucion es `kaggle-environments==1.33.3`, con el juego ConnectX obtenido de su pagina oficial y no incluido en el repositorio.

## Capacidades

- Jugar partidas completas de ConnectX de forma autonoma dentro del entorno de Kaggle.
- Busqueda alpha-beta con presupuesto de 0,8 segundos por jugada.
- Aprovechar victorias inmediatas cuando estan disponibles.
- Bloquear lineas de cuatro en raya del oponente.
- Competir contra bots integrados de Kaggle: negamax y random.
- Reproducibilidad de pruebas mediante semillas y cambios de lado en las partidas.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Evaluacion de bots en el entorno de Kaggle: el bot ofrece un punto de referencia reproducible con `kaggle-environments==1.33.3`, util para comprobar resultados frente a negamax y random con semillas fijas.
- Linea base para agentes entrenados: puede servir como oponente de referencia al entrenar modelos de refuerzo o redes neuronales para ConnectX, ya que juega con reglas deterministas y presupuesto fijo.
- Pruebas de integracion de entornos: ejecutar `duel.py` con semillas 3001-3050 y salida a JSONL permite verificar pipelines de evaluacion y el formato `play-package.v1`.
- Docencia y tutoriales de busqueda adversarial: el codigo en `bot.zip` permite explicar alpha-beta y poda en un juego resoluble con profundidades finitas.
- Experimentos de presupuesto de computo: ajustar o medir el limite de 0,8 segundos ayuda a estudiar el compromiso entre profundidad de busqueda y fuerza de juego.
- Reproduccion de evidencia: `play_manifest.json`, `final-test/*.jsonl` y `evidence.mp4` permiten auditar resultados de partidas sin depender de un servicio externo.

## Benchmarks y rendimiento

| Oponente | Partidas ganadas | Requisito de la prueba | Resultado |
|---|---|---|---|
| negamax | 99 / 100 | >= 80% | PASS |
| random | 100 / 100 | >= 95% | PASS |

Segun la model card, la prueba final se ejecuto una vez sobre partidas nuevas, con semillas 3001-3050 y cambio de lados, y la regla de aceptacion se fijo antes del test. El propio autor advierte de un limite honesto: los oponentes son bots sencillos integrados en Kaggle, no jugadores fuertes.

## Requisitos de hardware

- No es un modelo neural: no requiere VRAM ni GPU para inferencia.
- Ejecutable en CPU; el coste esta dominado por el presupuesto de 0,8 segundos de busqueda por jugada.
- Dependencia principal: `pip install kaggle-environments==1.33.3`.
- Ejecucion mediante el script de duelo del proyecto, por ejemplo `python devtools/connectx/duel.py --a searcher --b negamax --seeds 3001-3050 --out final-negamax.jsonl`.
- No se publican medidas de latencia ni throughput; la unica cota conocida es el presupuesto de 0,8 segundos por decision.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplicables a este artefacto.

## Comparativa con modelos similares

| Aspecto | autoteach-connectx-bot | Negamax de Kaggle | Random de Kaggle |
|---|---|---|---|
| Tipo | Bot con reglas y busqueda alpha-beta | Bot integrado de Kaggle | Bot integrado de Kaggle |
| Parametros | no aplicable | no aplicable | no aplicable |
| Contexto | no disponible (estado de tablero) | no disponible | no disponible |
| Rendimiento vs negamax | 99/100 | referencia | no disponible |
| Rendimiento vs random | 100/100 | no disponible | referencia |
| Licencia | Apache-2.0 | Apache-2.0 (kaggle-environments) | Apache-2.0 (kaggle-environments) |
| Disponibilidad | Repositorio en Hugging Face y GitHub BOT-MMORPG-AI | Paquete `kaggle-environments` | Paquete `kaggle-environments` |

## Limitaciones y advertencias

- No es una red neuronal entrenada: la model card lo aclara de forma explicita, asi que no debe citarse como modelo de aprendizaje automatico.
- Los resultados (99/100 y 100/100) proceden de una unica ejecucion de prueba y frente a bots sencillos, no frente a jugadores fuertes; el propio autor lo advierte.
- No se declaran sesgos, idiomas soportados ni pipeline en la ficha de Hugging Face.
- No hay datos de parametros, cuantizacion ni contexto; cualquier uso que asuma un modelo de lenguaje es incorrecto.
- La licencia Apache-2.0 permite uso comercial con atribucion, pero el juego ConnectX no se incluye y debe descargarse de su pagina oficial.
- Para ejecutar la prueba es necesario fijar `kaggle-environments==1.33.3`; cambios de version del entorno pueden alterar la reproducibilidad.
- El rendimiento depende del tiempo de computo disponible: en hardware mas lento la profundidad alcanzada en 0,8 segundos puede ser menor y la fuerza de juego inferior.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-connectx-bot
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Kaggle environments (ConnectX): https://github.com/Kaggle/kaggle-environments
