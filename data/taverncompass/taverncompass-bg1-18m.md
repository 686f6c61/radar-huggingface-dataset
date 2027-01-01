# TavernCompass/TavernCompass-BG1-18M

## Resumen

TavernCompass-BG1-18M es una red neuronal de tipo transformer de 18,4 millones de parámetros (30,47 millones contando todos los pesos del repositorio) entrenada mediante aprendizaje por refuerzo (PPO) para jugar la fase de reclutamiento de Hearthstone Battlegrounds. Desarrollada por TavernCompass, recibe el estado visible de un jugador como hasta 50 entidades (jugador, tablero, mano, taberna, opciones y rivales) junto con el texto de cada carta, y produce una puntuación para cada una de las 245 acciones legales, además de una distribución sobre los ocho puestos finales posibles.

El modelo está pensado para alimentar la capa de recomendaciones de TavernCompass, un overlay de código abierto para Battlegrounds, y se entrenó íntegramente en un simulador sobre una única tarjeta gráfica de consumo. La versión publicada, v1.1, es la más fuerte de la generación BG1 (la primera dedicada a Battlegrounds) y la última de esa generación, tras acumular 1.300 millones de decisiones de entrenamiento. Su relevancia radica en que demuestra que un modelo de apenas 18 millones de parámetros, entrenado con RL y sin datos humanos, puede superar ampliamente a bots programados por reglas en un juego de estrategia con información parcial.

Se distribuye bajo licencia AGPL-3.0, con pesos en formato safetensors y soporte declarado para inglés y chino en la documentación del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (384 de anchura, 8 capas, 12 cabezas de atención) |
| Parámetros totales | 18,4 M según la model card (30.477.602 en los metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada estructurada de hasta 50 entidades) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (librería PyTorch) |
| Versión del juego | 26.07.47 |
| Entrada | Estado de juego estructurado: hasta 50 entidades (jugador, tablero, mano, taberna, opciones, rivales) y texto de cartas |
| Salida | Puntuación por cada una de las 245 acciones legales y distribución sobre los 8 puestos |
| Pipeline | reinforcement-learning |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer compacto de 384 dimensiones ocultas, 8 capas y 12 cabezas de atención, con 18,4 millones de parámetros. La entrada no es texto libre, sino una representación estructurada generada por el motor del proyecto TavernCompass: hasta 50 entidades del estado de juego visible (jugador, tablero, mano, taberna, opciones de decisión y rivales) más el texto de las cartas. La salida consiste en una puntuación para cada una de las 245 acciones legales y una distribución de probabilidad sobre los ocho puestos finales posibles.

El entrenamiento se realizó mediante aprendizaje por refuerzo con el algoritmo PPO en un simulador del juego, optimizando únicamente la posición final en la partida, y se ejecutó en una sola tarjeta gráfica de consumo. La generación BG1 tiene dos versiones: v1.0, entrenada con 504 millones de decisiones a partir de un modelo `lambda-0.9` ensanchado a 384x8, y v1.1, entrenada desde v1.0 con los mismos ajustes, reglas corregidas y muestras regeneradas hasta alcanzar 1.300 millones de decisiones. No se menciona en la información disponible el uso de RLHF ni DPO con datos humanos.

## Capacidades

- Selección de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntúa las 245 acciones legales según el estado visible.
- Predicción de puesto final: produce una distribución de probabilidad sobre los ocho puestos de la partida.
- Inferencia con información parcial: trabaja únicamente con el estado visible por un jugador, sin acceso a información oculta.
- Razonamiento estratégico aprendido por refuerzo: optimizado para maximizar el puesto final, no para imitar partidas humanas.
- Generalización a parches y situaciones no vistas: las pruebas incluyen pistas `unseen`, `new patch` y `off-meta` con resultados altos.
- Integración con el overlay TavernCompass para recomendaciones en tiempo real.
- Capacidades multilingües limitadas a la documentación del proyecto (en, zh); no es un modelo de generación de texto conversacional.
- No dispone de tool calling, visión, audio ni modo de pensamiento.

## Casos de uso

- Overlay de recomendaciones en partida: el modelo puntúa en cada decisión de la fase de reclutamiento las 245 acciones legales y sugiere la de mayor puntuación, integrándose en la superposición de TavernCompass para asistir al jugador en tiempo real gracias a su escasa huella de memoria y baja latencia.
- Desarrollo de bots autónomos para Battlegrounds: el modelo puede sustituir al bot programado por reglas del motor y tomar decisiones de reclutamiento con el índice Top4Bench de 83,0 frente a 31,0 del bot de guiones.
- Investigación en aprendizaje por refuerzo para juegos: al ser un modelo pequeño con código de entrenamiento reproducible (`tcai.ppo`), sirve como banco de pruebas para estudiar PPO, optimización de hiperparámetros y calidad de recompensas en juegos de información parcial.
- Evaluación de agentes en un simulador: el proyecto incluye un banco de exámenes (fair, hard, unseen, start, guided, midway, suited) para medir agentes y comparar variantes de forma objetiva.
- Ajuste fino con datos propios: el flujo documentado permite reentrenar a partir de v1.1 (`tcai.ppo --init`) para adaptar el agente a nuevos parches o a estilos de mesa concretos con recursos de consumo.
- Análisis de estrategias con mapas de calor: la distribución sobre los ocho puestos finales permite estimar la probabilidad de ceñir el top 4 o de quedar primero y usar esa señal en herramientas estadísticas de análisis de decisiones.
- Educación sobre toma de decisiones con información parcial: su tamaño reducido y su código abierto lo hacen adecuado para demostraciones académicas de refuerzo y búsqueda en espacios de acciones grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card para TavernCompass-BG1-18M v1.1 (tarea: fase de reclutamiento de Hearthstone Battlegrounds; métrica: mean placement entre 1 y 8, menor es mejor; verificados: no):

