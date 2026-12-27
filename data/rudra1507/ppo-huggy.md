# Rudra1507/ppo-Huggy

## Resumen

`Rudra1507/ppo-Huggy` es un modelo de aprendizaje por refuerzo profundo que contiene la política entrenada de un agente autónomo para controlar a Huggy, un perro virtual del entorno Unity ML-Agents, con el objetivo de recoger un palo. Lo publica el usuario Rudra1507 en Hugging Face y se ha entrenado con el algoritmo Proximal Policy Optimization (PPO) sobre el entorno de simulación de Unity, usando PyTorch como marco de aprendizaje profundo.

No es un modelo de lenguaje ni un transformer generativo: es un artefacto de política (policy) para un entorno concreto de ML-Agents, empaquetado con la librería `mlagents` y exportado también a ONNX. Su relevancia es formativa y experimental: sirve como ejemplo reproducible de un flujo completo de RL (entorno, observaciones, recompensas, optimización de política y publicación en el Hub) y se puede probar de forma interactiva en una demo de Hugging Face Spaces.

El repositorio ocupa aproximadamente 0,2 GB, se publicó el 24 de diciembre de 2026, acumula 28 descargas y no tiene likes. La licencia es MIT y la model card declara el idioma inglés, aunque el modelo no procesa lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y red de valor (actor-critic) para PPO, entrenada con Unity ML-Agents; no es un transformer |
| Parametros totales | No disponible en la informacion proporcionada (los ficheros de configuración del repo contienen el tamaño de capas, pero no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; no aplica (el agente observa el estado del entorno, no secuencias de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en el formato nativo de ML-Agents y una exportación ONNX |
| Idiomas soportados | Ingles declarado en la model card; sin capacidades linguisticas reales |
| Licencia | MIT |
| Formato de pesos | Formato de modelo de Unity ML-Agents (`.onnx` y ficheros de modelo de ML-Agents en el repositorio) |

## Arquitectura y entrenamiento

El modelo implementa una política PPO estándar de tipo actor-critic: una red de política que selecciona acciones a partir de las observaciones del entorno y una red de valor que estima el retorno esperado. El entrenamiento se realizó con Unity ML-Agents sobre el entorno Huggy, donde el agente recibe observaciones del entorno, elige acciones, obtiene recompensas y actualiza su política limitando el tamaño de las actualizaciones mediante el objetivo recortado (clipped objective) de PPO. La model card menciona el uso de estimación de ventajas (GAE), factor de descuento (gamma), coeficiente de entropía (beta), parámetro de recorte (epsilon), tamaño de lote y de búfer, y un número determinado de pasos de entrenamiento, aunque no publica los valores concretos; estos estarían en los ficheros de configuración del repositorio.

El proyecto se desarrolló en Python con PyTorch, usando Google Colab como entorno de entrenamiento y TensorBoard para visualizar métricas. No hay datos sobre el número de pasos totales, la composición del dataset (en RL no hay dataset, sino experiencia generada por interacción) ni sobre técnicas de optimización adicionales como RLHF o DPO, que no aplican a este tipo de modelo. La model card describe el flujo de trabajo completo: entorno de Unity, observaciones del agente, red de política PPO, selección de acción, interacción con el entorno, cálculo de recompensa, optimización de la política y publicación del agente entrenado en el Hub.

## Capacidades

- Control de un agente autónomo en el entorno Huggy de Unity ML-Agents: navegar y recoger un palo.
- Aprendizaje por refuerzo mediante PPO con redes de política y valor.
- Toma de decisiones secuencial a partir de observaciones del entorno (no de texto).
- Exportación a ONNX para inferencia en otros entornos compatibles.
- Publicación e integración con Hugging Face Hub y con la demo interactiva de Spaces.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling, capacidades de agente multi-paso ni multilingüismo.

## Casos de uso

- Docencia y aprendizaje de RL: el modelo sirve como ejemplo práctico y reproducible de un pipeline completo de PPO con Unity ML-Agents, desde la configuración del entorno hasta la publicación en el Hub.
- Demostración interactiva en Spaces: se puede cargar en la demo pública de Huggy para observar el comportamiento de un agente entrenado sin necesidad de entrenar uno propio.
- Punto de partida para experimentos de hiperparámetros: el repositorio incluye los artefactos de entrenamiento, lo que permite comparar configuraciones de PPO (learning rate, batch size, gamma, GAE lambda, epsilon) sobre el mismo entorno.
- Pruebas de exportación e integración ONNX: el fichero ONNX permite validar pipelines de inferencia en aplicaciones que consuman modelos ONNX fuera de Unity.
- Evaluación de entornos personalizados en Unity: el agente puede servir como referencia de comportamiento para comparar entornos o recompensas modificadas.
- Investigación sobre reward shaping: al ser un entorno sencillo, es útil para estudiar cómo cambios en la función de recompensa afectan al comportamiento aprendido del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0,2 GB y corresponde a una red neuronal pequeña de ML-Agents, por lo que cabe en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte para ONNX o PyTorch es suficiente (por ejemplo, RTX 3060 o superior, aunque no es necesaria).
- GPU consumer: sí, cabe en cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: Unity ML-Agents (carga directa del modelo en el entorno), inferencia ONNX en Python con ONNX Runtime, y la demo interactiva de Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un entorno de simulación, dependen del motor de Unity y del bucle de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rudra1507/ppo-Huggy | Política PPO para Unity Huggy | No disponible | No aplica | No disponible | MIT | Hugging Face Hub |
| Modelos de referencia del curso Deep RL de Hugging Face (por ejemplo, `ThomasSimonini/Huggy` o similares del curso) | Políticas PPO para el mismo entorno | No disponible | No aplica | No disponible | No disponible | Hugging Face Hub y Spaces |
| Políticas entrenadas con Stable-Baselines3 para entornos similares | PPO/SAC/DQN | No disponible | No aplica | No disponible | MIT (en el caso de SB3) | Repositorios y documentación de SB3 |

No se dispone de datos de benchmarks ni de parámetros concretos de estos modelos comparables en la información proporcionada, por lo que la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para el entorno Huggy de Unity ML-Agents; no generaliza a otros entornos ni tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa ni genera texto, no responde preguntas y no tiene capacidades de razonamiento lingüístico.
- No hay datos publicados de rendimiento (recompensa media, tasa de éxito, pasos de entrenamiento) que permitan evaluar su calidad de forma objetiva.
- La model card no detalla los hiperparámetros efectivos ni el número de pasos, lo que dificulta reproducir el entrenamiento exacto.
- Posible sobreajuste al entorno de entrenamiento y sensibilidad a cambios en la recompensa o en las observaciones.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción.
- El autor no ofrece documentación sobre sesgos ni sobre el comportamiento del agente en condiciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rudra1507/ppo-Huggy
- Demo interactiva en Spaces: https://huggingface.co/spaces/ThomasSimonini/Huggy
- Perfil del autor: https://huggingface.co/Rudra1507
- Curso Deep Reinforcement Learning de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Unity ML-Agents Toolkit: https://github.com/Unity-Technologies/ml-agents
- Documentación de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
