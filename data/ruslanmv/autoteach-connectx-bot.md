# ruslanmv/autoteach-connectx-bot

## Resumen

`ruslanmv/autoteach-connectx-bot` es un bot para el juego ConnectX (la implementacion de Connect Four de Kaggle Environments) publicado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: es un bot escrito a mano basado en reglas y busqueda alpha-beta, empaquetado como repositorio de Hugging Face para su uso como "test world" reproducible.

El bot explora el arbol de juego durante 0,8 segundos por jugada, prioriza victorias inmediatas y bloquea alineaciones de cuatro fichas del rival. En la prueba final declarada por el autor gana 99 de 100 partidas contra el bot negamax de Kaggle y 100 de 100 contra un bot aleatorio, superando los umbrales fijados de antemano (80 % y 95 % respectivamente).

Su relevancia es limitada para la comunidad de IA generativa: el repositorio no contiene pesos, no tiene pipeline asociado y ocupa 0,0 GB. Resulta util como referencia de evaluacion reproducible de agentes de juego y como ejemplo de empaquetado de evidencias (manifiesto de partidas, JSONL por partida y video) en un flujo de "auto-teach".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas con busqueda alpha-beta (no es una red neuronal) |
| Parametros totales | No aplica (no hay pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible; el repositorio distribuye `bot.zip` con codigo Python congelado |

## Arquitectura y entrenamiento

El bot no emplea aprendizaje automatico. Su logica combina generacion de movimientos legales, deteccion de victoria inmediata, bloqueo de amenazas de cuatro en raya del oponente y busqueda alpha-beta con profundidad adaptativa limitada por un presupuesto temporal de 0,8 segundos por jugada. La model card indica explicitamente que es un "hand-written bot (rules and search), not a trained network", por lo que no hay datos de entrenamiento, tokens, ni fases de RLHF o DPO.

El repositorio incluye el codigo congelado en `bot.zip` (sha256 `0d8d30eed1fa4f1c373d1519078275fd0c58aa281dd02fb79d21b7d93aaec097`), un `play_manifest.json` con el paquete de reproduccion (`play-package.v1`), ficheros `final-test/*.jsonl` con una linea por partida y `evidence.mp4` con grabaciones de partidas ganadas. La evaluacion se puede repetir con `python devtools/connectx/duel.py --a searcher --b negamax --seeds 3001-3050 --out final-negamax.jsonl`, previa instalacion de `kaggle-environments==1.33.3`.

## Capacidades

- Juego de ConnectX (Connect Four) en el entorno de Kaggle Environments.
- Busqueda alpha-beta con presupuesto de 0,8 segundos por movimiento.
- Deteccion de victoria inmediata: ejecuta siempre una jugada ganadora si existe.
- Bloqueo de cuatro en raya del rival.
- Ejecucion autonoma como bot "runnable": juega por si mismo sin intervencion.
- Reproducibilidad de la evaluacion mediante manifiesto y ficheros JSONL de partidas.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Evaluacion de agentes de juego: el bot sirve como baseline reproducible para medir la fuerza de otros bots de ConnectX en el entorno de Kaggle, gracias a los umbrales de aceptacion fijados antes de la prueba (80 % contra negamax, 95 % contra aleatorio).
- Pruebas de integracion de pipelines de Kaggle Environments: permite verificar que la instalacion de `kaggle-environments==1.33.3` y el arranque de agentes funciona correctamente antes de desplegar bots mas complejos.
- Generacion de datos de partidas para entrenamiento: el manifiesto y los ficheros `final-test/*.jsonl` documentan 200 partidas con semillas 3001-3050 y lados intercambiados, utiles como conjunto de referencia para entrenar o validar agentes de refuerzo.
- Docencia y divulgacion sobre busqueda adversarial: el codigo de reglas y alpha-beta con presupuesto temporal es un ejemplo didactico de como equilibrar profundidad de busqueda y latencia.
- Verificacion de reproducibilidad en publicaciones: el patron de empaquetar codigo congelado con hash, manifiesto de partidas y video de evidencia es aplicable a cualquier evaluacion de agentes que se quiera auditar.
- Test world para el ecosistema BOT-MMORPG-AI: el propio autor lo etiqueta como "dev-test-world", un entorno de practica libre para validar la infraestructura del proyecto antes de incorporar bots recomendados.

## Benchmarks y rendimiento

| Oponente | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|
| negamax (Kaggle) | 99 / 100 | 80 % | PASS |
| random | 100 / 100 | 95 % | PASS |

Condiciones de la prueba: 100 partidas nuevas por oponente, semillas 3001-3050, lados intercambiados, umbrales fijados antes de ejecutar el test. El autor advierte que estos oponentes son los bots simples integrados en Kaggle, no jugadores fuertes.

## Requisitos de hardware

- No requiere GPU: el bot es codigo Python con busqueda acotada a 0,8 segundos por jugada.
- CPU suficiente para ejecutar `kaggle-environments==1.33.3` y el interprete de Python.
- No cabe plantear VRAM ni cuantizacion porque no hay pesos.
- Despliegue: ejecucion directa con Python tras descomprimir `bot.zip`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el presupuesto declarado es de 0,8 segundos por movimiento; no se publican cifras de throughput.

## Comparativa con modelos similares

| Bot | Tipo | Estrategia | Licencia | Disponibilidad |
|---|---|---|---|---|
| autoteach-connectx-bot | Reglas + busqueda | Alpha-beta, 0,8 s por jugada | Apache-2.0 | Hugging Face (ruslanmv/autoteach-connectx-bot) |
| negamax (Kaggle) | Reglas + busqueda | Negamax integrado en kaggle-environments | Apache-2.0 | Incluido en kaggle-environments |
| random (Kaggle) | Aleatorio | Eleccion uniforme de movimiento legal | Apache-2.0 | Incluido en kaggle-environments |

No se dispone de comparativas con bots de Connect Four basados en redes neuronales o MCTS en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red entrenada: no admite prompts, generacion de texto ni tareas fuera del juego ConnectX.
- Los oponentes de referencia (negamax y random de Kaggle) son bots simples; el 99 % de victorias no implica fuerza frente a jugadores expertos o motores MCTS.
- El autor lo etiqueta como "test world" y "not yet a recommended model"; no esta pensado para produccion.
- El repositorio ocupa 0,0 GB y no contiene pesos; quien espere un modelo descargable con inferencia estandar no encontrara nada de eso.
- La licencia Apache-2.0 permite uso comercial del codigo, pero el juego ConnectX no se incluye en el repositorio y debe obtenerse de Kaggle Environments, sujeto a su propia licencia.
- Dependencia de una version concreta del entorno (`kaggle-environments==1.33.3`); cambios de version pueden romper la reproduccion.
- No se declaran sesgos, riesgos de alucinacion ni cobertura idiomatica porque no aplican a un bot de reglas.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-connectx-bot
- Kaggle Environments (ConnectX): https://github.com/Kaggle/kaggle-environments
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
