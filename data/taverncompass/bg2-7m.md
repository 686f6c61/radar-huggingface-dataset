# TavernCompass/BG2-7M

## Resumen

BG2-7M es un transformer pequeno (7,2 M de parametros segun la model card; 19,3 M segun los metadatos del Hub) entrenado con aprendizaje por refuerzo para jugar la fase de reclutamiento de Hearthstone Battlegrounds. Lo desarrolla TavernCompass y forma parte de la segunda generacion de su familia de modelos de auto-battler. Dado lo que un jugador puede ver, el modelo puntua cada una de las 245 acciones legales y predice la probabilidad de cada uno de los ocho puestos finales.

El modelo resuelve un problema concreto de IA para juegos: tomar decisiones secuenciales de compra, nivelacion y posicionamiento en un entorno con informacion parcial, donde el objetivo no es ganar la partida sino maximizar el puesto final. Su relevancia ahora radica en que se distribuye junto a Top4Bench, un banco de pruebas con varias particiones (standard, elite, takeover, newpatch, barehand, off-meta) que permite comparar políticas de forma reproducible, y en que su tamano reducido lo hace entrenable y ejecutable en una sola GPU de consumo.

Arquitectura transformer de 256 dimensiones, 6 capas y 8 cabezas, con hasta 50 entidades de entrada y una salida doble (puntuacion por accion y distribucion sobre ocho puestos). El modelo esta entrenado para la version de juego 260747 y se publica bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de ancho, 6 capas, 8 cabezas) |
| Parametros totales | 7,2 M segun la model card; 19.273.122 segun los metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada admite hasta 50 entidades (jugador, tablero, mano, taberna, opciones y oponentes) con el texto de cada carta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 256 dimensiones, 6 capas y 8 cabezas que procesa hasta 50 entidades de estado del juego junto con el texto de cada carta. La cabeza de salida produce dos resultados: una puntuacion para cada una de las 245 acciones legales y una distribucion de probabilidad sobre los ocho puestos finales, que actua como funcion de valor.

El entrenamiento se realizo con PPO sobre un simulador, con una funcion de valor definida sobre los ocho puestos y el optimizador Muon en las capas ocultas. Cada ronda comprende 524.288 decisiones. La version v1.0 se entreno desde pesos aleatorios durante 1920 rondas (aproximadamente 1.000 millones de decisiones), en unas 21 horas sobre una RTX 5060 Ti, antes de una correccion del motor fechada el 2027-01-02. La mitad de los asientos del entrenamiento juega contra si mismo y contra versiones anteriores; la otra mitad contra asientos que replican tableros de jugadores reales. Los hiperparametros estan en config.json y el registro por ronda en training_log.jsonl.

## Capacidades

- Puntuacion de las 245 acciones legales de la fase de reclutamiento a partir de informacion parcial del estado de la partida.
- Prediccion de la probabilidad de cada uno de los ocho puestos finales (cabeza de valor).
- Manejo de estado estructurado con hasta 50 entidades y texto de cartas.
- Soporte de dos idiomas de interfaz: ingles y chino.
- Pensado como asesor y objeto de estudio; puede reentrenarse con el pipeline tcai.ppo de TavernCompass si se dispone de partidas reales propias.
- No dispone de generacion de texto libre, tool calling, vision ni audio.

## Casos de uso

- Asesor de decisiones en directo: el modelo recibe el estado actual de la fase de reclutamiento y devuelve la accion recomendada con su puntuacion, util para analizar lineas de compra y nivelacion.
- Analisis post-partida: confrontar las decisiones tomadas por un jugador con las acciones de mayor puntuacion del modelo para detectar errores en tableros y manos concretos.
- Evaluacion de nuevas politicas: servir como linea base fija en Top4Bench al comparar otro modelo o bot contra las particiones standard, elite o off-meta.
- Investigacion sobre informacion parcial: arrancar desde v1.0 y reentrenar con tcai.ppo para estudiar como evoluciona la politica ante cambios de meta o de version del juego.
- Deteccion de sesgos estrategicos: usar la particion takeover (42,6 puntos) o la tasa del 92% de composiciones de Mechs para estudiar la rigidez del modelo.
- Formacion de jugadores: presentar la distribucion de puestos estimada para ilustrar el riesgo de una linea de tablero antes de comprometer oro o nivelaciones.
- Simulacion de parches: evaluar con la particion newpatch (85,6 puntos) como responde la politica cuando cambian las cartas disponibles.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y el model-index (metrica "Points": 100 equivale a primer puesto en todas las partidas, 0 a ultimo en todas). El bot guionizado del motor obtiene 25,0. Ninguno de los valores figura como verificado.

| Version | Index | Elo | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1.0 | 72,8 | 1674 | 86,0 | 65,2 | 42,6 | 85,6 | 84,5 | 72,9 |

Tarea: reinforcement-learning, fase de reclutamiento de Hearthstone Battlegrounds. Conjunto de evaluacion: Top4Bench, conjunto de prueba del 2027-01-02. Entre 70 de los 650 asientos del conjunto de prueba procedian de tableros vistos durante el entrenamiento, sin que el autor observe ganancia atribuible a ello. No hay resultados de MMLU, HumanEval, GSM8K ni similares por no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: muy reducida por el tamano (7,2 M de parametros segun la model card; repositorio de 0,1 GB), sin cifra oficial de inferencia publicada.
- GPU recomendadas: no hay requisitos publicados para inferencia; el entrenamiento citado en la model card se realizo en una RTX 5060 Ti.
- Cabe en cualquier GPU de consumo, y con ese tamano tambien es viable en CPU. No se especifica una lista oficial de tarjetas.
- Opciones de despliegue: motor propio de TavernCompass (comandos tcai.hub, tcai.exam y tcai.ppo del repositorio), cargando el checkpoint convertido a runs/start.pt. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables en la informacion disponible. La model card solo menciona dos referencias internas de la familia TavernCompass: el bot guionizado del motor, con 25,0 puntos en el indice de Top4Bench, y un modelo de mayor tamano de la misma generacion, que segun el autor gano entre 0,05 y 0,24 puestos en 184 rondas adicionales. No hay cifras publicadas de parametros, contexto ni licencia de ese modelo mayor.

## Limitaciones y advertencias

- Entrenado con asistencia: durante el entrenamiento el programa sumaba una pequena bonificacion por nivelar a tiempo, refrescar, gastar bien el oro y ahorrar (apartado "tactics" de config.json). Las puntuaciones barehand y de escalera son sin esa ayuda; el resto, con ella.
- Politica poco diversa: con Mechs en el lobby termina como Mechs en el 92% de las partidas y sube de nivel mas tarde que los jugadores humanos.
- Conocimiento fijado a una sola version del juego (260747).
- Riesgo de sobreajuste a la meta de entrenamiento: la particion takeover cae a 42,6 puntos frente a los 86,0 de standard.
- Licencia AGPL-3.0, la misma que el codigo del proyecto: lo que se construya a partir del modelo y se publique o se ofrezca como servicio queda sujeto a las obligaciones de la licencia.
- El autor lo destina a asesorar y a ser estudiado y pide explicitamente que no se construyan bots con el.
- Entre 70 de los 650 asientos del conjunto de prueba solapaban con tableros de entrenamiento, aunque el autor no detecta ganancia atribuible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/BG2-7M
- Conjunto de datos Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Space de evaluacion Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
- Repositorio de codigo: https://github.com/lihan3238/TavernCompass
- Registro de experimentos: https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Hilo de entrenamiento colaborativo: https://github.com/lihan3238/TavernCompass/issues/5
