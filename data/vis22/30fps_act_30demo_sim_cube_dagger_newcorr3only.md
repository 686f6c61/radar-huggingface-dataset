# vis22/30fps_act_30demo_sim_cube_dagger_newcorr3only

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos de acciones en lugar de pasos individuales. El modelo ha sido entrenado con la librería LeRobot de Hugging Face y está diseñado para controlar un robot de tipo `piper_mujoco` en un entorno simulado, ejecutando la tarea "pick the cube and place it in the bin" (coger el cubo y depositarlo en la papelera).

El modelo consume observaciones multimodales (estado del robot de 7 dimensiones y dos flujos de imagen de 480x640 píxeles procedentes de una cámara global y otra en el gripper) y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros, es un modelo compacto orientado a control robótico en tiempo real a 30 FPS, no a generación de lenguaje.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental con cero descargas y cero likes, entrenado sobre un dataset de 50 episodios y 20.476 fotogramas generado mediante DAgger. No es un modelo de propósito general ni un LLM, sino un artefacto de investigación reproducible dentro del ecosistema LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | piper_mujoco |
| Camaras | cam_global, cam_gripper (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (7,) |
| Salida de accion | action, shape (7,) |
| Frecuencia de entrenamiento | 30 FPS |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de imitación propuesto en el paper arXiv:2304.13705 que emplea un transformer para predecir secuencias cortas de acciones (action chunks) en lugar de una única acción por paso de tiempo. La arquitectura combina un backbone visual que procesa las dos cámaras (global y gripper) con un decoder que genera el chunk de acciones condicionado por el estado del robot y las representaciones visuales. Esta formulación reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad del control.

El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset asociado (`vis22/dagger_newcorr3only_30fps_30demo_sim_cube_act`) contiene 50 episodios y 20.476 fotogramas a 30 FPS, recogidos mediante teleoperación y aumentados con DAgger (Dataset Aggregation), una técnica de aprendizaje por imitación interactivo en la que un experto corrige las trayectorias del modelo para reducir el desplazamiento de distribución. No se documenta el uso de RLHF ni de DPO, algo esperable en un modelo de control motor.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea específica "pick the cube and place it in the bin" sobre un robot `piper_mujoco` en simulación.
- Percepción visual multimodal: procesa simultáneamente una vista global de la escena y una vista del gripper a resolución 480x640.
- Predicción de chunks de acciones: genera secuencias de acciones de 7 dimensiones en lugar de pasos aislados, lo que aporta suavidad y robustez al control.
- Aprendizaje por imitación con correcciones DAgger: el dataset incorpora correcciones humanas sobre las trayectorias del modelo.
- Ejecución a 30 FPS: el modelo está calibrado para operar a la misma frecuencia que los datos de entrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para estudiar el efecto de DAgger en políticas ACT, comparando checkpoints entrenados con y sin correcciones.
- Replicación de experimentos en simulación: el robot `piper_mujoco` permite ejecutar la política en un entorno simulado sin necesidad de hardware físico, útil para validar pipelines de LeRobot.
- Benchmark de políticas de manipulación: puede emplearse como línea base en tareas de pick-and-place con dos cámaras, midiendo tasas de éxito frente a variantes del mismo método.
- Docencia y formación: ejemplo didáctico completo de un flujo LeRobot desde la grabación del dataset hasta el despliegue con `lerobot-rollout`.
- Pruebas de infraestructura de inferencia robótica: con 51,67 M de parámetros y 0,2 GB de pesos, es adecuado para validar latencias en GPUs de consumo y en sistemas embebidos.
- Generación de datos sintéticos de manipulación: la política puede utilizarse para producir trayectorias en simulación que alimenten otros entrenamientos o análisis de estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de éxito por tarea está vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (51,67 M de parámetros en fp32 ocupan aproximadamente 207 MB, y el repositorio completo pesa 0,2 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento se recomienda una RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: el modelo está entrenado a 30 FPS, por lo que el objetivo de inferencia es de aproximadamente 33 ms por paso; no se publican mediciones reales de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger_newcorr3only (este) | 51,67 M | no aplica | Pick-and-place en piper_mujoco | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación genérica | Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación visomotora | según checkpoint | Hugging Face |
| Políticas VQ-BeT | no disponible | no aplica | Manipulación visomotora | según checkpoint | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ha sido entrenado para "pick the cube and place it in the bin" y no generaliza a otras tareas sin reentrenamiento.
- Entorno simulado: el robot es `piper_mujoco`, por lo que el rendimiento en hardware real no está validado.
- Sin evaluación publicada: no hay tasas de éxito ni métricas de robustez, lo que impide estimar su fiabilidad en producción.
- Dataset pequeño: 50 episodios y 20.476 fotogramas son una base limitada; el riesgo de sobreajuste y de baja generalización ante cambios de iluminación, posición de objetos o distractores es alto.
- Dependencia de las cámaras: los nombres y la configuración de las cámaras (`cam_global`, `cam_gripper`) deben coincidir exactamente con los del entrenamiento; cualquier cambio invalida la política.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de entrenamiento.
- Sesgos: no documentados; en robótica los sesgos provienen de la distribución del dataset y de las condiciones de recogida, no evaluadas aquí.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger_newcorr3only
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/dagger_newcorr3only_30fps_30demo_sim_cube_act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/dagger_newcorr3only_30fps_30demo_sim_cube_act
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
