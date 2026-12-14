# Sushii-in/ppo-Pyramid

## Resumen

`Sushii-in/ppo-Pyramid` es un modelo de aprendizaje por refuerzo (reinforcement learning) entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramid del ecosistema Unity ML-Agents. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política neuronal (policy network) que controla un agente dentro de una simulación 3D de Unity. Lo publica el usuario Sushii-in en Hugging Face bajo el pipeline `reinforcement-learning` y la librería `ml-agents`.

El modelo resuelve una tarea concreta de control de agente en un entorno de tipo "Pyramids" (probablemente el escenario de ejemplo de ML-Agents en el que el agente debe recoger y apilar bloques). Su relevancia es limitada fuera de ese contexto: sirve como ejemplo reproducible de entrenamiento PPO con ML-Agents y como artefacto listo para visualizarse en el visor web de Unity en Hugging Face.

La información pública es muy escasa: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, no declara licencia ni idiomas, y la model card es la plantilla estándar que genera automáticamente ML-Agents al subir un modelo entrenado. No hay datos de arquitectura de red, hiperparámetros, número de pasos de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para PPO (ML-Agents); topología y capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.nn` / `.onnx` (según la model card, seleccionables en el visor de Unity) |

## Arquitectura y entrenamiento

El modelo es una política entrenada con PPO, el algoritmo de optimización de política por defecto en Unity ML-Agents. La arquitectura interna (número de capas, unidades por capa, tipo de codificador de observaciones —vectorial, visual o híbrido—) no se especifica en la información disponible. En ML-Agents, el agente suele combinar una red de política (actor) y una red de valor (crítico), opcionalmente con memoria recurrente (LSTM) si el entorno lo requiere.

No se dispone de datos sobre el número de pasos de entrenamiento, la composición de las observaciones, el uso de recompensas intrínsecas (curiosity, RND), ni si se aplicaron técnicas como self-play o curriculum learning. La model card únicamente indica que el entrenamiento se puede reanudar con `mlagents-learn ... --resume`, lo que sugiere que el checkpoint intermedio está incluido en el repositorio.

## Capacidades

- Control de un agente en el entorno Pyramid de Unity ML-Agents (movimiento y manipulación de bloques dentro de la simulación).
- Inferencia en tiempo real dentro del motor Unity mediante el formato `.nn` o `.onnx`.
- Visualización directa en el navegador a través del visor de modelos de Unity en Hugging Face.
- Reanudación del entrenamiento desde el checkpoint publicado.
- No soporta generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `mlagents-learn --resume` para continuar el entrenamiento y comparar curvas de recompensa en TensorBoard.
- Docencia y formación: usar el modelo como ejemplo mínimo de un agente PPO entrenado en ML-Agents para explicar el ciclo observación-acción-recompensa.
- Demostración interactiva: desplegar el agente en el visor web de Unity en Hugging Face para mostrar el comportamiento aprendido sin instalar nada.
- Punto de partida para fine-tuning: emplear los pesos como inicialización en variantes del entorno Pyramid (por ejemplo, con obstáculos adicionales) para acelerar la convergencia.
- Benchmarking de algoritmos: comparar este PPO con otros algoritmos de ML-Agents (SAC, POCA) sobre el mismo entorno para evaluar sample efficiency.
- Integración en pipelines de CI de RL: validar que el agente alcanza una recompensa mínima en un número fijo de episodios como test de regresión del entrenamiento.
- Prototipado de entornos personalizados: reutilizar la configuración de entrenamiento como plantilla para nuevos escenarios de ML-Agents.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política de ML-Agents de tamaño reducido (repo de 0.0 GB), es esperable que quepa en cualquier GPU consumer, pero no se confirma en la información.
- GPU recomendadas: no disponible. Para inferencia en Unity basta con ejecutar el motor en CPU o GPU integrada en la mayoría de escenarios de ML-Agents.
- Cabe en GPU consumer: probablemente sí, sin datos oficiales.
- Opciones de despliegue: Unity ML-Agents (runtime `.nn`/`.onnx`), visor web de Unity en Hugging Face, ONNX Runtime para inferencia fuera de Unity.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sushii-in/ppo-Pyramid | Pyramids (ML-Agents) | PPO | no disponible | Hugging Face |
| unity/ML-Agents oficiales (p. ej. Huggy, Walker) | Entornos oficiales ML-Agents | PPO / SAC | según repositorio Unity | Hugging Face (org. unity) |
| Cualquier política PPO de ML-Agents publicada por la comunidad | Variable | PPO | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ámbito extremadamente restringido: el modelo solo es útil en el entorno Pyramid para el que fue entrenado; no generaliza a otras tareas.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Sin métricas de evaluación: no hay recompensa media, tasa de éxito ni curvas de aprendizaje publicadas, por lo que se desconoce la calidad real de la política.
- Riesgo de sobreajuste al escenario exacto de entrenamiento (semilla, configuración del entorno, versión de ML-Agents).
- Compatibilidad de versión: los archivos `.nn` están ligados a la versión de ML-Agents usada en el entrenamiento; pueden fallar en versiones distintas.
- Repositorio sin mantenimiento aparente (0 descargas, 0 likes, sin documentación adicional).
- No aplica sesgo lingüístico ni riesgo de alucinación en el sentido de los LLM, pero sí puede exhibir comportamientos degenerados o explotar recompensas de forma no deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sushii-in/ppo-Pyramid
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización Unity en Hugging Face (visor de agentes): https://huggingface.co/unity
