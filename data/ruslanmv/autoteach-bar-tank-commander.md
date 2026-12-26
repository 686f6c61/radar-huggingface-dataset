# ruslanmv/autoteach-bar-tank-commander

## Resumen

AutoTeach · Beyond All Reason: Tank Commander es un bot ejecutable para el videojuego de estrategia en tiempo real Beyond All Reason (BAR). Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI, que agrupa bots para juegos y entornos interactivos. No es una red neuronal entrenada: tal como indica el autor, es un bot escrito a mano basado en reglas y busqueda, por lo que no tiene parametros ni pesos asociados en el sentido habitual de un modelo de lenguaje.

El bot juega como un jugador normal a traves de los widgets del motor del juego y ve unicamente lo que veria un jugador humano: construye minas, centrales de energia, factorias y torretas de defensa, y lanza ataques coordinados con bombarderos contra el comandante enemigo. Aproximadamente 40 de sus valores numericos se ajustaron empiricamente mediante partidas de prueba.

Su relevancia esLimitada y de nicho: sirve como referencia reproducible de como construir y validar un bot de estrategia con un criterio cuantitativo de exito preestablecido (ganar al menos 12 de 20 partidas nuevas contra BARb en nivel medio). El repositorio ocupa 0,1 GB e incluye codigo, manifiestos y evidencia en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda (no es una red neuronal entrenada) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; el codigo se distribuye como `bot.zip` junto con el motor del juego |

## Arquitectura y entrenamiento

La model card aclara expresamente que se trata de un bot escrito a mano, con reglas y busqueda, no de una red neuronal entrenada. La logica de juego se ejecuta como complemento (widget) del motor de Beyond All Reason, de modo que interactua con el juego a traves de la misma interfaz que un jugador y respeta la restriccion de informacion parcial del mapa.

No existe por tanto un entrenamiento con tokens, RLHF ni DPO. El ajuste se realizo mediante partidas de practica: aproximadamente 40 numeros del bot fueron calibrados empiricamente. De forma complementaria, el proyecto fija un protocolo de evaluacion preestablecido: 20 partidas nuevas de 30 minutos (semillas 5001 a 5020, con posiciones iniciales intercambiadas) contra el AI nativo BARb en nivel medio, sobre el mapa Red Comet Remake 1.8, con el umbral de exito fijado en 12 victorias antes de ejecutar la prueba.

## Capacidades

- Juega una faccion completa como un jugador, ejecutando la economia de base: minas, energia y factorias.
- Construye defensas y torretas de armamento de forma automatizada.
- Produce bombarderos y ejecuta una estrategia concreta de ataque relampago contra el comandante enemigo (aproximadamente 13 bombarderos en la oleada).
- Opera con informacion parcial, igual que un jugador humano.
- No dispone de capacidades de lenguaje natural, razonamiento general, vision artificial, codigo ni tool calling.

## Casos de uso

- Investigacion en bots de estrategia: permite disponer de un bot ejecutable y versionado que sirve como linea base reproducible para comparar algoritmos, dado que incluye semillas concretas, manifiestos de partidas y hash SHA-256 del codigo congelado.
- Validacion de entornos de simulacion: su protocolo de prueba (20 partidas, umbral fijado de antemano) sirve como ejemplo metodo para evaluar agentes en entornos con aleatoriedad y sin sobreajuste a un unico caso.
- Generacion de datos de partidas: `final-test/*.jsonl` y `play_manifest.json` documentan una partida por linea, utiles como corpus de trazas para estudios de comportamiento o de reproduccion.
- Entretenimiento en partidas locales offline: al ser ejecutable contra el juego original y no requerir servicio en la nube, se puede usar en partidas de practica o como sparring.
- Docencia y divulgacion tecnica: el flujo de "codigo congelado + video de evidencia + script de repeticion" es un material didactico util para ensenar verificacion empirica de agentes.
- Punto de partida para desarrollo de bots propios: el codigo Apache-2.0 bajo `devtools/bar_commander/play.py` permite extender la logica de reglas y busqueda a otras estrategias o mapas.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las de la propia evaluacion final del bot contra el AI nativo BARb.

