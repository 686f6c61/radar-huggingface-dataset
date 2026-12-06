# vineetr196/dp_push_v1

## Resumen

dp_push_v1 es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y empaquetada en formato LeRobot. La publica el usuario vineetr196 en Hugging Face y está diseñada para tareas de manipulación robótica con contacto físico intenso, en concreto una tarea de empuje ("push") sobre el robot SO101. En lugar de predecir una única acción por paso, el modelo trata el control como un proceso generativo de difusión y produce trayectorias de acción multimodales y suaves, lo que mejora la estabilidad en tareas donde el robot debe mantener contacto con un objeto.

El modelo tiene 266.622.884 parámetros y un repositorio de 1,1 GB en safetensors. Es un modelo compacto, pensado para inferencia en tiempo real sobre un brazo robótico de sobremesa, no un modelo de lenguaje. Se entrenó con el conjunto de datos vineetr196/so101_push_v1 usando la librería LeRobot, y se distribuye con licencia Apache 2.0.

Su relevancia es práctica: sirve como ejemplo reproducible de cómo entrenar y desplegar una política de difusión con LeRobot para un robot concreto, y como punto de partida para quien quiera adaptar Diffusion Policy a su propio hardware o tarea de manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión, según el paper arXiv:2303.04137) |
| Parámetros totales | 266.622.884 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la ventana la determina la observación de la política) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Librería | lerobot |
| Dataset de entrenamiento | vineetr196/so101_push_v1 |
| Tamaño del repositorio | 1,1 GB |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que modela el control visuomotor como un proceso de difusión generativo. En lugar de regresar directamente una acción, la política aprende a denoizar trayectorias de acción a partir de ruido, condicionadas por las observaciones (imágenes de cámara y estado del robot). Esto permite generar secuencias de acción multimodales y suaves, lo que resulta especialmente útil en manipulación con contacto, donde una política determinista tiende a oscilar o a fallar en los puntos de contacto.

La model card no detalla la composición del dataset, el número de episodios ni si se aplicaron técnicas de aumento de datos o regularización. El entrenamiento se realizó con LeRobot sobre el dataset vineetr196/so101_push_v1, y el robot objetivo es el SO101 (la guía de evaluación de la model card usa el tipo so100_follower). No se documentan fases de RLHF ni ajuste por preferencias, algo esperable en un modelo de robótica de imitación.

## Capacidades

- Generación de trayectorias de acción para control visuomotor de un brazo robótico.
- Manipulación con contacto físico intenso (tarea de empuje sobre el robot SO101).
- Producción de acciones multimodales y suavizadas gracias al proceso de difusión.
- Inferencia en tiempo real sobre hardware de sobremesa (modelo de 266 M de parámetros).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No dispone de tool calling, razonamiento multi-paso simbólico ni capacidades multilingües; es un modelo puramente motor.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible para estudiar Diffusion Policy sobre un robot de bajo coste como el SO101, comparando curvas de entrenamiento y éxito en la tarea de empuje.
- Despliegue de una tarea de pick-and-push en laboratorio: el modelo se carga con `lerobot-record` apuntando a `--policy.path` y se evalúa en 10 episodios, lo que permite medir la tasa de éxito directamente.
- Base para fine-tuning en tareas de contacto: al ser una política de difusión entrenada en empuje, es un punto de partida razonable para adaptar el modelo a tareas como inserción de piezas o deslizamiento de objetos.
- Docencia y formación: el repositorio de 1,1 GB y los 266 M de parámetros permiten entrenar y evaluar en una GPU de consumo, lo que facilita prácticas de aprendizaje por imitación.
- Benchmark interno de políticas: se puede comparar frente a políticas ACT entrenadas sobre el mismo dataset para decidir qué arquitectura conviene en producción.
- Prototipado de pipelines de datos robóticos: el par modelo-dataset sirve para validar el formato LeRobot, la grabación de episodios y la integración con Weights & Biases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en fp32 para los 266 M de parámetros; menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluida una RTX 3060 o superior; el modelo es pequeño y no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluación e inferencia), con soporte de PyTorch y CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La latencia vendrá determinada por el número de pasos de difusión configurados y por la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_push_v1 | 266,6 M | Diffusion Policy (robótica) | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | Transformer de imitación | no aplica | Apache 2.0 (típicamente) | Hugging Face / LeRobot |
| Diffusion Policy original (paper) | no disponible | Diffusion Policy | no aplica | según implementación | Repositorio de referencia |

La comparación cuantitativa con alternativas no está disponible: no hay métricas publicadas de este modelo ni de las políticas ACT entrenadas sobre el mismo dataset. La comparación relevante es cualitativa: Diffusion Policy suele superar a ACT en tareas con contacto, mientras que ACT es más ligera y rápida de entrenar.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea y un robot concretos (empuje sobre SO101); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- No se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y la distribución del dataset de demostraciones, incluida la sobrerrepresentación de posiciones iniciales o condiciones de iluminación.
- Riesgo de fallo fuera de distribución: cambios en la cámara, la iluminación o la posición inicial del objeto pueden degradar el rendimiento sin aviso.
- No hay métricas de éxito publicadas, por lo que no se puede garantizar un nivel de fiabilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan requisitos de seguridad física; en un robot real, los fallos de la política pueden provocar colisiones o daños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vineetr196/dp_push_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/vineetr196/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
