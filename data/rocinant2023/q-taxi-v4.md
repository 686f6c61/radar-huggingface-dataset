# rocinant2023/q-Taxi-v4

## Resumen

`rocinant2023/q-Taxi-v4` es un agente de aprendizaje por refuerzo basado en Q-learning tabular, entrenado para resolver el entorno `Taxi-v3` de Gymnasium. Lo publica el usuario `rocinant2023` en Hugging Face bajo el pipeline `reinforcement-learning` y sigue el formato estándar de la librería `rl-zoo3`/`stable-baselines3` para agentes Q-learning (pesos en un fichero `q-learning.pkl` que incluye el `env_id`).

No es un modelo de lenguaje: no tiene parámetros neuronales, ni tokenizador, ni ventana de contexto. Su "arquitectura" es una tabla Q sobre el espacio discreto de estados del entorno Taxi-v3 (500 estados) y 6 acciones. El repositorio ocupa 0.0 GB y no declara licencia ni idiomas.

Su relevancia es limitada fuera del ámbito educativo o de experimentación: sirve como ejemplo reproducible de un agente Q-learning entrenado con `stable-baselines3` y como referencia para comparar políticas tabulares en un entorno clásico de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de valores Q sobre estados discretos) |
| Parametros totales | No disponible (tabla Q; el espacio de estados de Taxi-v3 es de 500 estados x 6 acciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular, un algoritmo de control off-policy que actualiza la función de valor-acción Q(s, a) mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. No hay red neuronal, ni capas, ni representación distribuida: el conocimiento se almacena en una tabla indexada por estado y acción.

El entrenamiento se ha realizado sobre el entorno `Taxi-v3` de Gymnasium, un problema clásico de planificación con 500 estados, 6 acciones y recompensas discretas. La model card no detalla hiperparámetros (tasa de aprendizaje, gamma, epsilon, número de episodios), ni si se ha usado decaimiento de exploración, ni la semilla. Tampoco se indica si el entrenamiento se ha realizado con `stable-baselines3` o con una implementación propia, aunque la etiqueta `custom-implementation` sugiere que el autor ha escrito el bucle de entrenamiento.

## Capacidades

- Resolución del entorno `Taxi-v3` de Gymnasium mediante una política greedy derivada de la tabla Q.
- Toma de decisiones discretas en un espacio de estados finito (500 estados, 6 acciones).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle estándar de Gymnasium.
- No tiene capacidades multilingües ni visión, audio o modo de razonamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo reproducible de Q-learning tabular en un entorno clásico, cargando `q-learning.pkl` con `load_from_hub` y evaluando la política greedy.
- Comparación de algoritmos tabulares: servir de línea base frente a SARSA, Monte Carlo o métodos con aproximación de función sobre Taxi-v3.
- Pruebas de integración de `rl-zoo3`: validar que el pipeline de carga y evaluación de agentes de la librería funciona correctamente con un agente Q-learning.
- Experimentos de currículo y exploración: reutilizar la tabla Q como inicialización para estudiar estrategias de exploración (epsilon-greedy, decaimiento, etc.) en Taxi-v3.
- Benchmarking de entornos Gymnasium: comprobar el comportamiento de la versión instalada de `Taxi-v3` frente a la política aprendida.
- Reproducibilidad de experimentos: disponer de un artefacto versionado en el Hub para replicar resultados de Q-learning en un entorno pequeño y determinista.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.42 +/- 2.78 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el agente es una tabla Q en memoria (unos pocos kilobytes en el fichero `q-learning.pkl`).
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo: el repositorio ocupa 0.0 GB y el modelo se carga como un diccionario de Python.
- Opciones de despliegue: `stable-baselines3` / `rl-zoo3` con `load_from_hub`, o carga directa del `pickle` con `pickle.load` y evaluación manual contra `gym.make(model["env_id"])`.
- Latencia y throughput estimados: no disponibles; dependen del bucle de evaluación de Gymnasium, no del modelo.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada otros agentes Q-learning publicados para `Taxi-v3` con los que comparar parámetros, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- El `mean_reward` de 7.42 +/- 2.78 está marcado como no verificado en el `model-index`; conviene reproducirlo antes de citarlo.
- La model card advierte de que pueden ser necesarios atributos adicionales del entorno (por ejemplo `is_slippery=False`); si no se configuran correctamente, la evaluación puede no ser válida.
- El formato de pesos es un `pickle` de Python, lo que implica riesgo de seguridad al cargar ficheros de origen no confiable.
- El agente solo es válido para `Taxi-v3`; no generaliza a otros entornos ni a variantes con distinto espacio de estados o acciones.
- No hay información sobre hiperparámetros, semilla ni número de episodios, lo que dificulta la reproducibilidad exacta.
- No es un modelo de lenguaje: no debe usarse para tareas de generación, razonamiento o procesamiento de texto.

## Enlaces

- Hugging Face: https://huggingface.co/rocinant2023/q-Taxi-v4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Librería `rl-zoo3` (carga de agentes Q-learning): https://github.com/DLR-RM/rl-baselines3-zoo
