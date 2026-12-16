# Samru12/ppo-LunarLander-v2-cleanrl

## Resumen

`Samru12/ppo-LunarLander-v2-cleanrl` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v2 de Gymnasium. Lo publica el usuario Samru12 en Hugging Face como artefacto de un ejercicio del curso de Deep Reinforcement Learning, siguiendo la implementación de referencia de CleanRL. No es un modelo de lenguaje ni una red neuronal generativa: es una política neuronal pequeña que mapea observaciones del entorno (8 variables de estado) a acciones discretas (4 acciones posibles: no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho).

El interés práctico es limitado fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline PPO completo (recolección de rollouts, cálculo de ventajas con GAE, actualización con clipping, annealing del learning rate) y como referencia para comparar implementaciones propias. El rendimiento declarado es bajo: recompensa media de -24,69 con desviación de ±99,24, lo que indica una política que no ha convergido a un aterrizaje estable (el umbral habitual de "resuelto" en LunarLander-v2 es 200).

El repositorio ocupa 0,0 GB, no declara licencia ni idiomas, y no incluye información sobre arquitectura de la red, número de parámetros ni formato de pesos más allá de los tags de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para PPO; la model card no detalla capas ni tamaños) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL con observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo ocupa 0,0 GB; no se especifica el artefacto) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal. Por los hiperparámetros publicados se deduce que se trata de la implementación estándar de PPO de CleanRL para entornos discretos: un actor y un crítico (habitualmente dos MLP independientes) entrenados con `total_timesteps = 1.000.000`, `num_envs = 4`, `num_steps = 128`, `batch_size = 512` y `minibatch_size = 128`, lo que da 4 minibatches por actualización y 4 épocas de optimización (`update_epochs = 4`).

El resto de hiperparámetros son los valores por defecto de CleanRL: `learning_rate = 0.00025` con annealing activado, `gamma = 0.99`, `gae_lambda = 0.95`, `clip_coef = 0.2`, `clip_vloss = True`, `ent_coef = 0.01`, `vf_coef = 0.5`, `max_grad_norm = 0.5`, `norm_adv = True`, `seed = 1`, `torch_deterministic = True` y ejecución en CUDA. No se menciona ningún tipo de RLHF, DPO ni innovación técnica adicional; el entrenamiento es PPO on-policy clásico con GAE.

## Capacidades

- Control discreto en el entorno LunarLander-v2: selecciona una de las 4 acciones disponibles a partir de las 8 variables de observación.
- Política entrenada con PPO on-policy y ventajas calculadas mediante GAE (lambda 0,95).
- Reproducibilidad parcial: semilla fija (`seed = 1`) y modo determinista de PyTorch activado.
- Registro de métricas con TensorBoard (tag `tensorboard` en el repositorio).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni de capacidades de visión o audio.

## Casos de uso

- Docencia y reproducción de PPO: el repositorio permite reproducir un entrenamiento PPO completo sobre LunarLander-v2 con los hiperparámetros exactos documentados, útil en cursos de deep RL para comparar resultados entre semillas.
- Línea base para experimentos propios: sirve como punto de partida para medir mejoras al cambiar `total_timesteps`, `num_envs`, `learning_rate` o la arquitectura del actor-crítico.
- Validación de pipelines de entrenamiento: al estar entrenado con CleanRL y semilla fija, permite comprobar que una instalación de PyTorch/Gymnasium reproduce las métricas esperadas antes de escalar a entornos más costosos.
- Integración en entornos de simulación educativos: puede cargarse como política de demostración en notebooks o demos de Gymnasium para ilustrar el bucle agente-entorno.
- Estudio de fallos de convergencia: la recompensa media negativa (-24,69 ± 99,24) lo convierte en un caso de análisis de por qué PPO no alcanza el umbral de 200 en LunarLander-v2 con 1M de pasos y 4 entornos.
- Referencia para comparativas de algoritmos: puede contrastarse con agentes DQN o A2C entrenados en el mismo entorno para ilustrar diferencias de estabilidad y varianza entre algoritmos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | -24,69 ± 99,24 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible. El valor declarado está muy por debajo del umbral habitual de resolución del entorno (200 de recompensa media), lo que sugiere una política que no ha convergido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tipo de tarea (observación de 8 dimensiones y 4 acciones) el modelo es minúsculo y cabe en cualquier GPU consumer, pero la model card no publica el tamaño de la red ni el artefacto de pesos.
- GPU recomendadas: no disponibles; el entrenamiento se ejecutó con `cuda = True`, pero no se especifica el hardware empleado.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del entorno y del repositorio (0,0 GB), aunque no se detalla la arquitectura.
- Opciones de despliegue: no se documentan; al ser un agente de RL para Gymnasium, el despliegue típico sería cargar los pesos en un script de Python con PyTorch y Gymnasium, no mediante vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia contextual, el umbral de resolución de LunarLander-v2 en la literatura de RL es una recompensa media de 200, y la implementación de referencia de CleanRL para PPO en este entorno suele superar ese umbral con 1M de pasos; el agente aquí publicado obtiene -24,69 ± 99,24 con la misma configuración de hiperparámetros y semilla 1, por lo que su rendimiento es inferior al esperado para esa configuración. No se dispone de datos de otros agentes comparables publicados por el mismo autor.

## Limitaciones y advertencias

- Rendimiento bajo: la recompensa media declarada (-24,69 ± 99,24) no alcanza el umbral de resolución del entorno (200) y presenta una desviación estándar muy alta, indicando inestabilidad.
- Métrica no verificada: el `model-index` marca el resultado como `verified: false`.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Arquitectura no documentada: no se especifican capas, tamaños ni número de parámetros, lo que dificulta la reproducibilidad exacta.
- Formato de pesos no disponible: el repositorio ocupa 0,0 GB y no se indica qué artefacto contiene ni cómo cargarlo.
- Ámbito muy restringido: el agente solo es válido para LunarLander-v2 con observaciones de 8 dimensiones y 4 acciones discretas; no generaliza a otros entornos ni tareas.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje, por lo que no aplica ninguna de las capacidades habituales de un LLM.
- Caveat para producción: no se recomienda su uso en producción; es un artefacto educativo sin garantías de licencia, reproducibilidad ni rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Samru12/ppo-LunarLander-v2-cleanrl
- CleanRL (implementación de referencia de PPO): https://github.com/vwxyzjn/cleanrl
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
