# ravediamond/turbovla_so101_bowls

## Resumen

TurboVLA SO101 Bowls es una política de robótica (vision-language-action, VLA) entrenada con LeRobot para el robot seguidor SO101. La desarrolla el usuario ravediamond y está publicada en Hugging Face con licencia Apache 2.0. Resuelve una tarea de manipulación muy concreta: colocar un cuenco azul dentro de uno rosa y viceversa, a partir de dos cámaras (una frontal superior y otra en la muñeca) y del estado articular de seis dimensiones del robot.

El modelo tiene 209.286.150 parámetros (unos 209 M) y un tamaño de repositorio de 0,8 GB en formato safetensors. Es, por tanto, una política compacta de imitación, no un modelo de lenguaje general: consume observaciones visuales de 480x640 y el estado del robot, y emite un vector de acción de seis dimensiones. Su relevancia es la de un ejemplo reproducible de entrenamiento VLA con LeRobot 0.6.1 sobre un dataset propio de 182 episodios y 69.897 fotogramas a 30 FPS.

La model card no aporta información sobre arquitectura interna, idiomas ni evaluación real en hardware; los enlaces de write-up del autor (shissorobotics.com) apuntan a un análisis crítico del método, incluyendo un artículo titulado "TurboVLA: a policy that ignored its instruction", lo que sugiere limitaciones en el seguimiento de instrucciones que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA entrenada con LeRobot; tipo `turbovla_so101`) |
| Parametros totales | 209.286.150 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las tareas se especifican en inglés: "Put the blue bowl in the pink bowl.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como una política `turbovla_so101` entrenada con LeRobot. Por los artefactos publicados se trata de un modelo de imitación que mapea observaciones multimodales (dos imágenes de 3x480x640 y un vector de estado de 6 dimensiones) a un vector de acción de 6 dimensiones. El nombre y los enlaces de write-up del autor indican que se basa en el método TurboVLA, pero no se especifican en la información disponible ni el backbone visual, ni el encoder de lenguaje, ni el mecanismo de fusión.

El entrenamiento se realizó sobre el dataset `ravediamond/so101_bowls_all`: 182 episodios, 69.897 fotogramas a 30 FPS, con dos tareas ("Put the blue bowl in the pink bowl." y "Put the pink bowl in the blue bowl."). La configuración reportada es de 35.000 pasos, batch size 8, optimizador AdamW, learning rate 5e-05, semilla 1000 y LeRobot 0.6.1. No se indica número de tokens, composición del dataset más allá de los episodios, ni si hubo RLHF/DPO (no aplica en el sentido habitual de un LLM).

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para el robot SO101 a partir de observaciones visuales y propioceptivas.
- Percepción visual dual: procesa simultáneamente cámara frontal superior y cámara de muñeca, ambas a 480x640 y 30 FPS.
- Ejecución de instrucciones de tarea en inglés: acepta el texto de la tarea ("Put the blue bowl in the pink bowl.") como condicionamiento.
- Imitación de políticas: entrenado por imitation learning sobre demostraciones teleoperadas.
- Despliegue con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, código, audio ni modo thinking.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de introducir un cuenco en otro sobre el robot SO101, útil como banco de pruebas de manipulación diestra con dos cámaras.
- Reproducción de experimentos de imitation learning: sirve como referencia para comparar pipelines de entrenamiento con LeRobot 0.6.1 y validar configuraciones (pasos, batch, learning rate).
- Base para fine-tuning en tareas de encajado: al ser una política compacta de 209 M de parámetros, se puede reentrenar con `lerobot-train` sobre nuevos datasets de objetos similares.
- Docencia y formación en robótica: ejemplo completo y de bajo coste computacional para enseñar el flujo grabación-dataset-entrenamiento-despliegue con LeRobot.
- Pruebas de robustez visual: permite evaluar cómo afectan cambios de iluminación, posición de objetos o distracciones a una política entrenada con 182 episodios.
- Integración en pipelines de evaluación de VLA: útil como línea base para comparar políticas VLA en un montaje físico concreto (el rig del autor, documentado en shissorobotics.com).
- Prototipado de control en tiempo real: con 209 M de parámetros y pesos safetensors de 0,8 GB, cabe en GPUs de consumo para inferencia a 30 FPS, lo que facilita iterar en un puesto de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en hardware real, MMLU, HumanEval ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 209 M de parámetros en fp32 los pesos ocupan aproximadamente 0,84 GB, y en fp16 unos 0,42 GB, a lo que hay que sumar el coste de los dos streams de imagen de 480x640.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset y las cámaras operan a 30 FPS, lo que marca un objetivo de ciclo de control de aproximadamente 33 ms, pero no se confirma que el modelo lo alcance.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otras políticas VLA (por ejemplo, ACT, Diffusion Policy o pi0) en las mismas condiciones, ya que no hay benchmarks publicados para este modelo. A modo orientativo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turbovla_so101_bowls | 209 M | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face |
| ACT (LeRobot) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy | no disponible | no disponible | no disponible | MIT (referencia original) | Repositorios públicos |

Los datos de los modelos alternativos no están confirmados en la información proporcionada y deben verificarse antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset se limita a dos tareas y a un montaje concreto de robot y cámaras.
- Riesgo de alucinación: en el sentido de acciones incorrectas o no solicitadas; el artículo del autor "TurboVLA: a policy that ignored its instruction" sugiere que la política puede ignorar la instrucción de tarea, un fallo grave en producción.
- Limitaciones de contexto o idioma: las instrucciones de tarea están en inglés y limitadas a dos frases; no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de LeRobot y de sus dependencias, cuyas licencias deben revisarse por separado.
- Caveat para producción: sin evaluación en hardware real publicada, no se recomienda desplegarlo en entornos críticos sin una validación propia con múltiples repeticiones por tarea.
- Dependencia del montaje: las cámaras deben llamarse exactamente `front_top_camera` y `wrist_camera` y estar calibradas como en el entrenamiento; cualquier cambio de robot, iluminación o posición de objetos puede degradar el rendimiento.
- Tamaño del dataset reducido: 182 episodios y dos tareas limitan la generalización a objetos y escenas nuevas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ravediamond/turbovla_so101_bowls
- Dataset de entrenamiento: https://huggingface.co/datasets/ravediamond/so101_bowls_all
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ravediamond/so101_bowls_all
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Write-up del autor: https://shissorobotics.com/blog/2026/10/08/turbovla-a-policy-that-ignored-its-instruction/
- Análisis paper vs hardware: https://shissorobotics.com/blog/2026/10/23/paper-vs-hardware-turbovla/
- Registro de papers re-testeados: https://shissorobotics.com/papers/
