# TavernCompass/Apotheosis-1-7M

## Resumen

Apotheosis-1-7M es un modelo transformer pequeno desarrollado por TavernCompass, disenado para jugar la fase de reclutamiento (recruit phase) de Hearthstone Battlegrounds. El modelo puntua cada accion legal desde la perspectiva de la informacion visible por un jugador y predice la posicion final en la partida. Se entrena desde cero mediante aprendizaje por refuerzo (PPO), con el objetivo de quedar primero en lugar de simplemente quedar bien.

El modelo tiene 7,2M de parametros entrenables (256 de anchura, 6 capas, 8 cabezas de atencion), aunque la ficha de Hugging Face refleja 19,3M de parametros totales porque incluye dos tablas fijas con la informacion y propiedades de las cartas, que no se entrenan. Acepta hasta 50 entidades como entrada (jugador, tablero, mano, taberna, opciones y oponentes, junto con el texto de cada carta) y produce puntuaciones para 245 acciones y probabilidades para las ocho posiciones finales.

Su relevancia radica en que demuestra que un modelo de apenas 7,2M de parametros puede superar a redes de 18M en su dominio especifico, con una arquitectura y un entrenador compartidos con el proyecto TavernCompass. Ademas, el modelo viene acompanado del benchmark Top4Bench, que permite evaluar el rendimiento en la fase de reclutamiento de Hearthstone Battlegrounds bajo distintas condiciones de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de anchura, 6 capas, 8 cabezas de atencion) |
| Parametros totales | 19,3M en el Hub (7,2M entrenables; el resto son dos tablas fijas de cartas no entrenadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. La entrada admite hasta 50 entidades (jugador, tablero, mano, taberna, opciones y oponentes) junto con el texto de cada carta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt); el repositorio usa safetensors como etiqueta y libreria pytorch |

## Arquitectura y entrenamiento

El modelo es un transformer de 6 capas con anchura de 256 y 8 cabezas de atencion, con 7,2M de parametros entrenables. Recibe hasta 50 entidades como entrada: el jugador, el tablero, la mano, la taberna, las opciones disponibles y los oponentes, junto con el texto de cada carta. Produce dos salidas: una puntuacion para cada una de las 245 acciones legales y una distribucion de probabilidad sobre las ocho posiciones posibles de la partida. El motor, la arquitectura y el entrenador proceden del proyecto TavernCompass, mientras que la funcion de recompensa y el calendario de entrenamiento son propios de esta version.

El entrenamiento se realizo desde cero con PPO (Proximal Policy Optimization) durante 3520 rondas, lo que equivale a 1,85 mil millones de decisiones. La version 1.0 se entreno con un formato de entrada anterior y se convirtio al formato actual del codigo; esa misma conversion transforma la version 1.1 de Lodestar-1.1-18M en su version publicada 1.2, capa por capa. La version del juego cubierta es la 260747.

## Capacidades

- Evaluacion de acciones legales: puntua cada una de las 245 acciones disponibles durante la fase de reclutamiento de Hearthstone Battlegrounds.
- Prediccion de posicion final: estima la probabilidad de cada una de las ocho posiciones finales de la partida.
- Toma de decisiones basada en informacion parcial: opera con la informacion visible por un jugador, no con el estado completo del juego.
- Procesamiento de texto de cartas: incorpora la descripcion textual de las cartas como parte de la entrada del modelo.
- Juego auto-battler: optimizado para el formato Battlegrounds de Hearthstone.
- Multilingue en ingles y chino.
- No soporta tool calling ni function calling.
- No implementa modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Agente de juego automatico en Hearthstone Battlegrounds: el modelo puede integrarse como controlador de la fase de reclutamiento para seleccionar acciones de forma autonoma, gracias a que puntua las 245 acciones legales y predice la posicion final con hasta 50 entidades de contexto.
- Evaluacion comparativa de politicas de juego: Top4Bench permite medir el rendimiento del modelo frente a otras redes (Lodestar) en escenarios como Standard, Elite, Takeover, New patch, Barehand y Off-meta, facilitando la comparacion objetiva de estrategias.
- Entrenamiento de otros agentes mediante inicializacion: el modelo puede usarse como punto de partida para entrenar politicas propias con PPO, tal como muestra el comando `tcai.ppo --init runs/apotheosis.pt`, reduciendo el coste de entrenar desde cero.
- Investigacion en aprendizaje por refuerzo con informacion parcial: el escenario de Battlegrounds ofrece un entorno complejo con multiples agentes, cartas y estados cambiantes, util para estudiar tecnicas de RL como PPO en dominios de juego con gran ramificacion de acciones.
- Herramienta de analisis de partidas: las puntuaciones por accion y las probabilidades de posicion final pueden usarse para generar recomendaciones o explicaciones sobre decisiones concretas durante la fase de reclutamiento.
- Simulacion y estudio de estrategias en la fase de reclutamiento: el modelo permite explorar como distintas condiciones de tablero, mano o taberna afectan las decisiones optimas, con aplicaciones en investigacion sobre toma de decisiones secuenciales.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index corresponden a la tarea "Hearthstone Battlegrounds, recruit phase" sobre el dataset Top4Bench (test set 2027-01-02). La metrica "Points" usa 100 como primer puesto en todas las partidas y 0 como ultimo.

