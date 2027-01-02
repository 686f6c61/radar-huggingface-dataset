# TavernCompass/BG1-7M

## Resumen

BG1-7M es un transformer pequeno (7,2 millones de parametros segun la model card; 19,3 millones de parametros totales en los metadatos del Hub) entrenado con aprendizaje por refuerzo para jugar la fase de reclutamiento de Hearthstone Battlegrounds. Lo desarrolla TavernCompass, un proyecto que combina un simulador del juego con un entorno de entrenamiento PPO y un banco de pruebas propio, Top4Bench.

El modelo recibe hasta 50 entidades del estado observable por un jugador (tablero, mano, taberna, opciones, rivales y el texto de cada carta) y devuelve una puntuacion para cada una de las 245 acciones legales, ademas de la probabilidad de cada uno de los ocho puestos finales. Su interes radica en que demuestra que una red de 7,2M de parametros, entrenada unos 12 horas en una unica RTX 5060 Ti, alcanza 68,8 puntos en el indice de Top4Bench (100 equivale a quedar siempre primero), frente a los 25,0 del bot programado del motor.

La version actual es v1.1, una continuacion de v1.0 que conserva el comportamiento de juego pero adapta el formato de entrada al codigo vigente desde el 2 de enero de 2027. Es un modelo de investigacion sobre agentes para juegos, no un asistente generalista: no genera texto libre ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno (256 de anchura, 6 capas, 8 cabezas) |
| Parametros totales | 7,2M segun la model card; 19.273.122 en los metadatos de pesos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de hasta 50 entidades con el texto de cada carta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh); el modelo consume texto de cartas |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors y PyTorch (libreria `pytorch`) |

## Arquitectura y entrenamiento

Es un transformer de 256 dimensiones, 6 capas y 8 cabezas de atencion, sin capas especulativas ni mecanismos de atencion lineal. La entrada esta estructurada por entidades: el jugador, el tablero, la mano, la taberna, las opciones disponibles y los rivales, hasta un maximo de 50, junto con el texto de cada carta. La salida tiene dos cabezas: una de valor por accion (245 acciones legales) y otra de valor sobre los ocho puestos finales.

El entrenamiento se hizo con PPO y una funcion de valor sobre los ocho puestos, usando el optimizador Muon para las capas ocultas y 524.288 decisiones por ronda durante 960 rondas, lo que suma unos 504 millones de decisiones en la version v1.0. En cada ronda, la mitad de los asientos juega contra si mismo y contra versiones anteriores, y la otra mitad contra asientos que replican tableros de jugadores reales. El coste declarado es de unas 12 horas en una RTX 5060 Ti, tras ejecuciones previas mas cortas. v1.1 parte de v1.0 y solo cambia el formato de entrada al codigo actual; juega igual que v1.0.

Un dato relevante para interpretar los resultados: durante el entrenamiento se anadio una ayuda en forma de bonificacion hacia subir de nivel a tiempo, refrescar, gastar bien el oro y ahorrar (el bloque `tactics` de `config.json`). Las puntuaciones de Barehand y de la escalera se obtuvieron sin esa ayuda; el resto, con ella.

## Capacidades

- Puntuacion de acciones legales en la fase de reclutamiento de Hearthstone Battlegrounds: 245 salidas por decision.
- Prediccion de la distribucion de puestos finales (ocho clases) como cabeza auxiliar de valor.
- Procesamiento de estado estructurado por entidades (hasta 50) e incorporacion del texto de las cartas en ingles y chino.
- Aprendizaje por refuerzo multiagente: entrenamiento contra si mismo, contra versiones previas y contra tableros de jugadores reales.
- Reentrenamiento: el repositorio del proyecto permite continuar el entrenamiento con partidas reales propias mediante `tcai.ppo` y `tcai.exam`.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural ni generacion de texto libre.
- No tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Analisis de decisiones en una partida concreta: dado un estado observable, el modelo puntua las 245 acciones legales y permite comparar la accion elegida por un jugador humano con las mejor valoradas por la red, util para estudiar errores de linea.
- Evaluacion comparativa de agentes: integrado en Top4Bench, sirve como referencia fija para medir otros bots o politicas bajo el mismo test set y las mismas condiciones de asientos.
- Investigacion en aprendizaje por refuerzo explicable: la cabeza de valor sobre los ocho puestos permite analizar como relaciona la red la calidad de una accion con la probabilidad de entrar en el top 4.
- Estudio de sobreajuste a un parche: las variantes Elite, Takeover, New patch, Barehand y Off-meta de Top4Bench permiten medir la degradacion de la politica ante parches, tableros fuera de meta y lobbies de nivel alto.
- Reentrenamiento con nuevos parches: el proyecto expone `tcai.pull`, `tcai.human` y `tcai.ppo` para incorporar partidas reales y continuar el entrenamiento desde `runs/start.pt` con un coste de hardware doméstico.
- Docencia y experimentacion sobre politicas pequeñas: con 7,2M de parametros y un registro completo de experimentos (incluidos los fallidos) en `EXPERIMENTS.md`, es una base practica para reproducir un ciclo PPO de principio a fin.
- Analisis de estrategia en entornos simulados: la salida de probabilidades por puesto permite cuantificar el riesgo de una decision en terminos de posicion final, no solo de fuerza inmediata del tablero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, marca `verified: false` en el model-index). Metrica: puntos sobre 100, donde 100 es quedar primero en todas las partidas y 0 ultimo en todas. El bot programado del motor obtiene 25,0 puntos.

