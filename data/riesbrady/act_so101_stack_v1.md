# RiesBrady/act_so101_stack_v1

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para control robótico que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. Este repositorio, `RiesBrady/act_so101_stack_v1`, contiene una política ACT entrenada con LeRobot sobre el dataset `so101_stack_v1`, orientada a tareas de apilamiento (stacking) con el robot SO-101. El modelo lo publica el usuario RiesBrady y se distribuye con licencia Apache 2.0.

A diferencia de los modelos de lenguaje, no es un transformer generativo de texto: es una política de control que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias de comandos motores. Con 51.668.614 parámetros (unos 51,7 millones) y un repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware robótico de bajo coste.

Su relevancia es práctica: ACT es una de las referencias del aprendizaje por imitación en robótica de mesa (manipulación con brazos de bajo coste), y este checkpoint concreto permite reproducir o adaptar una tarea de apilamiento con el SO-101 sin entrenar desde cero. No obstante, es un modelo de nicho, sin descargas ni validación comunitaria en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación basada en transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; procesa observaciones por paso de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes de las cámaras) con un transformer que modela la secuencia de observaciones y genera un chunk de acciones futuras, lo que reduce el error de acumulación típico de las políticas paso a paso. El método se describe en el paper arXiv 2304.13705. Este checkpoint en concreto se ha entrenado con LeRobot sobre el dataset `so101_stack_v1`, que contiene demostraciones teleoperadas de una tarea de apilamiento con el robot SO-101.

No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens de entrenamiento (concepto no aplicable) ni si se aplicaron técnicas de refinamiento posteriores. La model card únicamente documenta el flujo de entrenamiento e inferencia mediante los comandos `lerobot-train` y `lerobot-record`.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones visuales y del estado del robot.
- Ejecución de tareas de manipulación de mesa, específicamente apilamiento de objetos con el SO-101.
- Integración nativa con LeRobot para entrenamiento, evaluación y despliegue.
- Inferencia en tiempo real sobre GPU (CUDA) según la configuración del pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de apilamiento con SO-101: la política ejecuta la tarea de stacking para la que fue entrenada, reproduciendo las demostraciones teleoperadas del dataset.
- Prototipado de pipelines de aprendizaje por imitación: sirve como checkpoint de referencia para validar el flujo `lerobot-train` / `lerobot-record` antes de entrenar políticas propias.
- Evaluación comparativa de políticas ACT: permite contrastar el rendimiento de una política entrenada con datos propios frente a este checkpoint base en la misma tarea.
- Docencia y laboratorio: útil para demostrar aprendizaje por imitación en robótica de bajo coste con hardware asequible.
- Fine-tuning sobre nuevas tareas de manipulación: al ser un checkpoint ACT con licencia permisiva, puede adaptarse a variantes de la tarea de apilamiento con datos adicionales.
- Investigación en chunking de acciones: base para experimentos sobre tamaño de chunk, frecuencia de control y robustez ante variaciones visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito ni métricas de evaluación para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros, el modelo ocupa del orden de 0,2 GB en precisión completa y menos de 0,1 GB en cuantización de 8 bits (estimación a partir del tamaño de pesos; no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060 o superior ofrece margen holgado. Para entrenamiento desde cero se recomienda una GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, incluidas GTX 1650 o superiores.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles; dependen del hardware y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| RiesBrady/act_so101_stack_v1 | 51,7 M | ACT (LeRobot) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (checkpoints oficiales) | variable | ACT (LeRobot) | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable | Política por difusión | variable | Repositorios académicos |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho sin descargas ni likes: no hay validación comunitaria de su funcionamiento.
- Específico de una tarea y un robot: la política está entrenada para apilar con el SO-101 y probablemente no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Riesgo de sobreajuste a las condiciones del dataset (iluminación, posiciones, fondo); el rendimiento puede degradarse fuera de ellas.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para generación de texto.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene conservar los avisos de licencia y atribución.
- Para producción en robótica, es imprescindible validar la política en el hardware real y establecer límites de seguridad (paradas de emergencia, límites de par y velocidad).
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es el fallo de la política ante distribuciones de entrada no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/RiesBrady/act_so101_stack_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/RiesBrady/so101_stack_v1