| Player | Index | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Apotheosis-1-7M v1.0** | **77,1** | **89,9** | **72,0** | **43,3** | **89,5** | **88,6** | **79,1** |
| Lodestar-2-7M | 72,8 | 86,0 | 65,2 | 42,6 | 85,6 | 84,5 | 72,9 |
| Lodestar-1.1-18M | 71,1 | 84,3 | 63,3 | 42,6 | 81,9 | 82,9 | 71,5 |

Frecuencia de primer puesto:

| Player | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|
| **Apotheosis-1-7M v1.0** | **62,9%** | **29,9%** | **11,6%** | **61,5%** | **59,8%** | **45,3%** |
| Lodestar-2-7M | 47,2% | 15,2% | 9,9% | 46,3% | 42,4% | 29,5% |
| Lodestar-1.1-18M | 40,9% | 11,1% | 9,6% | 36,0% | 36,6% | 23,6% |

En cuatro asientos en las mismas 512 mesas, Apotheosis-1-7M promedia la posicion 4,26 frente a 4,74 de Lodestar-1.1-18M. No se ha enfrentado a otras redes de la escalera, por lo que no se proporciona Elo.

Sobre el solapamiento con el conjunto de prueba: de sus 1359 tableros con cuatro o mas esbirros, 18 (1,3%) estaban en las partidas de entrenamiento, casi todos procedentes de 72 partidas propias del autor que se entrenaron sin reservar ninguna. Otro 92% estaban entre los tableros reservados para comparar rondas durante el entrenamiento.

Rendimiento en juego tardio (ataque mas salud del tablero completo, de los que siguen vivos):

| | Lodestar-1.1-18M | Apotheosis-1-7M | Jugadores reales |
|---|---:|---:|---:|
| Turno 10, mediana | 505 | 568 | 425 |
| Turno 12, mediana | 1.222 | 1.733 | 1.262 |
| Turno 14, mediana | 2.053 | 3.358 | 3.229 |
| Turno 14, decimo mas grande, desde | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 7,2M de parametros entrenables y el repositorio ocupa 0,1 GB, por lo que la inferencia cabe en practicamente cualquier GPU. No se han publicado cifras especificas de VRAM.
- GPU recomendadas: no disponible. Dado el tamano del modelo, no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual; tambien puede ejecutarse en CPU.
- Opciones de despliegue: el autor indica ejecucion con el codigo del proyecto TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`), no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Index Top4Bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Apotheosis-1-7M v1.0 | 7,2M entrenables (19,3M con tablas fijas) | No disponible (hasta 50 entidades) | 77,1 | AGPL-3.0 | Hugging Face |
| Lodestar-2-7M | 7M (segun nombre) | No disponible | 72,8 | No disponible | Publicado en la comparativa del autor |
| Lodestar-1.1-18M | 18M (segun nombre) | No disponible | 71,1 | No disponible | Publicado en la comparativa del autor |

Apotheosis-1-7M supera a ambos modelos Lodestar en todas las categorias de Top4Bench, incluyendo un indice de 77,1 frente a 72,8 y 71,1 respectivamente, a pesar de tener un numero de parametros entrenables sustancialmente menor que Lodestar-1.1-18M.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible, aunque el modelo no es generativo de texto libre, sino un puntuador de acciones.
- Limitaciones de contexto o idioma: el modelo admite hasta 50 entidades como entrada y esta limitado a la version del juego 260747 y a la fase de reclutamiento de Hearthstone Battlegrounds. Solo soporta ingles y chino.
- Restricciones de licencia: AGPL-3.0, lo que impone obligaciones de copyleft para uso en red y distribucion. Es necesario revisar las implicaciones para uso comercial.
- El autor advierte que no se ha enfrentado a otras redes de la escalera, por lo que no hay dato de Elo.
- Solapamiento con el conjunto de prueba: un 1,3% de los tableros de prueba (18 de 1359) aparecieron en las partidas de entrenamiento, y otro 92% estaban entre los tableros reservados durante el entrenamiento, lo que puede inflar ligeramente los resultados.
- No se han proporcionado datos de latencia, throughput ni requisitos de VRAM especificos.
- Depende del codigo y el motor del proyecto TavernCompass para generar las entradas y ejecutar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/Apotheosis-1-7M
- Repositorio de TavernCompass: https://github.com/lihan3238/TavernCompass
- Dataset Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Space Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
