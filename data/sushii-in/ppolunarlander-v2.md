# Sushii-in/ppoLunarLander-v2

## Resumen

`Sushii-in/ppoLunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno `LunarLander-v2` de Gymnasium, empaquetado con la librería Stable-Baselines3 y publicado en Hugging Face mediante la integración `huggingface_sb3`. No es un modelo de lenguaje: es una política neuronal que controla el módulo de aterrizaje del juego LunarLander, una tarea clásica de control continuo con observaciones de 8 dimensiones y acciones discretas.

El autor es el usuario de Hugging Face `Sushii-in`, y el repositorio se publicó el 15 de diciembre de 2026 con un tamaño de 0,0 GB (el peso del fichero de política es de unos pocos cientos de kilobytes). La model card está prácticamente sin completar: el bloque de uso contiene un `TODO` y no se declara licencia ni idiomas, lo que limita su reutilización directa en producción.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente PPO que alcanza una recompensa media de 267,28 ± 15,88 en LunarLander-v2, por encima del umbral habitual de 200 que se considera "resuelto" en ese entorno. Es útil para docentes, estudiantes e investigadores que quieran inspeccionar o reentrenar una política PPO funcional con Stable-Baselines3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal MLP (actor-crítico) de Stable-Baselines3 para PPO; número de capas y neuronas no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Fichero de política de Stable-Baselines3 (`.zip`), cargable con `stable_baselines3.PPO.load` |
| Libreria | stable-baselines3 |
| Entorno | LunarLander-v2 (Gymnasium) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El agente sigue el esquema actor-crítico de PPO implementado en Stable-Baselines3: una red de política que produce la distribución sobre las cuatro acciones discretas de LunarLander-v2 (no hacer nada, encender motor principal, encender motor lateral izquierdo, encender motor lateral derecho) y una red de valor que estima el retorno esperado. Las observaciones del entorno son vectores de 8 dimensiones (posición, velocidad, ángulo, velocidad angular y contacto de las patas). Los detalles concretos de la red (número de capas, unidades por capa, función de activación, hiperparámetros de PPO como `clip_range`, `gamma`, `n_steps` o `learning_rate`) no están documentados en la model card.

No se especifica el número de pasos de entrenamiento, el número de semillas, la composición del dataset (en RL no hay dataset en el sentido supervisado) ni si se aplicó algún tipo de currículo o recompensa modificada. Tampoco se indica si la política se entrenó con el entorno original de Gym o con la versión de Gymnasium. La única métrica declarada es la recompensa media de 267,28 ± 15,88, marcada como no verificada (`verified: false`) en el `model-index`.

## Capacidades

- Control de un agente en el entorno LunarLander-v2: la política selecciona acciones discretas a partir de observaciones de 8 dimensiones.
- Aprendizaje por refuerzo con PPO: el modelo es reentrenable y ajustable con Stable-Baselines3.
- Carga directa desde el Hub con `huggingface_sb3.load_from_hub`.
- Evaluación reproducible mediante `model.predict(obs)` y el bucle estándar de Gymnasium.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de PPO en un curso o taller, cargándolo con `load_from_hub` y ejecutando episodios en LunarLander-v2 para ilustrar el bucle de evaluación y la curva de recompensa.
- Línea base de comparación: emplear la recompensa media de 267,28 ± 15,88 como referencia al evaluar nuevos algoritmos (SAC, TD3, DQN) o variantes de PPO sobre el mismo entorno.
- Reproducción de experimentos: partir de este checkpoint para reentrenar con distintos hiperparámetros y comprobar si se supera el umbral de 200 que se considera resuelto en LunarLander-v2.
- Pruebas de integración de `huggingface_sb3`: validar en un pipeline de CI que la carga desde el Hub y la inferencia con Stable-Baselines3 funcionan correctamente en un entorno controlado.
- Benchmarking de infraestructura de RL: medir tiempos de carga, latencia de inferencia y throughput de episodios en distintas máquinas usando un agente pequeño y determinista como carga de prueba.
- Demostraciones interactivas: integrar el agente en un notebook o en una demo con renderizado de Gymnasium para mostrar visualmente el aterrizaje del módulo.
- Estudio de robustez: evaluar la varianza de la recompensa (desviación de 15,88) en múltiples episodios para analizar la estabilidad de la política entrenada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | 267,28 ± 15,88 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la política es una MLP pequeña y cabe holgadamente en CPU.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna ejecuta la inferencia en milisegundos por paso. Si se desea entrenar, una GPU consumer (RTX 3060 o superior) acelera el bucle de PPO, aunque LunarLander-v2 también se entrena en CPU en minutos.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: `stable_baselines3` (carga directa del `.zip`), `huggingface_sb3` para descarga desde el Hub, y Gymnasium para el entorno. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño de la política se espera una inferencia de microsegundos a milisegundos por paso en CPU.

## Comparativa con modelos similares

No se dispone de información sobre otros agentes PPO publicados en el Hub para LunarLander-v2 en la búsqueda realizada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el umbral de "resuelto" en LunarLander-v2 se sitúa en 200 de recompensa media, y este agente declara 267,28 ± 15,88.

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushii-in/ppoLunarLander-v2 | PPO | LunarLander-v2 | 267,28 ± 15,88 | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card está incompleta: el bloque de uso contiene un `TODO` y no hay ejemplo de código funcional.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor antes de reutilizarlo.
- La métrica de recompensa está marcada como no verificada (`verified: false`); no hay evidencia independiente de que se reproduzca.
- No se documentan hiperparámetros, número de pasos de entrenamiento ni semillas, lo que dificulta la reproducibilidad exacta.
- El agente está especializado exclusivamente en LunarLander-v2; no generaliza a otros entornos ni tareas.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; en RL, la política puede degradarse si las observaciones se salen de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño declarado es 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el fichero es muy pequeño; conviene verificar la integridad del repositorio antes de usarlo.
- No apto para producción como servicio de inferencia general: es un artefacto de investigación y docencia.

## Enlaces

- Hugging Face: https://huggingface.co/Sushii-in/ppoLunarLander-v2
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Hugging Face SB3 (utilidad de carga): https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
