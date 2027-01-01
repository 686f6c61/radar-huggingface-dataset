# TavernCompass/bg-recruit-18m

## Resumen

TavernCompass-BG1-18M es una red neuronal transformer de 18,4 millones de parámetros entrenada mediante aprendizaje por refuerzo (PPO) para jugar la fase de reclutamiento de Hearthstone Battlegrounds, el modo auto-battler de Hearthstone. El modelo, desarrollado por TavernCompass, recibe el estado visible de un jugador (tablero, mano, taberna, opciones y rivales, con el texto de cada carta) y devuelve una puntuación para cada una de las 245 acciones legales, además de una distribución sobre los ocho puestos finales posibles. Es la red que respalda el asistente de TavernCompass, un overlay de código abierto para este juego.

La relevancia del modelo radica en su enfoque: entrenamiento completamente en simulador, optimizando únicamente el puesto final en la partida y ejecutado en una sola GPU de consumo, con un resultado de 1,568 de puesto medio en el examen "fair" y un índice Top4Bench de 83,0 en la versión v1.1. El repositorio de pesos ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia AGPL-3.0, con soporte de inglés y chino en la documentación y las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (384 de anchura, 8 capas, 12 cabezas de atencion) |
| Parametros totales | 18,4 M segun la model card (30.477.602 segun los metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; la entrada se estructura como hasta 50 entidades del estado de juego |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (etiquetas de idioma del Hub y model card) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch y safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

La red es un transformer compacto de 18,4 millones de parámetros con 384 de dimensión, 8 capas y 12 cabezas de atención. La entrada es el estado del juego tal como lo percibe un jugador, codificado como hasta 50 entidades (el jugador, el tablero, la mano, la taberna, las opciones y los oponentes, incluyendo el texto de cada carta). La salida combina dos cabezales: una puntuación por cada una de las 245 acciones legales y una distribución de probabilidad sobre los ocho puestos finales de la partida. El modelo está entrenado para la versión 26.07.47 del juego.

El entrenamiento se realizó por aprendizaje por refuerzo con PPO en un simulador del juego, optimizando exclusivamente el puesto final obtenido. La versión v1.0 partió de un modelo de ablación denominado `lambda-0.9` ensanchado a la configuración 384x8, y se entrenó durante 960 rondas, lo que equivale a 504 millones de decisiones. La versión v1.1 continuó desde v1.0 con los mismos ajustes, reglas corregidas y muestras regeneradas, hasta alcanzar 2480 rondas y 1300 millones de decisiones; es la versión más fuerte de esta generación. No se documenta uso de RLHF, DPO ni datos de texto general fuera del simulador.

## Capacidades

- Evaluación de acciones: puntúa cada una de las 245 acciones legales de la fase de reclutamiento de Hearthstone Battlegrounds.
- Predicción de puesto: emite una distribución de probabilidad sobre los ocho puestos finales posibles de la partida.
- Procesamiento de estado estructurado: consume hasta 50 entidades del estado del juego, incluyendo el texto de las cartas.
- Soporte de asistentes de partida: integrado en el overlay TavernCompass, que muestra recomendaciones al jugador en tiempo real.
- Funcionamiento autónomo y guiado: la evaluación incluye pistas denominadas "guided", "start", "midway", "suited", "fair", "hard" y "unseen", lo que sugiere distintos niveles de asistencia o dificultad del escenario.
- No dispone de capacidad de generación de texto libre, tool calling, capacidades multimodales ni razonamiento de propósito general: está especializado exclusivamente en la tarea de juego.
- Soporte multilingüe: la documentación y las etiquetas cubren inglés y chino.

## Casos de uso

- **Asistente en tiempo real para Hearthstone Battlegrounds**: mediante el overlay TavernCompass, el modelo evalúa las acciones disponibles en cada turno de reclutamiento y recomienda la mejor jugada con la puntuación más alta; su tamaño reducido permite ejecutarlo en local sin latencia perceptible.
- **Entrenamiento de bots del modo auto-battler**: el modelo puede inicializar y acelerar el entrenamiento de nuevos agentes mediante `tcai.ppo --init`, sirviendo de red de partida para experimentos de RL con menos muestras.
- **Investigación en aprendizaje por refuerzo en juegos de información parcial**: la arquitectura y las versiones documentadas (v1.0 y v1.1) aportan un caso reproducible de entrenamiento PPO con recompensa basada en el puesto final.
- **Evaluación comparativa de agentes en simulador**: los exámenes "fair", "hard", "unseen", "start", "guided", "midway" y "suited" permiten medir de forma controlada agentes propios contra un oponente de referencia con un índice Top4Bench y un Elo calculado.
- **Análisis de posicionamiento en tablero**: la distribución de puestos finales puede utilizarse para herramientas que estiman la probabilidad de top-4 o de victoria a partir de una situación concreta de la partida.
- **Ablaciones y experimentos de diseño de la red**: los repositorios de ablaciones publicados permiten estudiar la influencia de la anchura, la profundidad y la configuración de entrenamiento sobre el rendimiento final.
- **Reentrenamiento con reglas actualizadas**: aunque el modelo está anclado a la versión 26.07.47, el código del proyecto permite afinar el modelo sobre nuevos datos del simulador cuando cambien las reglas del juego.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor del modelo y no están verificados de forma independiente. Todos los valores de "mean placement" pertenecen al examen de TavernCompass indicado, en la fase de reclutamiento y con escala de 1 a 8 (menor es mejor).

| Examen | Puesto medio (1 a 8) |
|---|---|
| TavernCompass exam: fair | 1,568 |
| TavernCompass exam: hard | 2,533 |
| TavernCompass exam: unseen | 1,371 |
| TavernCompass exam: start | 4,21 |
| TavernCompass exam: guided | 2,242 |
| TavernCompass exam: midway | 2,056 |
| TavernCompass exam: suited | 4,438 |

Resultados declarados en la tabla Top4Bench de la model card. El índice va de 0 a 100 (100 significa quedar primero en todas las partidas) y el Elo se calcula en partidas en la misma mesa con el bot guionizado del motor fijado en 1000.

| Jugador | Indice | Elo | Standard | Elite | Strangers | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BG1-18M v1.1 | 83,0 | 1732 | 91,7 | 77,8 | 94,6 | 53,9 | 89,8 | 90,9 | 81,9 |
| BG2-7M preview (en entrenamiento) | 82,9 | 1716 | 91,7 | 77,8 | 94,4 | 52,6 | 91,7 | 90,4 | 81,8 |
| BG1-18M v1.0 | 81,0 | 1701 | 90,2 | 75,3 | 93,0 | 52,9 | 87,1 | 89,0 | 79,5 |
| BG1-7M v1.0 | 80,5 | 1696 | 89,9 | 74,2 | 92,9 | 52,9 | 86,4 | 88,2 | 78,6 |
| lambda-0.9 | 77,3 | 1669 | 88,1 | 72,0 | 90,0 | 51,3 | 77,5 | 85,9 | 76,6 |
| mixed-opponents | 75,3 | 1654 | 85,5 | 70,6 | 87,7 | 50,2 | 76,0 | 83,1 | 74,2 |
| Bot guionizado del motor | 31,0 | 1000 | 35,4 | 15,3 | 36,7 | 34,3 | 35,4 | 35,4 | 24,5 |
| Cualquier accion legal | 4,7 | — | 1,4 | 0,2 | 1,0 | 27,2 | 1,2 | 1,3 | 0,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,4 millones de parámetros en precisión completa (aproximadamente 74 MB de pesos) debería caber en cualquier GPU de consumo actual, aunque el autor no publica cifras de consumo de memoria.
- GPU recomendadas: no disponibles en la información proporcionada. El autor indica únicamente que el entrenamiento se realizó en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, por tamaño de modelo, aunque no se detallan modelos concretos.
- Opciones de despliegue: el modelo se distribuye con el código del proyecto TavernCompass (`python3 -m tcai.hub take`, `python3 -m tcai.exam` y `python3 -m tcai.ppo`), y requiere los pesos y la infraestructura del simulador ARENA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta evaluada | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| TavernCompass-BG1-18M v1.1 | 18,4 M | No disponible | Indice Top4Bench 83,0 / Elo 1732 | AGPL-3.0 | Hugging Face |
| TavernCompass-BG1-18M v1.0 | 18,4 M | No disponible | Indice 81,0 / Elo 1701 | AGPL-3.0 | Hugging Face (revision v1.0) |
| TavernCompass-BG1-7M v1.0 | 7 M | No disponible | Indice 80,5 / Elo 1696 | AGPL-3.0 (mismo proyecto) | Hugging Face |
| BG2-7M preview (en entrenamiento) | 7 M | No disponible | Indice 82,9 / Elo 1716 | AGPL-3.0 (mismo proyecto) | En entrenamiento, sin publicación confirmada |
| Bot guionizado del motor | No disponible | No disponible | Indice 31,0 / Elo 1000 | No disponible | Incluido en el motor |

No se han identificado otros modelos públicos comparables de auto-battlers distintos del propio proyecto TavernCompass.

## Limitaciones y advertencias

- **Especialización estricta**: el modelo solo resuelve la fase de reclutamiento de Hearthstone Battlegrounds en la versión 26.07.47; no es un modelo de lenguaje general ni admite otros dominios.
- **Dependencia del motor y del simulador**: la entrada debe construirse con el motor del proyecto TavernCompass y el simulador ARENA, por lo que no es desplegable de forma autónoma como modelo suelto.
- **Resultados no verificados**: tanto las cifras de mean placement como la tabla Top4Bench están declaradas por el autor y no cuentan con verificación independiente.
- **Posible sobreajuste a los exámenes**: el autor no indica el tamaño de las muestras ni la metodología de los exámenes; conviene validar el rendimiento con partidas propias.
- **Riesgo de sesgo hacia el metajuego**: el entrenamiento se hizo en un simulador con una distribución de oponentes y estado del juego propia; el autor advierte de este extremo y la propia tabla muestra rendimientos más bajos en las pistas "Takeover" y "Off-meta".
- **Licencia AGPL-3.0**: cualquier uso en producción o distribución, incluidos servicios en red, obliga a liberar el código correspondiente bajo la misma licencia; revisar la compatibilidad con el producto.
- **Restricción legal sobre el uso del juego**: cualquier integración debe respetar los términos de servicio de Hearthstone y Blizzard; la información disponible no aclara cómo se gestiona esta relación.
- **Contexto e idioma**: no hay datos sobre la longitud máxima de entrada más allá de las 50 entidades; el modelo no genera texto y sus idiomas solo aplican a la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/bg-recruit-18m
- TavernCompass-BG1-7M: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Ablaciones de TavernCompass-BG1: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- Repositorio TavernCompass: https://github.com/lihan3238/TavernCompass
