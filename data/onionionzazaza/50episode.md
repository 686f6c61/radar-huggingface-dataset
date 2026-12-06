# onionionZazaza/50episode

## Resumen

El modelo `onionionZazaza/50episode` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo desarrolla el usuario onionionZazaza y se ha entrenado y publicado mediante LeRobot, la biblioteca de Hugging Face para aprendizaje por imitación en robótica. El modelo está pensado para controlar robots manipuladores a partir de datos de teleoperación, y su nombre sugiere que se ha entrenado sobre un conjunto de 50 episodios de demostración.

Con 13.129.117 parámetros (aproximadamente 13,1 millones), es un modelo compacto orientado a control motor fino, no a generación de lenguaje. Su relevancia radica en que demuestra el flujo completo de LeRobot: entrenamiento desde un dataset propio, publicación en el Hub y ejecución de inferencia sobre un robot real tipo SO-100. Es, por tanto, un ejemplo práctico de política de imitación reproducible y de bajo coste computacional.

La arquitectura es un transformer encoder-decoder con cabeza de predicción de acciones por chunks, según el paper ACT (arXiv:2304.13705). No dispone de ventana de contexto en el sentido de los LLM ni de capacidades lingüísticas; su "entrada" es la observación del robot (imágenes y estado de las articulaciones) y su "salida" es una secuencia de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para Action Chunking (ACT) |
| Parametros totales | 13.129.117 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Pipeline | robotics |
| Tamano del repositorio | 0,3 GB |
| Dataset de entrenamiento | onionionZazaza/50episode |
| Descargas | 91 |
| Fecha de creacion | 2026-10-30 |
| Ultima actualizacion | 2026-11-18 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso de control, predice un chunk de varias acciones futuras de forma conjunta. Esto reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un transformer encoder que procesa las observaciones (típicamente imágenes de cámaras y el estado de las articulaciones) con un decoder que genera la secuencia de acciones; el modelo incorpora además una componente de estilo CVAE para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se ha realizado con LeRobot sobre el dataset `onionionZazaza/50episode`, presumiblemente compuesto por 50 episodios de teleoperación. No se especifican en la información disponible el número total de frames, la composición exacta del dataset, la resolución de las cámaras ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta el uso de RLHF ni de ajuste por preferencias, algo que no aplica a este tipo de políticas. El comando de entrenamiento documentado usa `--policy.type=act`, dispositivo CUDA y seguimiento opcional con Weights & Biases.

## Capacidades

- Control de robots manipuladores mediante predicción de chunks de acciones a partir de observaciones visuales y de estado.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Ejecución de políticas sobre robots tipo SO-100 follower mediante el script `lerobot.record`.
- Evaluación reproducible con datasets de evaluación prefijados con `eval_`.
- Entrenamiento desde cero con el script `lerobot.scripts.train` y publicación directa en el Hub.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo puede ejecutar tareas de pick-and-place aprendidas de 50 episodios de teleoperación, aprovechando la predicción por chunks para reducir la acumulación de error en secuencias largas.
- Prototipado rápido de políticas con LeRobot: un equipo puede clonar el repositorio, apuntar `--policy.path` al checkpoint y evaluar el comportamiento en un SO-100 en minutos, lo que acelera la iteración sobre nuevos datasets.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, cambios en el número de episodios o configuraciones de cámaras.
- Formación y docencia en robótica: el flujo completo (dataset, entrenamiento, evaluación) es un ejemplo didáctico de bajo coste computacional para enseñar políticas visomotoras.
- Automatización de tareas repetitivas en entornos controlados: con un dataset específico de la tarea, la política puede desplegarse en una celda de trabajo para tareas de ensamblaje sencillas.
- Benchmark interno de hardware robótico: permite medir latencia de inferencia y éxito de la política sobre distintas configuraciones de GPU y robots sin depender de modelos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 13,1 millones de parámetros y el repositorio de 0,3 GB.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el cuello de botella real es la latencia del robot, no el modelo.
- Cabe holgadamente en GPU de consumo, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot.record`) como vía documentada; al ser un checkpoint safetensors de PyTorch, también puede cargarse con PyTorch estándar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del robot, la frecuencia de control y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onionionZazaza/50episode (ACT) | 13,1 M | no aplica | Imitación robótica | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | variable | no aplica | Imitación robótica | Apache 2.0 | Hugging Face / GitHub |
| Diffusion Policy | no disponible | no aplica | Imitación robótica | no disponible | Repositorios de investigación |
| RT-1 / RT-2 (Google) | no disponible | no aplica | Control robótico | no disponible | No público en su mayoría |

La comparación con modelos de lenguaje no procede: se trata de una política visomotora de 13 millones de parámetros, varias órdenes de magnitud menor que un LLM. Frente a Diffusion Policy, ACT es más ligera y rápida de entrenar, aunque puede ser menos expresiva en distribuciones multimodales complejas.

## Limitaciones y advertencias

- El modelo solo es válido para la tarea y el robot con los que se entrenó; no generaliza a otras morfologías ni a objetos no vistos.
- Con solo 50 episodios, el riesgo de sobreajuste y de fallos ante variaciones de iluminación, posición o textura es alto.
- No se documentan sesgos, pero los datos de teleoperación pueden reflejar sesgos del operador en trayectorias y velocidades.
- No es un modelo de lenguaje: no admite prompts textuales ni razonamiento simbólico.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el dataset de entrenamiento y su procedencia recae en el usuario.
- No se documentan limitaciones de contexto ni de idioma porque no aplican; sí conviene validar el comportamiento en el robot real antes de cualquier despliegue en producción.
- El repositorio tiene pocas descargas (91) y ningún like, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onionionZazaza/50episode
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/onionionZazaza/50episode
