# SamShumChun/lerobot_sayhi_pose_c

## Resumen

lerobot_sayhi_pose_c es una política de imitación (policy) entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que aprende a partir de demostraciones teleoperadas para ejecutar una tarea concreta de manipulación, en este caso una acción de saludo ("SaiHi") sobre un robot de tipo `so_follower`. El autor es SamShumChun y la licencia es Apache 2.0.

El modelo consume observaciones compuestas por el estado del robot (vector de 6 dimensiones) y una imagen de cámara frontal de resolución 720x1280, y produce como salida un vector de acción de 6 dimensiones. Su arquitectura es un transformer que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele mejorar la tasa de éxito en tareas de manipulación. El checkpoint contiene aproximadamente 51,7 millones de parámetros en formato safetensors.

Es relevante como ejemplo práctico de extremo a extremo del flujo de trabajo de LeRobot: grabación de datos, entrenamiento de una policy ACT y despliegue en un robot real mediante la CLI `lerobot-rollout`. Su alcance es muy acotado (una única tarea, un único tipo de robot, 30 episodios de entrenamiento), por lo que debe entenderse como una política de demostración más que como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras | `front` |
| Entrada `observation.state` | STATE, shape `(6,)` |
| Entrada `observation.images.front` | VISUAL, shape `(3, 720, 1280)` |
| Salida `action` | ACTION, shape `(6,)` |
| Version de LeRobot | 0.6.2 |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de una sola acción por paso de tiempo, combinando un backbone transformer con un encoder visual para procesar la imagen de la cámara. El modelo aprende de datos teleoperados: en este caso, el dataset `lerobot_sayhi_dataset_a_20261114_124837`, con 30 episodios, 13.017 fotogramas a 30 FPS y una única tarea etiquetada como "SaiHi". No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de estos recuentos.

La configuración de entrenamiento documentada es: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000, ejecutado con LeRobot 0.6.2. No se indica en la model card si hubo etapas de RLHF, DPO ni ningún otro ajuste posterior al entrenamiento supervisado, ni se documentan innovaciones adicionales más allá de las propias del método ACT (predicción de chunks de acción). Tampoco se especifica la estrategia de aumentación de datos ni el preentrenamiento del encoder visual.

## Capacidades

- Control robótico por imitación para la tarea "SaiHi" sobre un robot `so_follower`.
- Predicción de chunks de acción de 6 dimensiones a partir de estado propioceptivo de 6 dimensiones e imagen frontal.
- Ejecución autónoma en bucle mediante `lerobot-rollout` con estrategia `base`.
- Integración con el ecosistema LeRobot (entrenamiento, evaluación y despliegue).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación de agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la entrada visual de la cámara.

## Casos de uso

- Demostración de saludo robótico: la política reproduce el gesto "SaiHi" sobre un `so_follower` equipado con cámara frontal, útil para validar la cadena completa de LeRobot en un laboratorio o aula.
- Prototipado de pipelines de imitación: sirve como referencia para comprobar el flujo `lerobot-train` → `lerobot-rollout` antes de grabar datos propios para una tarea nueva.
- Docencia y formación: ejemplo reproducible de entrenamiento ACT con un dataset pequeño (30 episodios) y una configuración documentada, adecuado para explicar aprendizaje por imitación.
- Pruebas de integración hardware-software: permite verificar la calibración del robot, la asignación de cámaras y la latencia del bucle de control antes de abordar tareas más complejas.
- Base para fine-tuning: el checkpoint puede reutilizarse como punto de partida y reentrenarse con un dataset propio mediante `lerobot-train --policy.type=act` para una tarea distinta.
- Evaluación comparativa de métodos de imitación: al estar publicada con configuración y dataset abiertos, permite contrastar ACT frente a otras políticas de LeRobot en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de tareas, ensayos y tasa de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros el checkpoint es pequeño y en FP32 ocuparía del orden de 0,2 GB solo en pesos, aunque el consumo real depende del encoder visual y del tamaño de la imagen de entrada (3x720x1280).
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA suficiente para LeRobot debería poder ejecutar la política, pero no se documenta una recomendación concreta.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, aunque no confirmado en la información disponible.
- Opciones de despliegue: CLI de LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, la cámara y el hardware de cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lerobot_sayhi_pose_c (ACT) | 51,7 M | no aplica | Saludo "SaiHi" en `so_follower` | Apache 2.0 | Hugging Face, 64 descargas |
| Otras políticas ACT de LeRobot | no disponible | no aplica | Tareas de manipulación diversas | habitualmente Apache 2.0 | Hub de Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | Manipulación por imitación | habitualmente Apache 2.0 | Hub de Hugging Face |
| Políticas VLA (p. ej. familias abiertas tipo RT/OpenVLA) | no disponible en esta ficha | no aplica | Manipulación generalista | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Alcance muy restringido: entrenada para una única tarea ("SaiHi"), un único tipo de robot (`so_follower`) y una única cámara frontal; no generaliza a otras tareas ni configuraciones sin reentrenamiento.
- Dataset pequeño: 30 episodios y 13.017 fotogramas, lo que limita la robustez frente a variaciones de posición, iluminación o distractores.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que se desconoce su fiabilidad en producción.
- Riesgo de sobreajuste a las condiciones de grabación (posición de cámara, fondo, iluminación) y de degradación si el entorno cambia.
- Dependencia de la coincidencia exacta de los nombres de cámara con las claves de observación del entrenamiento (`observation.images.front`); un desajuste impide la ejecución.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tareas de NLP.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias (LeRobot) y del dataset asociado antes de redistribuir.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es de ejecución física incorrecta, con las consiguientes precauciones de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
