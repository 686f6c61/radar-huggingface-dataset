# njdonato/ppo-LunarLander-v3

## Resumen

`njdonato/ppo-LunarLander-v3` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno LunarLander-v3 de Gymnasium. Lo publica el usuario njdonato en Hugging Face como parte de un ejercicio del curso de deep reinforcement learning de Hugging Face, con una implementación propia del algoritmo.

No es un modelo de lenguaje: es una política neuronal que mapea observaciones continuas de 8 dimensiones (posición, velocidad, ángulo, contacto con el suelo de las patas) a 4 acciones discretas (no hacer nada, encender motor principal, encender motor lateral izquierdo, encender motor lateral derecho). El objetivo es aterrizar una nave entre dos banderas sin estrellarse.

Su relevancia es limitada fuera del ámbito educativo: sirve como referencia de hiperparámetros de PPO (5 millones de pasos, 16 entornos paralelos, learning rate 0,0003 con annealing) y como ejemplo reproducible de entrenamiento con CleanRL y registro en el Hub. El autor reporta una recompensa media de 133,65 ± 51,54 en LunarLander-v3, por encima del umbral de 200 que suele considerarse "resuelto" en este entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor (MLP) para PPO; dimensiones de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL, observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB; probablemente pesos PyTorch) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte (clipping) de la ratio de probabilidades (clip_coef = 0,2) y ventaja generalizada (GAE con gamma = 0,999 y gae_lambda = 0,98). Según los hiperparámetros de la model card, se usan 16 entornos en paralelo, 1024 pasos por entorno (batch_size = 16384), 32 minibatches de 512 muestras, 4 épocas de actualización por iteración, normalización de ventajas y recorte de la pérdida de valor.

El entrenamiento total es de 5.000.000 de timesteps con semilla 1, modo determinista de PyTorch, annealing del learning rate (0,0003 inicial) y coeficientes de entropía 0,01 y de función de valor 0,5, con norma máxima de gradiente 0,5. La configuración corresponde a una implementación propia de PPO (tag `custom-implementation`) dentro del curso de deep RL, ejecutada con CUDA activado y sin seguimiento en Weights & Biases (`track: False`). No se documenta la composición del dataset ni fases de RLHF/DPO, porque no aplica a este tipo de modelo.

## Capacidades

- Control de política en el entorno LunarLander-v3: selecciona acciones discretas a partir de observaciones continuas de 8 dimensiones.
- Aprendizaje por refuerzo con PPO: política estocástica entrenada con clipping y GAE.
- Ejecución determinista o estocástica según el modo de muestreo de la política.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle de interacción del entorno.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente y su configuración de hiperparámetros como referencia reproducible de PPO en un entorno de control continuo con acciones discretas.
- Reproducción de experimentos: la semilla fija (seed = 1) y los hiperparámetros explícitos permiten replicar el entrenamiento y comparar curvas de recompensa.
- Punto de partida para ajuste fino: cargar los pesos como inicialización y continuar el entrenamiento en variantes de LunarLander o entornos con espacio de observación similar.
- Evaluación de políticas en pipelines de RL: integrar el agente en un bucle de evaluación con Gymnasium para medir recompensa media y varianza por episodio.
- Comparación de algoritmos: contrastar PPO con otros métodos (DQN, SAC, A2C) sobre el mismo entorno usando esta configuración como línea base.
- Demostración de publicación en el Hub: ejemplo de cómo registrar un agente de RL con model-index y métricas declaradas en Hugging Face.
- Análisis de estabilidad del entrenamiento: estudiar la varianza de la recompensa (133,65 ± 51,54) y su relación con el annealing del learning rate y el número de entornos paralelos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v3 | mean_reward | 133,65 ± 51,54 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (política MLP de tamaño no especificado; cabe en cualquier GPU y en CPU).
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento se ejecutó con CUDA activado según la model card.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa de pesos con PyTorch y ejecución en bucle con Gymnasium; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de RL).
- Latencia y throughput estimados: no disponibles; dependen del entorno y del hardware, pero son del orden de microsegundos por paso de inferencia en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| njdonato/ppo-LunarLander-v3 | PPO | LunarLander-v3 | 133,65 ± 51,54 | No disponible | Hugging Face |
| Agentes PPO de referencia del curso deep RL | PPO | LunarLander-v3 | No disponible | No disponible | Hugging Face |
| Agentes DQN para LunarLander | DQN | LunarLander-v3 | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos verificados de otros agentes en la información proporcionada; la comparativa se limita a señalar la existencia de alternativas del mismo curso y de otros algoritmos para el mismo entorno.

## Limitaciones y advertencias

- Métrica no verificada: el valor de recompensa media (133,65 ± 51,54) está declarado por el autor con `verified: false`.
- Varianza elevada: la desviación típica de 51,54 indica un rendimiento inestable entre episodios; no se garantiza convergencia a una política óptima.
- Licencia no especificada: no hay información sobre permisos de uso comercial o redistribución.
- Tamaño del repo de 0,0 GB: puede indicar que los pesos no están subidos o que son muy pequeños; conviene verificar la disponibilidad real de los ficheros antes de usarlo.
- Ámbito muy restringido: solo es válido para LunarLander-v3; no generaliza a otros entornos ni tareas.
- Sin documentación de arquitectura: no se detallan las capas de la red ni el número de parámetros, lo que dificulta la reproducibilidad exacta.
- Sin información de sesgos ni de riesgos de alucinación: no aplica a un agente de RL, pero tampoco se documenta el comportamiento fuera de distribución del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/njdonato/ppo-LunarLander-v3
- Entorno LunarLander-v3 (Gymnasium): no disponible en la información proporcionada
- Curso de deep reinforcement learning de Hugging Face: no disponible en la información proporcionada
- Repositorio CleanRL (referenciado en los hiperparámetros): no disponible en la información proporcionada
