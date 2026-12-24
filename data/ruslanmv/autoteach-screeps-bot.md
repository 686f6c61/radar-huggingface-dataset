# ruslanmv/autoteach-screeps-bot

## Resumen

`ruslanmv/autoteach-screeps-bot` es un bot ejecutable para el juego de estrategia Screeps, publicado por Ruslan Magana Vsevolodovna dentro del proyecto BOT-MMORPG-AI. No es un modelo de lenguaje entrenado: se trata de un bot escrito a mano basado en reglas y busqueda, empaquetado en un repositorio de Hugging Face con licencia Apache-2.0. El repositorio ocupa 0.0 GB y no contiene pesos de red neuronal, sino codigo congelado (`bot.zip`), manifiestos de pruebas y artefactos de evidencia.

El bot resuelve la gestion de una colonia en Screeps: construye los workers en el orden correcto (harvest, carry, upgrade), coloca extensions y roads cerca del spawn y mantiene el controller en upgrade sin bloqueos. Su relevancia es acotada: sirve como referencia reproducible de evaluacion de agentes en entornos de juego (dev-test-world) y como ejemplo de metodologia de benchmarking con criterios fijados antes de la prueba.

Segun la model card, el bot gana 10 de 10 partidas frente a un bot naive propio, con una media de 6.379 puntos frente a 4.952 (1,29x), en salas selladas sin enemigos y con semillas 3001-3010 a 3.000 ticks. El propio autor advierte de que no es un modelo recomendado todavia y de que no se ha probado en el mundo oficial (de pago) de Screeps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda (no es una red neuronal entrenada) |
| Parametros totales | No disponible (no aplica: no hay pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible; el artefacto es `bot.zip` (codigo JavaScript congelado) con sha256 `749beb2352a502dc313904f13d0302ed59a1d19e42d85d05343f880112dc75e8` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento. El bot es codigo escrito a mano que implementa un planificador de colonia: decide el orden de creacion de workers (harvest, carry, upgrade), la ubicacion de extensions y roads alrededor del spawn y el mantenimiento continuo del controller. La logica combina reglas y busqueda, segun la propia model card.

El unico "entrenamiento" o evaluacion documentado es una prueba final ejecutada una sola vez sobre salas nuevas (semillas 3001-3010, 3.000 ticks cada una). El criterio de exito se fijo antes de la prueba: ganar al menos 8 de 10 salas al bot naive y obtener una media de puntos del controller de al menos 1,2x la del rival. El resultado registrado fue 10/10 y 1,29x. El autor indica que el servidor local no es perfectamente determinista para el planificador: en la repeticion de la sala 3002 se obtuvieron 9.338 puntos frente a 9.344 en el registro final, con el rival en 5.708 en ambos casos.

## Capacidades

- Gestion de colonia en Screeps: creacion ordenada de workers (harvest, carry, upgrade).
- Planificacion de construccion: colocacion de extensions y roads cerca del spawn.
- Mantenimiento del controller en upgrade sin bloqueos.
- Ejecucion autonoma dentro del motor de Screeps (open-source server engine y screeps-server-mockup).
- Reproducibilidad: incluye `play_manifest.json` (play-package.v1), ficheros `final-test/*.jsonl` con una linea por partida y `evidence.mp4` con una repeticion renderizada desde snapshots del motor.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, soporte multilingue ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de agentes en entornos de juego: el bot sirve como linea base reproducible para comparar planificadores en Screeps, ya que incluye manifiesto, registros por partida y script de reejecucion (`node bench.js --seeds 3001-3010 --ticks 3000`).
- Investigacion en game AI: permite estudiar el comportamiento de un planificador de colonia basado en reglas frente a un bot naive en salas selladas, con metricas de puntos del controller.
- Pruebas de integracion de motores de juego: el flujo con `screeps-server-mockup` y Node.js 18+ sirve para validar pipelines de simulacion local y renderizado de replays (`replay.js` + `render_replay.py`).
- Docencia y talleres: ejemplo completo de metodologia de evaluacion con criterio de exito fijado antes de la prueba y evidencia audiovisual del resultado.
- Desarrollo de bots para Screeps: punto de partida para extender la logica de construccion y gestion de workers en un servidor privado.
- Auditoria de reproducibilidad: el hash sha256 del `bot.zip` y los JSONL de la prueba final permiten verificar que el codigo evaluado es el publicado.

## Benchmarks y rendimiento

| Metrica | Planner | Naive | Ratio | Criterio |
|---|---|---|---|---|
| Salas ganadas (semillas 3001-3010) | 10 / 10 | 0 / 10 | - | >= 8 / 10 |
| Media de puntos del controller | 6.379 | 4.952 | 1,29x | >= 1,2x |
| Sala 3002 (repeticion local) | 9.338 | 5.708 | - | - |
| Sala 3002 (registro final) | 9.344 | 5.708 | - | - |

Veredicto declarado por el autor: PASS. Condiciones: 10 salas nuevas, 3.000 ticks por sala, rival naive propio, sala sellada sin enemigos, crecimiento de colonia sin combate.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de red neuronal que cargar en GPU.
- CPU y memoria: no disponibles en la informacion proporcionada; la ejecucion se realiza con Node.js 18+ y `screeps-server-mockup`.
- GPU recomendadas: no aplica.
- Despliegue: motor de Screeps (open-source server engine, screeps-server-mockup o servidor privado local); el bot se ejecuta descomprimiendo `bot.zip` y cargandolo en el motor.
- Reejecucion de la prueba: `cd devtools/screeps && npm ci && node bench.js --seeds 3001-3010 --ticks 3000 --out screeps-3k-final.jsonl`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| autoteach-screeps-bot | Bot de reglas y busqueda para Screeps | No aplica | No aplica | 10/10 vs naive, 1,29x puntos | Apache-2.0 | Hugging Face, repo de 0.0 GB |
| Bot naive de referencia (mismo proyecto) | Bot de reglas simple | No aplica | No aplica | 0/10 vs planner, 4.952 puntos medios | No disponible | Incluido en el paquete de prueba |
| Otros bots de Screeps | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo entrenado ni un modelo de lenguaje: es codigo de reglas y busqueda; no debe evaluarse con criterios de LLM.
- El rival de la prueba es un bot naive propio; no se ha comparado con bots competitivos de la comunidad.
- Las salas de prueba estan selladas y sin enemigos: se mide crecimiento de colonia, no combate ni defensa.
- No se ha probado en el mundo oficial (de pago) de Screeps.
- El servidor local no es perfectamente determinista para el planificador: se observo una diferencia de 6 puntos en la sala 3002 entre el registro final y la repeticion.
- El autor califica el entorno como test world y no como modelo recomendado.
- El repositorio no incluye el juego: hay que obtener Screeps desde su pagina oficial.
- Licencia Apache-2.0: permite uso comercial del codigo del bot, pero el juego y su motor tienen sus propias condiciones.
- Descargas y likes registrados: 0 en el momento de la consulta; el repositorio se creo y actualizo el 2026-12-23.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-screeps-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Web del autor: https://ruslanmv.com
- Juego Screeps: https://screeps.com/
