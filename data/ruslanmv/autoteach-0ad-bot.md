# ruslanmv/autoteach-0ad-bot

## Resumen

`ruslanmv/autoteach-0ad-bot` no es un modelo de lenguaje entrenado, sino un bot escrito a mano (reglas y búsqueda, sin red neuronal) que juega a 0 A.D. Alpha 26, el juego de estrategia en tiempo real libre desarrollado por Wildfire Games. Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto AutoTeach y BOT-MMORPG-AI, y su objetivo es demostrar que una regla táctica muy sencilla puede superar a baselines triviales en combates simulados, sirviendo de banco de pruebas reproducible para investigacion en agentes de juego.

La regla implementada se ejecuta cada 2 segundos: ataca al enemigo mas debil cercano al ejercito (y se acerca si esta fuera de vision) y retira detras de la linea a los soldados con menos del 30% de salud. El bot se evalua en un "test world" de practica libre, no en partidas completas de 0 A.D., por lo que el propio autor lo describe como un punto de partida y no como un jugador fuerte.

Su relevancia es metodologica: el repositorio incluye el binario congelado del bot, el manifiesto de evaluacion con todas las partidas del test final, los registros por partida y un video de evidencia reproducible, lo que permite auditar el resultado. El modelo tiene 0 descargas y 0 likes en Hugging Face y el repositorio ocupa 0,0 GB, lo que confirma que no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: bot basado en reglas y busqueda, sin red neuronal |
| Parametros totales | No disponible (no hay pesos; el codigo del bot va en `bot.zip`, sha256 `ea97470e2fb952a54aba051eea5aa156a5882b8ee7545aebe0d0f76c81f9015b`) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el bot consulta el estado del juego cada 2 s) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: paquete de codigo `bot.zip` + `play_manifest.json` (play-package.v1) + ficheros `final-test/*.jsonl` + `evidence.mp4` |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. El agente es una politica heuristica que, cada 2 segundos, selecciona como objetivo al enemigo mas debil proximo al ejercito, mueve las unidades hacia el si no estan en rango de vision y ordena retirarse a toda unidad propia por debajo del 30% de salud. La logica se ejecuta contra la interfaz de aprendizaje por refuerzo del juego (`zero_ad` RL client, en `source/tools/rlclient/python` de 0 A.D. Alpha 26).

La evaluacion se hizo con 10 combates nuevos (semillas 101-110, formato 6 contra 6 con extras aleatorios, politica enemiga `stalled`, 1500 pasos), comparando la regla `focus_retreat` contra dos baselines: `focus` (mismo objetivo pero sin retirada) e `idle`. El criterio de exito se fijo antes de ejecutar el test: media de intercambio superior a ambos baselines y al menos tantas victorias como `focus`.

## Capacidades

- Generacion de texto: no, no es un modelo de lenguaje.
- Vision, audio o matematicas: no disponible.
- Control de unidades en 0 A.D. Alpha 26 mediante comandos enviados al cliente RL del juego.
- Seleccion de objetivo por criterio de salud (enemigo mas debil al alcance del grupo).
- Microgestion basica de formacion: retirada automatica de unidades con salud inferior al 30%.
- Comportamiento reactivo con ciclo de decision fijo de 2 segundos.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes multi-paso: limitado a un bucle reactivo simple, sin planificacion a largo plazo.
- Capacidades multilingues: no disponible.
- Capacidad especial: empaquetado reproducible con manifiesto y video de evidencia (`evidence.mp4`, ultimos 60 s del combate de semilla 103).

## Casos de uso

- Banco de pruebas para investigacion en agentes de juego: el paquete permite reproducir exactamente 10 combates con semillas fijas y comparar nuevas politicas contra los baselines `focus` e `idle` sin reentrenar nada.
- Linea base de referencia en experimentos de RL: cualquier politica aprendida puede medirse contra esta heuristica de coste practicamente nulo antes de invertir en entrenamiento.
- Pruebas de integracion del cliente RL de 0 A.D.: el bot ejercita el envio de comandos cada 2 s, las consultas de estado y la lectura del resultado de la partida, sirviendo para validar la tuberia `zad_fight.py` en CI.
- Demostracion de microgestion tactica: ilustra en un caso concreto como una regla de retirada por umbral de salud no empeora el intercambio de bajas frente a atacar sin condiciones.
- Material docente de sistemas multiagente: un ejemplo minimo y auditable de politica reactiva con criterio de aceptacion pre-registrado.
- Generacion de datos de comportamiento para simulacion: los registros `final-test/*.jsonl` se pueden usar como trayectorias de referencia para imitar en estudios de imitation learning.
- Validacion de infraestructura de evaluacion: el manifiesto `play-package.v1` sirve de plantilla para versionar y comparar experimentos en entornos de juego.

