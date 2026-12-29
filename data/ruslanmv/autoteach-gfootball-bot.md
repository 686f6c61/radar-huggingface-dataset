# ruslanmv/autoteach-gfootball-bot

## Resumen
AutoTeach · Google Research Football: Striker es un bot escrito a mano (reglas y busqueda, no una red neuronal entrenada) que juega partidos completos de 11 contra 11 en Google Research Football 2.10.2. Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI, bajo licencia Apache-2.0. El bot controla unicamente al jugador mas cercano al balon, mientras el motor del juego mueve a los otros diez companeros.

Antes de cada accion compara ocho direcciones de carrera y todos los pases disponibles, evaluando la distancia a una posicion de disparo, que rivales pueden llegar antes, si el companero esta libre y en posicion legal (onside). Dispara cuando esta dentro de aproximadamente un tercio del campo rival y gestiona saques iniciales, corners, faltas, saques de banda y penaltis.

Es relevante como referencia reproducible de IA para videojuegos sin entrenamiento profundo: el repositorio incluye el codigo congelado (`bot.zip`), el manifiesto de pruebas, los registros JSONL del test final y un video de evidencia. El resultado declarado es 20/20 victorias contra el nivel easy, 12/20 contra medium y una diferencia de goles de +27 (36:9) frente a medium. No es un modelo de lenguaje: el repositorio no contiene pesos ni modelo entrenado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda heuristica (no es una red neuronal); controla 1 jugador y el motor mueve los otros 10 |
| Parametros totales | no disponible (no hay pesos entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el artefacto es `bot.zip` con codigo Python congelado (sha256 `15a5d04d47935d715bd7be5850501f13575050ac608a80746e65897484bdd384`) |

## Arquitectura y entrenamiento
El agente es una politica determinista escrita a mano, no un modelo entrenado. En cada paso evalua 8 direcciones de movimiento y todas las opciones de pase, con criterios de distancia al disparo, tiempo de llegada de los rivales y legalidad/onside del receptor, y decide disparar dentro de aproximadamente un tercio del campo contrario. Incluye rutinas especificas para situaciones a balon parado: saques iniciales, corners, faltas, saques de banda y penaltis.

No hay entrenamiento supervisado, RL, RLHF ni DPO. Los umbrales numericos se eligieron manualmente en partidos de practica. El repositorio declara como "frozen bot code" el archivo `bot.zip` y distribuye, ademas, `play_manifest.json` (formato play-package.v1), archivos `final-test/*.jsonl` con una linea por partido y `evidence.mp4` con partidos ganados.

## Capacidades
- Control en tiempo real de un agente individual en Google Research Football 2.10.2 (11v11), con el motor controlando a los otros diez jugadores.
- Evaluacion en cada tick de 8 direcciones de carrera y de todas las opciones de pase.
- Decision de disparo dentro de aproximadamente un tercio del campo rival.
- Comprension de geometria del juego: distancia a zonas de disparo, tiempos de llegada de rivales, receptores libres y fuera de juego (onside).
- Gestion de reinicios y balones parados: saques iniciales, corners, faltas, saques de banda y penaltis.
- Script reproducible de evaluacion (`devtools/gfootball/duel.py`) con niveles easy y medium y rangos de semillas (por ejemplo, `--seeds 5001-5020`).
- No dispone de generacion de texto, vision, audio, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso
- Baseline de evaluacion en investigacion de IA para juegos: sirve como referencia sin entrenamiento contra la que comparar agentes RL o modelos entrenados en Google Research Football, gracias al protocolo de test preinscrito y reproducible.
- Tests de regresion del entorno de simulacion: al ser determinista y congelado, permite detectar cambios de comportamiento del motor al actualizar versiones o recompilar desde fuente.
- Generacion de demos y contenido: los partidos grabados (`evidence.mp4`) y los JSONL del test final se pueden usar para videos, material docente o presentaciones de proyectos de IA para juegos.
- Punto de partida para sistemas multiagente: con la misma logica se pueden construir controladores para mas jugadores del mismo equipo o para rivales artificiales fuera del AI integrado del juego.
- Investigacion educativa sobre planificacion y busqueda: su politica heuristica ilustra tecnicas de evaluacion de acciones y geometria del juego sin requerir GPU ni entrenamiento.
- Integracion en pipelines de benchmarks propios de juegos: el formato play-package.v1 y los JSONL por partido permiten agregar resultados de forma automatizada junto a otros bots del mismo proyecto BOT-MMORPG-AI.

## Benchmarks y rendimiento
| Prueba | Resultado | Umbral |
|---|---|---|
| Victoria vs nivel easy (20 partidos nuevos) | 20 / 20 | >= 70 % para PASS |
| Victoria vs nivel medium (20 partidos nuevos) | 12 / 20 | sin umbral de victorias |
| Diferencia de goles vs medium | +27 (36:9, 6 empates) | > 0 |
| Nivel hard | No probado | no aplica |

Veredicto declarado por el autor: PASS. Los criterios se fijaron antes del test (al menos 14 victorias de 20 en easy y diferencia de goles positiva en medium).

## Requisitos de hardware
- GPU: no son necesarias. El bot es Python puro con busqueda sobre el estado del juego; el requisito real es CPU para el motor y, especialmente, para el renderizado.
- VRAM estimada: no aplica (no hay pesos de red neuronal).
- Motor: Google Research Football 2.10.2 compilado desde fuente en Linux con `sh devtools/gfootball/setup.sh`, que crea un entorno virtual en `.dev-data/sims/venv-gfootball`.
- Ejecucion de la evaluacion: `.dev-data/sims/venv-gfootball/bin/python devtools/gfootball/duel.py --agent agent_v6 --level easy --seeds 5001-5020`.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante `bot.zip` desempaquetado y ejecutado con el motor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Sistema | Tipo | Control | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach Striker (este bot) | Reglas y busqueda | 1 jugador, el mas cercano al balon | 20/20 vs easy, 12/20 vs medium, +27 vs medium | Apache-2.0 | Hugging Face, dentro del proyecto BOT-MMORPG-AI |
| AI integrada de Google Research Football (easy/medium/hard) | Reglas del propio juego | Equipo completo | Sin datos publicados en esta informacion; es el rival del test | Apache-2.0 (motor y AI) | Incluida en el juego |
| Agentes RL entrenados de la comunidad en Google Research Football | Redes neuronales | Equipo completo | no disponible | variable | no disponible |

No se dispone de datos de agentes RL comparables verificables en la informacion proporcionada.

## Limitaciones y advertencias
- Solo controla al jugador mas cercano al balon; el motor mueve a los otros diez, por lo que no es un bot de equipo completo.
- Los umbrales numericos se ajustaron a mano en partidos de practica y no existe un proceso de entrenamiento generalizado; el comportamiento fuera de la distribucion de niveles probados puede degradarse.
- El nivel hard no se ha probado; los resultados solo cubren easy y medium contra la AI integrada.
- Es un bot determinista sin adaptacion online frente a rivales no previstos (por ejemplo, otros bots o humanos): no hay aprendizaje ni memoria de partido.
- Restriccion practica: requiere Google Research Football 2.10.2 compilado desde fuente en Linux; no se proporciona el juego en el repositorio, solo el codigo del bot y artefactos de evidencia.
- No hay datos de idiomas, benchmarks estandar (MMLU, HumanEval, GSM8K) ni rendimiento medido de latencia, al no tratarse de un modelo de lenguaje.
- Licencia Apache-2.0 para el codigo del bot; el motor Google Research Football se distribuye tambien con Apache-2.0, pero debe obtenerse de su pagina oficial.
- El repositorio no contiene pesos, por lo que el termino "modelo" aqui designa codigo congelado, no un artefacto entrenado; verificarlo antes de integrarlo en un pipeline de modelos.

## Enlaces
- Hugging Face: https://huggingface.co/ruslanmv/autoteach-gfootball-bot
- Juego Google Research Football: https://github.com/google-research/football
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Autor: https://ruslanmv.com
