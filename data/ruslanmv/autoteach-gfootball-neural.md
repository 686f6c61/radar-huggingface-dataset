# ruslanmv/autoteach-gfootball-neural

## Resumen

`ruslanmv/autoteach-gfootball-neural` es una red neuronal pequeña entrenada para jugar partidos completos de Google Research Football (11 contra 11) contra la IA del propio juego. El modelo, publicado por el usuario ruslanmv dentro del proyecto AutoTeach / BOT-MMORPG-AI, lee el estado numérico del entorno (posiciones de jugadores y balón, poseedor, modo de juego y teclas mantenidas) y selecciona cada acción del jugador más cercano al balón; el motor del juego controla a los otros diez. No procesa píxeles ni imágenes.

El interés del modelo es metodológico: el autor documenta un pipeline de aprendizaje por imitación con cuatro rondas de DAgger sobre un jugador heurístico previo (v6), con 120 partidos de práctica, y descarta explícitamente PPO tras dos intentos sin mejora. El resultado se evalúa contra el profesor heurístico con un criterio de aceptación fijado antes del entrenamiento, lo que lo convierte en un caso reproducible de "política aprendida que iguala a su profesor" en un entorno de control multiagente.

Es relevante ahora como referencia práctica para quienes construyen agentes en entornos deportivos o de simulación con observaciones estructuradas: demuestra que con una red pequeña y datos de imitación se alcanza un rendimiento cercano al de una política escrita a mano (88:6 en fácil, 49:16 en medio, 27:16 en difícil sobre 20 partidos por nivel), y publica los artefactos y el procedimiento de repetición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal pequeña; el autor solo indica que el archivo es un `model.pth`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la observación es el estado numérico del entorno (jugadores, balón, poseedor, modo de juego, teclas mantenidas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entorno de juego, sin entrada de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pth` (PyTorch, carga con `weights_only=True`) + `student_manifest.json` |

## Arquitectura y entrenamiento

El autor no publica el diagrama ni el número de capas o parámetros de la red; se limita a describirla como una red neuronal pequeña entrenada con aprendizaje por imitación. La entrada es el vector de observación estructurada del entorno de Google Research Football y la salida, la acción a ejecutar por el jugador controlado (el más cercano al balón). El entrenamiento consta de una fase de clonación sobre 120 partidos de práctica del jugador heurístico v6, seguida de cuatro rondas de DAgger en las que la red actúa, el profesor v6 propone la acción correcta y el modelo aprende de sus propios errores. El autor indica que se probó PPO basado en recompensa de goles en dos ocasiones sin mejora, por lo que no forma parte de los pesos publicados.

La evaluación se realizó con 20 partidos nuevos por nivel, semillas 7001-7020, y un criterio escrito antes del entrenamiento (al menos 14 victorias sobre 20 en fácil y diferencia de goles positiva en medio). El veredicto fue PASS, pero no "mejor que el profesor" (criterio de +10 goles de diferencia acumulada sobre medio y difícil: obtuvo +44 frente a +47 de v6). Los resultados por nivel para la red son 19-0-1 (88:6) en fácil, 14-3-3 (49:16) en medio y 10-6-4 (27:16) en difícil; v6 obtiene 20-0-0 (93:3), 16-3-1 (53:13) y 9-7-4 (25:18).

## Capacidades

- Control de política en Google Research Football en partidos completos 11 contra 11 contra la IA del juego.
- Toma de decisiones a partir de observaciones numéricas estructuradas (posiciones de jugadores, balón, poseedor, modo de juego, teclas mantenidas).
- Control del jugador más cercano al balón; el motor del juego gestiona los otros diez jugadores, por lo que la capacidad de coordinación de equipo es limitada.
- Aprendizaje por imitación con DAgger: el modelo emula al jugador heurístico v6 y corrige sus propios errores durante el entrenamiento.
- No dispone de visión por computador, generación de texto, tool calling, capacidades multilingües ni modo "think"; las etiquetas think no aparecen en la información del modelo.
- Reproducibilidad: los artefactos incluyen manifiestos y registros partido a partido (`final-test/*.jsonl`) y un vídeo (`evidence.mp4`) con un partido de dificultad alta (semilla 7005, resultado 3:0) reproducido y dibujado por el motor.

## Casos de uso

- Investigación en aprendizaje por imitación: como referencia reproducible para comparar clonación de comportamiento simple frente a DAgger con varios ciclos de corrección, usando el jugador v6 como línea base.
- Experimentos de agentes en entornos de simulación: el modelo sirve como política de control de un solo agente dentro de un entorno multiagente donde el resto lo controla el motor, útil para estudiar efectos de imitación en escenarios de equipo.
- Evaluación de protocolos de evaluación: los criterios fijados a priori (victorias mínimas, diferencia de goles, comparación con el profesor) y las semillas documentadas permiten reproducir un protocolo de evaluación estadísticamente controlado en benchmarks de juegos.
- Educación y divulgación: ejemplo autocontenido de red neuronal que juega a un deporte, con instrucciones de réplica y un vídeo de partido, adecuado para talleres de refuerzo e imitación.
- Base para ingeniería de agentes deportivos: punto de partida para sustituir el vector de observación estructurado por características adicionales del simulador (marcador, tiempo, historial) y medir la ganancia con el mismo entorno y profesor.
- Validación de frameworks de entrenamiento: los manifiestos (`student_manifest.json`, `play_manifest.json`) con hashes y pasos de repetición permiten auditar la cadena de entrenamiento y verificar integridad de artefactos en pipelines de ML reproducibles.

## Benchmarks y rendimiento

Datos publicados en la model card (20 partidos nuevos por nivel, semillas 7001-7020, frente al jugador heurístico v6 en los mismos partidos):

| Nivel | Red neuronal (V-E-D) | Goles | Profesor v6 (V-E-D) | Goles |
|---|---|---|---|---|
| Fácil | 19-0-1 | 88:6 | 20-0-0 | 93:3 |
| Medio | 14-3-3 | 49:16 | 16-3-1 | 53:13 |
| Difícil | 10-6-4 | 27:16 | 9-7-4 | 25:18 |

Veredicto del autor: PASS (al menos 14 victorias en fácil y diferencia positiva en medio); no supera al profesor (diferencia acumulada de +44 frente a +47 de v6 sobre medio y difícil). No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es 0.0 GB y no se publica el número de parámetros; el peso `model.pth` convive con manifiestos en un repositorio vacío en disco según Hugging Face).
- GPU recomendadas: no disponibles; por el carácter de red pequeña sobre observación numérica cabe esperar ejecución viable en CPU.
- GPU de consumo: no hay datos específicos; la naturaleza de la carga (inferencia por paso en el simulador) sugiere compatibilidad con hardware de consumo e incluso CPU, sin cifras confirmadas.
- Opciones de despliegue: ejecución directa con PyTorch (`model.pth` cargado con `weights_only=True`) dentro del entorno de Google Research Football; no se documentan exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La única referencia temporal es la repetición de 120 partidos finales y el vídeo `evidence.mp4`, sin medición de milisegundos por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| `ruslanmv/autoteach-gfootball-neural` | Red neuronal por imitación (DAgger) | Estado numérico del entorno | 19-0-1, 14-3-3, 10-6-4 (fácil/medio/difícil) | Apache-2.0 |
| Profesor heurístico v6 (mismo proyecto) | Reglas escritas a mano | Estado numérico del entorno | 20-0-0, 16-3-1, 9-7-4 | No disponible |
| Colecciones académicas de Google Research Football (agentes estándar del entorno) | Diversas políticas RL (no detalladas en esta información) | Observación del entorno | No disponible en la información proporcionada | Apache-2.0 (el propio entorno) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo controla únicamente un jugador (el más cercano al balón) y no coordina al resto del equipo; el rendimiento depende del control por parte del motor.
- No procesa imágenes ni datos multimodales: solo el vector numérico estructurado del entorno.
- Rendimiento ligeramente inferior al heurístico v6 en fácil y medio (88:6 frente a 93:3 y 49:16 frente a 53:13), y solo marginalmente mejor en difícil (27:16 frente a 25:18); no conviene presentarlo como un jugador más fuerte que las reglas escritas.
- Los resultados provienen de 20 partidos por nivel y un único conjunto de semillas (7001-7020); no hay estimaciones de varianza ni intervalos de confianza publicados.
- Específico del juego Google Research Football (Apache-2.0) y de su versión de entorno; el juego no se incluye en el repositorio y hay que obtenerlo de la página oficial.
- No hay datos de sesgo, robustez frente a perturbaciones del entorno ni comportamiento fuera de la distribución de práctica.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribución y avisos de la licencia; el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste a la política del profesor v6 y al rango de estados cubierto por los 120 partidos de práctica; no hay comprobaciones de generalización a configuraciones del juego distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-gfootball-neural
- Google Research Football (entorno): https://github.com/google-research/football
