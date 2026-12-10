# sudori0127/policy-week3-act

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. Este repositorio concreto, `sudori0127/policy-week3-act`, es una política entrenada con LeRobot sobre un robot `so_follower` (SO-100/SO-101) con dos cámaras (overhead y wrist) y un estado proprioceptivo de 6 dimensiones.

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras aptas para inferencia en tiempo real en hardware de consumo. Se entrenó durante 200.000 pasos con batch size 8 sobre un dataset propio de 51 episodios y 86.387 frames a 30 FPS, con una única tarea denominada "Do task".

Es relevante como ejemplo reproducible de entrenamiento de políticas robóticas con LeRobot 0.6.1: la model card incluye la configuración completa de entrenamiento y los comandos de despliegue, aunque no aporta resultados de evaluación en robot real. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras | `overhead`, `wrist` (3, 480, 640) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Dataset de entrenamiento | `sudori0127/week3-dataset` (51 episodios, 86.387 frames, 30 FPS) |
| Tarea | "Do task" |
| Pasos de entrenamiento | 200.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Seed | 1000 |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice chunks de acciones (varias acciones futuras de golpe) en lugar de una acción por paso. La arquitectura combina un codificador visual (para las dos cámaras RGB de 480x640), un codificador del estado proprioceptivo de 6 dimensiones y un decodificador transformer que genera la secuencia de acciones de 6 dimensiones. Esta formulación reduce el error de compounding y facilita el control temporalmente coherente.

El entrenamiento se realizó con LeRobot 0.6.1 durante 200.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-05, con semilla 1000. El dataset contiene 51 episodios teleoperados (86.387 frames a 30 FPS) para una única tarea ("Do task"). No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores, algo coherente con un pipeline de imitación supervisada puro. Tampoco se detalla la composición exacta del dataset ni la variabilidad de posiciones, iluminación o distractores.

## Capacidades

- Generación de acciones de control robótico en chunks a partir de observaciones visuales y de estado.
- Percepción visual mediante dos cámaras (overhead y wrist) a resolución 480x640.
- Control de un robot `so_follower` con espacio de acción de 6 dimensiones.
- Aprendizaje por imitación de una tarea concreta ("Do task") a partir de demostraciones teleoperadas.
- Inferencia en tiempo real vía `lerobot-rollout` con estrategia base (sin grabación de episodios).
- Reentrenamiento y ajuste con `lerobot-train` sobre datasets propios en formato LeRobot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Manipulación robótica de una tarea concreta en laboratorio: la política se despliega con `lerobot-rollout` sobre un `so_follower` equipado con las mismas cámaras (overhead y wrist) para ejecutar "Do task" de forma autónoma durante sesiones de 60 segundos o indefinidas.
- Base para fine-tuning con nuevos datasets: al estar en formato LeRobot y con licencia Apache 2.0, sirve como punto de partida para reentrenar con `lerobot-train` sobre demostraciones adicionales y adaptar la política a variantes de la tarea.
- Prototipado rápido de pipelines de imitación: el repositorio incluye comandos completos de entrenamiento y despliegue, útil para validar la cadena LeRobot de extremo a extremo antes de escalar a datasets mayores.
- Docencia y experimentación en robótica de bajo coste: el tamaño (51,7 M de parámetros, 0,2 GB) permite entrenar y ejecutar en una GPU de consumo, lo que facilita prácticas con robots SO-100/SO-101.
- Evaluación comparativa de métodos de imitación: sirve como referencia ACT frente a otros métodos de LeRobot (Diffusion Policy, VQ-BeT, etc.) sobre el mismo dataset y hardware.
- Investigación en chunking de acciones: permite estudiar el efecto del tamaño de chunk y de la ventana de observación sobre la estabilidad del control en tareas de manipulación simples.
- Integración en flujos de teleoperación asistida: combinado con `lerobot-rollout`, se puede usar para comparar el rendimiento de la política frente a un operador humano en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de éxito por tarea, ni comparación con otras políticas sobre el mismo dataset, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros, ~0,2 GB de pesos en safetensors), más el coste de las dos cámaras y del preprocesado.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060, RTX 4090 o A100 funcionan sin problema. También es viable en CPU para inferencia, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2-4 GB de VRAM; incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) es el método documentado; también se puede integrar en scripts propios cargando el checkpoint con la librería `lerobot`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Al operar a 30 FPS con dos cámaras, la política debe inferir en menos de 33 ms por paso para control en tiempo real, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sudori0127/policy-week3-act` (ACT) | 51,7 M | no aplica | Imitación robótica (SO-100/SO-101) | Apache 2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | no aplica | Imitación robótica | MIT (repo LeRobot) | Hugging Face / repo |
| VQ-BeT (LeRobot) | no disponible | no aplica | Imitación robótica | MIT (repo LeRobot) | Hugging Face / repo |
| SmolVLA (Hugging Face) | ~450 M | no disponible | Política VLA para robots | Apache 2.0 | Hugging Face |

La comparación con Diffusion Policy y VQ-BeT es cualitativa: no se dispone de métricas de éxito sobre el mismo dataset para establecer una comparación cuantitativa. SmolVLA es una política visión-lenguaje-acción de mayor tamaño y con capacidades lingüísticas, por lo que no es directamente comparable en parámetros ni en requisitos. Los datos de los modelos alternativos no están confirmados en la información proporcionada y se indican como referencia general.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: se desconoce la tasa de éxito de la política y su robustez ante cambios de posición, iluminación o distractores.
- Entrenada para una única tarea ("Do task") y un robot concreto (`so_follower`): no generaliza a otras tareas, robots ni configuraciones de cámara sin reentrenamiento.
- Requiere que los nombres y la resolución de las cámaras coincidan exactamente con los de entrenamiento (overhead y wrist, 480x640, 30 FPS); cualquier cambio degrada el rendimiento.
- Dataset pequeño (51 episodios, 86.387 frames): riesgo de sobreajuste y de baja cobertura de estados; no se documenta la variabilidad de las demostraciones.
- Sin capacidades lingüísticas, de razonamiento ni de tool calling; no es un modelo de propósito general.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de acciones erróneas o inseguras fuera de la distribución de entrenamiento; se recomienda supervisión humana y límites de seguridad en el robot.
- Sesgos conocidos: no documentados; en robótica de imitación, los sesgos provienen del operador y del dataset, no del modelo en sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudori0127/policy-week3-act
- Dataset de entrenamiento: https://huggingface.co/datasets/sudori0127/week3-dataset
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=sudori0127/week3-dataset
