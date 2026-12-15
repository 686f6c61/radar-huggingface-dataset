# vis22/30fps_act_30demo_sim_cube_dagger_newcorr5only

## Resumen

Este repositorio contiene una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers), un método publicado en el artículo arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado con la librería LeRobot de Hugging Face sobre un conjunto de datos de teleoperación en simulación (MuJoCo) para la tarea "pick the cube and place it in the bin" con un robot Piper.

La política consume el estado del robot (vector de 7 dimensiones) y dos cámaras de 480x640 (global y de pinza) para producir un vector de acción de 7 dimensiones a 30 FPS. El entrenamiento se realizó con 50 episodios y 20.005 fotogramas, usando 20.000 pasos de optimización con AdamW y un tamaño de lote de 8. El modelo tiene 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace ligero y desplegable en hardware modesto.

Es relevante porque ejemplifica el flujo completo de LeRobot para robótica: recogida de datos, entrenamiento de políticas de imitación y despliegue en un robot simulado, con licencia Apache 2.0 y pesos en safetensors. No es un modelo de lenguaje, sino un modelo de control robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación para robótica |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes y estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (secuencias cortas de comandos) en lugar de una sola acción por paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política recibe observaciones multimodales: el estado del robot `observation.state` con forma `(7,)` y dos imágenes `observation.images.cam_global` y `observation.images.cam_gripper` con forma `(3, 480, 640)`, y produce `action` con forma `(7,)`.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `vis22/dagger_newcorr5only_30fps_30demo_sim_cube_act`: 50 episodios, 20.005 fotogramas a 30 FPS, tarea "pick the cube and place it in the bin". Configuración: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000. No se documenta el uso de RLHF/DPO ni de datos adicionales fuera del dataset citado. El nombre del repositorio sugiere recogida de datos tipo DAgger en simulación, aunque la model card no lo detalla.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 7 dimensiones a partir de estado y dos vistas de cámara.
- Predicción de chunks de acciones, lo que permite ejecutar secuencias cortas de movimiento de forma coherente.
- Procesamiento multimodal: integra estado propioceptivo y dos imágenes RGB de 480x640.
- Ejecución en bucle a 30 FPS mediante `lerobot-rollout`.
- Tarea específica: recoger un cubo y colocarlo en una papelera en entorno simulado MuJoCo con robot Piper.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Recogida y colocación de objetos en simulación: ejecutar la política en MuJoCo con el robot Piper para validar el pipeline de imitación antes de transferir a hardware real.
- Benchmark de métodos de imitación: usar esta política como línea base de ACT sobre la tarea del cubo para comparar con variantes de recogida de datos (por ejemplo, DAgger frente a teleoperación pura).
- Desarrollo de flujos LeRobot: servir como ejemplo reproducible de entrenamiento (`lerobot-train`) y despliegue (`lerobot-rollout`) con configuración documentada.
- Pruebas de integración de cámaras: validar la calibración y el emparejamiento de las cámaras `cam_global` y `cam_gripper` con las claves de observación esperadas por la política.
- Investigación en aprendizaje por imitación con pocos datos: 50 episodios y 20.005 fotogramas permiten estudiar la sensibilidad de ACT al volumen y la calidad de las demostraciones.
- Prototipado de control robótico en hardware modesto: con 51,67 millones de parámetros y 0,2 GB de pesos, la inferencia cabe en GPU de consumo y facilita ciclos rápidos de iteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es reducida y cabe en GPU de consumo.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos (0,2 GB), aunque no se documenta una GPU concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con robot `piper_mujoco` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible; la política está pensada para ejecutarse a 30 FPS según la tasa de fotogramas del dataset.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Tarea única y específica: entrenada solo para "pick the cube and place it in the bin" en simulación; no se espera generalización a otras tareas u objetos.
- Entorno simulado: el robot es `piper_mujoco`; el rendimiento en hardware real no está documentado.
- Sin evaluación publicada: no hay tasas de éxito ni número de ensayos, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de las cámaras: las claves de observación (`cam_global`, `cam_gripper`) y sus resoluciones deben coincidir exactamente con las usadas en entrenamiento.
- Dataset pequeño: 50 episodios y 20.005 fotogramas; posible sobreajuste y baja robustez ante cambios de iluminación, posiciones o distractores.
- Sesgos y alucinación: no aplica como modelo de lenguaje, pero sí existe riesgo de acumulación de error en la ejecución de políticas de imitación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos correspondientes.
- Sin cuantizaciones documentadas: no se ofrecen variantes GGUF ni cuantizadas para este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger_newcorr5only
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/dagger_newcorr5only_30fps_30demo_sim_cube_act
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/dagger_newcorr5only_30fps_30demo_sim_cube_act
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
