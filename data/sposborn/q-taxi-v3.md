# Sposborn/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo tabular que implementa Q-Learning sobre el entorno Taxi-v3 de Gymnasium. Lo desarrolla el usuario Sposborn en el contexto de la Unidad 2 del curso Deep RL de Hugging Face, como ejercicio formativo de implementación propia y no como un modelo de propósito general.

A diferencia de los modelos de lenguaje, no contiene una red neuronal ni parámetros entrenables profundos: el artefacto publicado consiste en una tabla Q serializada (fichero `q-learning.pkl`) junto con los metadatos del entorno. El problema que resuelve es el clásico pickup-and-drop de Taxi-v3, donde el agente aprende a recoger y dejar pasajeros maximizando la recompensa acumulada.

Su relevancia práctica es limitada fuera del ámbito educativo: sirve como referencia mínima y reproducible para validar pipelines de RL, entender el flujo de publicación en Hugging Face Hub y comparar implementaciones de Q-Learning tabular antes de pasar a métodos deep RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (sin red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entorno Taxi-v3: 500 estados discretos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) cargado vía `huggingface_sb3` |

## Arquitectura y entrenamiento

q-Taxi-v3 es un agente de Q-Learning tabular clásico. Mantiene una tabla Q indexada por el par (estado, acción) del entorno Taxi-v3, que tiene 500 estados discretos y 6 acciones (moverse al norte, sur, este, oeste, recoger pasajero y dejarlo). El entrenamiento actualiza iterativamente los valores Q mediante la regla de Bellman con una tasa de aprendizaje y factor de descuento (no detallados en la model card) y una política epsilon-greedy de exploración.

No hay datos de entrenamiento en forma de corpus ni uso de RLHF/DPO, ya que el aprendizaje proviene exclusivamente de la interacción con el entorno simulado. La model card no aporta hiperparámetros, número de episodios ni plan de decaimiento de epsilon, por lo que detalles como learning rate, gamma o estrategia de exploración se desconocen en este documento. El agente se publica con la etiqueta `custom-implementation`, señalando que la implementación no es la de una librería estándar.

## Capacidades

- Resolución del entorno Taxi-v3 mediante política greedy derivada de la tabla Q.
- Aprendizaje tabular sin requisitos de GPU.
- Carga directa con `huggingface_sb3.load_from_hub` y `gymnasium.make`.
- Serialización portable en `pickle` para reutilización rápida.
- No soporta generación de texto, código, visión, audio ni tool calling.
- No dispone de capacidades multilingües ni de agentes multi-paso.
- Sin soporte de cuantización ni formatos GGUF/safetensors.

## Casos de uso

- Docencia y formación en RL: sirve como ejemplo mínimo reproducible para explicar la actualización de Bellman y la política epsilon-greedy en un entorno finito, con la ventaja de que el entrenamiento se completa en segundos.
- Validación de pipelines de RL: útil para comprobar que un script de entrenamiento, evaluación y publicación en Hugging Face Hub funciona de extremo a extremo antes de escalar a agentes deep RL.
- Reproducibilidad comparativa: permite contrastar implementaciones tabulares entre estudiantes y publicar resultados con el campo `model-index` de la model card.
- Prototipado de entornos personalizados: los patrones de carga (pickle + gymnasium) se trasladan a entornos propios con espacio de estados discreto.
- Demos interactivas sencillas: puede integrarse en notebooks para mostrar visualmente la política aprendida en Taxi-v3, sin dependencias pesadas.
- Investigación sobre métodos tabulares: referencia para comparar variantes como Double Q-Learning o SARSA en el mismo entorno antes de pasar a DQN.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.56 +/- 2.71 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (tabla Q en CPU, el artefacto ocupa el repo de 0.0 GB).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier consumer GPU y también en entornos sin GPU.
- Opciones de despliegue: carga mediante `huggingface_sb3` y `gymnasium` en Python; no hay soporte para vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; la consulta a la tabla Q es O(1) y el coste dominante es el propio bucle del entorno Gymnasium.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Contexto/estados | Licencia | Resultado | Disponibilidad |
|---|---|---|---|---|---|---|
| Sposborn/q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | 500 estados | no disponible | 7.56 +/- 2.71 | HF Hub |
| Implementacion de referencia del curso HF | Q-Learning tabular | Taxi-v3 | 500 estados | no disponible | no disponible | Curso HF |
| DQN en Taxi-v3 | Deep RL | Taxi-v3 | 500 estados | no disponible | no disponible | no disponible |

Los dos comparadores son referencias funcionales de la misma tarea; no se dispone de datos de rendimiento publicados para ellos en la información proporcionada.

## Limitaciones y advertencias

- Es un agente específico para Taxi-v3: no generaliza a otros entornos ni tareas distintas.
- La licencia no está declarada, por lo que el uso comercial requiere contactar con el autor o asumir el riesgo legal correspondiente.
- La metrica `mean_reward` no está verificada (`verified: false`) y procede del propio autor.
- No se documentan hiperparámetros de entrenamiento, número de episodios ni semilla, lo que dificulta la reproducción exacta.
- La política es greedy sobre la tabla Q y no incorpora información sobre incertidumbre ni safety.
- El formato de pesos es `pickle`; cargar artefactos pickle de origen desconocido en producción implica riesgo de ejecución de código arbitrario.
- El resultado 7.56 +/- 2.71 refleja una varianza apreciable; puede no ser una política completamente estable en todos los episodios.

## Enlaces

- Hugging Face: https://huggingface.co/Sposborn/q-Taxi-v3
- Curso Deep RL de Hugging Face (Unidad 2): https://huggingface.co/learn/deep-rl-course/
- Modelo de referencia del curso (no incluido en la información): no disponible
