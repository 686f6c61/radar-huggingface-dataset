# prabhu-nithin/ppo-huggy

## Resumen

`ppo-huggy` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno Huggy, uno de los escenarios de ejemplo de la librería Unity ML-Agents. Lo desarrolla el usuario prabhu-nithin y lo publica en Hugging Face como artefacto reproducible de un entrenamiento, no como un modelo de lenguaje. El objetivo del entorno es que un perro virtual aprenda a perseguir y atrapar un palo lanzado por el jugador, una tarea de control motor continuo con recompensas dispersas.

El modelo no es un transformer ni un modelo generativo de texto: es una política neuronal entrenada mediante RL que mapea observaciones del entorno (posiciones, velocidades, orientación del agente y del objetivo) a acciones de movimiento continuas. Se distribuye en formato `.nn` (formato propietario de ML-Agents basado en Barracuda) y `.onnx`, lo que permite ejecutarlo tanto dentro del motor Unity como en inferencia standalone con ONNX Runtime.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo canónico de cómo entrenar, exportar y publicar un agente ML-Agents en el Hub, y como punto de partida para experimentar con PPO en entornos de control continuo. No tiene aplicación en procesamiento de lenguaje natural ni en tareas de razonamiento simbólico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor (MLP) para PPO, definida por la configuración de ML-Agents; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en formato nativo `.nn` y `.onnx` |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `.nn` (ML-Agents/Barracuda) y `.onnx` |
| Tamano del repositorio | 0,2 GB |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Entorno | Huggy (Unity ML-Agents) |
| Libreria | ml-agents |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (clipping) que estabiliza las actualizaciones y es el método por defecto en ML-Agents para entornos de control continuo y discreto. La política se implementa como una red neuronal multicapa cuyas dimensiones exactas, función de activación y número de capas dependen del fichero de configuración YAML usado durante el entrenamiento, que no se incluye en la información disponible. El entorno Huggy proporciona observaciones vectoriales del estado del perro y del palo, y el agente emite acciones de movimiento continuas.

No se dispone de datos sobre el número de pasos de entrenamiento, la composición del buffer de experiencias, el uso de recompensas intrínsecas (curiosity, RND), el currículo de dificultad ni hiperparámetros como learning rate, batch size o número de épocas por actualización. Tampoco se documenta si se aplicó normalización de observaciones o reward shaping. La model card únicamente indica que el agente fue entrenado con ML-Agents y ofrece instrucciones para reanudar el entrenamiento con `mlagents-learn --resume`, lo que sugiere que el checkpoint es reanudable si se dispone del YAML original.

## Capacidades

- Control motor continuo en el entorno Huggy: el agente aprende a orientarse y desplazarse para interceptar el palo.
- Política entrenada end-to-end mediante PPO, sin ingeniería de características manual.
- Exportación a `.onnx`, lo que permite inferencia fuera de Unity con ONNX Runtime.
- Ejecución interactiva en el navegador a través del visor de Hugging Face para entornos ML-Agents oficiales.
- Reanudación del entrenamiento desde el checkpoint con la herramienta `mlagents-learn`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo resuelto de PPO en un entorno de control continuo, comparando curvas de recompensa y comportamiento final frente a entrenamientos propios.
- Punto de partida para experimentos: reanudar el entrenamiento con un YAML modificado para probar variaciones de hiperparámetros, reward shaping o curricula y comparar el impacto en la política resultante.
- Integración en Unity: importar el fichero `.nn` en un proyecto Unity con Barracuda para disponer de un contrincante o PNJ controlado por una política entrenada en el escenario Huggy.
- Inferencia standalone con ONNX: cargar el `.onnx` en un script de Python con ONNX Runtime para evaluar la política fuera del motor, por ejemplo en tests de regresión del comportamiento.
- Referencia de reproducibilidad: emplear el artefacto como plantilla para publicar otros agentes ML-Agents en el Hub siguiendo el mismo formato de model card y estructura de repositorio.
- Benchmarking de algoritmos: comparar PPO con alternativas como SAC o PPO con recompensas intrínsecas sobre el mismo entorno, usando este agente como línea base.
- Demostración en navegador: enlazar el modelo en el visor de Hugging Face para mostrar el comportamiento del agente sin instalación local, útil en materiales divulgativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye curvas de recompensa, media de retorno por episodio, tasa de éxito en la tarea de atrapar el palo ni comparaciones con otros agentes entrenados en Huggy.

## Requisitos de hardware

- El repositorio ocupa 0,2 GB, pero el peso real de la red es muy inferior; la mayor parte del tamaño corresponde probablemente a checkpoints y ficheros auxiliares.
- Inferencia en CPU: viable con ONNX Runtime para un único agente; la red es una MLP de tamaño reducido y no requiere GPU.
- GPU: no es necesaria para inferencia. Para reentrenamiento, una GPU consumer (RTX 3060 o superior) es suficiente para el entorno Huggy, que es ligero.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Despliegue: Unity con Barracuda para el `.nn`, ONNX Runtime para el `.onnx`, y `mlagents-learn` para reanudar el entrenamiento.
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de simulación de Unity.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prabhu-nithin/ppo-huggy | PPO | Huggy | `.nn`, `.onnx` | no disponible | Hugging Face |
| Agentes oficiales de Unity en `huggingface.co/unity` | PPO y otros | Varios entornos ML-Agents | `.nn`, `.onnx` | generalmente permisiva, consultar cada repo | Hugging Face |
| Agentes de la unidad 5 del curso Deep RL de Hugging Face | PPO | SnowballTarget, Huggy y otros | `.nn`, `.onnx` | variable | Hugging Face |

La comparación cuantitativa de rendimiento entre estos agentes no está disponible en la información proporcionada, ya que ninguno publica métricas comparables en la model card.

## Limitaciones y advertencias

- Especialización extrema: la política solo es válida para el entorno Huggy con la misma configuración de observaciones y acciones; no generaliza a otros entornos ni a variaciones del escenario.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial o de redistribución; hay que contactar con el autor antes de reutilizarlo en producción.
- Sin documentación de hiperparámetros: no se incluye el YAML de entrenamiento, lo que dificulta la reproducibilidad exacta y la reanudación fiable.
- Sin métricas de rendimiento: no hay curvas de recompensa ni tasas de éxito, por lo que no se puede evaluar la calidad de la política sin ejecutarla.
- Riesgo de sobreajuste al escenario: al ser un entrenamiento único sin validación documentada, el agente puede exhibir comportamientos frágiles ante pequeñas perturbaciones de la física o del lanzamiento del palo.
- Sin soporte de lenguaje, visión ni tool calling: no debe confundirse con un modelo de propósito general; su uso fuera de RL carece de sentido.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabhu-nithin/ppo-huggy
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents Toolkit: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto de Huggy en el curso Deep RL: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents (unidad 5): https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes ML-Agents en Hugging Face: https://huggingface.co/unity
