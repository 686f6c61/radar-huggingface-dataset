# shreejayb/q-Taxi-v4

## Resumen

`shreejayb/q-Taxi-v4` es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular para el entorno `Taxi-v4` de Gymnasium. Lo publica el usuario `shreejayb` en Hugging Face y se distribuye como un pequeño archivo `q-learning.pkl` en lugar de pesos de red neuronal. El problema que resuelve es el clásico entorno Taxi: un agente debe recoger pasajeros y dejarlos en destino sobre una rejilla 5x5 con 500 estados discretos y 6 acciones posibles.

El interés práctico es didáctico y de investigación básica: sirve como referencia de convergencia de Q-Learning en un entorno discreto reproducible, no como modelo de lenguaje. El autor reporta un retorno medio de 7,48 +/- 2,74 en `Taxi-v4`, una cifra baja frente al óptimo del entorno (cerca de 0 a 10 según dificultad), lo que indica un entrenamiento parcial o con hiperparámetros poco ajustados. Es relevante sobre todo como punto de partida para comparar implementaciones propias de Q-Learning y pipelines de evaluación en `reinforcement-learning` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q de estados-acciones; no es una red neuronal) |
| Parametros totales | no disponible (el valor del atributo `state_space x action_space` depende de la tabla Q; Taxi-v4 tiene 500 estados y 6 acciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el entorno Taxi-v4 define el espacio de observación) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; es un agente sobre un entorno simulado) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) serializado y cargado mediante `load_from_hub` |

## Arquitectura y entrenamiento

Se trata de un agente de Q-Learning tabular. Mantiene una tabla Q de dimensiones `nS x nA` (para `Taxi-v4`, 500 estados por 6 acciones), inicializada y actualizada con la regla de Bellman estándar Q(s,a) <- Q(s,a) + alfa*(r + gamma*max Q(s',a') - Q(s,a)). No hay codificador de características, red neuronal ni componentes atencionales. El algoritmo es de tipo off-policy, con política epsilon-greedy durante el entrenamiento.

La model card no documenta hiperparámetros (alpha, gamma, epsilon, schedule de decaimiento, número de episodios), ni la composición de los datos, ni la semilla utilizada. Tampoco menciona técnicas adicionales como DQN, doble Q-Learning, experience replay o RLHF/DPO, que no aplicarían en este contexto. La única información de entrenamiento recuperable es el resultado declarado: un retorno medio de 7,48 +/- 2,74 tras el entrenamiento. El script de carga sugiere que el objeto pickle contiene al menos claves `env_id` y `q_table` (implícitos en el ejemplo de uso, que pide revisar atributos adicionales como `is_slippery=False`).

## Capacidades

- Toma de decisiones secuencial en el entorno `Taxi-v4` de Gymnasium.
- Política determinista derivada de `argmax` sobre la tabla Q.
- Ejecución sin GPU ni framework de inferencia neuronal: solo requiere `pickle`, `gym`/`gymnasium` y Python estándar.
- Carga directa mediante `load_from_hub` de Hugging Face.
- Reproducción de la evaluación declarada con `mean_reward = 7,48 +/- 2,74`.
- No soporta generación de texto, visión, audio, tool calling, agentes de lenguaje ni razonamiento simbólico.

## Casos de uso

