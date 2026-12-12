# RulOfficial/ppo-LunarLander-v2-unit8

## Resumen

PPO LunarLander-v2 Unit 8 es una política de aprendizaje por refuerzo entrenada con el algoritmo Proximal Policy Optimization (PPO) mediante la librería Stable-Baselines3 sobre el entorno LunarLander-v2 de Gymnasium. Lo desarrolla el usuario RulOfficial como entregable de la Parte I de la Unidad 8 de un curso de deep reinforcement learning, y su propósito es resolver la tarea de aterrizaje controlado de un módulo lunar en dos dimensiones.

No se trata de un modelo de lenguaje ni de un transformer generativo: es un agente de control con una política neuronal de pequeñas dimensiones que mapea el vector de estado de ocho componentes del entorno (posición, velocidad, ángulo, velocidad angular, contacto con el suelo y señales de las patas) a una de cuatro acciones discretas (no hacer nada, encender motor izquierdo, encender motor principal o encender motor derecho). El repositorio ocupa 0,0 GB y contiene los artefactos del entrenamiento: el fichero de pesos `ppo-LunarLander.zip`, el `results.json` con métricas, una gráfica de evidencia y un vídeo de repetición.

Su relevancia es fundamentalmente didáctica y de reproducibilidad: documenta de forma explícita la configuración del entrenamiento (1.001.472 pasos completados, semilla 42, coeficiente de clipping 0,2, 10 episodios de evaluación) y declara una recompensa media de 154,68 con desviación estándar de 96,18. El resultado supera el umbral local de −500 fijado en el assignment, aunque la propia model card advierte que la evaluación es local y no certifica por sí sola el estado del ejercicio en el panel de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal MLP (Stable-Baselines3 PPO) para espacio de observación Box(8) y espacio de acciones Discrete(4) |
| Parametros totales | No disponible (no se declara el recuento; típicamente del orden de decenas de miles en la política por defecto de Stable-Baselines3, sin confirmación del autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (pesos en el formato nativo de Stable-Baselines3, fichero `.zip`) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`ppo-LunarLander.zip`) |
| Entorno | LunarLander-v2 (Gymnasium 0.29.1) |
| Algoritmo | PPO con coeficiente de clipping 0,2 |
| Pasos de entrenamiento | 1.001.472 (presupuesto solicitado: 1.000.000) |
| Semilla | 42 (entrenamiento y evaluación) |
| Episodios de evaluación | 10 |

## Arquitectura y entrenamiento

El agente emplea PPO, un método de gradiente de política con optimización de región de confianza aproximada mediante recorte de la ratio de probabilidad (clipping) a 0,2. La política y la función de valor se implementan como perceptrones multicapa sobre el vector de observación de 8 dimensiones del entorno LunarLander-v2, con espacio de acciones discreto de 4 valores. El entrenamiento se realizó con Stable-Baselines3 sobre Gymnasium 0.29.1, con un presupuesto de 1.000.000 de pasos que se completó hasta 1.001.472 porque PPO finaliza el rollout en curso antes de detenerse.

No se documenta en la información disponible la composición de la red (número de capas, unidades ocultas, función de activación), la tasa de aprendizaje, el tamaño de rollout ni el uso de normalización de observaciones o recompensas. Tampoco se indica si hubo ajuste de hiperparámetros más allá del clipping. La evaluación se realizó sobre 10 episodios con semilla 42, lo que produce una estimación de recompensa media con alta varianza (desviación estándar de 96,18 sobre una media de 154,68), un indicio de que la política no es completamente estable entre episodios.

## Capacidades

