# TavernCompass/Lodestar-1.1-18M

## Resumen

Lodestar-1.1-18M es una red neuronal transformer pequena (18,2 millones de parametros) desarrollada por TavernCompass, entrenada mediante aprendizaje por refuerzo (PPO) para jugar la fase de reclutamiento de Hearthstone Battlegrounds. A partir de la informacion observable por un jugador (como maximo 50 entidades: tablero, mano, taberna, oponentes y el texto de cada carta), el modelo puntua las 245 acciones legales posibles y predice la probabilidad de cada uno de los ocho puestos finales.

El modelo se entrena en un simulador con el objetivo unico del puesto final, y es la version mas fuerte de la primera generacion de Lodestar. Su relevancia radica en que demuestra que una arquitectura compacta (384 dimensiones, 8 capas, 12 cabezas de atencion) puede alcanzar un rendimiento solido en un entorno de juego complejo con un presupuesto de entrenamiento modesto: unas 29 horas en una unica RTX 5070 Ti, tras alcanzar 1.300 millones de decisiones segun la model card.

Ademas, el autor publica el conjunto de evaluacion Top4Bench y el codigo del proyecto, lo que convierte a Lodestar-1.1-18M en una referencia reproducible para estudiar aprendizaje por refuerzo aplicado a juegos de informacion parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ancho 384, 8 capas, 12 cabezas de atencion) |
| Parametros totales | 18,2 millones (metadatos del Hub: 30.340.898 pesos totales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta 50 entidades) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Lodestar-1.1-18M es un transformer de 18,2 millones de parametros con 384 dimensiones ocultas, 8 capas y 12 cabezas de atencion. Recibe como entrada hasta 50 entidades del estado de la partida (el jugador, el tablero, la mano, la taberna, las opciones disponibles y los oponentes), junto con el texto de cada carta, y produce dos salidas: una puntuacion para cada una de las 245 acciones legales y la probabilidad de cada uno de los ocho puestos finales. Esta disenado para la version 260747 del juego.

El entrenamiento utiliza PPO con una funcion de valor sobre los ocho puestos, Muon para las capas ocultas y 524.288 decisiones por ronda. La mitad de los asientos juega contra si mismo y contra versiones anteriores, y la otra mitad contra asientos que siguen tableros de jugadores reales. Lodestar-1.1-18M parte de Lodestar-1-18M (que acumulo 504 millones de decisiones en 960 rondas) y continua el entrenamiento con los mismos ajustes, reglas corregidas y muestras regeneradas hasta alcanzar 1.300 millones de decisiones en 2.480 rondas. El entrenamiento completo requirio aproximadamente 29 horas en una RTX 5070 Ti. Todos los ajustes estan en `config.json` y el registro de rondas en `training_log.jsonl`.

## Capacidades

- Puntuacion de acciones legales en la fase de reclutamiento de Hearthstone Battlegrounds (245 acciones).
- Prediccion de la distribucion de los ocho puestos finales de la partida.
- Procesamiento de hasta 50 entidades de estado con el texto de cada carta como parte de la entrada.
- Aprendizaje por refuerzo con PPO y funcion de valor sobre el puesto final.
- Soporte multilingue limitado a ingles y chino en la documentacion y las etiquetas del modelo.
- Capacidad de ser reentrenado: la model card documenta comandos para examinar el modelo y continuar su entrenamiento con partidas reales.

## Casos de uso

- Asesoramiento en tiempo real durante la fase de reclutamiento: el modelo puntua cada accion legal y predice la probabilidad de cada puesto, lo que permite ofrecer recomendaciones concretas al jugador en cada turno.
- Estudio academico de aprendizaje por refuerzo en juegos de informacion parcial: el codigo, el conjunto Top4Bench y el registro de entrenamiento permiten reproducir y analizar el proceso completo con un presupuesto de calculo reducido.
- Evaluacion de politicas en simuladores: las 245 puntuaciones de accion pueden usarse como funcion de recompensa o como referencia para comparar otras politicas en el mismo entorno.
- Generacion de datos de juego etiquetados: el modelo puede etiquetar estados de partida con la mejor accion esperada y la distribucion de puestos, util para construir conjuntos de datos supervisados.
- Analisis de cambio de version del juego: Top4Bench incluye un subconjunto `newpatch`, lo que permite medir la degradacion del modelo cuando cambian las reglas o el contenido.
- Investigacion sobre generalizacion fuera de distribucion: los subconjuntos `barehand`, `offmeta` y `elite` permiten evaluar el comportamiento en regimenes de juego atipicos.
- Demostracion educativa de un pipeline completo de RL: desde el entorno simulado hasta el despliegue en un overlay experimental.

