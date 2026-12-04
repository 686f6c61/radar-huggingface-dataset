# TheBobTheBlob/dp_push_v1

## Resumen

dp_push_v1 es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el Hub mediante LeRobot, la librería de aprendizaje por imitación de Hugging Face. El modelo lo desarrolla el usuario TheBobTheBlob y está asociado al dataset so101_push_v1, por lo que su propósito es ejecutar una tarea concreta de empuje (push) sobre un robot SO-101. No es un modelo de lenguaje: es un policy de robótica que mapea observaciones visuales y de estado a secuencias de acciones.

La relevancia de este modelo es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, pensado para reproducir o extender un experimento de manipulación con Diffusion Policy. Diffusion Policy trata el control visuomotor como un proceso generativo de difusión, produciendo trayectorias de acción suaves y multimodales que funcionan bien en tareas con contacto rico, como empujar objetos.

El modelo tiene 266.622.884 parámetros en formato safetensors (aproximadamente 1,1 GB de repositorio) y licencia Apache 2.0. No se dispone de información sobre arquitectura interna detallada, datos de entrenamiento más allá del dataset citado, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor); detalles de red no disponibles |
| Parametros totales | 266.622.884 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un policy de robótica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que modela la generación de acciones como un proceso de difusión: en lugar de predecir una única acción, aprende a denoizar trayectorias de acción completas, lo que permite representar distribuciones multimodales de comportamiento y producir movimientos suaves. La model card no detalla la red concreta (por ejemplo, el backbone visual o el número de pasos de difusión), por lo que ese dato no está disponible.

El entrenamiento se realizó con LeRobot sobre el dataset TheBobTheBlob/so101_push_v1, orientado a una tarea de empuje con un robot SO-101. No se especifican el número de episodios, la composición del dataset, ni si hubo fases de refinamiento adicionales. La model card incluye comandos de entrenamiento con `--policy.type=act`, lo que parece un resto de plantilla y no refleja necesariamente el tipo de política realmente entrenada (diffusion).

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción a partir de observaciones visuales y de estado del robot.
- Ejecución de tareas con contacto rico, como empujar objetos, gracias al modelado generativo de trayectorias.
- Producción de acciones multimodales y suaves, característica de Diffusion Policy.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No soporta tool calling, agentes de texto, razonamiento lingüístico, visión general ni capacidades multilingües: es un policy específico de robótica.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como checkpoint de referencia para validar pipelines de LeRobot en una tarea de empuje con SO-101.
- Evaluación comparativa de políticas: puede usarse como línea base frente a otras políticas (ACT, etc.) en el mismo dataset so101_push_v1.
- Investigación en manipulación con contacto: adecuado para estudiar cómo la difusión genera trayectorias suaves en tareas de empuje.
- Fine-tuning sobre nuevos datasets: al estar en formato LeRobot y licencia Apache 2.0, se puede reentrenar para tareas de empuje similares.
- Docencia y prototipado en robótica: ejemplo funcional de entrenamiento y evaluación de políticas con LeRobot en hardware SO-101.
- Despliegue en laboratorio con `lerobot-record`: ejecución de la política sobre el robot físico para recoger episodios de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 266,6 M de parámetros en fp32 el peso ronda 1,1 GB, por lo que en fp16 cabría en GPUs consumer de gama media (por ejemplo, RTX 3060 de 12 GB o superiores), aunque no se confirma el consumo real.
- GPU recomendadas: no disponible; para entrenamiento se recomienda CUDA según los comandos de la model card (`--policy.device=cuda`).
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint, pero sin datos oficiales de memoria pico.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_push_v1 (este) | 266,6 M | no aplica | Empuje SO-101 (Diffusion Policy) | Apache 2.0 | Hub, 0 descargas |
| Políticas ACT de LeRobot | no disponible | no aplica | Manipulación por imitación | según checkpoint | Hub |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no disponible | Manipulación con contacto | según checkpoint | Hub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (empuje con SO-101); no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin métricas publicadas de éxito, robustez ni generalización; no se puede evaluar su calidad objetivamente.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por la comunidad.
- La model card contiene inconsistencias (comandos con `--policy.type=act` en un modelo de difusión), lo que reduce la fiabilidad de la documentación.
- Riesgo de sobreajuste al dataset so101_push_v1 y a las condiciones de captura (iluminación, posición de cámara, objetos concretos).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de benchmarks hace desaconsejable su uso en producción sin validación propia.
- No aplica a tareas de lenguaje, visión general ni agentes de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheBobTheBlob/dp_push_v1
- Dataset asociado: https://huggingface.co/datasets/TheBobTheBlob/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
