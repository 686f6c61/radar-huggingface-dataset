# ruslanmv/autoteach-starcraft2-bot

## Resumen

Skyfleet es un bot para StarCraft II desarrollado por Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI. No es una red neuronal entrenada, sino un bot escrito a mano que combina reglas y busqueda: juega con la raza Protoss, defiende su base, construye una flota de void rays y ataca cuando la flota esta lista. Se distribuye como codigo congelado (`bot.zip`) que se ejecuta contra la API oficial de IA de Blizzard mediante `python-sc2`/`burnysc2`.

Su relevancia es practica y reproducible: el autor publica un protocolo de evaluacion definido antes de ejecutar las pruebas y los resultados por partida en ficheros `jsonl`, lo que permite verificar el rendimiento. En la prueba final gano 24/24 partidas contra la IA Medium y 24/24 contra Hard de Blizzard, superando los umbrales fijados (95 % y 70 % respectivamente). En una segunda ronda mas exigente fallo: 19/24 contra Very Hard y 16/24 contra Harder (se necesitaban 17).

Al tratarse de un bot de reglas y no de un modelo de lenguaje, no aplican parametros, contexto, cuantizacion ni formatos de pesos; la ficha refleja esa naturaleza y marca como no disponibles los campos que no corresponden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda (no es una red neuronal entrenada) |
| Parametros totales | no disponible (no aplica: no hay pesos de red neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; se distribuye como codigo fuente empaquetado en `bot.zip` (sha256 `cc7b377b710b1f831ec87a6f63cca49d9b74b07c0c57d21f9fd842f299f89cb7`) |

## Arquitectura y entrenamiento

El bot es una logica escrita a mano que combina reglas y busqueda, sin fase de entrenamiento con datos ni pesos aprendidos. Su estrategia es fija: defensa de la base, produccion de una flota de void rays y ataque cuando la flota alcanza el tamano previsto. Se ejecuta contra el juego real a traves de la API oficial de IA de StarCraft II de Blizzard, usando `python-sc2`/`burnysc2`.

La parte metodologica destacable es el protocolo de evaluacion: el criterio de exito se escribio antes de la prueba (ganar al menos el 95 % contra Medium y el 70 % contra Hard en 4 mapas nuevos x 3 razas x 2 partidas en la ronda 1). El paquete de evaluacion incluye `play_manifest.json` (formato `play-package.v1`) y ficheros `final-test/*.jsonl` con una linea por partida, lo que permite reproducir y auditar los resultados. El comando de reproduccion indicado en la model card es `SC2PATH=... python devtools/sc2/duel.py --maps EphemeronLE,WorldofSleepersLE,DiscoBloodbathLE,WintersGateLE --difficulty Hard --repeats 2 --out final-hard.jsonl`, con StarCraft II, los map packs de Blizzard y `pip install burnysc2` como requisitos.

## Capacidades

- Juego completo autonomo de partidas 1v1 de StarCraft II contra la IA integrada de Blizzard.
- Estrategia Protoss especializada: defensa de base, macroeconomia orientada a void rays y ataque coordinado con la flota.
- Generalizacion entre mapas y razas dentro del protocolo de prueba (4 mapas x 3 razas x 2 partidas por dificultad).
- Ejecucion determinista y reproducible mediante codigo congelado con hash publicado.
- Registro estructurado de resultados por partida en `jsonl` para analisis posterior.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de bots de estrategia en tiempo real: sirve como linea base reproducible frente a la IA de Blizzard, con umbrales de exito definidos antes de la prueba y resultados por partida auditables.
- Investigacion en IA para juegos: permite comparar nuevas politicas (aprendizaje por refuerzo, planificadores) contra un oponente de reglas con rendimiento conocido en Medium y Hard.
- Ensenanza de programacion de bots con `python-sc2`: el codigo congelado y el comando `duel.py` documentado facilitan montar practicas de laboratorio con evaluacion automatica.
- Pruebas de regresion de infraestructura de simulacion: el arnes de `duel.py` con mapas, dificultad y repeticiones configurables sirve para validar instalaciones de StarCraft II y `burnysc2` en entornos nuevos.
- Analisis de estrategias Protoss: el comportamiento (defensa, transicion a aire, timing de ataque) se puede estudiar y modificar en el codigo para experimentar con variantes de build order.
- Demostraciones y material divulgativo: el video de la BOT-MMORPG-AI Game Library muestra una partida completa ganada contra Very Hard, util como ejemplo de bot ejecutable de principio a fin.
- Benchmarking de hardware y latencia de la API de IA de Blizzard: ejecutar lotes de partidas con `--repeats` permite medir tiempos de simulacion en una maquina concreta.

## Benchmarks y rendimiento

| Prueba | Oponente | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|---|
| Ronda final (4 mapas x 3 razas x 2 partidas) | Medium | 24 / 24 | 95 % | PASS |
| Ronda final (4 mapas x 3 razas x 2 partidas) | Hard | 24 / 24 | 70 % | PASS |
| Segunda ronda mas dura | Very Hard | 19 / 24 | no disponible | no superada |
| Segunda ronda mas dura | Harder | 16 / 24 | 17 / 24 | no superada |

Veredicto publicado: PASS en la ronda final. Limitaciones declaradas por el autor: los oponentes son las IA integradas de Blizzard, no jugadores humanos; el bot solo esta probado contra Medium y Hard; y el video de demostracion contra Very Hard corresponde a otra fecha y no forma parte de las partidas de la prueba final.

## Requisitos de hardware

- VRAM: no aplica; no se ejecuta inferencia de red neuronal. El consumo depende del motor de StarCraft II.
- GPU: no se especifica ninguna; el bot funciona sobre la API oficial de IA de Blizzard y `python-sc2`/`burnysc2`, por lo que el requisito real es ejecutar el juego.
- GPU de consumo: no aplica en el sentido habitual de modelos; cualquier equipo capaz de ejecutar StarCraft II en modo offline con la API de IA habilitada es suficiente.
- Despliegue: no hay servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). La ejecucion es local con StarCraft II instalado, los map packs de Blizzard, `pip install burnysc2` y el arnes `devtools/sc2/duel.py`.
- Latencia y throughput: no disponibles. Dependen del motor del juego y de la velocidad de simulacion configurada.

