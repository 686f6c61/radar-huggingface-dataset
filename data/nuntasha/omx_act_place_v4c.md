# nuntasha/omx_act_place_v4c

## Resumen

`nuntasha/omx_act_place_v4c` es una política de control robótico entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. El modelo lo ha desarrollado el usuario nuntasha y se distribuye a través de Hugging Face Hub con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales y de estado del robot a secuencias cortas de acciones motoras, pensado para ejecutar tareas de manipulación como colocar objetos.

El modelo tiene 51.673.734 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras que pueden ejecutarse en tiempo real sobre hardware modesto. Se ha entrenado con el dataset `nuntasha/omx_place_v4c`, presumiblemente compuesto por demostraciones de teleoperación de la tarea de colocación (place) sobre una plataforma OMX. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de imitación con LeRobot, desde el entrenamiento hasta la evaluación con `lerobot-record`, y como punto de partida para quien quiera adaptar ACT a su propio robot o tarea. No debe confundirse con un modelo generativo de propósito general; su ámbito es exclusivamente la robótica de manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.673.734 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa observaciones por paso) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Tamaño del repositorio | 0,2 GB |
| Dataset de entrenamiento | nuntasha/omx_place_v4c |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones en lugar de pasos individuales. La arquitectura combina un codificador visual (típicamente un backbone tipo ResNet preentrenado) que procesa las imágenes de las cámaras del robot, con un transformer que fusiona esas características visuales con el estado de las articulaciones y genera una secuencia de acciones futuras. Esta predicción por chunks reduce el error de acumulación y mejora la estabilidad del control en comparación con políticas que predicen una sola acción por paso.

El entrenamiento se realiza sobre demostraciones de teleoperación recogidas en el dataset `nuntasha/omx_place_v4c`. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos. Tampoco hay datos publicados sobre el uso de RLHF, DPO u otras fases de ajuste; ACT es puramente supervisado sobre las demostraciones. La innovación principal del método es el propio action chunking, que permite al modelo comprometerse con una secuencia de movimientos coherente y reducir la frecuencia de inferencia necesaria.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones articulares para ejecutar la tarea de colocación (place) sobre la plataforma OMX.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones de teleoperación.
- Predicción por chunks: emite múltiples acciones por inferencia, lo que mejora la suavidad y reduce la latencia efectiva del bucle de control.
- Procesamiento multimodal de entrada: combina imágenes de cámara con el estado de las articulaciones del robot.
- Integración con LeRobot: entrenamiento, evaluación y despliegue mediante las herramientas `lerobot-train` y `lerobot-record`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de la tarea de colocación en el robot OMX: el modelo ejecuta directamente la política aprendida para colocar objetos en la posición deseada, adecuado porque ha sido entrenado específicamente sobre el dataset `omx_place_v4c`.
- Reproducción de experimentos de imitación: sirve como referencia para validar un pipeline completo de LeRobot, desde el entrenamiento hasta la evaluación con `lerobot-record`, gracias a que el checkpoint y el dataset están publicados.
- Base para fine-tuning en tareas similares: al ser una política ACT ligera (51,7 M de parámetros), puede reentrenarse con un dataset propio de colocación en pocas horas en una GPU consumer.
- Evaluación comparativa de métodos de imitación: útil como línea base ACT frente a otras políticas (Diffusion Policy, VQ-BeT) en el mismo robot y tarea.
- Prototipado de investigación en robótica: permite a un laboratorio con un SO-100 u OMX probar control por imitación sin partir de cero, usando el comando de entrenamiento documentado en la model card.
- Docencia y demostraciones: el tamaño reducido del repositorio (0,2 GB) y la licencia Apache 2.0 facilitan su uso en cursos y talleres de robótica de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 dado el tamaño de 51,7 M de parámetros; en la práctica, el consumo lo domina el backbone visual y el búfer de imágenes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una RTX 3090, RTX 4090, A100 o H100 según el tamaño del dataset y el número de épocas.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivos CUDA o CPU mediante `--policy.device`.
- Latencia y throughput: no disponibles en la información proporcionada; el método ACT está diseñado para inferencia en tiempo real, pero no se han publicado mediciones concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuntasha/omx_act_place_v4c (ACT) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | ~50 M típicamente | no aplica | varía por dataset | Apache 2.0 | Hugging Face |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | según implementación |

No se dispone de datos cuantitativos para establecer una comparación de rendimiento con alternativas. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para la tarea de colocación del dataset `omx_place_v4c`; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dependencia del entorno de entrenamiento: cambios en la iluminación, la posición de las cámaras, el fondo o el tipo de objeto pueden degradar el rendimiento, como es habitual en aprendizaje por imitación.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que permitan estimar su fiabilidad en producción.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden evaluar sesgos de distribución ni casos límite.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de acciones erráticas ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin variantes cuantizadas publicadas: no hay pesos GGUF ni ONNX en el repositorio, lo que limita el despliegue fuera del ecosistema LeRobot.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuntasha/omx_act_place_v4c
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/nuntasha/omx_place_v4c
