# vis22/30fps_act_30demo_sim_cube_dagger1

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers), un método publicado en el paper arXiv 2304.13705 (Zhao et al., 2023) que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica real. No es un modelo de lenguaje: es una política visomotora que mapea observaciones (estado articular de 7 dimensiones y dos cámaras RGB de 480x640) a comandos de acción de 7 dimensiones.

El modelo está especializado en una única tarea de manipulación simulada: "pick the cube and place it in the bin" (coger el cubo y colocarlo en el contenedor), sobre un robot tipo `piper_mujoco`. Se entrenó con 70 episodios y 23.150 fotogramas a 30 FPS, recogidos mediante teleoperación y presumiblemente aumentados con DAgger (el nombre del dataset incluye "dagger"). Con 51,67 millones de parámetros y un peso de repositorio de 0,2 GB, es un modelo ligero pensado para inferencia en tiempo real en el bucle de control del robot.

Su relevancia es acotada: se trata de un artefacto de investigación o demostración, no de un modelo de propósito general. Resulta útil como referencia para entender el flujo de trabajo de LeRobot con ACT, como punto de partida para reentrenar sobre una tarea similar y como ejemplo de política entrenada sobre datos simulados con DAgger. No dispone de resultados de evaluación publicados ni de descargas o interacciones en el Hub en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo visomotor, sin entrada ni salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que, en cada paso de inferencia, predice un chunk de acciones futuras en lugar de una sola acción. Esto reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad del control. La política consume el estado articular (`observation.state`, vector de 7 dimensiones) y dos imágenes RGB de 480x640 (`cam_global` y `cam_gripper`), y produce un vector de acción de 7 dimensiones. La implementación concreta corresponde a LeRobot 0.6.1 con `policy.type=act`.

El entrenamiento se realizó durante 20.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `vis22/daggeract1_30fps_30demo_sim_cube_act` (70 episodios, 23.150 fotogramas, 30 FPS, tarea única de pick-and-place). El nombre del dataset sugiere recogida con DAgger, lo que implicaría iteraciones de política experta sobre estados visitados por la política aprendida. No se documentan detalles sobre composición del dataset, aumentos de datos, número de tokens de entrenamiento (no aplica) ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Control visomotor para manipulación robótica: genera comandos de acción de 7 dimensiones a partir de estado articular e imágenes.
- Ejecución de una tarea concreta de pick-and-place: "pick the cube and place it in the bin".
- Predicción de chunks de acciones, lo que aporta suavidad y reduce el error acumulado en el bucle de control.
- Entrada multimodal: dos cámaras RGB (vista global y de pinza) más estado propioceptivo.
- Compatible con el ecosistema LeRobot: entrenamiento, rollout y visualización de datos mediante CLI (`lerobot-train`, `lerobot-rollout`).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto, código, matemáticas, visión general, audio ni modo thinking.
- Capacidades multilingües: no aplica.

## Casos de uso

- Demostración de referencia de ACT en LeRobot: sirve para reproducir el flujo completo de entrenamiento e inferencia con `lerobot-train` y `lerobot-rollout` sobre un robot `piper_mujoco` simulado, verificando la integración de cámaras y el pipeline de datos.
- Punto de partida para fine-tuning en tareas de pick-and-place: reentrenar sobre un dataset propio con la misma estructura de observaciones (estado de 7 dimensiones y dos cámaras) para adaptar la política a nuevos objetos o contenedores.
- Evaluación de técnicas de aumento de datos con DAgger: el nombre del dataset indica recogida con DAgger, por lo que el modelo sirve como baseline para comparar estrategias de agregación de datos frente a imitación pura.
- Pruebas de infraestructura de inferencia en tiempo real: con 51,67 M de parámetros y pesos de 0,2 GB, permite validar latencias y throughput del bucle de control antes de escalar a políticas mayores.
- Benchmark interno de políticas de manipulación: usar la tasa de éxito en la tarea del cubo como referencia para comparar nuevas arquitecturas o configuraciones de entrenamiento.
- Docencia y formación en robótica con aprendizaje por imitación: ejemplo autocontenido para explicar chunking de acciones, codificación visual y despliegue en robot simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,67 M de parámetros en FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que cualquier GPU consumer con 4 GB o más es suficiente.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 3060, RTX 4060 o superior bastaría. Para entrenamiento, una GPU con CUDA (el ejemplo de la model card usa `--policy.device=cuda`).
- Cabe en GPU consumer: sí, con amplio margen; también podría ejecutarse en CPU para pruebas, aunque no se documenta latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La inferencia debe ejecutarse a 30 FPS para coincidir con la frecuencia de entrenamiento, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger1 (este) | 51,67 M | estado 7D + 2 cámaras 480x640 | pick-and-place simulado | apache-2.0 | Hugging Face Hub |
| Otros modelos ACT en LeRobot | variable | variable | variable | habitualmente apache-2.0 | Hugging Face Hub |
| Políticas tipo Diffusion Policy | variable | variable | manipulación | variable | Hugging Face Hub / repos de investigación |

No se dispone de datos de rendimiento de alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "pick the cube and place it in the bin" sobre un robot `piper_mujoco`; no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito ni protocolo de evaluación, por lo que se desconoce su fiabilidad real.
- Entrenamiento en simulación: el robot es `piper_mujoco`, lo que implica una brecha sim-to-real no cuantificada; el rendimiento en hardware físico puede degradarse.
- Dependencia de la configuración de cámaras: los nombres y la resolución de las cámaras (`cam_global`, `cam_gripper`, 480x640) deben coincidir exactamente con los de entrenamiento; cambios de calibración o iluminación pueden afectar al comportamiento.
- Dataset pequeño: 70 episodios y 23.150 fotogramas es un volumen reducido, lo que limita la cobertura de estados y aumenta el riesgo de sobreajuste.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo visomotor entrenado en simulación puede heredar sesgos de la distribución de datos y del entorno simulado.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones erráticas o fuera de distribución ante observaciones no vistas.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia de los datos de entrenamiento antes de un uso en producción.
- Sin descargas ni interacciones en el Hub: no hay evidencia de uso por terceros ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger1
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/daggeract1_30fps_30demo_sim_cube_act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/daggeract1_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