## Benchmarks y rendimiento

Resultados del test final (semillas 101-110, 6 contra 6 con extras aleatorios, politica enemiga `stalled`, 1500 pasos):

| Regla | Intercambio medio (bajas enemigas menos propias) | Combates ganados |
|---|---|---|
| `focus_retreat` (propia) | -0,7 | 2 / 10 |
| `focus` (baseline) | -0,8 | 1 / 10 |
| `idle` (baseline) | -2,8 | 0 / 10 |

Veredicto del autor: PASS, con margen estrecho. La regla supera a ambos baselines en intercambio medio y gana al menos tantos combates como `focus`, pero sigue perdiendo de media 0,7 unidades por combate contra el enemigo scripteado.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay red neuronal; el consumo lo determina el propio motor de 0 A.D. Alpha 26.
- GPU recomendadas: no hay requisitos especificos documentados; el bot usa los graficos del juego, por lo que basta con lo que exija 0 A.D. Alpha 26 en modo normal.
- Cabe en GPU consumer: si, en la medida en que el juego se ejecute en ella; el bot no aporta carga de calculo adicional.
- Opciones de despliegue: motor 0 A.D. Alpha 26 + cliente RL `zero_ad` (`source/tools/rlclient/python`); ejecucion del script `devtools/sim_games/zad_fight.py`. No procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato temporal es el ciclo de decision de 2 segundos y el limite de 1500 pasos por combate.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ruslanmv/autoteach-0ad-bot` | Bot de reglas para 0 A.D. | No aplica | No disponible | Intercambio medio -0,7; 2/10 victorias | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Baseline `focus` (misma evaluacion) | Regla sin retirada | No aplica | No disponible | Intercambio medio -0,8; 1/10 victorias | Apache-2.0 | Dentro del mismo paquete |
| Baseline `idle` (misma evaluacion) | Sin accion | No aplica | No disponible | Intercambio medio -2,8; 0/10 victorias | Apache-2.0 | Dentro del mismo paquete |
| Otros bots de 0 A.D. o MMORPG | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier comparacion con modelos neuronales o con LLM no tiene sentido; el autor lo califica explicitamente como bot escrito a mano.
- Rendimiento tactico bajo: pierde de media 0,7 unidades por combate y solo gana 2 de cada 10 enfrentamientos contra un enemigo scripteado con politica `stalled`.
- Alcance muy limitado: la evaluacion cubre combates 6 contra 6 (con extras aleatorios) de 1500 pasos en un mundo de practica; no hay datos de partidas completas, economia, construccion ni gestion de base.
- Sensibilidad a los parametros: los umbrales (2 s de ciclo, 30% de salud) no cuentan con estudio de ablacion en la informacion disponible.
- Dependencia de terceros: requiere 0 A.D. Alpha 26 y su cliente RL de Python, que no se distribuyen en el repositorio (tamano del repo 0,0 GB).
- Sesgos conocidos: no disponibles; al ser una regla determinista, su "sesgo" es la propia heuristica de priorizar al enemigo mas debil.
- Riesgo de alucinacion: no aplica al no generar texto.
- Licencia Apache-2.0: permite uso comercial del codigo del bot con atribucion y avisos; el juego 0 A.D. tiene su propia licencia (libre y de codigo abierto) que debe respetarse al distribuir el motor.
- Estado del proyecto: 0 descargas y 0 likes en Hugging Face; es material de investigacion en fase temprana, no listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-0ad-bot
- Repositorio del proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Pagina oficial de 0 A.D.: https://play0ad.com/
