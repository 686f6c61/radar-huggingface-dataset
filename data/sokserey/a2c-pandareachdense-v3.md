# Sokserey/a2c-PandaReachDense-v3

## Resumen

A2C-PandaReachDense-v3 es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo Advantage Actor-Critic (A2C) mediante la librería Stable-Baselines3. Lo publica el usuario Sokserey en Hugging Face como artefacto de un ejercicio del curso de Deep RL de Hugging Face (Unidad 6). No es un modelo de lenguaje ni un modelo generativo: es una política neuronal que controla el brazo robótico simulado Panda en la tarea PandaReachDense-v3 de pymoo/Gymnasium-Robotics, cuyo objetivo es mover el efector final hasta una posición objetivo en el espacio 3D.

El entorno PandaReachDense-v3 recompensa de forma densa la distancia al objetivo, de modo que el agente aprende a acercar la pinza al punto meta. El resultado declarado por el autor es una recompensa media de -0,25 +/- 0,14, lo que indica que la política se aproxima al objetivo pero no lo alcanza de forma consistente. Se trata de un modelo de demostración educativa, no de un sistema listo para producción.

La relevancia de esta ficha es acotada: sirve como referencia para quien quiera reproducir el flujo de entrenamiento A2C con Stable-Baselines3 en entornos robóticos de Gymnasium-Robotics, o como punto de partida para comparar con otros algoritmos (SAC, PPO, TD3) en la misma tarea. El repositorio pesa 0,0 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor (actor-critic) entrenada con A2C sobre Stable-Baselines3; capas y tamaños no especificados en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .zip de Stable-Baselines3) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | .zip (Stable-Baselines3) y vec_normalize.pkl (normalizador de observaciones) |
| Entorno de entrenamiento | PandaReachDense-v3 (Gymnasium-Robotics) |
| Algoritmo | A2C (Advantage Actor-Critic) |
| Framework | Stable-Baselines3 |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C, un método actor-critic on-policy que combina una política (actor) y una función de valor (crítico) actualizadas con estimaciones de ventaja. En Stable-Baselines3, A2C se implementa típicamente con una red MLP compartida o separada para actor y crítico, con observaciones vectoriales del entorno PandaReachDense-v3 (posición del efector final y del objetivo). El entrenamiento se realizó siguiendo la Unidad 6 del curso de Deep RL de Hugging Face, que propone entrenar agentes con Stable-Baselines3 y subirlos al Hub.

No se dispone de información sobre el número de pasos de entrenamiento, hiperparámetros (learning rate, n_steps, ent_coef, etc.), tamaño de las capas ocultas ni composición del dataset (en RL no hay dataset, sino interacciones con el simulador). El autor incluye un archivo `vec_normalize.pkl` que indica que se aplicó normalización de observaciones durante el entrenamiento; es imprescindible cargarlo junto con el modelo para que la política opere en el mismo régimen de entrada. No consta uso de RLHF, DPO ni técnicas de decodificación especulativa, por tratarse de un agente de control.

## Capacidades

- Control de un brazo robótico simulado Panda en la tarea de alcance (reach) en espacio 3D.
- Aprendizaje de política de control continuo a partir de recompensa densa.
- Inferencia determinista o estocástica según el modo de muestreo de la política.
- Carga directa con `A2C.load("a2c-PandaReachDense-v3.zip")` y `VecNormalize.load("vec_normalize.pkl", env)`.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.
- No tiene modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Reproducción de ejercicios del curso de Deep RL de Hugging Face: sirve como referencia para verificar que el pipeline de entrenamiento A2C con Stable-Baselines3 funciona en PandaReachDense-v3 y que el artefacto se sube correctamente al Hub.
- Comparación de algoritmos en la misma tarea: puede usarse como baseline A2C frente a SAC, PPO o TD3 en PandaReachDense-v3 para estudiar diferencias de convergencia y recompensa media.
- Docencia en robótica simulada: permite ilustrar el comportamiento de una política A2C en un entorno de manipulación con recompensa densa y analizar por qué la recompensa media es negativa.
- Pruebas de integración de Stable-Baselines3 con Gymnasium-Robotics: útil para validar la carga de modelos y normalizadores en pipelines de evaluación.
- Punto de partida para fine-tuning: se puede continuar el entrenamiento con más pasos o ajustar hiperparámetros para mejorar la recompensa media declarada.
- Estudio de normalización de observaciones: el archivo `vec_normalize.pkl` permite analizar el impacto de VecNormalize en el rendimiento del agente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Tarea | Dataset/entorno | Métrica | Valor |
|---|---|---|---|---|
| A2C | reinforcement-learning | PandaReachDense-v3 | mean_reward | -0,25 +/- 0,14 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; al ser una política MLP pequeña para observaciones vectoriales, cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: inferencia directa con Stable-Baselines3 en Python; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; en la práctica la inferencia es de milisegundos por paso en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sokserey/a2c-PandaReachDense-v3 | A2C | PandaReachDense-v3 | no aplica | no disponible | Hugging Face |
| Agentes PPO en PandaReachDense-v3 | PPO | PandaReachDense-v3 | no aplica | variable | Hugging Face (múltiples) |
| Agentes SAC en PandaReachDense-v3 | SAC | PandaReachDense-v3 | no aplica | variable | Hugging Face (múltiples) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparación se limita al algoritmo y al entorno.

## Limitaciones y advertencias

- Recompensa media negativa (-0,25 +/- 0,14): la política no alcanza el objetivo de forma consistente; no es apta para control real sin reentrenamiento.
- Modelo de demostración educativa, sin validación en producción ni verificación de resultados (verified: false en el model-index).
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Dependencia del archivo `vec_normalize.pkl`: cargar solo el .zip sin el normalizador produce comportamiento incorrecto.
- Sin información sobre hiperparámetros, semillas ni número de pasos: la reproducibilidad es limitada.
- No aplica a tareas de lenguaje, visión ni generación; cualquier uso fuera del entorno PandaReachDense-v3 requiere reentrenamiento.
- Riesgo de sobreajuste al simulador: el comportamiento en un Panda físico no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokserey/a2c-PandaReachDense-v3
- Curso de Deep RL de Hugging Face (Unidad 6): https://huggingface.co/learn/deep-rl-course/unit6/introduction
- Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Gymnasium-Robotics (PandaReachDense-v3): https://robotics.farama.org/envs/fetch/reach/