| Dataset del examen | Mean placement |
|---|---:|
| TavernCompass exam: fair | 1,568 |
| TavernCompass exam: hard | 2,533 |
| TavernCompass exam: unseen | 1,371 |
| TavernCompass exam: start | 4,210 |
| TavernCompass exam: guided | 2,242 |
| TavernCompass exam: midway | 2,056 |
| TavernCompass exam: suited | 4,438 |

Tabla Top4Bench declarada en la model card (índice de 0 a 100, donde 100 es primero en todas las partidas y 0 es último siempre; Elo calculado frente al bot programado a 1000):

| Jugador | Índice | Elo | Standard | Elite | Strangers | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BG1-18M v1.1 | 83,0 | 1732 | 91,7 | 77,8 | 94,6 | 53,9 | 89,8 | 90,9 | 81,9 |
| BG2-7M preview (en entrenamiento) | 82,9 | 1716 | 91,7 | 77,8 | 94,4 | 52,6 | 91,7 | 90,4 | 81,8 |
| BG1-18M v1.0 | 81,0 | 1701 | 90,2 | 75,3 | 93,0 | 52,9 | 87,1 | 89,0 | 79,5 |
| BG1-7M v1.0 | 80,5 | 1696 | 89,9 | 74,2 | 92,9 | 52,9 | 86,4 | 88,2 | 78,6 |
| lambda-0.9 | 77,3 | 1669 | 88,1 | 72,0 | 90,0 | 51,3 | 77,5 | 85,9 | 76,6 |
| mixed-opponents | 75,3 | 1654 | 85,5 | 70,6 | 87,7 | 50,2 | 76,0 | 83,1 | 74,2 |
| Bot de guiones del motor | 31,0 | 1000 | 35,4 | 15,3 | 36,7 | 34,3 | 35,4 | 35,4 | 24,5 |
| Acción legal aleatoria | 4,7 | — | 1,4 | 0,2 | 1,0 | 27,2 | 1,2 | 1,3 | 0,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,4 millones de parámetros en fp32 el peso ocupa unos 74 MB (30,47 millones de pesos en el repositorio equivalen a unos 122 MB en fp32), por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU de consumo; el propio autor indica que el entrenamiento completo se realizó con una sola tarjeta de consumo.
- Cabe en GPU de consumo: sí, incluidas tarjetas de gama baja y medias (por ejemplo GTX 1060, RTX 3050 o superiores) e incluso en CPU para inferencia individual.
- Opciones de despliegue: el modelo se ejecuta con el código del proyecto TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`), que construye la entrada a partir del motor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento Top4Bench (índice / Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-18M v1.1 | 18,4 M | Estado estructurado de hasta 50 entidades | 83,0 / 1732 | AGPL-3.0 | Hugging Face (revisión v1.1) |
| TavernCompass-BG1-7M v1.0 | 7 M (según nombre) | Misma familia de entrada | 80,5 / 1696 | AGPL-3.0 | Hugging Face |
| TavernCompass-BG1-18M v1.0 | 18,4 M | Misma familia de entrada | 81,0 / 1701 | AGPL-3.0 | Hugging Face (revisión v1.0) |
| Bot de guiones del motor | No disponible | Estado de juego | 31,0 / 1000 | Incluido en el proyecto | Repositorio de TavernCompass |
| BG2-7M preview (en entrenamiento) | 7 M (según nombre) | No disponible | 82,9 / 1716 | No disponible | No publicada |

La información disponible no proporciona comparativas con agentes de RL ajenos al proyecto ni con modelos de lenguajes generalistas aplicados al juego.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse por RL en un simulador, el modelo hereda las sesgos del entorno y de la versión del juego con la que se entrenó (26.07.47).
- Riesgo de alucinación: fuera de aplicación; el modelo no genera texto, pero sus predicciones de puesto final deben considerarse estimaciones probabilísticas y no certezas.
- Limitaciones de contexto o idioma: la entrada es un estado estructurado de hasta 50 entidades; no acepta texto libre. Los idiomas declarados (en, zh) se refieren a la documentación, no a una capacidad de comprensión lingüística general.
- Restricción de licencia: AGPL-3.0 obliga a liberar el código fuente de las obras derivadas o de los servicios en red que lo usen; es preciso revisar las implicaciones antes de integrarlo en productos comerciales cerrados.
- Dependencia del motor: el modelo no funciona de forma independiente; requiere el código y el motor del proyecto TavernCompass para construir la entrada y ejecutar la inferencia.
- Rendimiento sensible al examen: el puesto medio varía entre 1,371 y 4,438 según el conjunto de prueba; las pistas `start` y `suited` muestran los peores resultados y conviene validar en el entorno real antes de producción.
- Métricas no verificadas: todos los resultados del model-index aparecen con `verified: false` y proceden del propio autor.
- Reproducibilidad: los exámenes se ejecutan sobre muestras propia del proyecto, por lo que la comparación con otros agentes requiere usar el mismo banco de pruebas.
- Versión del juego: el comportamiento puede degradarse al cambiar el parche del juego o las reglas, como indica el propio proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- Repositorio del proyecto: https://github.com/lihan3238/TavernCompass
- Modelo hermano TavernCompass-BG1-7M: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Ablaciones: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- README en chino: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M/blob/main/README_zh.md
- Ablación `lambda-0.9`: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations/tree/main/lambda-0.9
