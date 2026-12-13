# SamShumChun/lerobot_sayhi_pose_c_smolvla

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y un comando de tarea en lenguaje natural. La ficha que nos ocupa, `SamShumChun/lerobot_sayhi_pose_c_smolvla`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de 16 episodios que ejecuta la tarea "sayhi" con un robot de tipo `so_follower`. Con 450 millones de parámetros, es lo bastante pequeño para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios con presupuesto limitado.

Este checkpoint concreto es un ejemplo de política de imitación entrenada con muy pocos pasos (20 pasos de entrenamiento, batch de 8), lo que sugiere un fine-tuning ligero sobre el modelo base más que un entrenamiento desde cero. Resulta relevante como muestra práctica del flujo de trabajo de LeRobot: grabar un dataset, ajustar una política VLA y desplegarla en un robot real con `lerobot-rollout`. No obstante, la ausencia de resultados de evaluación publicados limita seriamente cualquier afirmación sobre su fiabilidad en producción.

La información disponible sobre este checkpoint es escasa y proviene casi exclusivamente de su model card y de los metadatos de Hugging Face; no hay documentación adicional, paper propio ni benchmarks publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en SmolVLA; detalles internos no disponibles |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `front` (la model card declara tres entradas visuales de 256x256) |
| Entrada de estado | `observation.state`, shape `(6,)` |
| Salida de acción | `action`, shape `(6,)` |
| Tamaño del repositorio | 1,8 GB |
| Librería | lerobot |
| Modelo base | `lerobot/smolvla_base` |

## Arquitectura y entrenamiento

SmolVLA se presenta en el paper asociado (arXiv 2506.01844) como un modelo VLA compacto y eficiente que logra rendimiento competitivo con costes computacionales reducidos, apto para hardware de consumo. La arquitectura concreta (composición de codificador visual, modelo de lenguaje y cabeza de acciones) no se detalla en la información proporcionada. El checkpoint consume tres imágenes de 256x256 píxeles y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones, lo que encaja con una política de imitación que mapea observaciones multimodales a comandos motores de bajo nivel.

El entrenamiento de este checkpoint se realizó mediante fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `SamShumChun/lerobot_sayhi_dataset_a_20261114_124837`, compuesto por 16 episodios y 6973 fotogramas a 30 FPS para la tarea "sayhi". La configuración reportada es: 20 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.7.2. No se especifica el número de tokens de entrenamiento, la composición del dataset más allá de la tarea, ni si se aplicaron técnicas de RLHF o DPO. El volumen de entrenamiento es extremadamente reducido, lo que es coherente con un ajuste rápido sobre una política preentrenada.

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Condicionamiento por tarea en lenguaje natural: acepta un comando textual (`--task="sayhi"`) que guía la política.
- Procesamiento visual multimodal: consume tres flujos de imagen de 256x256 píxeles.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- Ejecución en hardware de consumo: el tamaño de 450 M de parámetros y la afirmación del paper sobre despliegue en hardware asequible lo permiten.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Demostración educativa de imitación robótica: grabar un dataset pequeño (16 episodios) y ajustar una política VLA para mostrar el ciclo completo de LeRobot en talleres o cursos, gracias a la baja exigencia de cómputo del fine-tuning.
- Prototipado rápido de gestos sociales: la tarea "sayhi" sirve como banco de pruebas para validar que un robot de bajo coste puede ejecutar gestos de saludo condicionados por lenguaje.
- Validación de pipelines de datos: usar este checkpoint para comprobar que el formato de observaciones (estado de 6 dimensiones y tres cámaras de 256x256) y las claves de cámara coinciden antes de entrenar políticas más complejas.
- Investigación en políticas compactas: comparar el rendimiento de SmolVLA fine-tuneado frente a políticas más grandes en una tarea sencilla, con el fin de estudiar el equilibrio entre tamaño y capacidad.
- Pruebas de despliegue en robot real: ejecutar `lerobot-rollout` durante 60 segundos para verificar la latencia y la estabilidad del bucle de control a 30 FPS en un `so_follower`.
- Base para fine-tuning posterior: partir de este checkpoint como inicialización para tareas relacionadas con gestos, reduciendo el número de pasos necesarios frente a entrenar desde el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito por tarea vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en precisión completa (fp32) el peso ronda 1,8 GB, y en fp16 aproximadamente 0,9 GB, a lo que hay que sumar el coste de los tres flujos de imagen de 256x256 y del codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, aunque no hay confirmación oficial.
- Cabida en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido número de parámetros; el paper del modelo base afirma despliegue en hardware de consumo.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y `lerobot-train` para reentrenamiento; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no son el marco habitual para políticas VLA de robótica.
- Latencia y throughput: no disponibles. El dataset se grabó a 30 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se confirma el rendimiento real en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SamShumChun/lerobot_sayhi_pose_c_smolvla` | 450 M | no disponible | Control robótico (tarea "sayhi") | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible en la información | no disponible | VLA base para fine-tuning | no disponible | Hugging Face |
| Políticas VLA de mayor tamaño (p. ej. familias tipo OpenVLA) | no disponible en la información | no disponible | Control robótico general | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad del checkpoint y su modelo base.

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card no reporta tasas de éxito ni pruebas en robot real, por lo que se desconoce su fiabilidad.
- Entrenamiento muy limitado: 20 pasos con batch 8 y solo 16 episodios; es probable que la política esté poco ajustada y generalice mal fuera de las condiciones del dataset.
- Tarea única y específica: la política está entrenada solo para "sayhi"; no es un modelo generalista ni reutilizable directamente en otras tareas.
- Dependencia del hardware: requiere un robot `so_follower`, las cámaras con las claves de observación exactas y la calibración correspondiente; cualquier cambio de configuración puede degradar el comportamiento.
- Idiomas: no se declaran idiomas soportados; el condicionamiento por lenguaje se limita al comando de tarea usado en el entrenamiento.
- Riesgo de alucinación y sesgos: no hay información específica; en políticas de imitación el riesgo se traduce en acciones erráticas o inseguras ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene verificar la licencia del modelo base y del paper asociado antes de un despliegue comercial.
- Fecha de creación futura en los metadatos (2026): conviene tratar las marcas temporales con cautela y verificar la procedencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
