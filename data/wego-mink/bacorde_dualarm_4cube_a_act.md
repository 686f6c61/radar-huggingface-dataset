# wego-mink/bacorde_dualarm_4cube_A_act

## Resumen

`bacorde_dualarm_4cube_A_act` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el artículo arXiv 2304.13705. La desarrolla el usuario wego-mink y se distribuye a través del Hub de Hugging Face como un artefacto compatible con la librería LeRobot. No es un modelo de lenguaje: es un modelo de control motor que, a partir de observaciones visuales y del estado del robot, predice secuencias cortas de acciones (action chunks) para un brazo robótico doble.

El modelo está entrenado sobre el dataset `wego-mink/bacorde_dualarm_4cube_A`, presumiblemente una colección de demostraciones teleoperadas de una tarea de manipulación con cuatro cubos y dos brazos. Con 51.685.006 parámetros en formato safetensors y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a ejecución en tiempo real sobre hardware de consumo o estaciones de trabajo con GPU.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de LeRobot (entrenamiento, publicación y evaluación) y como política de referencia para tareas de manipulación bimanual con ACT. No hay información pública sobre resultados de éxito, composición del dataset ni detalles de entrenamiento más allá de lo que indica la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación definida por la configuración de LeRobot; no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | wego-mink/bacorde_dualarm_4cube_A |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de predicción de chunks de acciones. En lugar de predecir una única acción por paso de tiempo, el modelo genera una secuencia corta de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad del control. La arquitectura típica de ACT incluye un encoder de imágenes (habitualmente ResNet) que procesa las cámaras del robot, un encoder de estado proprioceptivo y un decoder transformer que produce los chunks. La implementación concreta de este checkpoint no se detalla en la model card.

El entrenamiento se realizó con LeRobot sobre el dataset `wego-mink/bacorde_dualarm_4cube_A`, que contiene demostraciones teleoperadas de la tarea. No se especifica el número de episodios, la composición de las cámaras, la frecuencia de control ni si se aplicaron técnicas de aumento de datos o regularización temporal. Tampoco hay información sobre RLHF, DPO ni ajuste fino posterior: ACT es puramente supervisado sobre demostraciones.

## Capacidades

- Control robótico bimanual: genera comandos de acción para un robot de doble brazo a partir de observaciones visuales y estado articular.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la suavidad y reduce el error acumulado.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integración con LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Manipulación de objetos: la tarea asociada implica cuatro cubos, aunque no se detalla el objetivo exacto (apilado, clasificación, etc.).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general; el encoder visual está especializado en las cámaras del robot de entrenamiento.

## Casos de uso

- Reproducción de la tarea de manipulación bimanual: ejecutar la política sobre el mismo robot y configuración de cámaras del dataset para replicar el comportamiento aprendido, útil como línea base en experimentos de imitación.
- Punto de partida para ajuste fino: reentrenar o afinar la política con nuevas demostraciones del mismo robot para adaptarla a variaciones de la tarea (distintas posiciones de cubos, colores u obstáculos).
- Evaluación comparativa de métodos de imitación: usar este checkpoint ACT como referencia frente a Diffusion Policy, VQ-BeT u otros métodos disponibles en LeRobot.
- Docencia y formación en robótica: ejemplo completo y ligero (0,2 GB) para enseñar el ciclo teleoperación-dataset-entrenamiento-evaluación con LeRobot.
- Pruebas de integración de pipelines de control: validar la latencia y el throughput de inferencia de ACT en un robot real o en simulación antes de escalar a modelos mayores.
- Investigación en manipulación bimanual: analizar cómo se comporta ACT cuando la tarea requiere coordinación de dos brazos y cuatro objetos, y documentar los modos de fallo.
- Despliegue en hardware de bajo coste: al ser un modelo de 51,7 M de parámetros, puede ejecutarse en GPUs de consumo o incluso en CPU para inferencia a baja frecuencia, aunque no se han publicado medidas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones con otras políticas sobre el dataset `bacorde_dualarm_4cube_A`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 51,7 M de parámetros en fp32, los pesos ocupan aproximadamente 207 MB; el consumo real depende del encoder visual y del tamaño de las imágenes de entrada.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder cargar el modelo, pero no hay datos de latencia.
- GPU de consumo: probablemente cabe en GTX 1650, RTX 3050, RTX 4060 o superiores, así como en Apple Silicon mediante MPS, aunque no está confirmado.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que internamente usa PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La frecuencia de control del robot condiciona los requisitos; sin datos del dataset no se puede estimar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacorde_dualarm_4cube_A_act | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (implementación LeRobot) | no disponible | no disponible | no disponible | MIT (repo LeRobot) | Hugging Face / GitHub |
| VQ-BeT (implementación LeRobot) | no disponible | no disponible | no disponible | MIT (repo LeRobot) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada. La comparación se limita a la disponibilidad y licencia; los parámetros de las alternativas dependen de la configuración concreta y no se especifican aquí.

## Limitaciones y advertencias

- Especialización extrema: la política solo es válida para la tarea, el robot y la configuración de cámaras del dataset de entrenamiento. Fuera de ese dominio, el comportamiento no está garantizado.
- Sin métricas publicadas: no hay tasas de éxito ni análisis de fallos, lo que impide evaluar su fiabilidad en producción.
- Dataset no documentado en la ficha: se desconoce el número de episodios, la frecuencia de control, la resolución de las cámaras y la variabilidad de las demostraciones.
- Riesgo de sobreajuste a posiciones y objetos concretos: al tratarse de una tarea con cuatro cubos, es probable que la política falle ante cambios de disposición, iluminación o tipo de objeto.
- Sin capacidades lingüísticas ni de razonamiento general: no debe usarse como modelo de lenguaje ni para tareas fuera del control robótico.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos: no aplica en el sentido habitual, pero puede heredar sesgos de las demostraciones teleoperadas (por ejemplo, trayectorias preferidas del operador).
- Fecha de creación futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wego-mink/bacorde_dualarm_4cube_A_act
- Dataset de entrenamiento: https://huggingface.co/datasets/wego-mink/bacorde_dualarm_4cube_A
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
