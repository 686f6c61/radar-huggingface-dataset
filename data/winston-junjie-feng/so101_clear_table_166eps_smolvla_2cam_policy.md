# winston-junjie-feng/so101_clear_table_166eps_smolvla_2cam_policy

## Resumen

`so101_clear_table_166eps_smolvla_2cam_policy` es una política de visión-lenguaje-acción (VLA) basada en SmolVLA y entrenada con LeRobot para el robot manipulador SO-101 (`so_follower`). La desarrolla el usuario de Hugging Face winston-junjie-feng y está pensada para una tarea concreta de manipulación: recoger un objeto que está fuera de una caja y colocarlo dentro.

El modelo se obtiene por ajuste fino (fine-tuning) de otra política SmolVLA del mismo autor y se entrenó sobre el conjunto de datos `so101_clear_table_166eps`, con 166 episodios y 106.731 fotogramas a 30 FPS. Consume el estado articular del robot junto con tres cámaras de 256x256 píxeles y produce un vector de acción de 6 dimensiones.

Su relevancia es práctica: demuestra el flujo completo de imitación con LeRobot sobre hardware de bajo coste, con pesos en safetensors y licencia Apache-2.0, lo que facilita reproducir el entrenamiento y desplegar la política en un robot real. Cuenta con unos 450 millones de parámetros según los metadatos del Hub y un repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), librería LeRobot |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación; ventana de observación de 3 cámaras a 256x256) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (entrada de instrucción textual en inglés para las tareas entrenadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo compacto de visión-lenguaje-acción que combina un codificador visual con un modelo de lenguaje y un decodificador de acciones para predecir comandos de control a partir de observaciones e instrucciones textuales. En esta política concreta, la entrada está formada por `observation.state` (vector de 6 valores), tres vistas de cámara (`observation.images.camera1`, `camera2` y `camera3`, cada una de 3x256x256) y la salida es `action` con forma `(6,)`. Las cámaras declaradas en la model card son `claw` y `birdeyes`, aunque la interfaz de entradas expone tres entradas visuales.

El entrenamiento se realizó con LeRobot 0.7.0 mediante aprendizaje por imitación sobre `so101_clear_table_166eps`: 166 episodios, 106.731 fotogramas a 30 FPS, con las tareas "place the orange stressball into the box" y "put an object that is outside the box into the box". La configuración fue de 20.000 pasos, tamaño de lote 16, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. La model card no documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de acciones de control para el robot SO-101 (`so_follower`) a partir de observaciones visuales y del estado articular.
- Condicionamiento por instrucción textual en inglés para las dos tareas entrenadas.
- Fusión de tres vistas de cámara de 256x256 píxeles con el estado de 6 articulaciones.
- Ejecución autónoma de episodios de manipulación mediante `lerobot-rollout` con estrategia `base`.
- Ajuste fino adicional sobre el mismo modelo base con `lerobot-train`.
- No dispone de capacidades de razonamiento general, código, matemáticas, tool calling ni agentes multi-paso: es una política de control, no un modelo conversacional.
- No hay soporte de visión general ni de audio documentado fuera del pipeline de control robótico.

## Casos de uso

- Recogida automática de objetos en una caja: la política ejecuta la tarea "put an object that is outside the box into the box" sobre el robot SO-101, usando las tres cámaras para localizar el objeto y el estado articular para planificar el movimiento.
- Clasificación y ordenación en línea de producción: sirve como punto de partida para entrenar variantes que coloquen objetos concretos (por ejemplo, la pelota naranja antideslizante) en contenedores designados.
- Investigación en aprendizaje por imitación: el repositorio incluye la configuración completa de entrenamiento (20.000 pasos, AdamW, lr 0,0001), lo que permite reproducir y comparar experimentos con LeRobot 0.7.0.
- Prototipado de bajo coste: con 450 millones de parámetros y pesos de 0,9 GB, puede ejecutarse en GPUs de gama media para validar políticas antes de escalar a modelos mayores.
- Teleoperación asistida y demostraciones: útil como política de respaldo en sesiones de grabación de datos, generando trayectorias coherentes con el dataset de 166 episodios.
- Educación y formación en robótica: el flujo `lerobot-rollout` con `so_follower`, cámaras OpenCV a 640x480 y 30 FPS permite montar un laboratorio de imitación con hardware asequible.
- Benchmarking de políticas VLA compactas: sirve como referencia interna frente a otras políticas SmolVLA entrenadas por el mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación con la plantilla vacía ("No evaluation results") y no reporta tasas de éxito en robot real ni métricas de simulación.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 450 millones de parámetros y pesos en safetensors de 0,9 GB, la inferencia en precisión completa requiere aproximadamente 2 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles; SmolVLA se describe en la model card como desplegable en hardware de consumo.
- GPU de consumo: no se especifica compatibilidad con modelos concretos (RTX 4090, etc.).
- Despliegue: `lerobot-rollout` para ejecución en robot y `lerobot-train` para ajuste fino, ambos de LeRobot 0.7.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La captura de cámaras se configura a 30 FPS y 640x480 en el ejemplo de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_clear_table_166eps_smolvla_2cam_policy | 450.046.176 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_60eps_policy (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| SmolVLA (modelo de referencia del paper 2506.01844) | no disponible | no disponible | no disponible en esta ficha | no disponible | paper y Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está ajustado a un entorno, robot y conjunto de objetos concretos, por lo que su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras si las condiciones visuales difieren de las del entrenamiento.
- Limitaciones de contexto e idioma: la instrucción textual está en inglés y limitada a las dos tareas del dataset; no hay soporte multilingüe documentado.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo depende de SmolVLA y LeRobot, cuyas condiciones deben verificarse por separado.
- Caveats para producción: no hay evaluación en robot real publicada, el repositorio tiene 0 descargas y 0 likes, y la sección de evaluación de la model card está sin completar. La política expone tres entradas visuales aunque la model card declara dos cámaras (`claw`, `birdeyes`), lo que obliga a verificar los nombres de cámara en el despliegue.
- El modelo base es otra política del mismo autor, no un checkpoint oficial de SmolVLA, lo que puede introducir sesgos heredados del ajuste previo.

## Enlaces

- Hugging Face: https://huggingface.co/winston-junjie-feng/so101_clear_table_166eps_smolvla_2cam_policy
- Modelo base: https://huggingface.co/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_60eps_policy
- Dataset: https://huggingface.co/datasets/winston-junjie-feng/so101_clear_table_166eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/so101_clear_table_166eps
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
