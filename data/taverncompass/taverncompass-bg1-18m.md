# TavernCompass/TavernCompass-BG1-18M

## Resumen

TavernCompass-BG1-18M es un agente de aprendizaje por refuerzo desarrollado por TavernCompass, un proyecto de código abierto, diseñado para jugar la fase de reclutamiento de Hearthstone Battlegrounds. A partir del estado observable de un jugador (tablero, mano, taberna, opciones, oponentes y texto de las cartas), el modelo puntúa las 245 acciones legales disponibles y predice la distribución de probabilidad sobre los ocho puestos finales de la partida.

El modelo es una red transformer pequena de 18,4 millones de parametros (ancho 384, 8 capas y 12 cabezas de atencion) entrenada con PPO en un simulador, optimizando exclusivamente el puesto final alcanzado. Es la red que impulsa las recomendaciones de TavernCompass, una superposicion (overlay) de código abierto para el juego.

La versión v1.1, la más reciente de esta generación, se entrenó durante 2480 rondas adicionales sobre v1.0 con reglas corregidas y muestras regeneradas, alcanzando 1.300 millones de decisiones de entrenamiento. Es relevante por su tamano reducido, que permite entrenamiento e inferencia en una única GPU de consumo, y por estar orientado a un dominio de auto-battler con estado parcialmente observable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ancho 384, 8 capas, 12 cabezas) |
| Parametros totales | 18,4 M (30.477.602 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (entrada en el Hub); el uso requiere convertir a `.pt` con `tcai.hub take` |
| Pipeline | reinforcement-learning |
| Entrada | Estado del juego como hasta 50 entidades (jugador, tablero, mano, taberna, opciones, oponentes) más el texto de cada carta |
| Salida | Puntuacion por cada una de las 245 acciones y distribucion sobre los 8 puestos |
| Version del juego | 26.07.47 |
| Tamanos del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas con anchura 384 y 12 cabezas de atencion. Procesa hasta 50 entidades que representan el estado observable por un jugador (incluyendo el texto de cada carta) y produce dos cabezas: una de política con puntuaciones para 245 acciones legales y una de valor distribuido sobre los 8 puestos finales de la partida.

El entrenamiento usa PPO con valor distribuido sobre los ocho puestos, optimizando directamente el puesto final alcanzado en un simulador. La versión v1.0 se inicializó a partir de un modelo de ablación (`lambda-0.9`) ensanchado a 384x8, se entrenó durante 960 rondas y 504 millones de decisiones. La versión v1.1 partió de v1.0 y continuó con los mismos hiperparámetros, reglas corregidas y muestras regeneradas, hasta 2480 rondas y 1.300 millones de decisiones. El simulador está validado frente a partidas reales, si bien no se ha medido todavía la ganancia de un jugador humano al seguir las recomendaciones.

## Capacidades

- Puntuacion de las 245 acciones legales en la fase de reclutamiento de Hearthstone Battlegrounds.
- Prediccion de la distribucion de probabilidad sobre los ocho puestos finales de la partida.
- Manejo del estado parcialmente observable desde la perspectiva de un único asiento.
- Procesamiento del texto de las cartas como parte de la entrada.
- Funcionamiento integrado en el overlay de código abierto TavernCompass.
- Entrenamiento adicional con PPO sobre pesos preexistentes mediante `tcai.ppo`.
- Soporte de evaluación con el examinador `tcai.exam`.
- Capacidades multilingües limitadas a en y zh en la metadata del modelo.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Asistente en tiempo real durante partidas de reclutamiento: el modelo puntúa las acciones legales a partir del estado observable y el overlay TavernCompass muestra la recomendación al jugador en el momento de su turno de reclutamiento.
- Análisis post-partida: pese a que la salida natural es una puntuación de acciones y una distribución de puestos, puede registrarse la distribución predicha en cada turno para diagnosticar decisiones subóptimas.
- Investigación en auto-battlers: sirve como línea base reproducible para experimentos de RL en juegos con estado parcialmente observable y ciclo de renacimiento por turnos.
- Aprendizaje por refuerzo tipo PPO: los pesos pueden reutilizarse como inicialización para entrenar políticas propias con `tcai.ppo` y referencias congeladas (`--ref`).
- Comparación de ablaciones: el modelo es el más grande de su generación y se complementa con TavernCompass-BG1-7M y los modelos de ablación para medir el efecto del tamano o de componentes específicos.
- Evaluación de competiciones guiadas: en modo `guided` o `midway` el modelo responde mejor cuando se le indica el complemento a seguir (puesto medio 2,24 y 2,06 respectivamente), por lo que es útil para simulaciones dirigidas.
- Automatización de partidas simuladas: ejecutado dentro del simulador, permite generar trayectorias y estimaciones de puesto en lotes de miles de vestíbulos (8192 por examen en los resultados publicados).

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden al puesto medio de un asiento entre ocho (menor es mejor; 4,5 es la media), y entre paréntesis la frecuencia con la que queda primero. Cada examen se ejecutó sobre 8192 vestíbulos simulados con error estándar de 0,01 a 0,02. El resto de asientos siguen tableros de jugadores reales, con la fuerza que se encuentra en partidas reales.

| Examen | Descripcion | v1.0 | v1.1 |
|---|---|---|---|
| fair | Oponentes de fuerza comparable a la real | 1,72 (57 %) | 1,568 (65 %) |
| hard | Oponentes más fuertes que los reales | 2,74 (25 %) | 2,533 (32 %) |
| unseen | Como fair, con tableros excluidos del entrenamiento | 1,50 (69 %) | 1,371 (77 %) |
| start | Coger una partida real en los turnos 5 a 10 | 4,30 (10 %) | 4,21 (12 %) |
| guided | Complemento indicado al inicio | 2,87 (18 %) | 2,242 (36 %) |
| midway | Complemento indicado entre los turnos 4 y 9 | 2,58 (23 %) | 2,056 (41 %) |
| suited | Como start, complemento indicado segun el tablero más afín | 4,65 (5 %) | 4,438 (7 %) |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la evaluación específica del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 18,4 millones de parámetros en fp32 el peso bruto ronda los 74 MB y en fp16 unos 37 MB, sin contar búferes de activación.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizó en una única tarjeta gráfica de consumo.
- Encaje en GPU de consumo: muy probable por tamano, aunque no se detallan modelos concretos.
- Opciones de despliegue: el modelo se ejecuta con el código del proyecto TavernCompass (`tcai.exam`, `tcai.ppo`); no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni frameworks de inferencia de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo y tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-18M | Transformer RL para Hearthstone Battlegrounds | 18,4 M | no disponible | Apache-2.0 | Hugging Face (v1.0, v1.1) |
| TavernCompass-BG1-7M | Mismo dominio, menor tamaño | 7 M | no disponible | Apache-2.0 | Hugging Face |
| TavernCompass-BG1-Ablations | Ablaciones de la misma arquitectura | variable | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de agentes RL para Battlegrounds | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos detallados frente a otros agentes de auto-battler o de otros dominios.

## Limitaciones y advertencias

- El modelo solo cubre la fase de reclutamiento del modo Battlegrounds en la versión del juego 26.07.47; cambios de reglas o de cartas posteriores pueden degradar su rendimiento.
- No se ha medido la ganancia real de un jugador humano al seguir sus recomendaciones; la validación del motor frente a partidas reales no garantiza mejora del usuario.
- Los resultados de benchmark corresponden a exámenes internos del proyecto y no están verificados de forma independiente (`verified: false`).
- El modelo requiere el código y el motor del proyecto para construir la entrada; no es un LLM de texto general y no puede usarse con pipelines estándar de generación.
- Riesgo de sobreajuste a los tableros y estilos de los oponentes simulados; en la prueba `start`, a mitad de partida, el puesto medio empeora a 4,21.
- No admite tool calling, agentes multi-paso ni razonamiento textual; sus capacidades son exclusivamente las del juego.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de licencia, pero no se dispone de más detalles sobre términos del proyecto.
- Metadata en en y zh; no se documenta un soporte multilingüe distinto de los textos de cartas en inglés y chino.
- No se han publicado requisitos de hardware ni latencias, por lo que la planificación en producción debe medirse con `tcai.exam`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- Versión menor: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Ablaciones: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- Rama de ablación `lambda-0.9`: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations/tree/main/lambda-0.9
- Proyecto y overlay TavernCompass: https://github.com/lihan3238/TavernCompass
- README en chino: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M/blob/main/README_zh.md
- Papel o blog adicionales: no disponible.
