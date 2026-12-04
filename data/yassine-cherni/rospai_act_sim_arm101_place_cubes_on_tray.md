# Yassine-cherni/rospai_act_sim_arm101_place_cubes_on_tray

## Resumen

El modelo `rospai_act_sim_arm101_place_cubes_on_tray` es una política de imitación basada en ACT (Action Chunking with Transformers), entrenada y publicada con LeRobot por el usuario Yassine-cherni. Resuelve una tarea concreta de manipulación robótica: colocar cubos en una bandeja con un brazo simulado SO-ARM101. No es un modelo de lenguaje general, sino un controlador visomotor que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias cortas de acciones articulares.

ACT predice "chunks" de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza la ejecución en tareas de imitación. El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors dentro de un repositorio de 0,2 GB, bajo licencia Apache 2.0. Su relevancia es práctica para quien quiera reproducir o adaptar un pipeline de imitación con LeRobot sobre el brazo SO-ARM101 en simulación.

Al tratarse de una política entrenada para un único entorno y una única tarea, su valor no está en la generalidad sino en servir como referencia reproducible de entrenamiento ACT, con dataset asociado y comandos de entrenamiento e inferencia documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control visomotor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | francocipollone/rospai_sim_arm101_place_cubes_on_tray |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visomotora. El encoder procesa las observaciones (imágenes de las cámaras y el vector de estado de las articulaciones) y el decoder genera un chunk de acciones futuras de forma autorregresiva. La innovación central del método es predecir varios pasos de acción a la vez, lo que mitiga el problema de la acumulación de errores típico de las políticas que predicen un único paso. El paper asociado es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot sobre el dataset `francocipollone/rospai_sim_arm101_place_cubes_on_tray`, que contiene episodios de teleoperación en simulación con el brazo SO-ARM101. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; en el contexto de imitación supervisada, lo habitual es entrenamiento por comportamiento clonado sin refuerzo, pero este dato no está confirmado en la información disponible.

## Capacidades

- Control visomotor para manipulación robótica: predice chunks de acciones articulares a partir de observaciones de cámara y estado del robot.
- Ejecución de la tarea específica de colocar cubos en una bandeja con el brazo SO-ARM101 en simulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación/inferencia (`lerobot-record`).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general: la visión se limita a la percepción necesaria para la política.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar un pipeline LeRobot completo, desde el dataset hasta la evaluación con `lerobot-record`.
- Base para fine-tuning en tareas similares: se puede partir de estos pesos y reentrenar con un dataset propio de manipulación sobre el mismo brazo simulado.
- Evaluación de políticas ACT en simulación: útil para comparar curvas de éxito y estabilidad frente a otras variantes de imitación.
- Docencia y formación: ejemplo didáctico de entrenamiento por comportamiento clonado con un modelo de tamaño moderado (≈51,7 M de parámetros) y un repositorio ligero (0,2 GB).
- Pruebas de integración con SO-ARM101: permite verificar la cadena de teleoperación, grabación de episodios y despliegue de políticas en el simulador.
- Benchmark interno de infraestructura: al ser pequeño, sirve para medir latencia de inferencia y throughput en distintas GPUs antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,21 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM libre, incluyendo el overhead de las cámaras y del entorno de simulación.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060 o superior es suficiente. Para entrenamiento, se recomienda al menos 8-12 GB de VRAM según el tamaño del batch y la resolución de las imágenes.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo reciente (RTX 20xx en adelante).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con backend PyTorch/CUDA. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| rospai_act_sim_arm101_place_cubes_on_tray (este) | 51.668.614 | Colocar cubos en bandeja, SO-ARM101 sim | Apache 2.0 | Hugging Face, LeRobot |
| Otras políticas ACT en LeRobot Hub | no disponible | Manipulación con distintos robots y datasets | variable (habitualmente Apache 2.0) | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | Manipulación por imitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a la categoría (políticas de imitación para robótica con LeRobot) y a la licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único entorno simulado; no generaliza a otras tareas, objetos ni configuraciones de robot sin reentrenamiento.
- Sesgos de datos: al derivar de teleoperación humana en simulación, hereda los sesgos de las demostraciones (posiciones iniciales, trayectorias, velocidades) y puede fallar ante condiciones fuera de distribución.
- Riesgo de fallo silencioso: en robótica, una política de imitación puede ejecutar acciones incorrectas sin señal de error; es necesario monitorizar y limitar el espacio de acciones en producción.
- Sin datos de evaluación publicados: no hay métricas de tasa de éxito ni de robustez en la información disponible, por lo que no se puede afirmar su rendimiento real.
- Contexto e idioma: no aplica como modelo de lenguaje; no procesa texto ni instrucciones en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar las licencias del dataset y del simulador utilizados, que pueden tener condiciones adicionales.
- Madurez: 18 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yassine-cherni/rospai_act_sim_arm101_place_cubes_on_tray
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Dataset asociado: https://huggingface.co/datasets/francocipollone/rospai_sim_arm101_place_cubes_on_tray
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
