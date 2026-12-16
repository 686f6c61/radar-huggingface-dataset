# wolfL/bimanual_act_v3

## Resumen

`wolfL/bimanual_act_v3` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario `wolfL`. El modelo resuelve una tarea concreta de manipulación bimanual: colocar un bloque delante y apilar otro encima. A diferencia de un modelo de lenguaje, no genera texto ni razona en lenguaje natural: consume observaciones del robot (estado articular de 12 dimensiones y tres cámaras) y produce comandos de acción de 12 dimensiones.

La arquitectura sigue el método ACT descrito en el paper arXiv 2304.13705, que predice "chunks" de acciones de varios pasos en lugar de acciones individuales, lo que reduce el error de acumulación típico de las políticas de imitación paso a paso. El modelo tiene 51.680.908 parámetros y un tamaño de repositorio de 0,4 GB en formato safetensors.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de una política bimanual con LeRobot 0.7.0 sobre un dataset de 118 episodios y 56.970 frames a 30 FPS, útil como referencia para quien quiera replicar el pipeline de imitación en un robot `bi_so_follower` con dos brazos y tres cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer |
| Parametros totales | 51.680.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación definida por el chunk de acciones, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors |
| Tipo de robot | `bi_so_follower` (bimanual) |
| Cámaras | `left_wrist`, `top`, `right_wrist` |
| Entrada `observation.state` | STATE, shape `(12,)` |
| Entrada visual | `left_wrist` `(3, 640, 480)`, `top` `(3, 480, 640)`, `right_wrist` `(3, 640, 480)` |
| Salida `action` | ACTION, shape `(12,)` |
| Librería | lerobot |
| Pipeline | robotics |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de un único paso. La política combina un backbone transformer con codificación visual de las tres cámaras (`left_wrist`, `top`, `right_wrist`) y el estado articular de 12 dimensiones, y devuelve un vector de acción también de 12 dimensiones. El entrenamiento se realizó con LeRobot 0.7.0 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000.

El dataset de entrenamiento es `wolfL/bimanual_block_stacking_v3`, con 118 episodios, 56.970 frames a 30 FPS y una única tarea: "Place a block in front, then stack another block on top of it". No se documenta en la información disponible el número total de tokens (no aplica), la composición del dataset más allá de los episodios y frames indicados, ni si se aplicó RLHF o DPO (no procede en una política de imitación). Tampoco se detallan innovaciones adicionales más allá del propio chunking de acciones del método ACT.

## Capacidades

- Control robótico bimanual: genera comandos de acción de 12 dimensiones para un robot `bi_so_follower`.
- Percepción visual multi-cámara: procesa simultáneamente las vistas `left_wrist`, `top` y `right_wrist`.
- Ejecución de una tarea específica de apilamiento de bloques ("Place a block in front, then stack another block on top of it").
- Aprendizaje por imitación a partir de datos de teleoperación (118 episodios, 56.970 frames).
- Predicción de chunks de acciones, lo que reduce la acumulación de error frente a políticas paso a paso.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión general, audio, modo "thinking" ni agentes.

## Casos de uso

- Apilamiento de bloques en laboratorio: el modelo ejecuta directamente la tarea para la que fue entrenado sobre un robot `bi_so_follower`, usando las tres cámaras como entrada y emitiendo acciones de 12 dimensiones a 30 FPS.
- Reproducción de pipelines de imitación: sirve como referencia para validar el flujo completo de LeRobot (`lerobot-rollout` y `lerobot-train`) antes de entrenar políticas propias.
- Investigación en manipulación bimanual: permite estudiar el comportamiento de ACT con dos brazos y tres cámaras en una tarea de precisión como es apilar un bloque sobre otro.
- Base para fine-tuning: al estar en formato safetensors y con la configuración de entrenamiento documentada, puede servir como punto de partida para reentrenar sobre datasets propios de tareas similares.
- Benchmark interno de hardware: útil para medir latencia y throughput de inferencia de una política ACT de ~51,7 M de parámetros en la GPU disponible antes de escalar a modelos mayores.
- Docencia y demostraciones: ejemplo reproducible de entrenamiento de una política robótica con LeRobot 0.7.0 sobre un dataset pequeño (118 episodios), adecuado para explicar el método ACT en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,4 GB de repo) la huella es pequeña y cabe holgadamente en GPUs de consumo, aunque no se documenta el pico real con las tres cámaras a 640x480.
- GPU recomendadas: no disponible en la información proporcionada; el comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica GPU NVIDIA para entrenamiento.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (51,7 M), aunque no se especifican modelos concretos ni VRAM medida.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=wolfL/bimanual_act_v3`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput estimados: no disponible. La model card solo indica que el dataset se grabó a 30 FPS y que el rollout admite `--duration=60`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas ACT comparables ni resultados de otros modelos de la misma categoría (mismo robot o misma tarea) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Tarea única: el modelo está entrenado exclusivamente para "Place a block in front, then stack another block on top of it"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Licencia no disponible: la model card marca la licencia como "[More Information Needed]", lo que impide confirmar si el uso comercial está permitido.
- Dependencia de hardware concreto: requiere un robot `bi_so_follower` y tres cámaras con los nombres y resoluciones exactos (`left_wrist` 640x480, `top` 480x640, `right_wrist` 640x480); cualquier cambio de configuración invalida la política.
- Dataset pequeño: 118 episodios y 56.970 frames pueden ser insuficientes para robustez ante variaciones de iluminación, posiciones de objetos o distractores; no se documenta evaluación en esas condiciones.
- Sesgos y alucinación: no aplica en el sentido de un modelo de lenguaje, pero sí existe riesgo de fallo de la política ante distribuciones de entrada fuera del dataset de entrenamiento.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de generación de texto, código o razonamiento.
- Versión de LeRobot: entrenado con LeRobot 0.7.0; versiones distintas pueden requerir ajustes de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_act_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v3
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
