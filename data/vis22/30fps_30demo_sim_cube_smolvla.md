# vis22/30fps_30demo_sim_cube_smolvla

## Resumen

Este repositorio contiene una política de control robótico denominada `30fps_30demo_sim_cube_smolvla`, publicada por el usuario `vis22` en Hugging Face. No es un modelo de lenguaje de propósito general, sino un ajuste fino (fine-tuning) del modelo vision-language-action (VLA) SmolVLA, desarrollado originalmente por Hugging Face dentro del ecosistema LeRobot. Su función es traducir observaciones multimodales (estado de las articulaciones e imágenes de cámaras) en comandos de acción de 7 dimensiones para un brazo robótico, resolviendo una tarea concreta de manipulación: coger un cubo y depositarlo en una papelera.

El modelo hereda la arquitectura compacta de SmolVLA, presentada en el artículo arXiv:2506.01844, que busca ofrecer rendimiento competitivo en tareas de manipulación con un coste computacional reducido, hasta el punto de poder desplegarse en hardware de consumo. Con aproximadamente 450 millones de parámetros (450.046.176 según los pesos en safetensors) y un tamaño de repositorio de 0,9 GB, se sitúa en un rango de tamaño manejable para inferencia en tiempo real sobre GPU de gama media.

La relevancia de esta ficha es doble: por un lado, ilustra el flujo de trabajo de imitación (imitation learning) en LeRobot, desde la grabación de un dataset hasta el entrenamiento y despliegue de una política; por otro, es un ejemplo de ajuste muy específico sobre un único entorno simulado (`piper_mujoco`), lo que condiciona fuertemente su aplicabilidad fuera de ese contexto. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; transformer multimodal con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica como modelo de lenguaje; tarea de instrucción única en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto que combina percepción visual y comprensión de instrucciones lingüísticas para generar acciones motoras. El modelo consume tres entradas de imagen de 3×256×256 píxeles, un vector de estado de 6 dimensiones y una instrucción de tarea en lenguaje natural, y produce un vector de acción de 7 dimensiones. La arquitectura sigue el paradigma de los VLA modernos, con un codificador visual preentrenado y un cabezal de acciones, optimizado para reducir el coste computacional frente a alternativas de mayor tamaño.

El ajuste fino se realizó sobre el checkpoint base `lerobot/smolvla_base` mediante el flujo de entrenamiento de LeRobot (versión 0.6.1), con 100.000 pasos, batch de 8, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset de entrenamiento, `vis22/30fps_30demo_sim_cube`, contiene 30 episodios y 17.832 fotogramas a 30 FPS, correspondientes a la tarea "pick the cube and place it in the bin" en un robot simulado de tipo `piper_mujoco` con dos cámaras (`cam_global` y `cam_gripper`). No se documenta el uso de RLHF ni DPO, algo esperable en aprendizaje por imitación supervisada.

## Capacidades

- Generación de acciones de control robótico de 7 dimensiones a partir de observaciones multimodales (estado + imágenes).
- Percepción visual mediante dos cámaras (global y de pinza), con resolución de entrada de 3×256×256 píxeles.
- Comprensión de una instrucción de tarea en lenguaje natural ("pick the cube and place it in the bin").
- Ejecución de políticas de imitación en bucle cerrado sobre el robot `piper_mujoco`.
- Despliegue en hardware de consumo gracias a su tamaño compacto (450 M de parámetros).
- No dispone de tool calling ni de razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingües no disponibles; la instrucción de tarea está en inglés.
- No incluye modo de pensamiento, visión general, audio ni otras capacidades especiales más allá de la percepción visual para control.

## Casos de uso

- Manipulación pick-and-place en simulación: el modelo ejecuta la tarea de coger un cubo y depositarlo en una papelera sobre el entorno `piper_mujoco`, sirviendo como referencia para validar pipelines de imitación en LeRobot.
- Prototipado de políticas VLA en investigación: investigadores pueden partir de este checkpoint para estudiar el efecto del número de demostraciones (30 episodios) y de la tasa de fotogramas (30 FPS) en el éxito de la tarea.
- Evaluación de infraestructura de entrenamiento: al documentarse pasos, batch, optimizador y tasa de aprendizaje, resulta útil para reproducir y comparar configuraciones de entrenamiento en LeRobot 0.6.1.
- Base para ajuste fino con nuevos datasets: el modelo puede reentrenarse con `lerobot-train` sobre otros datasets de manipulación, usando `lerobot/smolvla_base` como punto de partida.
- Docencia y demostraciones de aprendizaje por imitación: el comando `lerobot-rollout` permite ejecutar la política en un robot real o simulado y observar su comportamiento en tiempo real.
- Integración en pipelines de robótica simulada: puede conectarse a entornos MuJoCo para pruebas de estrés de control antes de trasladar la política a hardware físico.
- Referencia para despliegue en hardware de consumo: su tamaño de 0,9 GB y 450 M de parámetros permiten ejecutarlo en GPU de gama media para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet". No se dispone de tasas de éxito, número de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en precisión FP32 el peso ronda 1,8 GB, y en FP16 aproximadamente 0,9 GB, aunque no se documentan cuantizaciones específicas.
- GPU recomendadas: no disponibles en la documentación; por tamaño, una GPU consumer con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en FP16.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y el enfoque de SmolVLA en hardware de consumo, aunque no se confirma en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para entrenamiento); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset está grabado a 30 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se aportan medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_30demo_sim_cube_smolvla | 450 M | 3 imágenes 256×256 + estado 6D | Pick-and-place en `piper_mujoco` | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | multimodal VLA | Base preentrenada para ajuste fino | no disponible en la información | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | variables según política | Manipulación por imitación | no disponible | Hugging Face / LeRobot |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea y un entorno concretos ("pick the cube and place it in the bin" en `piper_mujoco`); no generaliza a otras tareas ni robots sin reentrenamiento.
- El dataset es muy reducido (30 episodios, 17.832 fotogramas), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de posición, iluminación o distractores.
- No se han publicado evaluaciones de éxito; se desconoce su fiabilidad real en el robot objetivo.
- Las cámaras de entrada deben coincidir con las claves de observación del entrenamiento (`cam_global`, `cam_gripper`); un desajuste en nombres o índices provoca fallos de ejecución.
- La instrucción de tarea está en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí de acciones erróneas o inseguras en el control físico del robot.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y la especificidad del entorno desaconsejan su uso en producción sin validación adicional.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_30demo_sim_cube_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/30fps_30demo_sim_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/30fps_30demo_sim_cube
