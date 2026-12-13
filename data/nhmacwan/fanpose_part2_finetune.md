# nhmacwan/fanpose_part2_finetune

## Resumen

`nhmacwan/fanpose_part2_finetune` es una política de control robótico entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. A pesar del nombre del repositorio, la model card declara el nombre interno `interact` y el tipo de política `act` (Action Chunking Transformer), un modelo de imitación que predice secuencias de acciones a partir de observaciones visuales y de estado del robot. El autor es el usuario de Hugging Face `nhmacwan`.

El modelo se ha ajustado de forma fina sobre el dataset `nhmacwan/lerobot_fanpose_main_part_2_finetune_dagger_r1`, cuyo nombre sugiere un proceso de entrenamiento con DAgger (Dataset Aggregation) sobre una tarea de manipulación denominada "fanpose" (posiblemente manipulación de un ventilador). Los pesos completos suman 90.285.516 parámetros y el repositorio ocupa 0,4 GB en formato safetensors.

Es relevante como ejemplo de política robótica de código abierto publicada con licencia Apache 2.0 y reproducible mediante la CLI de LeRobot, aunque carece de documentación sustantiva: la model card es la plantilla por defecto sin rellenar y no aporta detalles sobre la tarea, el robot o los resultados. Se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de aprendizaje por imitación de LeRobot |
| Parametros totales | 90.285.516 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura declarada es ACT, un transformer que aprende una política de imitación mapeando observaciones (típicamente imágenes de cámaras y estado de las articulaciones) a *chunks* de acciones futuras, lo que reduce el error de acumulación en control continuo. El modelo tiene 90,3 millones de parámetros, coherente con una política ACT de tamaño medio con codificador visual.

El entrenamiento se realizó con LeRobot sobre el dataset `lerobot_fanpose_main_part_2_finetune_dagger_r1`. El sufijo "dagger_r1" indica que se empleó DAgger en al menos una ronda, técnica que agrega datos de las trayectorias del propio modelo bajo supervisión humana para corregir la distribución de estados. No se dispone de información sobre número de episodios, composición del dataset, tipo de robot ni hiperparámetros de entrenamiento, ya que la model card no los documenta.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (action chunks) para un robot manipulador a partir de observaciones visuales y de estado.
- Ejecución de una tarea concreta de manipulación ("fanpose") para la que fue entrenado.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatible con el robot de referencia `so100_follower` en los comandos de ejemplo de la model card.
- No soporta tool calling, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como punto de partida para replicar un entrenamiento ACT con DAgger sobre un dataset propio, usando los comandos de LeRobot documentados.
- Evaluación de políticas en simulación o laboratorio: el checkpoint puede cargarse con `lerobot-record` y `--policy.path` para medir la tasa de éxito de la tarea fanpose en 10 episodios, como indica la model card.
- Base para ajuste fino adicional: al estar en safetensors y con licencia Apache 2.0, puede reentrenarse sobre datos nuevos de la misma tarea para mejorar la robustez.
- Estudio de DAgger en robótica de bajo coste: el nombre del dataset permite analizar cómo una ronda de agregación de datos afecta a la política resultante frente a un entrenamiento puramente conductual.
- Docencia y prototipado con LeRobot: ejemplo práctico de pipeline completo (dataset, entrenamiento, evaluación) para cursos de aprendizaje por imitación.
- Integración en un robot SO-100/SO-101: el modelo encaja en flujos de robótica de sobremesa de bajo coste, aunque requiere validación previa en el hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de entrenamiento ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 90,3 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,36 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, sumando el coste del codificador visual y del búfer de observaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060 o superior es suficiente para inferencia. Para reentrenamiento se recomienda RTX 4090, A100 o H100 según el tamaño del dataset y el número de cámaras.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch en CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhmacwan/fanpose_part2_finetune | 90,3 M | ACT (LeRobot) | no aplica | Apache 2.0 | Hub de Hugging Face |
| Políticas ACT de referencia de LeRobot | variable (decenas de millones) | ACT | no aplica | Apache 2.0 | Hub de Hugging Face |
| Políticas Diffusion Policy de LeRobot | variable | Diffusion Policy | no aplica | Apache 2.0 | Hub de Hugging Face |
| Políticas pi0 / OpenVLA | miles de millones | VLA | no aplica | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a tipo de arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Documentación insuficiente: la model card es la plantilla por defecto sin rellenar, por lo que no se especifican la tarea exacta, el robot objetivo, las cámaras ni los hiperparámetros.
- Especialización estrecha: la política está entrenada para una única tarea ("fanpose") y no generaliza a otras manipulaciones sin reentrenamiento.
- Riesgo de sobreajuste al entorno de recogida de datos: cambios de iluminación, posición de cámara u objetos pueden degradar el rendimiento; DAgger mitiga parcialmente este problema, pero no lo elimina.
- Sin métricas publicadas: no hay evidencia documentada de tasa de éxito, por lo que cualquier uso en producción requiere evaluación propia.
- Sin información sobre sesgos: no se documentan sesgos de dataset ni de comportamiento; en robótica, los sesgos se manifiestan como fallos sistemáticos ante estados fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-13): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhmacwan/fanpose_part2_finetune
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lerobot_fanpose_main_part_2_finetune_dagger_r1
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
