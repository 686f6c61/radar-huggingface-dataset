# ruslanmv/autoteach-battlesnake-bot

## Resumen

`ruslanmv/autoteach-battlesnake-bot` es un bot jugable para Battlesnake, el juego competitivo de serpientes desarrollado por la comunidad Battlesnake. Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI, una iniciativa de "AutoTeach" orientada a generar agentes de juego reproducibles y evaluables.

No es una red neuronal entrenada ni un modelo de lenguaje: se trata de un bot escrito a mano que combina reglas y busqueda (flood fill para calcular espacio libre, evitacion de choques frontales contra serpientes mas largas y recogida de comida cuando es seguro). El repositorio de Hugging Face pesa 0,0 GB y contiene el codigo congelado del bot (`bot.zip`), un manifiesto de reproduccion (`play_manifest.json`), los registros de las partidas de test final (`final-test/*.jsonl`) y un video de evidencia (`evidence.mp4`).

Su relevancia es metodologica mas que de rendimiento: ilustra un flujo de publicacion reproducible con criterio de aceptacion fijado antes del test (>=70 % de victorias contra el bot "safe" y >=90 % contra "random" en 200 partidas nuevas cada uno). El autor lo etiqueta explicitamente como "test world", es decir, un entorno de practica y no un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda (flood fill + heuristica de seguridad); no es una red neuronal |
| Parametros totales | no disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el bot no procesa lenguaje natural) |
| Licencia | Apache-2.0 (codigo del bot); el motor oficial de Battlesnake es AGPL-3.0 |
| Formato de pesos | no hay pesos; se distribuye como `bot.zip` (codigo congelado, sha256 `b72e1585bad91bdafc67a5db6148119a9ac5cc490f1c03fb13d15198483938f6`) |

## Arquitectura y entrenamiento

El bot no tiene entrenamiento ni datos de entrenamiento. Su logica es una heuristica determinista escrita a mano: para cada movimiento legal calcula el area alcanzable mediante flood fill, descarta los movimientos que exponen a un choque frontal contra una serpiente de mayor longitud y prioriza la comida cuando la ruta resultante es segura. El objetivo de la heuristica es conservar espacio de maniobra ("keeps room to move") en lugar de maximizar la comida a corto plazo.

No hay RLHF, DPO, decodificacion especulativa ni ninguna innovacion de aprendizaje automatico. La parte destacable es el protocolo de evaluacion: el umbral de aceptacion se fija antes de ejecutar el test, las semillas estan acotadas (10001-10200), el empate puntua 0,5 y se publican los registros partida a partida junto con el manifiesto de reproduccion. El propio autor advierte que los rivales son los bots simples incluidos en el motor, no jugadores fuertes.

## Capacidades

- Juego de Battlesnake en tiempo real contra otros bots a traves del motor oficial de reglas.
- Calculo de espacio libre por movimiento mediante flood fill.
- Evitacion de choques frontales contra serpientes de mayor longitud.
- Recogida de comida condicionada a la seguridad de la ruta.
- Ejecucion reproducible: el test final se puede relanzar con `devtools/battlesnake/duel.py` indicando motor, rango de semillas y oponente.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de pipelines de agentes de juego: sirve como bot de referencia con umbral de aceptacion explicito y registros partida a partida para validar un framework de pruebas propio.
- Baseline en investigacion de Battlesnake: cualquier bot nuevo puede medirse contra este con las mismas 200 semillas, lo que da una comparacion reproducible sin depender de servidores externos.
- Pruebas de integracion del motor de reglas: al ser determinista y ligero, permite comprobar que el motor oficial y el entorno de despliegue responden correctamente antes de conectar agentes mas costosos.
- Docencia de heuristicas de busqueda: el codigo de flood fill y evasion de choques es un ejemplo pequeno y legible para explicar busqueda en juegos por turnos.
- Generacion de datos de partidas: los ficheros `final-test/*.jsonl` y `play_manifest.json` permiten construir un conjunto de trazas etiquetadas para entrenar o analizar otros agentes.
- Verificacion de reproducibilidad en publicaciones: el par `bot.zip` con hash sha256 y el manifiesto de juego permiten auditar que el resultado publicado corresponde exactamente al codigo distribuido.
- Demostracion en video: `evidence.mp4` recoge partidas reales ganadas en el test final, util para presentar el proyecto sin desplegar el motor.

## Benchmarks y rendimiento

Resultados del test final publicado por el autor (200 partidas nuevas por oponente, semillas 10001-10200, victoria 1 y empate 0,5):

| Oponente | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|
| safe | 194 / 200 (97,0 %) | 70 % | PASS |
| random | 200 / 200 (100,0 %) | 90 % | PASS |

Veredicto declarado: PASS. El autor limita explicitamente el alcance de estas cifras: los oponentes son los bots simples incluidos en el motor, no jugadores fuertes. No se han publicado resultados contra bots competitivos ni rankings de Battlesnake en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia neuronal. El bot es codigo de reglas que se ejecuta en CPU.
- GPU recomendadas: ninguna. No requiere GPU.
- Cabe en cualquier maquina capaz de ejecutar el motor oficial de Battlesnake; el cuello de botella es el motor de reglas escrito en Go, no el bot.
- Despliegue: el bot se ejecuta como servicio HTTP contra el motor oficial (`go install github.com/BattlesnakeOfficial/rules/cli/battlesnake@latest`). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del motor y del entorno de ejecucion, no del bot.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ruslanmv/autoteach-battlesnake-bot | Bot de reglas y busqueda | no aplica | no aplica | 194/200 vs safe, 200/200 vs random | Apache-2.0 (bot) | Hugging Face, repo de 0,0 GB |
| Bots integrados del motor Battlesnake ("safe", "random") | Bots de reglas del motor oficial | no aplica | no aplica | Usados como rivales de referencia | AGPL-3.0 (motor) | Motor oficial de Battlesnake |
| Bots de la comunidad Battlesnake | Redes neuronales y heuristicas diversas | no disponible | no disponible | No disponible en la informacion proporcionada | Variable | Repositorios de la comunidad |

La comparacion con bots neuronales de la comunidad no se puede cuantificar con los datos disponibles: no hay cifras publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no procesa texto, no tiene ventana de contexto y no admite cuantizacion.
- Los rivales del test son los bots simples del motor; el 97 % y el 100 % de victorias no implican rendimiento competitivo contra bots fuertes.
- El autor lo clasifica como "test world": un entorno de practica, no un modelo recomendado.
- Heuristica determinista: puede quedar atrapada en patrones predecibles y no se adapta a oponentes que exploten su logica de flood fill.
- Dependencia externa: el juego no se incluye; hay que obtener el motor oficial de Battlesnake (AGPL-3.0) por separado. La licencia Apache-2.0 cubre el codigo del bot, no el motor.
- Sin datos de idiomas, sesgos ni alucinacion: no aplican a un bot de reglas, pero tampoco hay evaluacion de robustez frente a entradas malformadas del motor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senal de adopcion ni de mantenimiento continuado.
- El codigo se distribuye congelado en un zip con hash; cualquier modificacion invalida la reproducibilidad del test publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-battlesnake-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Battlesnake (juego y motor oficial): https://play.battlesnake.com/
- Motor de reglas oficial: `go install github.com/BattlesnakeOfficial/rules/cli/battlesnake@latest`
