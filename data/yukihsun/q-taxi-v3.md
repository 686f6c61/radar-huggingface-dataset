# YukiHSun/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno Taxi-v3 de Gymnasium. Lo publica el usuario YukiHSun en Hugging Face y no se trata de un modelo de lenguaje, sino de una tabla Q serializada (fichero `q-learning.pkl`) que se carga junto a la definición del entorno para reproducir la política aprendida. El entorno Taxi-v3 es un problema clásico de planificación con 500 estados discretos y 6 acciones, donde un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadrícula.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo mínimo y reproducible de un agente Q-Learning funcional que alcanza una recompensa media de 7,50 ± 2,78 según declara el autor (métrica no verificada). No dispone de arquitectura neuronal, parámetros, contexto ni capacidades de generación; cualquier comparación con modelos de lenguaje o de visión es inaplicable.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no incluye licencia ni idiomas declarados. Es, por tanto, un artefacto de investigación de pequeño formato, útil para estudiar el flujo de entrenamiento y carga de agentes tabulares en el ecosistema de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q sobre estados y acciones discretos) |
| Parametros totales | no disponible (tabla Q, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de 500 estados discretos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (serialización pickle de la tabla Q) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un algoritmo de aprendizaje por refuerzo off-policy y sin modelo que actualiza una tabla Q indexada por el estado discreto del entorno Taxi-v3 (500 estados) y las 6 acciones posibles (moverse al norte, sur, este, oeste, recoger pasajero y dejar pasajero). La política final es la acción con mayor valor Q en cada estado, típicamente con una política epsilon-greedy durante el entrenamiento.

La model card no detalla hiperparámetros (tasa de aprendizaje, factor de descuento, epsilon, número de episodios), la composición del dataset de entrenamiento ni si se aplicaron técnicas adicionales. Tampoco indica si el entorno se configuró con `is_slippery=True` o `False`, un detalle relevante porque cambia la estocasticidad de las transiciones y, con ello, la dificultad del problema. No hay innovaciones técnicas destacables: es una implementación personal (`custom-implementation`) de un algoritmo estándar.

## Capacidades

- Resolución del entorno Taxi-v3: recoger y dejar pasajeros en una cuadrícula de 5x5 con cuatro ubicaciones y paredes.
- Política determinista derivada de la tabla Q para seleccionar acciones en cada estado.
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl` y el `env_id` correspondiente.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión ni audio.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo para explicar Q-Learning tabular, la actualización de valores y la política epsilon-greedy en un entorno con espacio de estados finito.
- Reproducción de experimentos: cargar el modelo con `load_from_hub` y evaluar la recompensa media en Taxi-v3 para contrastar con el valor declarado de 7,50 ± 2,78.
- Punto de partida para comparativas de algoritmos: servir de baseline tabular frente a métodos como SARSA, Double Q-Learning o aproximaciones con redes neuronales en el mismo entorno.
- Pruebas de infraestructura de RL: validar pipelines de carga de agentes desde el Hub, serialización con pickle y ejecución con Gymnasium en entornos de CI.
- Material de tutoriales y notebooks: ilustrar el ciclo completo de entrenamiento, guardado y publicación de un agente en Hugging Face.
- Experimentos de sensibilidad al entorno: modificar `is_slippery` y medir cómo cambia el rendimiento de la política aprendida, útil para estudiar robustez en entornos estocásticos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,50 ± 2,78 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es una tabla Q en pickle de tamaño despreciable (repositorio de 0,0 GB).
- GPU recomendadas: no aplica; la inferencia es una consulta a una tabla en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU.
- Despliegue: Python con Gymnasium y el helper `load_from_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, pero al ser una búsqueda en tabla la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto/estados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | 500 estados | no disponible | Hugging Face |
| Agentes Q-Learning de referencia (p. ej. los generados por el RL Zoo de Stable-Baselines3) | Q-Learning / DQN | Taxi-v3 y otros | variable | MIT (según proyecto) | Hugging Face / GitHub |
| Agentes SARSA tabulares sobre Taxi-v3 | SARSA | Taxi-v3 | 500 estados | variable | Repositorios de tutoriales |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La métrica de recompensa media (7,50 ± 2,78) está declarada por el autor y marcada como no verificada; conviene reproducirla antes de citarla.
- No se especifica si el entorno usa `is_slippery=True` o `False`; el rendimiento puede diferir sustancialmente según la configuración.
- La política es específica de Taxi-v3 y no generaliza a otros entornos ni a variantes con distinto espacio de estados.
- No hay licencia declarada, lo que impide determinar las condiciones de uso comercial o de redistribución.
- El formato pickle puede suponer un riesgo de seguridad al deserializar ficheros de origen no confiable.
- No hay información sobre hiperparámetros, semillas ni número de episodios, lo que dificulta la reproducibilidad exacta.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/q-Taxi-v3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de Hugging Face Hub para RL: https://huggingface.co/docs/hub/en/models
