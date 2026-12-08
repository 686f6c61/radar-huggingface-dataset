# vis22/30fps_act_30demo_sim_cube_dagger2_low

## Resumen

Este repositorio contiene una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705 y distribuida a través de la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visuomotor que, a partir de dos cámaras (una global y otra en la pinza) y del estado articular del robot, predice directamente comandos de acción para una tarea concreta de manipulación. El autor es el usuario vis22 y el modelo se publicó en diciembre de 2026.

La tarea aprendida es "pick the cube and place it in the bin" sobre un robot simulado de tipo `piper_mujoco`. El entrenamiento se hizo con 87 episodios y 27.536 fotogramas a 30 FPS, procedentes del dataset `vis22/daggeract2_low_30fps_30demo_sim_cube_act`, con 20.000 pasos de entrenamiento, batch de 8 y AdamW a una tasa de aprendizaje de 1e-05. El nombre del repositorio sugiere un flujo de entrenamiento con DAgger sobre demostraciones simuladas.

El modelo tiene 51.670.663 parámetros en formato safetensors y ocupa 0,2 GB, por lo que es muy ligero y cabe en cualquier GPU consumer. Su relevancia es la de un artefacto de referencia para reproducir un pipeline completo de imitation learning con LeRobot: grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout` y evaluación. No se han publicado resultados de evaluación ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `piper_mujoco` |
| Cámaras de entrada | `cam_global`, `cam_gripper` (3, 480, 640) |
| Entrada de estado | `observation.state` (7,) |
| Salida de acción | `action` (7,) |
| Frecuencia de control | 30 FPS |
| Tarea | "pick the cube and place it in the bin" |
| Librería | lerobot 0.6.1 |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de imitation learning que predice chunks de acciones (varias acciones futuras de una vez) en lugar de un único paso, lo que reduce el error de compounding y mejora la estabilidad del control. La arquitectura combina un encoder de imágenes (las dos cámaras a 480x640) con un transformer que fusiona las representaciones visuales con el estado articular de 7 dimensiones y genera una secuencia de acciones de 7 dimensiones. Es un modelo condicionado por la tarea, no un modelo generativo de propósito general.

El entrenamiento se realizó con 20.000 pasos, batch de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000, usando LeRobot 0.6.1. El dataset contiene 87 episodios y 27.536 fotogramas a 30 FPS, con una única tarea. El nombre del repositorio indica un flujo con DAgger (dagger2) sobre demostraciones simuladas, aunque la model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en este contexto). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visuomotor de manipulación: predice acciones de 7 dimensiones a partir de dos imágenes y del estado articular.
- Ejecución de una tarea concreta de pick-and-place sobre un cubo en simulación.
- Predicción de chunks de acción, lo que aporta suavidad y robustez frente a ruido en las observaciones.
- Integración nativa con LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Reproducción de un pipeline de imitation learning: sirve como referencia para validar la instalación de LeRobot, la grabación de datos y el entrenamiento ACT de principio a fin.
- Prototipado de pick-and-place en simulación: el modelo ejecuta la tarea "pick the cube and place it in the bin" sobre `piper_mujoco`, útil para comparar configuraciones de cámaras y tasas de control.
- Base para fine-tuning con datos propios: al ser ligero (51,7 M de parámetros) y con licencia Apache 2.0, se puede reentrenar con un dataset propio de otra tarea de manipulación.
- Evaluación de robustez ante cambios de iluminación o posición de objetos: permite medir la degradación de la política en condiciones distintas a las del entrenamiento.
- Docencia y formación en robótica: ejemplo completo y de bajo coste computacional para explicar ACT, DAgger y el ciclo de datos en robótica.
- Despliegue en hardware de bajo presupuesto: al ocupar 0,2 GB, se puede ejecutar en una GPU consumer o incluso en CPU para pruebas de latencia.
- Generación de datos sintéticos adicionales: combinado con el simulador, puede usarse para aumentar el dataset antes de un reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento (51,7 M de parámetros y 0,2 GB de pesos); con overhead de activaciones y cámaras, un entorno típico requiere menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo reciente; también es viable en CPU para pruebas.
- Opciones de despliegue: `lerobot-rollout` (recomendado por el autor), e integración con el stack de LeRobot; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen del robot, de las cámaras y de la frecuencia de control de 30 FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger2_low | 51,7 M | no aplica | Pick-and-place simulado (piper_mujoco) | apache-2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación diversa | apache-2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación diversa | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta la tarea "pick the cube and place it in the bin" sobre el robot `piper_mujoco`; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas de robustez, por lo que no se puede garantizar su fiabilidad en producción.
- Dependencia de la simulación: entrenado con datos simulados; el gap sim-to-real puede degradar el rendimiento en hardware físico.
- Sensible a la configuración de cámaras: los nombres y resoluciones (`cam_global`, `cam_gripper`, 480x640) deben coincidir exactamente con los del entrenamiento.
- Sesgos conocidos: no documentados; al ser un modelo de control, los sesgos se manifiestan como fallos ante posiciones, iluminación o distractores no vistos.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar la licencia del dataset asociado.
- Sin soporte multilingüe ni de texto: no debe emplearse como modelo de lenguaje ni como agente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger2_low
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/daggeract2_low_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/daggeract2_low_30fps_30demo_sim_cube_act