| Version | Index | Elo | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1.1 | 68,8 | 1629 | 82,2 | 61,8 | 41,0 | 78,1 | 80,7 | 69,2 |

Notas del autor: hasta 70 de los 650 asientos del test set correspondian a tableros contra los que el modelo entreno, sin mejora observada por ello. Barehand y la escalera se midieron sin la ayuda `tactics`; el resto de cifras, con ella.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision de 32 bits, dado el tamano de 7,2M de parametros y la entrada de 50 entidades; no hay cifras oficiales de VRAM publicadas.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento original se ejecuto en una unica RTX 5060 Ti durante unas 12 horas. No se publican requisitos para GPU de centro de datos como A100 o H100.
- Cabe ampliamente en GPU de consumo, incluso en tarjetas de gama baja; el repositorio ocupa 0,2 GB.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama. El uso previsto es el motor del proyecto TavernCompass, con los comandos `tcai.hub`, `tcai.exam` y `tcai.ppo`, y `PYTHONPATH=ARENA:.:..` apuntando a una arena compilada del juego.
- Latencia y throughput: no disponibles de forma directa; la model card indica 524.288 decisiones por ronda en entrenamiento, sin cifras de inferencia.
- Dependencia de codigo: v1.1 requiere el codigo posterior al 2 de enero de 2027 (commit `dcca5cf721b3`); v1.0 necesita el commit `c9ea5d1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BG1-7M v1.1 | 7,2M (model card) / 19,3M (Hub) | Hasta 50 entidades y textos de cartas | Indice 68,8; Elo 1629 en Top4Bench | AGPL-3.0 | Hugging Face `TavernCompass/BG1-7M` |
| BG1-18M v1.0 | 1,8x el tamano de BG1-7M (el 7M es "dos quintos" del 18M) | Misma interfaz de entidades | No disponible para esta version en la informacion | AGPL-3.0 | Hugging Face, espacio TavernCompass |
| Bot programado del motor | No es una red neuronal | Estado del juego | 25,0 puntos en Top4Bench | AGPL-3.0 (codigo) | Repositorio `lihan3238/TavernCompass` |
| Otros agentes de Battlegrounds | No disponible | No disponible | No disponible en la informacion | No disponible | Leaderboard de Top4Bench |

El leaderboard publico de Top4Bench lista todas las redes del proyecto y permite comparar sus puntuaciones por escenario, pero la informacion proporcionada solo detalla las cifras de BG1-7M v1.1.

## Limitaciones y advertencias

- Entrenado con ayuda: el entrenamiento incluyo una bonificacion adicional para subir de nivel a tiempo, refrescar, gastar oro y ahorrar (`tactics`). Las puntuaciones de Barehand y la escalera carecen de esa ayuda.
- Politica poco diversa: con Mechs en el lobby termina como Mechs en el 96% de las partidas y sube de nivel mas tarde que los jugadores humanos.
- Conocimiento anclado a una sola version del juego (260747): no se adapta a parches nuevos sin reentrenamiento.
- Solapamiento parcial con el entrenamiento: hasta 70 de 650 asientos del test set coinciden con tableros vistos en entrenamiento, aunque el autor declara no haber detectado mejora por ello.
- Riesgo de alucinacion: no aplicable en el sentido de generacion de texto libre, pero las puntuaciones de acciones y las probabilidades de puesto son estimaciones de la red, no valores exactos.
- Restriccion de uso: AGPL-3.0, igual que el codigo del proyecto; cualquier obra derivada debe distribuirse bajo la misma licencia, incluido el servicio en red.
- Uso previsto limitado: el autor indica explicitamente que el modelo es para asesorar y para ser estudiado, y pide no construir bots con el.
- Idiomas: solo en y zh, y unicamente en la medida en que afecta al texto de las cartas.
- Dependencia fuerte del entorno: sin la arena compilada y el codigo del proyecto el modelo no puede ejecutarse; la version de la interfaz de entrada esta ligada a commits concretos.
- Resultados no verificados: el model-index marca todas las metricas como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/BG1-7M
- Repositorio del proyecto: https://github.com/lihan3238/TavernCompass
- Commit de codigo requerido: https://github.com/lihan3238/TavernCompass/commit/dcca5cf721b3
- Dataset de evaluacion Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Demo y leaderboard en Hugging Face Spaces: https://huggingface.co/spaces/TavernCompass/Top4Bench
- Ablaciones (incluida `lambda-0.9`): https://huggingface.co/TavernCompass/BG1-Ablations/tree/main/lambda-0.9
- Registro de experimentos: https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Aviso de colaboracion para entrenamiento: https://github.com/lihan3238/TavernCompass/issues/5
