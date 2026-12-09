# vis22/30fps_act_30demo_sim_cube_dagger3

## Resumen

Este repositorio contiene una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente por Zhao et al. en 2023. El modelo ha sido entrenado y subido al Hub mediante la librería LeRobot de Hugging Face, y está especializado en una única tarea de manipulación simulada: coger un cubo y depositarlo en una papelera. El autor es el usuario `vis22` y el modelo se publica bajo licencia Apache 2.0.

A diferencia de los modelos de lenguaje, no se trata de un transformer generativo de texto, sino de una política visomotora que consume el estado articular del robot (7 dimensiones) y dos imágenes de cámara (global y de pinza, 480x640) para producir un chunk de acciones de 7 dimensiones. El número total de parámetros es de 51.670.663, lo que lo sitúa en el rango de los 50 millones, un tamaño típico de las políticas ACT entrenadas con LeRobot.

El modelo es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con DAgger (el nombre del repositorio sugiere iteraciones de agregación de datos), entrenado sobre 130 episodios y 40.548 frames a 30 FPS en el entorno `piper_mujoco`. Su utilidad práctica es acotada: sirve como referencia para quienes quieran replicar el flujo de entrenamiento de ACT con LeRobot o evaluar políticas sobre el mismo robot simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer codificador-decodificador con CVAE |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; secuencia de observaciones fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varios pasos futuros de una vez) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un transformer con un componente de autoencoder condicional variacional (CVAE) que modela la variabilidad de las demostraciones humanas, y utiliza una estrategia de atención que fusiona las observaciones visuales de las dos cámaras con el estado propioceptivo del robot.

El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. El dataset contiene 130 episodios y 40.548 frames a 30 FPS sobre la tarea "pick the cube and place it in the bin" en el robot simulado `piper_mujoco`. El nombre del repositorio (`dagger3`) sugiere que se han realizado al menos tres iteraciones de DAgger (Dataset Aggregation), una técnica de aprendizaje interactivo que añade correcciones humanas sobre los estados visitados por la política. No se especifica el número de tokens ni la composición detallada del dataset más allá de los episodios y frames indicados.

## Capacidades

- Control visomotor para manipulación robótica: genera acciones de 7 dimensiones (posición y orientación del efector final más apertura de pinza) a partir de dos imágenes y el estado articular.
- Predicción de chunks de acciones, lo que permite un control más suave y con menor latencia efectiva que políticas paso a paso.
- Fusión multimodal de dos cámaras (`cam_global` y `cam_gripper`) con el estado del robot.
- Ejecución de una tarea concreta de pick-and-place sobre cubo en simulador MuJoCo.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Replicación de pipelines de aprendizaje por imitación: sirve como checkpoint de referencia para validar que una instalación de LeRobot y un entorno `piper_mujoco` funcionan correctamente antes de entrenar políticas propias.
- Evaluación de técnicas DAgger: al haberse entrenado con iteraciones de agregación de datos, permite comparar el rendimiento frente a políticas ACT entrenadas solo con demostraciones base.
- Docencia y formación en robótica: útil como ejemplo mínimo (51 M de parámetros, 0,2 GB) para explicar el flujo completo de grabación de datos, entrenamiento y despliegue con LeRobot.
- Benchmarking de infraestructura de simulación: permite medir latencia de inferencia y throughput de políticas ACT en distintas GPUs dentro de MuJoCo.
- Punto de partida para fine-tuning: puede adaptarse a variaciones de la misma tarea (nuevas posiciones del cubo, iluminación distinta) con un dataset adicional pequeño.
- Validación de integración hardware-software: el comando `lerobot-rollout` documentado permite probar la cadena completa robot-cámaras-política en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros, ~207 MB de pesos) más el overhead de las dos cámaras a 480x640; en la práctica, menos de 2 GB incluyendo buffers.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe holgadamente en GPU de consumo, incluidas las integradas de gama media con soporte CUDA.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y del bucle de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger3 | 51,7 M | no aplica | Pick-and-place en `piper_mujoco` | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | ~50 M (típico) | no aplica | Manipulación variable según dataset | Apache 2.0 | Hugging Face |
| Diffusion Policy (Chi et al., 2023) | variable según configuración | no aplica | Manipulación con acciones por difusión | no disponible | Repositorios de investigación |

La comparación con modelos de lenguaje no procede por diferencia de dominio. Frente a otras políticas ACT de LeRobot, este checkpoint se distingue por su entrenamiento específico con DAgger sobre 130 episodios y una tarea concreta en simulador. Diffusion Policy es una alternativa metodológica con enfoque generativo por difusión, pero no se dispone de datos comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea ("pick the cube and place it in the bin") en el robot simulado `piper_mujoco`; no generaliza a otras tareas ni a robots reales sin reentrenamiento.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Dependencia estricta de la configuración de cámaras: los nombres `cam_global` y `cam_gripper` y sus resoluciones (480x640) deben coincidir exactamente con los usados en entrenamiento.
- Riesgo de sobreajuste al entorno simulado: cambios de iluminación, texturas o posiciones de objetos pueden degradar el rendimiento.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto.
- Aunque la licencia Apache 2.0 permite uso comercial, la aplicabilidad comercial es muy limitada por la especificidad de la tarea y el entorno simulado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero sí puede heredar sesgos de las demostraciones humanas (posiciones preferidas, velocidad de ejecución).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger3
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/daggeract3_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/daggeract3_30fps_30demo_sim_cube_act
