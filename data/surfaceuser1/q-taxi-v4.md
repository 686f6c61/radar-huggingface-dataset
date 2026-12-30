# surfaceuser1/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo basado en Q-Learning, entrenado para resolver el entorno Taxi-v4 de Gymnasium. Lo publica el usuario surfaceuser1 en Hugging Face como un repositorio de modelo con un fichero de pesos `q-learning.pkl` y una model card mínima generada a partir de una plantilla de agente Q-Learning.

El modelo no es una red neuronal ni un transformer: implementa una tabla Q (Q-table) explícita sobre el espacio de estados discretos de Taxi-v4, un entorno clásico de gridworld de 5x5 donde un taxi debe recoger y dejar pasajeros en las cuatro ubicaciones marcadas. El problema que resuelve es el control óptimo de políticas en un MDP tabular, con un espacio de 500 estados y 6 acciones.

Su relevancia es formativa y de referencia: sirve como ejemplo canónico de Q-Learning tabular aplicado a Taxi-v4 y como punto de partida reproducible para experimentos de aprendizaje por refuerzo. El autor declara un `mean_reward` de 7.56 +/- 2.71, obtenido sobre Taxi-v4 con `is_slippery=False` (entorno determinista). No se dispone de información sobre idiomas, licencia ni cuantización, ya que no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (Q-table sobre espacio de estados discretos de Taxi-v4, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones; no se reporta tamaño en parámetros) |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo con observaciones discretas) |
| Tipos de cuantizacion | no disponible (pesos serializados en pickle, no safetensors/GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clásico: una tabla Q que mapea cada estado discreto de Taxi-v4 (500 estados posibles, correspondientes a las combinaciones de posición del taxi, posición del pasajero y destino) a valores Q para cada una de las 6 acciones disponibles (movimientos en cuatro direcciones, recoger y soltar pasajero). No hay función de aproximación ni red neuronal; los valores Q se aprenden mediante actualizaciones de Bellman off-policy, con la política epsilon-greedy estándar del algoritmo.

La model card no documenta hiperparámetros de entrenamiento (tasa de aprendizaje, factor de descuento, epsilon, número de episodios, semilla) ni detalles sobre si se usó `is_slippery=False` durante el entrenamiento, aunque la propia card advierte de la necesidad de verificar esa bandera al cargar el entorno. No se menciona RLHF, DPO ni datos de entrenamiento en el sentido habitual, pues el entrenamiento proviene de la interacción con el entorno Taxi-v4. No se identifican innovaciones técnicas adicionales.

## Capacidades

- Control de política en el entorno Taxi-v4: selecciona acciones óptimas a partir del estado actual del taxi, el pasajero y el destino.
- Resolución de tareas de refuerzo tabular: aprende a recoger y dejar pasajeros maximizando la recompensa acumulada.
- Compatibilidad con Gymnasium: el agente se carga desde el hub con `load_from_hub` y se usa directamente sobre `gym.make(model["env_id"])`.
- Reproducibilidad experimental: el fichero `q-learning.pkl` contiene los pesos de la Q-table y la metadata necesaria para reconstruir el entorno.
- No tiene capacidades de lenguaje, razonamiento simbólico, visión, audio, generación de código, tool calling ni agentes multi-paso.
- No soporta multilingüismo ni ningún otro dominio distinto del entorno Taxi-v4.

## Casos de uso

- Docencia y tutoriales de aprendizaje por refuerzo: uso del agente como ejemplo reproducible para enseñar Q-Learning tabular, comparando su política aprendida con una política aleatoria sobre Taxi-v4.
- Validación de entornos Gymnasium: útil para comprobar que una instalación de Gymnasium y Taxi-v4 funciona correctamente, verificando recompensas y dinámica del entorno antes de entrenar algoritmos más complejos.
- Línea base en experimentos comparativos: emplear los 7.56 +/- 2.71 de recompensa media como referencia inferior frente a métodos como SARSA, Q-Learning con redes (DQN) o métodos de gradiente de política en Taxi-v4.
- Reproducción de investigaciones educativas: punto de partida para reproducir resultados publicados o comparar hiperparámetros (alpha, gamma, epsilon) alterando el entrenamiento desde la Q-table cargada.
- Integración en pipelines de pruebas de agentes RL: usar el modelo como caso de humo en un pipeline que valida la carga de pesos y la ejecución de episodios antes de abordar tareas mayores.
- Demostración de despliegue en Hugging Face: ejemplo mínimo de un modelo de aprendizaje por refuerzo subido al hub con model-index y métricas declaradas, útil como plantilla para estructurar la model card de nuevos agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset/Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement learning | Taxi-v4 | mean_reward | 7.56 +/- 2.71 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La model card no incluye comparativas con otros agentes ni detalles sobre el número de episodios de evaluación.

## Requisitos de hardware

- Inferencia sobre Q-table en CPU: el fichero `q-learning.pkl` ocupa 0.0 GB en el repositorio y la tabla Q tiene 500 x 6 entradas, por lo que la carga y la evaluación son triviales en cualquier CPU.
- GPU: no es necesario GPU ni acelerador; la inferencia es una simple búsqueda de índice sobre la tabla Q.
- Memoria: el requisito dominante es la instalación de Gymnasium y sus dependencias, no el modelo.
- Opciones de despliegue: carga directa con `load_from_hub` y `gym.make`; no aplican servidores de inferencia LLM (vLLM, TGI, Ollama, llama.cpp) porque no es un modelo neuronal de lenguaje.
- Latencia y throughput: no disponibles; dependen de la implementación de Gymnasium y del bucle de episodios, con coste despreciable por paso en comparación con modelos neuronales.
- Infraestructura: un contenedor Python estándar con `gymnasium` y `huggingface_hub` es suficiente; no requiere CUDA.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en el hub con métricas directamente equiparables. La comparativa cualitativa con alternativas habituales en Taxi-v4 es la siguiente:

| Modelo | Algoritmo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| surfaceuser1/q-Taxi-v4 | Q-Learning tabular | Taxi-v4 | no disponible | Hugging Face Hub |
| Agentes Q-Learning del curso Deep RL (Hugging Face) | Q-Learning tabular | Taxi-v4 | no disponible | Hugging Face Hub |
| SARSA tabular sobre Taxi-v4 | SARSA | Taxi-v4 | no disponible | Implementación propia |
| DQN sobre Taxi-v4 | Deep Q-Network | Taxi-v4 | no disponible | Implementación propia |

No se dispone de valores de benchmark de estos modelos comparables en la informacion proporcionada, por lo que no se puede ofrecer una comparativa numérica.

## Limitaciones y advertencias

- Modelo específico de un único entorno: no generaliza fuera de Taxi-v4 y no puede usarse en otros dominios sin reentrenamiento.
- Métricas no verificadas: el `mean_reward` de 7.56 +/- 2.71 está declarado por el autor y marcado como `verified: false`, sin detalles del protocolo de evaluación (episodios, semilla, modo determinista).
- Advertencia de la model card: es necesario comprobar si el entorno se debe crear con `is_slippery=False` y otros atributos al cargar el modelo; usar la configuración incorrecta puede degradar el rendimiento.
- Licencia no disponible: no se especifica licencia, por lo que no se puede garantizar el uso comercial ni la redistribución de los pesos.
- Idiomas no disponibles: no aplica; no es un modelo de lenguaje y no produce texto.
- Riesgo de sobreajuste al entorno determinista: el resultado declarado sugiere un entrenamiento en modo `is_slippery=False`; su comportamiento en el modo resbaladizo (estocástico) no está documentado.
- Ausencia de hiperparámetros: la model card no incluye alpha, gamma, epsilon, número de episodios ni semilla, lo que dificulta la reproducción exacta del entrenamiento.
- Sin soporte para despliegue en infraestructura de inferencia LLM: herramientas como vLLM, TGI, llama.cpp u Ollama no son aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/surfaceuser1/q-Taxi-v4
- Documentación de Gymnasium (entorno Taxi-v4): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de Hugging Face Hub para `load_from_hub`: https://huggingface.co/docs/huggingface_hub
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
