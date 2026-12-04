# RiesBrady/dp_push_v1

## Resumen

RiesBrady/dp_push_v1 es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el Hub mediante LeRobot, la librería de robótica de Hugging Face. El modelo resuelve una tarea concreta de manipulación robótica (empujar objetos, según indica el nombre "push" y el dataset asociado so101_push_v1) sobre un robot SO-101, y no es un modelo de lenguaje: es un policy que mapea observaciones visuales y de estado del robot a trayectorias de acción.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con 4 descargas y 0 likes, creado en diciembre de 2026, pensado para reproducir un experimento de imitación en un brazo robótico de bajo coste. No obstante, Diffusion Policy es una referencia consolidada en manipulación con contacto (paper arXiv 2303.04137), y este repositorio sirve como ejemplo práctico de cómo LeRobot empaqueta y distribuye políticas entrenadas.

El modelo tiene 266.622.884 parámetros en formato safetensors (1,1 GB de repositorio) y licencia Apache 2.0. No se dispone de información sobre idiomas, benchmarks ni detalles del dataset de entrenamiento más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor), empaquetada con LeRobot |
| Parametros totales | 266.622.884 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | RiesBrady/so101_push_v1 |
| Tamano del repositorio | 1,1 GB |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, que formula el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, el modelo genera una secuencia de acciones (action chunking) mediante un proceso de denoising iterativo, lo que produce trayectorias suaves y multimodales. Esta formulación es especialmente adecuada para tareas de manipulación con contacto rico, donde las distribuciones de acciones son multimodales y una regresión directa tiende a promediar modos incompatibles. El checkpoint se ha entrenado y subido con LeRobot, lo que implica que sigue la interfaz de políticas de esa librería (configuración, normalización y carga vía `--policy.path`).

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición exacta del dataset so101_push_v1, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. La model card no documenta detalles del proceso de entrenamiento más allá del flujo de `lerobot-train` y `lerobot-record`. Tampoco se especifica si el backbone visual es ResNet o ViT, ni la longitud de la secuencia de acciones predicha.

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción multi-paso a partir de observaciones visuales y de estado del robot.
- Tarea específica de empuje (push) de objetos sobre una superficie, entrenada sobre el dataset so101_push_v1.
- Generación de trayectorias suaves y multimodales gracias al proceso de difusión, adecuada para tareas con contacto.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train`, evaluación e inferencia con `lerobot-record`.
- Compatibilidad con el robot SO-101 (el ejemplo de evaluación usa `so100_follower`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Investigación en imitación robótica: reproducir el experimento de empuje sobre SO-101 cargando el checkpoint con `--policy.path` y evaluando con `lerobot-record` durante 10 episodios, como indica la model card.
- Benchmark de políticas de difusión: comparar el rendimiento de esta política frente a otras arquitecturas (ACT, VQ-BeT) sobre el mismo dataset so101_push_v1 para estudiar el efecto del algoritmo en tareas de contacto.
- Base para fine-tuning en tareas de empuje similares: partir de este checkpoint y reentrenar con un dataset propio de empuje para adaptar la política a nuevas geometrías de objeto o superficies.
- Docencia y formación en robótica de bajo coste: usar el robot SO-101 y esta política como ejemplo completo del ciclo entrenamiento-evaluación con LeRobot en un laboratorio o curso.
- Prototipado de pipelines de datos robóticos: emplear el repositorio como referencia de estructura de un policy en el Hub (configuración, pesos safetensors, dataset asociado) para automatizar la publicación de nuevos checkpoints.
- Validación de infraestructura de evaluación: ejecutar `lerobot-record` con este policy para verificar que el entorno de simulación o el robot físico, la cámara y el controlador funcionan antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,6 M de parámetros en safetensors (aproximadamente 1,07 GB en fp32), una estimación razonable es de 2-4 GB de VRAM incluyendo activaciones y buffers de difusión, aunque no está confirmado por el autor.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar la inferencia.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles. La inferencia de Diffusion Policy implica varios pasos de denoising por chunk de acciones, lo que añade latencia frente a políticas de regresión directa, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiesBrady/dp_push_v1 | 266,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face (4 descargas) |
| ACT (Action Chunking Transformer) | no disponible | no aplica | no disponible | no disponible | implementado en LeRobot |
| VQ-BeT | no disponible | no disponible | no disponible | no disponible | implementado en LeRobot |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada; la comparación se limita a la disponibilidad de implementaciones en LeRobot y a la licencia del checkpoint.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea concreta (empuje sobre SO-101) y un dataset específico; no generaliza a otras tareas, objetos o entornos sin reentrenamiento.
- Sin datos de evaluación: no hay métricas publicadas de éxito, por lo que no se puede afirmar su calidad ni compararla con alternativas.
- Sesgos de datos: al entrenarse con un dataset propio no documentado, puede heredar sesgos de las demostraciones (posiciones iniciales, iluminación, tipo de objeto) que reduzcan su robustez fuera de las condiciones de recogida.
- Riesgo de fallo en producción: la manipulación con contacto es sensible a calibración de cámara, fricción y variaciones físicas; no se recomienda su uso en entornos reales sin validación exhaustiva.
- Sin soporte de lenguaje: no puede interpretar instrucciones en lenguaje natural ni mantener conversaciones; cualquier expectativa de uso como modelo de texto es incorrecta.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar el aviso de licencia y citar el paper de Diffusion Policy.
- Fecha de creación futura (2026-12-03) y métricas de adopción mínimas (4 descargas, 0 likes): trátese como un experimento de investigación, no como un artefacto maduro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RiesBrady/dp_push_v1
- Dataset asociado: https://huggingface.co/datasets/RiesBrady/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
