# Nicoticoni/act_so101_cupstack_v2_100k

## Resumen

`act_so101_cupstack_v2_100k` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705. El modelo lo publica el usuario Nicoticoni en Hugging Face y se ha entrenado con el framework LeRobot de Hugging Face sobre el dataset `Nicoticoni/so101_cupstack_v1`. Su función es controlar un brazo robótico SO-101 (variante del SO-100) para ejecutar la tarea de apilar vasos, prediciendo trozos cortos de acciones en lugar de pasos individuales.

El modelo tiene 51.668.662 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras que caben holgadamente en GPU de consumo. No es un modelo de lenguaje: no procesa texto ni genera respuestas, sino que mapea observaciones visuales y de estado del robot a secuencias de comandos motores. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas de imitación con LeRobot, reproducible con pocos recursos y con licencia Apache 2.0.

La ficha se basa únicamente en los metadatos y la model card disponibles. No hay información publicada sobre composición del dataset, número de episodios, tasas de éxito ni resultados de evaluación, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente ResNet preentrenado) con un transformer que predice chunks de acciones, es decir, secuencias de varias acciones futuras en una sola pasada. Esta predicción por trozos reduce el error de acumulación típico de las políticas paso a paso y suaviza el comportamiento del robot. El modelo incluye además una componente de estilo CVAE que modela la variabilidad de las demostraciones humanas durante el entrenamiento y se descarta en inferencia.

El entrenamiento se realizó con LeRobot sobre el dataset `Nicoticoni/so101_cupstack_v1`, que contiene teleoperaciones de la tarea de apilar vasos con un SO-101. No se dispone de información sobre el número de episodios, la resolución de las cámaras, la composición exacta de las observaciones ni si se aplicaron aumentos de datos. Tampoco hay datos sobre duración del entrenamiento, hiperparámetros o número de tokens o muestras procesadas.

## Capacidades

- Control robótico de imitación para la tarea de apilar vasos con un brazo SO-101.
- Predicción de chunks de acciones a partir de observaciones visuales y del estado de las articulaciones.
- Ejecución de políticas entrenadas mediante el pipeline `lerobot-record` para evaluación e inferencia.
- Integración nativa con el ecosistema LeRobot (entrenamiento, registro, evaluación y publicación en el Hub).
- No soporta tool calling, function calling, agentes de texto, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de apilar vasos sobre un SO-101, útil para validar pipelines de imitación antes de escalar a tareas más complejas.
- Reproducción de experimentos de investigación: sirve como punto de partida para comparar ACT con otras políticas de LeRobot (Diffusion Policy, TDMPC, VQ-BeT) sobre el mismo dataset y robot.
- Prototipado rápido de robots de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, se puede desplegar en estaciones con GPU de consumo para pruebas de concepto en entornos educativos.
- Benchmark interno de recogida de datos: permite evaluar la calidad del dataset `so101_cupstack_v1` midiendo la tasa de éxito de la política entrenada con él.
- Base para fine-tuning en tareas de manipulación similares: al estar entrenado con LeRobot y licencia Apache 2.0, se puede reentrenar con nuevos datasets de apilado o de manipulación de objetos.
- Demostraciones y docencia en robótica: el flujo de entrenamiento e inferencia documentado en la model card facilita tutoriales reproducibles sobre aprendizaje por imitación.
- Integración en celdas de montaje simples: para tareas repetitivas de apilado con objetos ligeros, siempre que el entorno esté controlado y la variabilidad sea baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con los pesos en safetensors de 0,2 GB; el codificador visual y los buffers de inferencia añaden un margen pequeño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 es más que suficiente para inferencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU NVIDIA moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_cupstack_v2_100k | 51,7 M | ACT (imitación) | no aplica | Apache 2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | Política de difusión | no aplica | MIT (implementación LeRobot) | Hugging Face / GitHub |
| VQ-BeT (LeRobot) | no disponible | Política discretizada | no aplica | MIT (implementación LeRobot) | Hugging Face / GitHub |
| TDMPC (LeRobot) | no disponible | Model-based RL | no aplica | MIT (implementación LeRobot) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a tipo de método, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una única tarea (apilar vasos) con un robot SO-101 concreto; no generaliza a otros objetos, entornos o morfologías sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni análisis de fallos, por lo que su robustez real es desconocida.
- Riesgo de sobreajuste al dataset: al no conocerse el número de episodios ni la diversidad de las demostraciones, puede fallar ante cambios de iluminación, posición de cámara o variaciones de los objetos.
- Dependencia del hardware: requiere un SO-101 y la configuración de cámaras del dataset original; cambios en la calibración pueden degradar el comportamiento.
- Sin capacidades de lenguaje ni de razonamiento simbólico: no debe emplearse como modelo conversacional ni como agente de texto.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No apto para entornos no controlados o con presencia humana sin medidas de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicoticoni/act_so101_cupstack_v2_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/Nicoticoni/so101_cupstack_v1
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
