# nju520/q-taxi_v3

## Resumen

`nju520/q-taxi_v3` es un agente de aprendizaje por refuerzo (Q-learning tabular) entrenado para resolver el entorno clásico `Taxi-v3` de Gym. Lo publica el usuario `nju520` en Hugging Face con una implementación personalizada (`custom-implementation`) y el pipeline `reinforcement-learning`. No es un modelo de lenguaje: se trata de un agente que aprende una política sobre el espacio discreto de estados del entorno Taxi-v3 para maximizar la recompensa acumulada.

El agente se distribuye como política serializada en un fichero `q-learning.pkl` que se carga mediante `load_from_hub` y se vincula al entorno `gym.make(model["env_id"])`. El resultado declarado por el autor es una recompensa media de 7,56 ± 2,71 episodios evaluados, sin verificación independiente (`verified: false`).

Su relevancia es didáctica y experimental: sirve como referencia mínima de un agente Q-learning funcional sobre Taxi-v3 para comparar algoritmos, hiperparámetros o técnicas de exploración en un entorno de dificultad baja-media y coste computacional despreciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (agente RL, no red neuronal) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entorno discreto Taxi-v3) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (política Q serializada en pickle) |

## Arquitectura y entrenamiento

El agente emplea Q-learning tabular, un método de control off-policy que aproxima la función de valor-acción Q(s, a) mediante una tabla indexada por los estados discretos del entorno Taxi-v3 (500 estados) y las 6 acciones disponibles (norte, sur, este, oeste, recoger y dejar pasajero). El objetivo es aprender la política greedy sobre la tabla Q maximizando la recompensa acumulada.

No se dispone de información sobre el número de episodios de entrenamiento, la tasa de aprendizaje (α), el factor de descuento (γ) ni la estrategia de exploración (ε-greedy u otra). Tampoco se documenta si el entorno utilizado corresponde a la variante `is_slippery=True` o `False`; la model card advierte explícitamente de que deben comprobarse atributos adicionales del entorno al cargar el modelo. No hay datos de entrenamiento con RLHF ni DPO, ni innovaciones técnicas documentadas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Resolución del entorno `Taxi-v3`: política greedy capaz de recoger al pasajero y dejarlo en la parada correcta.
- Aprendizaje por refuerzo tabular: la política está encapsulada en una tabla Q.
- Serialización y carga mediante `load_from_hub(repo_id="nju520/q-taxi_v3", filename="q-learning.pkl")`.
- Integración con Gym a través de `gym.make(model["env_id"])`.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües fuera del dominio del entorno.

## Casos de uso

- Benchmark didáctico de algoritmos de RL: ejecutar el agente como línea base para comparar Q-learning tabular frente a SARSA, doble Q-learning o métodos con redes neuronales sobre Taxi-v3.
- Experimentación en asignatura de aprendizaje por refuerzo: cargar la política, reproducir la recompensa declarada de 7,56 ± 2,71 y analizar la política obtenida por estado.
- Ajuste de hiperparámetros: usar el fichero `.pkl` como punto de partida o comparación tras cambiar α, γ o la estrategia de exploración.
- Validación de pipelines de carga desde Hugging Face Hub: ejemplo mínimo de `load_from_hub` con un artefacto no neuronal que valida la infraestructura de distribución.
- Estudio de robustez estocástica: evaluar el comportamiento del agente si se cambia `is_slippery` en el entorno, midiendo degradación de la recompensa.
- Material de evaluación de entornos Gym: reproducción automatizada del episodio medio para comparar implementaciones propias de Taxi-v3.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Dataset | Métrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v3 | mean_reward | 7,56 ± 2,71 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente. El agente es una tabla Q tabular y la carga del `.pkl` es inmediata; no requiere GPU.
- GPU recomendadas: ninguna. Compatible con cualquier máquina con Python y `gym`.
- VRAM estimada: prácticamente nula (el repositorio ocupa 0,0 GB).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue se reduce a `gym.make` + carga del `.pkl`.
- Latencia y throughput: no disponibles, pero del orden de milisegundos por paso en CPU, dado que es una consulta directa a la tabla Q.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Política | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nju520/q-taxi_v3 | Q-learning tabular | Taxi-v3 | Tabla Q (.pkl) | no disponible | Hugging Face, 0 descargas |
| Agente Q-learning por defecto de SB3 / tutoriales | Q-learning tabular | Taxi-v3 | Tabla Q | depende del proyecto | Ejemplos públicos en documentación de RL |
| Agente DQN (por ejemplo, SB3 DQN) | Deep Q-Network | Taxi-v3 | Red neuronal | MIT / Apache según librería | Disponible en librerías estándar |
| Agente PPO (SB3) | Policy gradient | Taxi-v3 | Red neuronal | MIT según librería | Disponible en librerías estándar |

Las alternativas con redes neuronales (DQN, PPO) pueden superar la recompensa declarada en Taxi-v3 en entrenamientos maduros; la ventaja de este modelo es la simplicidad y el coste nulo de cómputo.

## Limitaciones y advertencias

- Recompensa media declarada de 7,56 ± 2,71: el entorno Taxi-v3 tiene una penalización de -10 por recogida/entrega incorrecta y -1 por paso, por lo que valores alrededor de 7 indican un aprendizaje parcial; la desviación típica de 2,71 muestra una variabilidad considerable en la evaluación.
- `verified: false`: los resultados no han sido verificados externamente.
- No se documentan hiperparámetros, episodios de entrenamiento ni la variante del entorno (`is_slippery`), lo que dificulta la reproducibilidad.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El modelo está acotado al entorno Taxi-v3; no generaliza a otros entornos ni tareas híbridas sin reentrenar.
- En la información disponible no se especifica el número de descargas o likes relevantes (0 y 0 respectivamente), lo que sugiere que no ha sido validado por la comunidad.
- No hay modelo de lenguaje ni capacidades de texto; no confundir con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/nju520/q-taxi_v3
- Repositorio de referencia de agentes RL en Hugging Face (contexto): https://huggingface.co/docs/hub/models-the-hub
- Env Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