## Comparativa con modelos similares

| Bot | Tipo | Estrategia | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skyfleet (ruslanmv/autoteach-starcraft2-bot) | Reglas y busqueda, escrito a mano | Protoss con flota de void rays | 24/24 vs Medium, 24/24 vs Hard; falla vs Very Hard y Harder | Apache-2.0 | Codigo en `bot.zip` con hash publicado |
| IA integrada de Blizzard (Medium, Hard, Very Hard, Harder) | Bots del propio juego | No disponible | No disponible | Sujeta a la licencia de StarCraft II | Incluida con el juego |
| Otros bots del proyecto BOT-MMORPG-AI | Reglas y busqueda, escritos a mano | No disponible | No disponible | Apache-2.0 | Repositorio GitHub del proyecto |

No se dispone de datos de otros bots de StarCraft II comparables en la informacion proporcionada, por lo que la comparativa se limita a las categorias anteriores.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, no se puede afinar ni aplicar cuantizacion; las mejoras requieren editar el codigo de reglas.
- Rendimiento no demostrado frente a Very Hard ni Harder: la segunda ronda fallo (19/24 y 16/24, con umbral de 17/24 para Harder).
- Los oponentes de las pruebas son las IA integradas de Blizzard, no jugadores humanos; el rendimiento frente a personas no esta medido.
- Uso restringido: la model card indica jugar solo en modo offline contra la IA integrada y nunca en partidas online o clasificatorias.
- Dependencia externa: requiere StarCraft II (Starter Edition gratuita), los map packs de Blizzard y `burnysc2`; el juego no se incluye en el repositorio.
- Licencia del juego: el bot usa la API oficial de StarCraft II bajo la licencia de IA y Machine Learning de Blizzard; no esta hecho ni respaldado por Blizzard. StarCraft II es marca registrada de Blizzard Entertainment.
- El video de demostracion contra Very Hard no forma parte de la prueba final y no debe usarse como evidencia de rendimiento en esa dificultad.
- El repositorio de Hugging Face figura con 0.0 GB, 0 descargas y 0 likes; el artefacto real es el `bot.zip` referenciado en la model card.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-starcraft2-bot
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- StarCraft II (Blizzard): https://starcraft2.blizzard.com/
