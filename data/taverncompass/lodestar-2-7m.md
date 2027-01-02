# TavernCompass/Lodestar-2-7M

## Resumen

Lodestar-2-7M es una red neuronal pequena basada en transformer (7,2 millones de parametros: 256 de anchura, 6 capas y 8 cabezas de atencion) desarrollada por TavernCompass para jugar la fase de reclutamiento de Hearthstone Battlegrounds. A partir de la informacion visible por un jugador (hasta 50 entidades: jugador, tablero, mano, taberna, opciones y rivales, con el texto de cada carta), el modelo puntua las 245 acciones legales y predice la probabilidad de cada uno de los ocho puestos finales. Es el modelo pequeno de la segunda generacion de la familia y se entreno desde pesos aleatorios con aprendizaje por refuerzo (PPO) en un simulador, optimizando unicamente el puesto final.

Su relevancia reside en que demuestra que un modelo de apenas 7,2 M de parametros, entrenado unas 21 horas en una unica RTX 5060 Ti, alcanza un indice de 72,8 puntos en Top4Bench (donde el bot scriptado del motor obtiene 25,0 y 100 equivale a quedar primero en todas las partidas), con 1674 de Elo. Es un caso de estudio compacto y reproducible de RL aplicado a juegos de auto-battler, con configuracion, registros de entrenamiento y registro de experimentos publicados. Su licencia AGPL-3.0 y su orientacion a asesoramiento y estudio (no a la construccion de bots) condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de anchura, 6 capas, 8 cabezas), aprendizaje por refuerzo con PPO y cabeza de valor sobre los ocho puestos |
| Parametros totales | 7,2 M segun la model card (19.273.122 en los metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada estructurada de hasta 50 entidades, no una ventana de tokens declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (safetensors en el repositorio; el script de carga convierte a `.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer pequeno que recibe una representacion estructurada del estado de la fase de reclutamiento: hasta 50 entidades (jugador, tablero, mano, taberna, opciones y rivales) junto con el texto de cada carta. Produce dos salidas: una puntuacion para cada una de las 245 acciones legales y una distribucion de probabilidad sobre los ocho puestos finales, utilizada como funcion de valor en PPO. El entrenamiento empleo Muon para las capas ocultas y 524.288 decisiones por ronda, durante 1920 rondas (unos mil millones de decisiones). Todas las opciones estan en `config.json`, con los cambios del proceso en `schedule`, y cada ronda documentada en `training_log.jsonl`.

Mitad de los asientos se enfrentaban al propio modelo y a versiones anteriores, y la otra mitad a tableros que reproducen partidas de jugadores reales. El entrenamiento completo llevo unas 21 horas en una sola RTX 5060 Ti antes de la correccion del motor del 2 de enero de 2027. El autor indica que el modelo grande de esta generacion gano entre 0,05 y 0,24 puestos en 184 rondas adicionales (las ultimas 120 con el motor corregido), por lo que continuar el entrenamiento es la primera accion recomendada para este modelo. El modelo corresponde a la version del juego 260747.

## Capacidades

- Puntuacion de las 245 acciones legales de la fase de reclutamiento de Hearthstone Battlegrounds a partir del estado observable por un jugador.
- Prediccion de la distribucion de probabilidad de los ocho puestos finales como funcion de valor.
- Toma de decisiones de un solo paso dentro de un simulador concreto (no es un modelo de lenguaje general: no genera texto libre).
- Evaluacion frente a distintos subconjuntos de Top4Bench: index, standard, elite, takeover, newpatch, barehand y offmeta.
- Comprension del texto de las cartas como parte de la entrada estructurada.
- Capacidad de reentrenamiento y ajuste fino mediante el comando `tcai.ppo` con partidas reales propias.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Evaluacion de politicas de auto-battler: como referencia reproducible en Top4Bench para comparar nuevas politicas de reclutamiento con una linea base de 72,8 puntos de indice, usando el comando `tcai.exam` sobre el conjunto de test.
- Estudio academico de RL: analisis del efecto de la inicializacion desde pesos aleatorios, de la mezcla de oponentes (auto-juego frente a tableros de jugadores reales) y de la recompensa basada solo en el puesto final, con registros completos de cada ronda.
- Investigacion sobre sesgos de politica: el comportamiento documentado (termina como Mechs en el 92 % de las partidas cuando hay Mechs en el lobby y sube de nivel mas tarde que las personas) permite estudiar colapso de estrategia y sobreajuste a un arquetipo.
- Asesoramiento humano durante la fase de reclutamiento: el modelo puede señalar la accion mejor puntuada y la probabilidad estimada de cada puesto, respetando la indicacion del autor de no construir bots automatizados.
- Analisis de cambios de parche: la separacion de `Top4Bench: newpatch` (85,6) frente a `Top4Bench: takeover` (42,6) permite estudiar la robustez de la politica ante cambios de mecánicas y de distribucion de tableros.
- Docencia y prototipado de RL en entornos con accionamiento discreto: con 7,2 M de parametros y 21 horas de entrenamiento en una GPU de gama media, sirve como ejemplo completo de bucle PPO, funcion de valor y evaluacion en un simulador propio.
- Investigacion sobre entrenamiento continuado: reanudar el entrenamiento desde `runs/start.pt` con partidas reales obtenidas mediante `tcai.pull` y `tcai.human` para medir la mejora tras la correccion del motor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre el conjunto de test de Top4Bench del 2 de enero de 2027. Puntuacion de 0 a 100: 100 equivale a quedar primero en todas las partidas y 0 a quedar ultimo en todas. El bot scriptado del motor obtiene 25,0 como referencia.

| Conjunto de Top4Bench | Puntos Lodestar-2-7M |
|---|---:|
| Index | 72,8 |
| Standard | 86,0 |
| Elite | 65,2 |
| Takeover | 42,6 |
| Newpatch | 85,6 |
| Barehand | 84,5 |
| Offmeta | 72,9 |

| Red | Indice | Elo |
|---|---:|---:|
| Lodestar-2-7M | 72,8 | 1674 |

Nota del autor: hasta 70 de los 650 asientos del conjunto de test correspondian a tableros contra los que el modelo entreno, sin mejora observada por ello.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa unos 7,2 M de parametros (del orden de 29 MB en FP32 y 14 MB en FP16); el repositorio completo mide 0,1 GB. La huella real de inferencia no esta documentada.
- GPU recomendadas: el autor indica que el entrenamiento completo (1920 rondas) se realizo en una unica RTX 5060 Ti durante unas 21 horas. Para inferencia, cualquier GPU consumer deberia ser suficiente dado el tamano.
- GPU consumer: cabe sin problemas en GPUs de gama media y baja por el numero de parametros, aunque el consumo dominante sera probablemente el entorno del juego y el almacen del estado, no el modelo.
- Opciones de despliegue: el modelo no se usa como servidor generico; requiere el codigo del proyecto TavernCompass (revision `dcca5cf721b3` de la carpeta `ai`), la variable `PYTHONPATH` apuntando a la carpeta `ARENA` y los comandos `tcai.hub`, `tcai.exam` y `tcai.ppo`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Lodestar-2-7M | 7,2 M | Reclutamiento en Hearthstone Battlegrounds | Indice 72,8; Elo 1674 en Top4Bench | AGPL-3.0 | Hugging Face (pesos y codigo en TavernCompass) |
| Bot scriptado del motor TavernCompass | No aplicable (reglas) | Misma tarea | 25,0 puntos de indice | AGPL-3.0 (mismo repositorio) | Incluido en el motor |
| Modelo grande de la segunda generacion de TavernCompass | No disponible | Misma tarea | Mejora de 0,05 a 0,24 puestos sobre este en 184 rondas | AGPL-3.0 | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de auto-battler en la informacion proporcionada.

## Limitaciones y advertencias

- Aprendizaje con ayuda: durante el entrenamiento el programa anadia una pequena bonificacion al subir de nivel a tiempo, refrescar, gastar bien el oro y ahorrar (parametro `tactics` en `config.json`). Todos los resultados incluyen esa ayuda salvo `Barehand` y la escalera.
- Politica muy estrecha de arquetipo: si hay Mechs en el lobby, termina como Mechs en el 92 % de las partidas, y sube de nivel mas tarde que los jugadores humanos.
- Conocimiento limitado a una unica version del juego (260747); el rendimiento cae a 42,6 puntos en el subconjunto `takeover`.
- Entrenado antes de la correccion del motor del 2 de enero de 2027; conviene reentrenarlo con el motor corregido segun el propio autor.
- Procedencia de los datos de evaluacion: hasta 70 de los 650 asientos del test correspondian a tableros vistos en entrenamiento, sin mejora observada, y las metricas del model-index figuran como no verificadas.
- El modelo no es un modelo de lenguaje: no admite indicaciones en lenguaje natural ni tool calling, y sus entradas dependen del formato exacto del motor.
- Licencia AGPL-3.0: obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de integrarlo en un producto.
- Uso previsto: el autor indica que esta pensado para asesorar y para ser estudiado, y pide expresamente que no se construyan bots con el, lo que puede entrar en conflicto con los terminos de servicio del juego.
- Idiomas: aunque el Hub declara ingles y chino, la entrada real es el texto de las cartas del juego, por lo que las capacidades linguisticas generales no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/Lodestar-2-7M
- Repositorio de codigo: https://github.com/lihan3238/TavernCompass
- Registro de experimentos: https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Peticion de entrenamiento conjunto: https://github.com/lihan3238/TavernCompass/issues/5
- Dataset Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Space y clasificacion de Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
