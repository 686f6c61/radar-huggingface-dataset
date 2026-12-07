# vis22/30fps_act_30demo_sim_cube_dagger2_base

## Resumen

El modelo `vis22/30fps_act_30demo_sim_cube_dagger2_base` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face por el usuario vis22 y entrenada con la librería LeRobot de Hugging Face. ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele lograr tasas de éxito altas en tareas de manipulación a partir de datos de teleoperación.

La política está especializada en una única tarea: "pick the cube and place it in the bin" (coger el cubo y colocarlo en el contenedor), sobre un robot simulado de tipo `piper_mujoco` con dos cámaras (`cam_global` y `cam_gripper`). Consume un vector de estado de 7 dimensiones y dos imágenes RGB de 480x640, y produce una acción de 7 dimensiones. El entrenamiento se realizó sobre el dataset `vis22/daggeract2_30fps_30demo_sim_cube_act`, con 100 episodios y 31.366 fotogramas a 30 FPS.

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace muy ligero y apto para inferencia en tiempo real en hardware modesto. Es relevante como ejemplo reproducible de entrenamiento de políticas ACT con LeRobot en entornos simulados, y por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice secuencias de acciones (chunks) en lugar de acciones individuales. La arquitectura combina un codificador visual (para procesar las imágenes de las cámaras `cam_global` y `cam_gripper` a 480x640) con un transformer que modela la secuencia de estados y acciones, y un decodificador que genera el chunk de acciones de 7 dimensiones. Esta formulación reduce el problema de acumulación de errores típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `vis22/daggeract2_30fps_30demo_sim_cube_act`, compuesto por 100 episodios y 31.366 fotogramas a 30 FPS de la tarea "pick the cube and place it in the bin". Se usaron 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. El nombre del repositorio sugiere un proceso de DAgger (Dataset Aggregation) en segunda iteración, aunque la model card no detalla explícitamente la composición del dataset ni si hubo fases de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Control robótico de manipulación: genera acciones de 7 dimensiones (probablemente 6 de articulación más pinza) para el robot `piper_mujoco`.
- Percepción visual multimodal: procesa dos cámaras simultáneamente (`cam_global` y `cam_gripper`) a 480x640.
- Aprendizaje por imitación con action chunking: predice fragmentos de acciones, lo que mejora la estabilidad frente a políticas paso a paso.
- Ejecución en tiempo real: diseñado para inferencia a 30 FPS en el bucle de control del robot.
- Especialización en una tarea concreta: "pick the cube and place it in the bin".
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo ejecuta la tarea de coger un cubo y depositarlo en un contenedor sobre el robot `piper_mujoco` en MuJoCo, sirviendo como base para pipelines de manipulación simulada.
- Generación de datos sintéticos para entrenamiento: al ejecutarse en simulación a 30 FPS, puede producir trayectorias etiquetadas que alimenten posteriores iteraciones de DAgger o entrenamientos de políticas más robustas.
- Evaluación de infraestructura LeRobot: útil como policy de referencia para validar la instalación, el flujo `lerobot-rollout` y la integración con cámaras OpenCV antes de entrenar políticas propias.
- Prototipado rápido de tareas de manipulación: con 51,7 M de parámetros y 0,2 GB, se puede desplegar en estaciones de trabajo con GPU consumer para experimentar con variaciones de la tarea.
- Investigación en aprendizaje por imitación: permite reproducir y comparar el comportamiento de ACT frente a otras políticas (Diffusion Policy, VQ-BeT) en una tarea estandarizada de cubo y contenedor.
- Base para fine-tuning con datos propios: al estar bajo Apache 2.0 y en formato safetensors, se puede reentrenar con `lerobot-train` sobre datasets adicionales del mismo robot y tarea.
- Docencia y demostraciones: su tamaño reducido y su naturaleza simulada lo hacen adecuado para talleres sobre imitación y control robótico sin necesidad de hardware físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (51,7 M de parámetros), y muy por debajo de 0,5 GB en fp16; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA RTX 3060, RTX 4060 o superior es más que suficiente. También funciona en CPU para inferencia a baja frecuencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía principal; el formato safetensors permite cargarlo con PyTorch directamente. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: el modelo está entrenado para operar a 30 FPS (33 ms por paso) en el bucle de control; no se publican mediciones de latencia reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger2_base (este) | 51,7 M | no aplica | Pick-and-place cubo en simulacion | Apache 2.0 | Hugging Face |
| ACT original (paper Zhao et al., 2023) | no disponible | no aplica | Manipulacion general con action chunking | Codigo abierto (repositorio original) | GitHub / paper |
| Diffusion Policy (Chi et al., 2023) | no disponible | no aplica | Manipulacion con politicas de difusion | Codigo abierto | GitHub / paper |
| Otras politicas LeRobot ACT en el Hub | variable (decenas de millones) | no aplica | Tareas diversas | variable (a menudo Apache 2.0) | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible, ya que este modelo no publica tasas de éxito ni métricas de evaluación.

## Limitaciones y advertencias

- Especialización extrema: la política solo está entrenada para la tarea "pick the cube and place it in the bin" en el robot `piper_mujoco`; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Entorno simulado: el modelo se entrenó en simulación (MuJoCo), por lo que el gap sim-to-real puede degradar gravemente su comportamiento en un robot físico.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas de robustez, lo que impide estimar su fiabilidad real.
- Dependencia de las cámaras: requiere exactamente las cámaras `cam_global` y `cam_gripper` con los nombres e índices configurados; cambios de calibración, iluminación o posición afectan al rendimiento.
- Sin capacidades de lenguaje ni agentes: no soporta tool calling, razonamiento multi-paso ni interacción conversacional.
- Sesgos: al derivarse de teleoperación humana, puede heredar sesgos de los demostradores en trayectorias y posiciones preferidas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí puede generar acciones no válidas ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de copyright y no ofrece garantías.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene tratarlo como un experimento preliminar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger2_base
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/daggeract2_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/daggeract2_30fps_30demo_sim_cube_act
