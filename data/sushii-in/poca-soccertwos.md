# Sushii-in/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con la libreria Unity ML-Agents para el entorno SoccerTwos, un escenario de futbol 2 contra 2 en el que dos equipos de agentes compiten por marcar goles. Lo publica el usuario Sushii-in en Hugging Face y esta etiquetado con el algoritmo POCA (Policy Optimization with Clipped Actions), segun se deduce del prefijo "poca" del identificador. No se trata de un modelo de lenguaje, sino de una politica neuronal entrenada mediante deep reinforcement learning.

El modelo se distribuye en el repositorio con un tamano aproximado de 0,2 GB e incluye artefactos compatibles con ML-Agents (ficheros .nn y .onnx, ademas de registros de TensorBoard), lo que permite reanudar el entrenamiento o visualizar al agente jugando directamente en el navegador a traves de la plataforma de Unity en Hugging Face. Es relevante como ejemplo reproducible de un pipeline completo de RL: entrenamiento con ML-Agents, publicacion en el Hub y evaluacion interactiva.

La informacion disponible es muy limitada: no se especifican licencia, idiomas, hiperparametros de entrenamiento ni resultados de evaluacion. Esta ficha documenta lo que se puede verificar en la model card y en los metadatos del repositorio, marcando como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL (ML-Agents, algoritmo POCA); topologia concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato .nn y .onnx) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | .nn (ML-Agents) y .onnx |

## Arquitectura y entrenamiento

El agente se entrena con la libreria Unity ML-Agents, un framework de aprendizaje por refuerzo para entornos Unity. El identificador "poca" sugiere el uso del algoritmo POCA (Policy Optimization with Clipped Actions), una variante de policy gradient con recorte de acciones pensada para entornos con acciones continuas o discretas y recompensas dispersas como SoccerTwos. La arquitectura concreta de la red (numero de capas, unidades, si usa memoria recurrente o redes separadas de politica y valor) no se detalla en la model card.

No se proporcionan datos sobre el numero de pasos de entrenamiento, la configuracion YAML utilizada, la composicion de episodios ni si se aplicaron tecnicas adicionales como self-play, curriculum learning o recompensas conformadas. El repositorio incluye registros de TensorBoard, lo que sugiere que el autor monitorizo curvas de recompensa durante el entrenamiento, pero no se publican graficas ni metricas finales. Tampoco consta ninguna innovacion tecnica destacable mas alla del uso estandar de ML-Agents.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents: el agente aprende a moverse, orientarse y golpear el balon en partidos 2 contra 2.
- Inferencia en tiempo real mediante el runtime de ML-Agents o mediante el modelo exportado a ONNX.
- Reanudacion del entrenamiento con `mlagents-learn --resume` usando la configuracion YAML del autor.
- Visualizacion interactiva en el navegador a traves de la integracion de Unity en Hugging Face.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, capacidades de agente conversacional ni soporte multilingue, ya que no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: el agente sirve como linea base reproducible para comparar algoritmos (PPO, POCA, SAC) en el entorno SoccerTwos, cargando los pesos .nn con ML-Agents y midiendo la recompensa media por episodio.
- Demostracion educativa de ML-Agents: permite a estudiantes cargar el modelo en el visor web de Unity en Hugging Face y observar el comportamiento aprendido sin necesidad de entrenar desde cero.
- Reanudacion y ajuste fino: partiendo de los pesos publicados, un investigador puede continuar el entrenamiento con `mlagents-learn --resume` para explorar variaciones de hiperparametros o recompensas.
- Evaluacion de robustez frente a oponentes: el agente puede enfrentarse a politicas propias o a otros agentes publicados en el Hub para estudiar generalizacion y estrategias emergentes en futbol 2v2.
- Integracion en pipelines de simulacion: el fichero .onnx puede cargarse en un runtime ONNX fuera de Unity para prototipar control de agentes en entornos propios con observaciones compatibles.
- Benchmark de algoritmos de RL: al ser un entorno estandar de ML-Agents, los resultados del agente pueden compararse con los de otros modelos SoccerTwos del Hub para calibrar implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de victorias, Elo ni curvas de entrenamiento; solo se menciona la existencia de registros de TensorBoard en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,2 GB, por lo que la politica cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la practica).
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU es suficiente para la inferencia de un agente SoccerTwos; para reanudar el entrenamiento se recomienda una GPU dedicada (RTX 3060 o superior) por el coste de simular multiples entornos en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: runtime de Unity ML-Agents (.nn), ONNX Runtime (.onnx) y el visor web de Unity en Hugging Face para reproduccion en navegador.
- Latencia y throughput estimados: no disponibles; en SoccerTwos la latencia depende mas del bucle de simulacion de Unity que de la propia red.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushii-in/poca-SoccerTwos | SoccerTwos (ML-Agents) | POCA (inferido del nombre) | no disponible | no disponible | Hugging Face |
| Modelos SoccerTwos de la organizacion unity | SoccerTwos (ML-Agents) | PPO (por defecto en ML-Agents) | no disponible | no disponible | Hugging Face (huggingface.co/unity) |
| Otros agentes SoccerTwos de la comunidad | SoccerTwos (ML-Agents) | PPO, POCA u otros | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada en el repositorio, por lo que no se puede confirmar si se permite el uso comercial; conviene contactar con el autor antes de reutilizarlo en productos.
- No hay metricas de evaluacion publicadas (recompensa, tasa de victorias), de modo que no es posible verificar la calidad del agente sin ejecutarlo.
- El agente esta especializado exclusivamente en el entorno SoccerTwos; no generaliza a otras tareas ni a otros entornos de ML-Agents sin reentrenamiento.
- El algoritmo exacto (POCA) se infiere del nombre del repositorio, no de la model card, que no lo confirma explicitamente.
- La topologia de la red y los hiperparametros de entrenamiento son desconocidos, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Al ser un modelo de RL y no de lenguaje, no presenta riesgos de alucinacion ni sesgos linguisticos, pero si puede mostrar comportamientos degenerados o estrategias no deseadas propias del aprendizaje por refuerzo (explotacion de recompensas, colisiones, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sushii-in/poca-SoccerTwos
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto de ML-Agents (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organizacion de Unity en Hugging Face (visor de agentes): https://huggingface.co/unity