- Control de un agente en el entorno LunarLander-v2: selecciona entre cuatro acciones discretas para aterrizar el módulo lunar de forma estable.
- Toma de decisiones paso a paso a partir de un vector de estado continuo de 8 dimensiones.
- Política entrenada con PPO, reproducible a partir de la semilla 42 y la configuración declarada.
- Evaluación integrada mediante el método `evaluate` de Stable-Baselines3 con 10 episodios.
- Artefactos de auditoría incluidos: `results.json`, `evidencia_entrenamiento.png` y `replay.mp4`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, generación de texto, código, matemáticas, visión ni audio.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Docencia y ejercicios de deep RL: sirve como referencia reproducible de un entrenamiento PPO completo sobre LunarLander-v2, con semilla, presupuesto de pasos y métricas declaradas, útil para comparar configuraciones entre alumnos o grupos.
- Verificación de pipelines de Stable-Baselines3: el fichero `.zip` puede cargarse con `PPO.load()` para comprobar que el entorno Gymnasium 0.29.1 y las dependencias del curso están correctamente instaladas.
- Evaluación comparativa de hiperparámetros: al fijar semilla 42 y 10 episodios de evaluación, permite contrastar variantes (clipping distinto, normalización de observaciones) frente a esta línea base.
- Demostración visual de políticas RL: el `replay.mp4` incluido facilita presentaciones y material docente sin necesidad de reentrenar.
- Pruebas de integración de entornos Gymnasium: útil como caso de prueba ligero para validar wrappers, vectores de entorno y monitorización de recompensas.
- Análisis de varianza de políticas: la desviación estándar de 96,18 sobre 10 episodios permite estudiar la estabilidad del agente y la conveniencia de aumentar el número de episodios de evaluación.
- Reproducción de resultados en el aula: cualquier estudiante puede descargar el repositorio y replicar la evaluación local con las mismas condiciones declaradas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por Hugging Face):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | LunarLander-v2 | mean_reward | 154,68 +/- 96,18 |

| Configuracion de evaluacion | Valor |
|---|---|
| Episodios de evaluacion | 10 |
| Semilla | 42 |
| mean_reward - std_reward | 58,50 |
| Umbral local (>= -500) | Superado |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente. La política es una MLP de pequeñas dimensiones sobre observaciones de 8 valores; no requiere GPU.
- VRAM estimada: no disponible; en la práctica, despreciable (inferior a 1 GB en cualquier GPU, y ejecutable en CPU sin penalización relevante).
- GPU recomendadas: no aplica. Cualquier GPU con soporte CUDA puede ejecutar el entorno, pero no aporta ventaja significativa frente a CPU para una política de este tamaño.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`PPO.load("ppo-LunarLander.zip")`) sobre Gymnasium 0.29.1; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen principalmente del renderizado del entorno, no de la política.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Pasos | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PPO LunarLander-v2 Unit 8 (RulOfficial) | LunarLander-v2 | PPO | 1.001.472 | 154,68 +/- 96,18 | No disponible | Hugging Face |
| Políticas PPO de referencia del curso Deep RL (varios autores) | LunarLander-v2 | PPO | ~1.000.000 | No disponible | No disponible | Hugging Face |
| Soluciones DQN para LunarLander-v2 (varios autores) | LunarLander-v2 | DQN | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos verificados de modelos comparables en la información proporcionada. La comparación con otras políticas del mismo curso requeriría consultar sus respectivas model cards y confirmar que usan la misma versión de Gymnasium y el mismo protocolo de evaluación (10 episodios, semilla 42), condición necesaria para que las cifras sean comparables.

## Limitaciones y advertencias

- Específico de un único entorno: la política solo es válida para LunarLander-v2 con la versión de Gymnasium 0.29.1; cambios en la dinámica, en la escala de recompensas o en el espacio de observación invalidan el agente.
- Varianza alta: la desviación estándar de 96,18 sobre una media de 154,68 indica episodios con recompensas muy dispares; el rendimiento no es homogéneo y puede incluir episodios fallidos.
- Evaluación limitada: solo 10 episodios y una única semilla (42), insuficiente para estimaciones robustas del rendimiento esperado.
- Resultados no verificados: la métrica del model-index figura con `verified: false`; procede del propio autor.
- La model card advierte que la evaluación es local y no confirma por sí sola el estado del assignment en el panel de Hugging Face.
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso fuera del ámbito del curso.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá del propio entorno de entrenamiento.
- No es un modelo de lenguaje: no admite prompts, instrucciones en lenguaje natural ni integración en pipelines de texto.
- El tamaño del repositorio aparece como 0,0 GB en los metadatos, aunque incluye varios artefactos; conviene verificar la integridad de los ficheros tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RulOfficial/ppo-LunarLander-v2-unit8
- Stable-Baselines3 (librería de entrenamiento): https://github.com/DLR-RM/stable-baselines3
- Documentación de PPO en Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- Gymnasium (entorno LunarLander-v2): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Curso Deep Reinforcement Learning (contexto del assignment): https://github.com/huggingface/deep-rl-class
- No se han encontrado en la información disponible otros enlaces a papers, blogs, demos o repositorios adicionales.
