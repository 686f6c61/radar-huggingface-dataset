# ruslanmv/autoteach-planet-wars-bot

## Resumen

`ruslanmv/autoteach-planet-wars-bot` es un bot para el juego de estrategia Planet Wars (el clasico de la Google AI Challenge, hoy empaquetado en `kaggle-environments`) publicado por Ruslan Magana Vsevolodovna dentro del proyecto BOT-MMORPG-AI. No es un modelo de lenguaje ni una red neuronal entrenada: la propia model card lo describe como un bot escrito a mano basado en reglas y busqueda, que decide movimientos sobre el estado del juego sin pesos aprendidos.

El repositorio es un paquete reproducible de un agente jugable, no un checkpoint de inferencia. Incluye `bot.zip` con el codigo congelado (SHA-256 `805f1f3a2e8a6a1e2fa806f6385bb3630f5d04957bcee5fc6f14ff5fff8d070c`), un manifiesto de partidas (`play_manifest.json`), los registros de la prueba final en `final-test/*.jsonl` y un video `evidence.mp4` con partidas ganadas. El repo ocupa 0,0 GB porque el artefacto es codigo, no tensores.

Su interes es metodologico: ejemplifica un flujo "autoteach" con evaluacion congelada y regla de aceptacion escrita antes del test. El bot gana 98 de 100 partidas contra el bot `nearest_enemy` y 100 de 100 contra el bot aleatorio en semillas 6001-6050 con intercambio de lados. El autor advierte explicitamente que esos rivales son los bots simples integrados en el entorno, no jugadores fuertes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en reglas y busqueda (no es una red neuronal entrenada) |
| Parametros totales | 0 (codigo sin pesos aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (el estado lo define la observacion del entorno `kaggle-environments`) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (el bot no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | No hay pesos; se distribuye codigo en `bot.zip` |

## Arquitectura y entrenamiento

La politica del bot consta de dos reglas descritas en la model card: cada planeta retiene suficientes naves para sobrevivir a los ataques ya en curso, y las naves sobrantes se envian a capturar los planetas que crecen mas rapido con el menor coste en naves. La seleccion de objetivos se apoya en una busqueda (`planner`) sobre el estado del juego. No se documenta ningun proceso de entrenamiento supervisado, RL ni ajuste por preferencias: no hay dataset, ni numero de tokens, ni checkpoints.

La reproducibilidad se apoya en tres piezas: el codigo congelado con hash publicado, el manifiesto `play-package.v1` con todas las partidas de la prueba final y los JSONL por partida. El test se ejecuta con `devtools/planetwars/duel.py --a planner --b nearest_enemy --seeds 6001-6050`, que requiere `pip install kaggle-environments==1.33.3`. La regla de aceptacion (>= 90 % contra `nearest_enemy` y >= 95 % contra `random` en 100 partidas nuevas con lados intercambiados) se declaro antes de ejecutar el test.

## Capacidades

- Toma de decisiones en un juego de estrategia por turnos sobre el mapa de Planet Wars.
- Gestion defensiva: calculo de naves necesarias para repeler ataques ya lanzados contra cada planeta.
- Asignacion ofensiva: priorizacion de objetivos por velocidad de crecimiento y coste de captura.
- Busqueda de planes (`planner`) mas alla de la heuristica inmediata.
- Ejecucion autonoma contra el motor de `kaggle-environments` sin intervencion humana.
- Sin soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Referencia base en competiciones de Planet Wars: sirve como bot rival fuerte frente a los bots incorporados del entorno para medir la calidad de nuevas heuristicas.
- Desarrollo de agentes de juego: el codigo de `bot.zip` es un punto de partida legible para implementar y comparar planificadores propios en el mismo motor.
- Docencia de IA para juegos: el par regla de aceptacion + test congelado con semillas fijas es un ejemplo reutilizable de evaluacion reproducible.
- Pruebas de integracion de `kaggle-environments`: con la version fijada 1.33.3 y el comando `duel.py`, permite verificar que un entorno local instala y ejecuta partidas correctamente.
- Benchmarking de agentes propios: los JSONL de `final-test` y el manifiesto `play-package.v1` permiten replicar exactamente las mismas semillas y condiciones para comparar resultados.
- Material de divulgacion tecnica: `evidence.mp4` y los registros por partida documentan el comportamiento del bot para articulos o tutoriales del proyecto BOT-MMORPG-AI.
- Automatizacion de pruebas de regresion: el hash del codigo y la ventana de semillas fija permiten detectar degradaciones de rendimiento tras cambios en el entorno o en el planificador.

## Benchmarks y rendimiento

| Rival | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|
| `nearest_enemy` (bot integrado de Kaggle) | 98 / 100 | >= 90 % | PASS |
| `random` | 100 / 100 | >= 95 % | PASS |

Condiciones del test: 100 partidas nuevas por rival, semillas 6001-6050, con intercambio de lados. El autor indica como limite honesto que los rivales son los bots simples integrados en el entorno y no jugadores fuertes. No se publican resultados frente a agentes competitivos.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia neuronal. El consumo lo determina el motor `kaggle-environments` y el proceso Python del bot.
- GPU: no se requiere ninguna. Funciona en CPU.
- Ejecucion en equipo de consumo: si, en cualquier maquina capaz de ejecutar Python 3 con `kaggle-environments==1.33.3`.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. La ejecucion es local con `devtools/planetwars/duel.py` y el codigo descomprimido de `bot.zip`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ruslanmv/autoteach-planet-wars-bot` | Bot de reglas y busqueda | 0 | No aplica | 98/100 vs `nearest_enemy`, 100/100 vs `random` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Bot `nearest_enemy` de `kaggle-environments` | Bot heuristico integrado | 0 | No aplica | No disponible | Apache-2.0 | Incluido en el paquete `kaggle-environments` |
| Bot `random` de `kaggle-environments` | Bot aleatorio integrado | 0 | No aplica | No disponible | Apache-2.0 | Incluido en el paquete `kaggle-environments` |

No se dispone de informacion sobre otros agentes publicados para Planet Wars que permitan una comparativa adicional.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, ni cuantizaciones, ni inferencia en el sentido habitual; cualquier expectativa de uso como LLM es invalida.
- Los resultados de 98/100 y 100/100 se miden solo contra los bots simples del entorno, no contra jugadores fuertes; el rendimiento en competicion real no esta caracterizado.
- El bot esta especializado en el mapa y las reglas de Planet Wars; no generaliza a otros juegos sin reescritura.
- No se documentan sesgos, comportamiento multilingue ni riesgo de alucinacion, porque no hay salida en lenguaje natural ni datos de entrenamiento.
- Dependencia de version: el comando de reproduccion fija `kaggle-environments==1.33.3`; versiones distintas del entorno podrian cambiar el resultado.
- El juego no se distribuye en el repositorio; debe obtenerse por separado desde su pagina oficial.
- La licencia Apache-2.0 cubre el codigo del bot; el uso del entorno de juego se rige por la licencia de `kaggle-environments`.
- Repositorio sin adopcion publica (0 descargas, 0 likes): no hay evidencia de mantenimiento ni de soporte mas alla de la publicacion inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-planet-wars-bot
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno del juego (kaggle-environments): https://github.com/Kaggle/kaggle-environments
- Pagina del autor: https://ruslanmv.com
- `final-test`: https://huggingface.co/ruslanmv/autoteach-planet-wars-bot/tree/main/final-test
- `evidence.mp4`: https://huggingface.co/ruslanmv/autoteach-planet-wars-bot/resolve/main/evidence.mp4