| Prueba | Resultado | Observaciones |
|---|---|---|
| BARb:medium, Red Comet Remake 1.8, semillas 5001-5020 | 13 / 20 victorias (65 %) | Umbral 60 %; veredicto PASS |
| Version inicial del bot (numeros elegidos a mano) | 2 / 20 victorias | Referencia de comparacion interna |
| BARb:hard (partidas de practica) | 0 / 6 victorias | Derrota sistematica frente a este nivel |
| Partida de evidencia (semilla 5014) | Victoria en 10,9 minutos | Grabada en `evidence.mp4` |

El autor advierte de que un 13/20 corresponde a un intervalo de confianza aproximado del 41 % al 85 % en tasa de victoria real. No hay datos de benchmarks estandar de modelos (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: al no ser un modelo neuronal, no necesita VRAM para pesos ni cuantizacion.
- Se ejecuta dentro de Beyond All Reason, por lo que los requisitos son los del propio juego (motor 2026.09.03, version de juego test-32347), con GPU grafica estandar para el motor 3D.
- Despliegue local offline; el empaquetado es un `bot.zip` que se descomprime y se ejecuta con el motor.
- La repeticion de la evaluacion se lanza con `python devtools/bar_commander/play.py --final`.
- Latencia y throughput no disponibles; el dato temporal disponible es que una partida ganada se resolvio en 10,9 minutos de tiempo de juego.

## Comparativa con modelos similares

| Bot / modelo | Tipo | Licencia | Contexto / entorno | Rendimiento publicado |
|---|---|---|---|---|
| Tank Commander (este) | Reglas y busqueda, escrito a mano | Apache-2.0 | Beyond All Reason, informacion parcial | 13/20 frente a BARb medium; 0/6 frente a BARb hard |
| BARb (AI integrada del juego) | AI nativa del motor de BAR | La del motor y el juego (GPL) | Beyond All Reason, acceso completo al estado | Nivel medio y dificil como referencia del propio juego |
| BOT-MMORPG-AI (proyecto marco) | Marco de generacion de bots | Apache-2.0 | Enfoque generalista sobre juegos | No disponible a nivel comparativo |

No se dispone de datos homogeneos de otros bots de BAR en la informacion proporcionada.

## Limitaciones y advertencias

- Generalizacion muy limitada: el resultado positivo se obtuvo en un unico mapa, contra un unico nivel de oponente y con una unica composicion de ejercito.
- Estrategia unica: gana mediante un plan de bombarderos contra el comandante enemigo; no compite mejor en combate de tanques, segun el propio autor.
- Caida clara frente a oponentes fuertes: perdio las 6 partidas de practica contra BARb en nivel dificil.
- Muestra pequena: 13 victorias de 20 suponen un intervalo de confianza aproximado de 41 % a 85 %; no hay evidencia estadistica solida de reproducibilidad.
- No es un modelo entrenado: no se puede usar como LLM ni como red neuronal; el estudio de pesos, cuantizacion o fine-tuning no aplica.
- Dependencia de versiones exactas del motor (2026.09.03) y del juego (test-32347) para reproducir la evaluacion.
- La licencia Apache-2.0 cubre el codigo del bot; el juego Beyond All Reason y su motor se distribuyen bajo GPL y no estan incluidos en el repositorio, por lo que su uso queda sujeto a las condiciones de dicho proyecto.
- Sesgos y riesgos de alucinacion no aplicables en el sentido de un LLM; el riesgo equivalente es de fragilidad ante cambios del juego o del mapa.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-bar-tank-commander
- Beyond All Reason (juego oficial): https://www.beyondallreason.info/
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Dataset de videos de tutoriales: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos
- Documentacion de la tarea: `docs/bar-commander-task.md` (dentro del repositorio del proyecto)
- Evidencia en video: `evidence.mp4` (en el repositorio de Hugging Face)
