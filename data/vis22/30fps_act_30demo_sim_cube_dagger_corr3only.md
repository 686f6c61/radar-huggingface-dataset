# vis22/30fps_act_30demo_sim_cube_dagger_corr3only

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para una tarea robótica concreta: coger un cubo y depositarlo en un contenedor. Lo desarrolla el usuario vis22 y se publica como un checkpoint de robótica (`pipeline_tag: robotics`), no como un modelo de lenguaje: el artefacto es una política visuomotora que mapea observaciones (estado articular de 7 dimensiones y dos cámaras RGB de 480x640) a acciones de 7 dimensiones. El modelo tiene 51.670.663 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de un flujo completo de aprendizaje por imitación con LeRobot 0.6.1, incluyendo una fase de DAgger (el dataset se llama `dagger_corr3only_30fps_30demo_sim_cube_act`), sobre un robot simulado `piper_mujoco`. No es un modelo generalista ni multilingüe: es un controlador especializado para una única tarea entrenado con 60 episodios y 27.133 fotogramas a 30 FPS.

Conviene subrayar que el autor no ha publicado resultados de evaluación en la model card, de modo que el rendimiento real de la política no está verificado documentalmente. Cualquier uso en producción requeriría una validación propia sobre el robot objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suaviza la ejecución. La política consume `observation.state` (7 valores), `observation.images.cam_global` (3x480x640) y `observation.images.cam_gripper` (3x480x640), y produce `action` (7 valores). El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, batch de 8, optimizador AdamW, learning rate 1e-5 y semilla 1000.

El dataset de entrenamiento es `vis22/dagger_corr3only_30fps_30demo_sim_cube_act`, con 60 episodios, 27.133 fotogramas a 30 FPS y la tarea "pick the cube and place it in the bin". El nombre sugiere una recolección mediante DAgger con correcciones, aunque la model card no detalla la composición exacta ni el desglose entre demostraciones humanas y correcciones. No se documenta el uso de RLHF, DPO ni otras técnicas de refinamiento posteriores.

## Capacidades

- Control visuomotor para una tarea de manipulación concreta: coger un cubo y colocarlo en un contenedor.
- Predicción de chunks de acción de 7 dimensiones a partir de estado articular y dos vistas de cámara.
- Fusión de información visual global y de pinza mediante dos entradas de imagen independientes.
- Ejecución en bucle cerrado a 30 FPS sobre el robot `piper_mujoco`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entradas de audio.

## Casos de uso

- Reproducción de un pipeline de imitación con LeRobot: sirve como referencia para validar la instalación, el formato de dataset y el comando `lerobot-train` antes de abordar tareas propias.
- Investigación en aprendizaje por imitación con DAgger: el checkpoint permite comparar el efecto de las correcciones frente a políticas entrenadas solo con demostraciones.
- Evaluación de robustez visuomotora en simulación: útil para medir sensibilidad a cambios de iluminación, posición del cubo o distracciones en `piper_mujoco`.
- Docencia y formación en robótica: ejemplo autocontenido (0,2 GB) para explicar action chunking, observaciones multimodales y políticas de imitación.
- Punto de partida para fine-tuning: se puede reentrenar con un dataset propio de la misma tarea y robot para adaptar la política a una celda real.
- Pruebas de integración de hardware: el comando `lerobot-rollout` documentado permite verificar cámaras, puerto del robot y calibración con una política funcional.
- Benchmark interno de latencia y throughput: al ser pequeño (51,7 M de parámetros), permite medir el coste de inferencia de ACT en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño (51,7 M de parámetros, repo de 0,2 GB) es esperable que quepa holgadamente en GPUs de consumo, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible. El comando de entrenamiento documentado usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, pero sin confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política opera a 30 FPS en el dataset, pero no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger_corr3only | 51,7 M | ACT | pick cube (sim) | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | ACT | tareas diversas | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy en LeRobot | no disponible | Diffusion Policy | manipulación | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenada para una única tarea ("pick the cube and place it in the bin") y un único robot (`piper_mujoco`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: el autor no aporta tasas de éxito ni número de ensayos, por lo que el rendimiento real es desconocido.
- Dependencia del entorno: cambios en cámaras, iluminación, posiciones de objetos o en el robot pueden degradar la política.
- Dataset limitado: 60 episodios y 27.133 fotogramas; la cobertura de estados es reducida y puede provocar fallos fuera de la distribución observada.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes; la etiqueta `task` del comando de ejecución es solo una cadena de identificación.
- Riesgo de sobreajuste a la simulación: al entrenarse en `piper_mujoco`, el traslado a un robot físico requiere validación y probablemente ajuste fino.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y citar el método y LeRobot.
- Sin datos de sesgos: no aplica el análisis de sesgos de modelos de lenguaje, pero sí existe riesgo de comportamiento inseguro en manipulación física si se despliega sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger_corr3only
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/dagger_corr3only_30fps_30demo_sim_cube_act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/dagger_corr3only_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
