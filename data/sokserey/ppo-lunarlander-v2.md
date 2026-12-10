# Sokserey/ppo-LunarLander-v2

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno LunarLander-v2 de OpenAI Gym/Gymnasium, usando la librería stable-baselines3. No es un modelo de lenguaje ni un transformer generativo: es una política neuronal de refuerzo que mapea observaciones del entorno (posición, velocidad, ángulo, contacto con el suelo, estado de las patas) a una de cuatro acciones discretas (no hacer nada, encender motor principal, encender motor lateral izquierdo, encender motor lateral derecho).

El modelo lo publica el usuario Sokserey en Hugging Face y sigue el formato estándar de los agentes exportados con huggingface_sb3, el mismo que emplean los ejercicios del curso de Deep Reinforcement Learning de Hugging Face. El repositorio es de tamaño mínimo (0.0 GB), coherente con una política MLP de pocas capas y decenas de miles de parámetros.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un agente PPO que alcanza una recompensa media de 266.09 ± 16.86 en LunarLander-v2, por encima del umbral de 200 que se suele considerar resuelto para este entorno. No está pensado para producción ni para tareas fuera de ese entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO con red MLP (actor-crítico), entrenada con stable-baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observación de 8 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se documentan conversiones) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch de stable-baselines3 (`.zip`), cargables con `huggingface_sb3` |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (clipped surrogate objective) y actor-crítico. La política es una red perceptrón multicapa que procesa el vector de observación de 8 componentes de LunarLander-v2 y produce logits sobre 4 acciones discretas; el crítico estima el valor del estado. No hay mecanismos de atención, memoria externa ni componentes multimodales.

El entrenamiento se realizó sobre el entorno LunarLander-v2 con la implementación de stable-baselines3. La model card no documenta hiperparámetros (learning rate, número de timesteps, tamaño de batch, coeficiente de entropía, GAE lambda), composición del dataset (en RL no aplica en el sentido supervisado) ni si hubo búsqueda de hiperparámetros. Tampoco se indica el número total de pasos de entorno utilizados. La única métrica declarada es la recompensa media final de 266.09 ± 16.86, marcada como no verificada (`verified: false`).

## Capacidades

- Control de política discreta en el entorno LunarLander-v2: selecciona entre 4 acciones para aterrizar el módulo lunar.
- Aprendizaje por refuerzo profundo: política entrenada con PPO, apta como referencia de implementación.
- Integración con stable-baselines3 y huggingface_sb3 para carga y evaluación.
- Reproducibilidad de experimentos: sirve como baseline para comparar variantes de PPO.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Docencia y tutoriales de RL: usar el agente como ejemplo resuelto de PPO en un entorno clásico de control, cargándolo con `load_from_hub` y evaluándolo con `evaluate_policy` de stable-baselines3.
- Baseline de comparación: medir la recompensa media de nuevas variantes de PPO (por ejemplo, con distintos coeficientes de entropía o GAE) contra los 266.09 ± 16.86 declarados.
- Pruebas de infraestructura de RL: validar pipelines de entrenamiento, evaluación y registro de modelos en Hugging Face con un agente de bajo coste computacional.
- Investigación en robustez: evaluar cómo se degrada la política ante perturbaciones del entorno (viento, cambios de gravedad) para estudiar generalización en RL.
- Reproducción de resultados: verificar el umbral de resolución de LunarLander-v2 (>200 de recompensa media) con un checkpoint concreto.
- Demostraciones visuales: renderizar episodios del aterrizaje para material divulgativo o clases, dado el bajo coste de inferencia de una MLP pequeña.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| reinforcement-learning | LunarLander-v2 | mean_reward | 266.09 ± 16.86 |

No se han publicado otros resultados de benchmarks en la información disponible. No hay comparación con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; una MLP de pocas capas cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna ejecuta la política a tiempo real. GPU opcional (cualquier modelo, incluida una GTX 1050 o superior) para entrenamiento o evaluación por lotes.
- Cabe en GPU consumer: sí, en todas; el cuello de botella es el renderizado del entorno, no el modelo.
- Opciones de despliegue: stable-baselines3 (`PPO.load`), huggingface_sb3 para descarga, Gymnasium para el entorno; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por la arquitectura, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sokserey/ppo-LunarLander-v2 | PPO | LunarLander-v2 | 266.09 ± 16.86 | no disponible | Hugging Face |
| Agentes de referencia del curso HF Deep RL | PPO | LunarLander-v2 | no disponible en esta ficha | no disponible | Hugging Face (varios autores) |
| Alternativas DQN/A2C para LunarLander-v2 | DQN / A2C | LunarLander-v2 | no disponible en esta ficha | no disponible | Hugging Face / stable-baselines3 zoo |

No se dispone de datos verificados de los modelos comparables en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Específico del entorno: la política solo es válida para LunarLander-v2 con la misma configuración de observación y acción; no generaliza a otros entornos.
- Resultado no verificado: la métrica 266.09 ± 16.86 está marcada como `verified: false`; conviene reproducirla antes de usarla como referencia.
- Falta de documentación: la model card no incluye hiperparámetros, número de timesteps ni código de uso (contiene un TODO).
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial queda sin garantías legales; conviene contactar con el autor.
- Sin información de sesgos ni robustez: no se documentan evaluaciones ante perturbaciones del entorno.
- No apto para tareas de lenguaje, visión ni agentes conversacionales; cualquier uso fuera de RL es inadecuado.
- Riesgo de sobreajuste al entorno de entrenamiento: sin datos de evaluación en variantes del entorno, la generalización es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokserey/ppo-LunarLander-v2
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- Curso Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