## Benchmarks y rendimiento

Resultados declarados por el autor en Top4Bench (conjunto de prueba de 2027-01-02). La metrica de puntos se define sobre 100: 100 equivale a quedar primero en todas las partidas y 0 a quedar ultimo en todas. El bot con guion del motor obtiene 25,0.

| Conjunto de prueba | Modalidad | Lodestar-1.1-18M | Lodestar-1-18M |
|---|---|---|---|
| Indice | Index (puntos) | 71,1 | 68,7 |
| Indice | Elo | 1665 | 1636 |
| Estandar | Standard (puntos) | 84,3 | 82,2 |
| Elite | Elite (puntos) | 63,3 | 61,9 |
| Takeover | Takeover (puntos) | 42,6 | 40,6 |
| Nuevo parche | New patch (puntos) | 81,9 | 78,0 |
| Mano vacia | Barehand (puntos) | 82,9 | 80,5 |
| Fuera de meta | Off-meta (puntos) | 71,5 | 69,2 |

Estos resultados no estan verificados de forma independiente. Hasta 70 de los 650 asientos del conjunto de prueba estaban entre los tableros contra los que el modelo se entreno, aunque segun el autor no se ha observado ganancia por ello.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (18,2 millones de parametros, menos de 0,1 GB en precision de 32 bits); no se han publicado cifras oficiales.
- GPU recomendadas para entrenamiento: una unica RTX 5070 Ti fue suficiente para aproximadamente 29 horas de entrenamiento completo; no hay datos publicados sobre A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo actual, asi como en CPU para inferencia puntual.
- Opciones de despliegue: el modelo se ejecuta con el codigo del proyecto TavernCompass (checkout `dcca5cf721b3`, directorio `ai/`), que incluye los comandos `tcai.hub`, `tcai.exam` y `tcai.ppo`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top4Bench (indice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lodestar-1.1-18M | 18,2 M | hasta 50 entidades | 71,1 | AGPL-3.0 | Hugging Face + GitHub |
| Lodestar-1-18M | 18,2 M | hasta 50 entidades | 68,7 | AGPL-3.0 | Hugging Face |
| Bot con guion del motor | no disponible | no disponible | 25,0 | misma del proyecto | incluido en el motor |

No se dispone de informacion sobre otros modelos comparables en la misma tarea.

## Limitaciones y advertencias

- Durante el entrenamiento el programa anadio ayuda a nivelar a tiempo, refrescar, gastar oro correctamente y ahorrar (`tactics` en `config.json`). Las puntuaciones `Barehand` y de la escalera se obtuvieron sin esa ayuda; el resto de puntuaciones, con ella.
- Conocimiento de una unica estrategia: cuando hay Mechs en el lobby termina como Mechs en el 96 % de las partidas, y sube de nivel mas tarde que los jugadores humanos.
- Conocimiento limitado a una unica version del juego (260747).
- El uso previsto es asesorar y servir de objeto de estudio; la model card pide expresamente no construir bots con el modelo.
- Riesgo de sobreajuste a los tableros de entrenamiento: hasta 70 de los 650 asientos del conjunto de prueba procedian de tableros usados durante el entrenamiento.
- Licencia AGPL-3.0: cualquier uso distribuido o en red de modificaciones puede estar sujeto a obligaciones de copyleft; conviene revisar las implicaciones antes de un uso comercial.
- No se han publicado datos de cuantizacion ni de latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/Lodestar-1.1-18M
- Repositorio GitHub: https://github.com/lihan3238/TavernCompass (checkout `dcca5cf721b3`)
- Conjunto de datos Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Demo Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
- Ablaciones Lodestar-1: https://huggingface.co/TavernCompass/Lodestar-1-Ablations/tree/main/lambda-0.9
- README en chino: https://huggingface.co/TavernCompass/Lodestar-1.1-18M/blob/main/README_zh.md
