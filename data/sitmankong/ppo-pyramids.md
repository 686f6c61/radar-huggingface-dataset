# sitmankong/ppo-Pyramids

## Resumen

PPO Pyramids es una política de aprendizaje por refuerzo entrenada con el algoritmo PPO (Proximal Policy Optimization) combinado con RND (Random Network Distillation) para el entorno Unity `Pyramids` de ML-Agents 1.0.0. El modelo lo ha publicado el usuario `sitmankong` de Hugging Face como artefacto de la Unidad 5 del curso de Deep Reinforcement Learning de Hugging Face. No es un modelo de lenguaje: es un agente de control que recibe observaciones del entorno `ML-Agents-Pyramids` y emite acciones discretas para guiar al agente hacia el ladrillo dorado.

El entrenamiento utilizó recompensas extrínsecas e intrínsecas (RND), con semilla 42 y un checkpoint seleccionado a los 1.650.119 pasos. El artefacto exportado en formato ONNX obtiene una recompensa media de 1,607 ± 0,562 en 100 episodios completados sobre el build original de Unity (semilla 2027, acciones estocásticas), alcanzando el ladrillo dorado en 96 de cada 100 episodios.

Su relevancia es acotada: se trata de una política de referencia para el citado curso, reproducible y verificable, no de un modelo de propósito general. No dispone de datos de licencia, idiomas, arquitectura detallada ni benchmarks comparativos públicos fuera de la métrica declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política entrenada con PPO + RND (ML-Agents 1.0.0); topología de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de RL episódico, observaciones por paso) |
| Tipos de cuantizacion | no disponible; se distribuye un artefacto ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`) |
| Biblioteca | ml-agents |
| Pipeline | reinforcement-learning |
| Entorno objetivo | Unity ML-Agents-Pyramids (build original Linux, ML-Agents 1.0.0) |
| Semilla de entrenamiento | 42 |
| Pasos al checkpoint | 1.650.119 |
| Tamano del repositorio | 0,0 GB (redondeado según la ficha de Hugging Face) |

## Arquitectura y entrenamiento

La política se entrenó con PPO, el algoritmo de optimización de política proximal estándar de ML-Agents, y con RND (Random Network Distillation) como mecanismo de motivación intrínseca por novedad. El entrenamiento empleó recompensas extrínsecas del entorno y recompensas intrínsecas calculadas por el predictor RND. La configuración inicial se conserva en el archivo `initial-configuration.yaml` del repositorio; en una fase de continuación se redujeron la regularización por entropía y la fuerza de la recompensa RND.

El checkpoint seleccionado se alcanzó a los 1.650.119 pasos y se exportó a ONNX para su uso en el entorno Unity. El repositorio incluye los ajustes efectivos de entrenamiento y los resultados de evaluación episodio a episodio. No se documenta el número de capas, neuronas por capa, función de activación ni el volumen de episodios de entrenamiento, por lo que la arquitectura concreta de la red no está disponible.

## Capacidades

- Control de un agente en el entorno Unity `ML-Agents-Pyramids` mediante observaciones del entorno.
- Selección de acciones estocásticas (evaluación principal) y deterministas (evaluación secundaria).
- Resolución de la tarea de recoger el ladrillo dorado con una tasa de éxito del 96 % en modo estocástico y 70 % en modo determinista (100 episodios, semilla 2027).
- Ejecución mediante el runtime de ML-Agents con pesos en formato ONNX.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión por computador general, tool calling, capacidad de agentes basada en lenguaje ni capacidades multilingües.

## Casos de uso

- Reproduccion de la unidad 5 del curso de Deep RL de Hugging Face: el repositorio incluye configuración inicial y resultados episodio a episodio, lo que permite reproducir y verificar el entrenamiento PPO + RND de referencia.
- Evaluacion comparativa de algoritmos de RL: sirve como línea base de PPO + RND sobre el entorno Pyramids para contrastar contra variantes (SAC, DQN, PPO sin RND) en el mismo benchmark.
- Integracion en Unity mediante ONNX: el archivo `Pyramids.onnx` se carga en la demo de Hugging Face Spaces de Unity, lo que permite probar la política sin reentrenar.
- Estudio de reward shaping: el repositorio recoge la reducción de la fuerza de RND y de la regularización por entropía en la continuación, lo que documenta el efecto de esos hiperparámetros sobre la recompensa media.
- Depuracion de sistemas ML-Agents: al haberse entrenado con ML-Agents 1.0.0 en el build Linux original, es util para validar pipelines de exportación a ONNX y de carga de políticas en Unity.
- Docencia de aprendizaje por refuerzo: el modelo y su información de entrenamiento permiten ilustrar el papel de la novedad intrínseca (RND) en entornos con recompensa dispersa como Pyramids.
- Benchmark de entornos de investigación: al declarar semilla y métrica, puede emplearse como criterio de comparación en trabajos que usen el entorno Pyramids de la suite ML-Agents.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Tarea | Conjunto de datos | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | ML-Agents-Pyramids | Mean Reward | 1,607 ± 0,562 | No |

Detalle de la evaluación publicada en la model card:

| Modo de acciones | Episodios | Semilla | Recompensa media | Episodios con ladrillo dorado |
|---|---|---|---|---|
| Estocástico | 100 | 2027 | 1,607 ± 0,562 | 96/100 |
| Determinista | 100 | 2027 | 0,940 ± 1,296 | 70/100 |

La desviación indicada corresponde a la desviación estándar muestral y las recompensas son las emitidas por el entorno. No hay comparación con otras políticas dentro de la información disponible.

## Requisitos de hardware

- Inferencia en GPU: no disponible (el modelo se ejecuta como política ONNX dentro de Unity, sin requisitos de VRAM publicados).
- GPU recomendadas: no disponibles; el consumo depende del runtime de Unity y del tamaño de la red de política, que no se detalla.
- Ejecucion en GPU de consumo: no confirmada por el autor; al tratarse de una política ONNX de ML-Agents, es habitual que funcione en CPU y en GPU integradas, pero este dato no está en la documentación disponible.
- Opciones de despliegue: runtime de ML-Agents en Unity con el archivo `Pyramids.onnx`; también la demo pública de Hugging Face Spaces `unity/ML-Agents-Pyramids`. No se documentan vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| PPO Pyramids (`sitmankong/ppo-Pyramids`) | Política RL (PPO + RND) | ML-Agents-Pyramids | no disponible | no aplica | Mean Reward 1,607 ± 0,562 (100 episodios) | no disponible |
| Políticas de la demo Unity ML-Agents-Pyramids (Hugging Face Spaces `unity/ML-Agents-Pyramids`) | Política RL | ML-Agents-Pyramids | no disponible | no aplica | no disponible | no disponible |
| Otras políticas del curso Hugging Face Deep RL, unidad 5 | Políticas RL | ML-Agents-Pyramids | no disponible | no aplica | no disponible | no disponible |

No se han localizado en la información proporcionada otros modelos comparables con datos públicos de parámetros y rendimiento para este entorno.

## Limitaciones y advertencias

- Ámbito muy restringido: la política solo está entrenada para el entorno `ML-Agents-Pyramids`; no generaliza a otras tareas ni a otros entornos.
- Licencia no declarada: la ausencia de licencia impide confirmar si el uso comercial o la redistribución del artefacto ONNX están permitidos.
- Datos de evaluación no verificados: la métrica del `model-index` figura con `verified: false` y procede únicamente del autor.
- Sensibilidad al modo de acción: la recompensa media cae de 1,607 (estocástico) a 0,940 (determinista), y la tasa de éxito del 96 % baja al 70 %, por lo que el modo de selección de acciones afecta de forma apreciable al rendimiento.
- Variabilidad alta en modo determinista: la desviación estándar (1,296) supera la media (0,940), lo que indica una distribución muy dispersa de recompensas entre episodios.
- Dependencia del entorno: los resultados corresponden al build original de Unity con ML-Agents 1.0.0; cambios de versión o del build pueden alterar las recompensas y la tasa de éxito.
- Reproducción dependiente de semilla: la evaluación usa la semilla 2027 y el entrenamiento la semilla 42; no se documenta variabilidad entre semillas de entrenamiento.
- Trazabilidad de tamaño: el repositorio aparece con 0,0 GB en Hugging Face, por lo que los tamaños de pesos no son medibles desde la ficha.
- No es un modelo de lenguaje: carece de cualquier capacidad de generación de texto, razonamiento simbólico o multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitmankong/ppo-Pyramids
- Demo Unity Pyramids (Hugging Face Spaces): https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- Curso de Deep Reinforcement Learning, unidad 5 (tutorial de entrenamiento): https://huggingface.co/learn/deep-rl-course/unit5/hands-on
- Archivo de configuración inicial citado en la model card: `initial-configuration.yaml` (incluido en el repositorio del modelo)
- Artefacto de política exportado: `Pyramids.onnx` (incluido en el repositorio del modelo)