- **Práctica docente de Q-Learning tabular**: el agente permite ilustrar cómo una tabla de valores converge en un entorno finito de 500 estados, útil en asignaturas de aprendizaje por refuerzo donde no se requiere hardware especializado.
- **Verificación de implementaciones propias**: sirve como línea base para comparar el comportamiento de una implementación personal de Q-Learning con la del autor sobre el mismo entorno `Taxi-v4`.
- **Estudio de convergencia y sensibilidad de hiperparámetros**: el resultado 7,48 +/- 2,74 permite estudiar empíricamente cómo cambia el retorno al variar epsilon, alpha o el número de episodios.
- **Pipelines de evaluación `reinforcement-learning` en Hugging Face**: el repositorio ejemplifica el formato `model-index` que esperan las herramientas de evaluación de entornos Gym/Gymnasium, y puede servir de plantilla para publicar otros agentes.
- **Prototipado de agentes sobre entornos discretos**: el agente puede embeberse en un bucle de simulación con `gymnasium.make("Taxi-v4")` para validar el flujo carga-evaluación-visualización antes de escalar a entornos más complejos.
- **Referencia negativa para refuerzo profundo**: el bajo retorno obtenido documenta lo que ofrece Q-Learning tabular sin ingeniería de hiperparámetros, y resulta útil para contrastar con DQN o PPÔ en las mismas tareas discretas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v4 | reinforcement-learning | mean_reward | 7,48 +/- 2,74 | no |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no aplican a un agente sobre un entorno discreto. No se ofrecen comparativas numéricas con otros agentes en la model card.

## Requisitos de hardware

- **CPU**: suficiente para ejecutar la política; la inferencia es una consulta `O(1)` sobre la tabla Q.
- **GPU**: no requerida en ningún caso.
- **VRAM estimada**: 0 MB (no hay pesos en memoria de GPU).
- **Memoria RAM**: unos pocos kilobytes para la tabla Q de 500x6 flotantes y el entorno Gym.
- **Opciones de despliegue**: Python con `gymnasium` y `pickle`/`load_from_hub`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no publicados; por construcción, una consulta a la tabla Q es prácticamente instantánea (microsegundos) en CPU.

## Comparativa con modelos similares

| Agente | Entorno | Algoritmo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `shreejayb/q-Taxi-v4` | Taxi-v4 | Q-Learning tabular | tabla 500x6 (implica exacto) | no aplica | mean_reward 7,48 +/- 2,74 (declarado, no verificado) | no disponible | Hugging Face |
| `Q-Learning` tabular de referencia de Gymnasium (implementación clásica) | Taxi-v4 | Q-Learning tabular | tabla 500x6 | no aplica | no disponible | BSD-3 (Gymnasium) | código fuente de Gymnasium |
| Agentes DQN publicados en Hugging Face para Taxi-v4 | Taxi-v4 | Deep Q-Network | no disponible | no aplica | no disponible | según autor | Hugging Face |

No se han encontrado resultados comparables verificables en la informacion disponible; los agentes de la tabla inicial se incluyen como referencia de categoría, sin datos numéricos confirmados.

## Limitaciones y advertencias

- **Rendimiento bajo**: el retorno declarado (7,48 +/- 2,74) queda lejos del óptimo del entorno Taxi-v4 (retorno máximo habitualmente en el rango de 0 a 10 para políticas entrenadas correctamente), lo que sugiere un entrenamiento parcial.
- **Sin hiperparámetros documentados**: no se indican alpha, gamma, epsilon, número de episodios ni semilla, lo que impide reproducir el entrenamiento y dificulta la depuración.
- **Licencia no disponible**: no se declara licencia; uso comercial o redistribución quedan en zona gris y deben consultarse con el autor antes de producción.
- **Metadatos incompletos**: el repositorio no tiene tamaño visible (0,0 GB) y carece de idiomas y licencia en la especificación de la ficha del Hub.
- **Formato pickle**: `q-learning.pkl` es un formato de serialización de Python; cargarlo ejecuta deserialización y expone al riesgo clásico de ejecución arbitraria si la fuente no es de confianza.
- **Dependencia de Gymnasium**: el código de ejemplo llama a `gym.make(model["env_id"])` y advierte de la necesidad de comprobar atributos como `is_slippery`; versiones incompatibles de Gym puedan comportarse de forma distinta.
- **Metrica no verificada**: el `mean_reward` está marcado como `verified: false` en el `model-index`; no debe tomarse como resultado replicado por terceros.
- **Generalización nula**: al ser tabular, no traslada conocimiento a entornos distintos de Taxi-v4 ni a variaciones con otro espacio de estados.

## Enlaces

- Hugging Face: https://huggingface.co/shreejayb/q-Taxi-v4
- Documentación del entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
