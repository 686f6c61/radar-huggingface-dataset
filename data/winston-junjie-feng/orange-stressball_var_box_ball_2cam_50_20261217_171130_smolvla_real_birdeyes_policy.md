# winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_real_birdeyes_policy

## Resumen

Esta ficha describe `orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_real_birdeyes_policy`, una política de vision-language-action (VLA) derivada de SmolVLA y afinada por el usuario winston-junjie-feng mediante LeRobot. El modelo resuelve una tarea robótica concreta de manipulación: colocar una pelota antiestrés naranja dentro de una caja, a partir de observaciones de estado articular y tres cámaras. Es relevante porque demuestra el flujo completo de imitación en robótica con hardware de consumo: grabar un dataset pequeño, afinar un VLA compacto y desplegarlo en un brazo `so_follower`.

SmolVLA es un modelo VLA compacto y eficiente, con unos 450 millones de parámetros en el checkpoint publicado, pensado para ejecutarse en GPUs de gama consumer. El modelo base es `lerobot/smolvla_base` y esta versión se ha especializado con 50 episodios (36.742 fotogramas a 30 FPS) de una única tarea. La licencia es Apache 2.0.

El contexto de uso es muy acotado: no es un modelo de propósito general, sino una política de control entrenada para una tarea, un robot y una configuración de cámaras específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, un VLA compacto que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para producir comandos motores a partir de observaciones multimodales. Consume `observation.state` con forma `(6,)` y tres entradas visuales de `(3, 256, 256)` (`camera1`, `camera2`, `camera3`), y emite una acción de forma `(6,)`. El robot objetivo es `so_follower` y las cámaras declaradas en la model card son `claw` y `birdeyes`.

El afinado se realizó con LeRobot 0.7.0 sobre el dataset `winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130`: 50 episodios, 36.742 fotogramas a 30 FPS, con la instrucción "place the orange stressball into the box". La configuración de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documentan detalles sobre datos de preentrenamiento del modelo base, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para el brazo `so_follower`.
- Percepción visual multimodal: procesa tres cámaras simultáneas a 256x256 píxeles.
- Condicionamiento por tarea en lenguaje natural: acepta la instrucción "place the orange stressball into the box".
- Política de imitación entrenada para una única tarea y configuración de robot.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Automatización de una celda de manipulación: ejecutar la tarea de recoger la pelota naranja y depositarla en la caja con el brazo `so_follower`, usando las tres cámaras como entrada.
- Banco de pruebas de imitación robótica: servir como referencia para validar pipelines de LeRobot con datasets pequeños (50 episodios) antes de escalar a tareas más complejas.
- Investigación en VLA compactos: evaluar el rendimiento de SmolVLA en hardware de consumo con una tarea reproducible y un dataset público.
- Prototipado de robots de bajo coste: desplegar la política en brazos de tipo `so_follower` para demostraciones educativas o de laboratorio.
- Reentrenamiento y transferencia: usar el checkpoint como punto de partida para afinar variantes de la tarea (posiciones variables de la pelota, distractores) con nuevos datos.
- Validación de infraestructura de inferencia: comprobar latencia y throughput de un VLA de 450 M de parámetros en una GPU consumer antes de integrarlo en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han aportado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros, la inferencia en precisión completa ronda los 2 GB de pesos, más el coste de las tres cámaras de 256x256.
- GPU recomendadas: no especificadas en la información proporcionada. SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU consumer: sí, según la descripción general de SmolVLA; no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA afinado) | 450.046.176 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA de la familia LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("place the orange stressball into the box") y un único robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Requiere que los nombres e índices de cámara coincidan con las claves de observación usadas en el entrenamiento (`camera1`, `camera2`, `camera3`).
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en el mundo real.
- Dataset pequeño (50 episodios, 36.742 fotogramas): riesgo de sobreajuste a posiciones, iluminación y condiciones del entorno de grabación.
- Riesgo de fallo ante cambios de objeto, distractores o variaciones de la escena no presentes en los datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `lerobot/smolvla_base`.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de la tarea entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_real_birdeyes_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
