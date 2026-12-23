# ruslanmv/autoteach-planet-wars-bot

## Resumen

`ruslanmv/autoteach-planet-wars-bot` es un bot jugador para el entorno Planet Wars (el clasico juego de estrategia de la Google AI Challenge, hoy disponible en `kaggle-environments`). Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro de su proyecto BOT-MMORPG-AI, y se presenta como un "runnable bot" de mundo de pruebas: codigo de bot escrito a mano con reglas y busqueda, no una red neuronal entrenada.

El bot implementa una heuristica de planificacion concreta: cada planeta retiene suficientes naves para sobrevivir a los ataques ya en transito, y las naves sobrantes se envian a los planetas que crecen mas rapido con el menor coste en naves. El autor reporta una tasa de victoria del 98/100 frente al bot "nearest enemy" de Kaggle y del 100/100 frente a un bot aleatorio en 100 partidas nuevas con semillas 6001-6050 y lados intercambiados.

Es relevante como ejemplo reproducible y verificable de evaluacion de agentes en entornos de juego: incluye el codigo congelado (`bot.zip` con hash sha256), el manifiesto de partidas (`play_manifest.json`), los registros `final-test/*.jsonl` y un video de evidencia. No es un modelo de lenguaje ni una red entrenada, por lo que no tiene parametros, contexto ni cuantizacion en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot heuristico escrito a mano (reglas + busqueda); no es una red neuronal ni un modelo de lenguaje |
| Parametros totales | no disponible (no aplica: no hay pesos de red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el artefacto distribuido es `bot.zip` (codigo Python congelado, sha256 `805f1f3a2e8a6a1e2fa806f6385bb3630f5d04957bcee5fc6f14ff5fff8d070c`) |

## Arquitectura y entrenamiento

No hay entrenamiento. El bot es un planificador heuristico determinista: en cada turno calcula las naves necesarias para defender cada planeta frente a flotas enemigas ya lanzadas y, con el excedente, selecciona objetivos priorizando planetas de mayor crecimiento y menor coste de conquista. El autor lo describe explicitamente como "hand-written bot (rules and search), not a trained network".

El artefacto se apoya en el motor `kaggle-environments==1.33.3` para ejecutar las partidas. La evaluacion se realiza con el script `devtools/planetwars/duel.py`, que enfrenta al planificador (`--a planner`) contra el bot `nearest_enemy` (`--b nearest_enemy`) sobre semillas 6001-6050, con intercambio de lados. El criterio de aceptacion se fijo antes de la prueba: >= 90 % de victorias contra `nearest_enemy` y >= 95 % contra un bot aleatorio en 100 partidas nuevas cada uno.

## Capacidades

- Juego autonomo de Planet Wars: toma decisiones de movimiento de flotas turno a turno sin intervencion humana.
- Defensa reactiva: reserva naves suficientes para repeler ataques enemigos ya en transito.
- Expansion ofensiva: envia el excedente a planetas con mayor tasa de crecimiento y menor coste.
- Planificacion con busqueda sobre el estado del juego (reglas + search).
- Ejecucion reproducible: el codigo congelado y las semillas permiten repetir exactamente la evaluacion.
- Trazabilidad: genera registros JSONL por partida y un manifiesto de paquete de juego (`play-package.v1`).
- No dispone de generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Evaluacion de referencia en entornos de juego: usar el bot como linea base fuerte frente a bots simples (`nearest_enemy`, aleatorio) al comparar nuevos agentes en Planet Wars.
- Investigacion en agentes heuristicos: servir de punto de partida para estudiar planificadores basados en reglas antes de pasar a metodos de aprendizaje por refuerzo.
- Pruebas de integracion de `kaggle-environments`: validar que el entorno y la version del motor (1.33.3) funcionan correctamente ejecutando el duelo reproducible con las semillas fijadas.
- Docencia y divulgacion: ejemplo completo de un bot con criterio de aceptacion predefinido, evidencia en video y registros de partidas.
- Benchmark de infraestructura de simulacion: medir throughput de partidas y latencia del motor al ejecutar 100 duelos por oponente.
- Base para bots de estrategia mas complejos: el planificador de defensa y expansion puede extenderse con busqueda mas profunda o aprendizaje.

## Benchmarks y rendimiento

| Oponente | Partidas ganadas | Requisito | Resultado |
|---|---|---|---|
| nearest enemy | 98 / 100 | >= 90 % | PASS |
| random | 100 / 100 | >= 95 % | PASS |

Prueba ejecutada una vez sobre partidas nuevas (semillas 6001-6050, lados intercambiados). El propio autor advierte que estos oponentes son los bots simples incluidos en Kaggle, no jugadores fuertes.

## Requisitos de hardware

- VRAM: no aplica; el bot es codigo Python sin pesos de red.
- GPU: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier maquina capaz de ejecutar Python y `kaggle-environments==1.33.3`.
- Despliegue: ejecucion local con `pip install kaggle-environments==1.33.3` y el motor de Kaggle; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Bot | Tipo | Estrategia | Licencia | Disponibilidad |
|---|---|---|---|---|
| autoteach-planet-wars-bot | Heuristico (reglas + busqueda) | Defensa de ataques en transito y expansion por crecimiento/coste | Apache-2.0 | Hugging Face (repo `ruslanmv/autoteach-planet-wars-bot`) |
| nearest enemy (Kaggle) | Heuristico simple incluido en el entorno | Ataca al planeta enemigo mas cercano | Apache-2.0 (kaggle-environments) | Incluido en `kaggle-environments` |
| random (Kaggle) | Aleatorio | Acciones aleatorias | Apache-2.0 (kaggle-environments) | Incluido en `kaggle-environments` |

No se dispone de datos sobre otros bots comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay aprendizaje ni generalizacion mas alla de las reglas programadas.
- Los oponentes de la prueba son bots simples de Kaggle; el rendimiento frente a jugadores o agentes fuertes no esta medido.
- El autor lo etiqueta como "test world" y "not yet a recommended model".
- Requiere la version exacta `kaggle-environments==1.33.3` para reproducir la prueba.
- El juego Planet Wars no se incluye en el repositorio; debe obtenerse de su pagina oficial.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de licencia.
- No hay informacion sobre sesgos, alucinacion ni soporte multilingue porque no aplica a un bot de juego.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-planet-wars-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Planet Wars en kaggle-environments: https://github.com/Kaggle/kaggle-environments
