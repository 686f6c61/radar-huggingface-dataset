# nju520/qlearning_taxi_v4

## Resumen

`nju520/qlearning_taxi_v4` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular para resolver el entorno `Taxi-v4` de Gymnasium (antes OpenAI Gym). Lo publica el usuario `nju520` en Hugging Face siguiendo la plantilla estándar de agentes RL de la plataforma, que empaqueta la política entrenada en un fichero `q-learning.pkl` cargable mediante `load_from_hub`.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de una tabla Q que asigna valores a pares estado-acción sobre un espacio de estados discreto y pequeño (500 estados en `Taxi-v4`, 6 acciones). Su relevancia es, por tanto, didáctica y de referencia: sirve como ejemplo mínimo reproducible de un agente RL publicado en el Hub y como punto de partida para comparar algoritmos tabulares frente a métodos de deep RL.

El rendimiento declarado por el autor es una recompensa media de 7,48 ± 2,74 en el entorno `Taxi-v4`, una cifra modesta que sugiere una política funcional pero lejos de la solución óptima del entorno (que ronda las recompensas positivas altas por episodio). No se proporciona información sobre hiperparámetros, número de episodios de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-acción, sin red neuronal) |
| Parametros totales | No disponible (tabla Q sobre 500 estados y 6 acciones en Taxi-v4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | Fichero pickle (`q-learning.pkl`) |
| Entorno | Gymnasium `Taxi-v4` |
| Pipeline | `reinforcement-learning` |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El agente emplea Q-Learning clásico, un método de diferencias temporales off-policy y model-free. La política se representa como una tabla Q indexada por estado y acción; en `Taxi-v4` el espacio de observaciones es discreto con 500 estados (combinaciones de posición del taxi, ubicación del pasajero y destino) y el espacio de acciones tiene 6 opciones (norte, sur, este, oeste, recoger y dejar). No hay redes neuronales, ni función de aproximación, ni proceso de entrenamiento distribuido documentado en la model card.

La model card no detalla hiperparámetros (tasa de aprendizaje, factor de descuento, epsilon de exploración, número de episodios, política de decaimiento) ni la composición del dataset de entrenamiento, ya que en RL tabular el "dataset" es la interacción con el simulador. Tampoco se indica si se aplicó alguna variante como Q-Learning con Double Q, SARSA o inicialización optimista. El único dato de entrenamiento disponible es el resultado declarado en `model-index`: recompensa media de 7,48 ± 2,74.

## Capacidades

- Resolución del entorno `Taxi-v4` de Gymnasium mediante política Q tabular.
- Toma de decisiones discreta en un espacio de 500 estados y 6 acciones.
- Carga e inferencia mediante `load_from_hub(repo_id="nju520/qlearning_taxi_v4", filename="q-learning.pkl")`.
- Integración con `gym.make(model["env_id"])` para ejecutar episodios.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni agentes multi-paso fuera del bucle episódico del entorno.
- No tiene capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo reproducible de Q-Learning tabular en un entorno discreto, permitiendo a estudiantes inspeccionar la tabla Q y comparar con implementaciones propias.
- Línea base en experimentos de RL: servir como referencia de rendimiento (7,48 ± 2,74 de recompensa media) frente a algoritmos más avanzados como DQN, PPO o SARSA en el mismo entorno.
- Pruebas de infraestructura de evaluación RL: validar pipelines de carga de agentes desde el Hub y ejecución con Gymnasium antes de desplegar modelos más complejos.
- Reproducción de tutoriales: acompañar cuadernos o artículos que expliquen el flujo `load_from_hub` + `gym.make` para agentes RL publicados en Hugging Face.
- Comparación de políticas tabulares: analizar la política aprendida (por ejemplo, qué acciones elige en estados concretos) para estudiar convergencia y sesgos de exploración.
- Prototipado de entornos personalizados: reutilizar el esqueleto de carga y evaluación para agentes Q-Learning en problemas discretos propios antes de escalar a deep RL.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset / entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,48 +/- 2,74 | No |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el agente es una tabla Q en un fichero pickle de tamano despreciable (el repositorio ocupa 0.0 GB).
- GPU recomendadas: no aplica; la inferencia es CPU pura y no requiere aceleración.
- Cabe en cualquier consumer GPU y también en CPU sin requisitos especiales.
- Opciones de despliegue: carga directa con `load_from_hub` y ejecución con `gym.make`; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; en la práctica, la inferencia es una consulta a una tabla en memoria y la latencia dominante es la del propio simulador de Gymnasium.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nju520/qlearning_taxi_v4 | Q-Learning tabular | Taxi-v4 | 7,48 +/- 2,74 | No disponible | Hugging Face |
| Otros agentes `qlearning_taxi_v*` del Hub | Q-Learning tabular | Taxi-v4 | No disponible | No disponible | Hugging Face |
| Agentes DQN sobre Taxi-v4 | Deep Q-Network | Taxi-v4 | No disponible | No disponible | Repositorios de RL |

No se dispone de datos comparativos verificados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier uso fuera del entorno `Taxi-v4` carece de sentido.
- Rendimiento modesto: la recompensa media de 7,48 ± 2,74 sugiere una política lejos de la solución óptima del entorno, con alta varianza entre episodios.
- La métrica declarada no está verificada (`verified: false`), por lo que debe tomarse con cautela.
- No se documentan hiperparámetros ni número de episodios de entrenamiento, lo que dificulta la reproducibilidad.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- La carga requiere comprobar atributos del entorno (por ejemplo `is_slippery=False` en entornos resbaladizos) antes de ejecutar; la model card lo advierte explícitamente.
- El fichero es un pickle: cargarlo de fuentes no confiables implica riesgo de ejecución de código arbitrario.
- Sin soporte multilingüe, de visión, de audio ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/nju520/qlearning_taxi_v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de Hugging Face sobre agentes RL: https://huggingface.co/docs/hub/models-rl
