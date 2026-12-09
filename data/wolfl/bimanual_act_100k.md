# wolfL/bimanual_act_100k

## Resumen

`wolfL/bimanual_act_100k` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo ha sido entrenado y empaquetado con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, y está pensado para controlar un robot bimanual del tipo `bi_so_follower` equipado con tres cámaras (muñeca izquierda, vista superior y muñeca derecha). Resuelve una tarea concreta de manipulación: colocar un bloque delante y apilar otro encima.

La política consume un vector de estado de 12 dimensiones y tres flujos de imagen (640x480 y 480x640 según la cámara) para producir un vector de acción de 12 dimensiones, correspondiente a los grados de libertad del robot bimanual. El entrenamiento se realizó sobre 61 episodios (22.824 fotogramas a 30 FPS) del dataset `wolfL/bimanual_block_stacking_v2_clean`, durante 100.000 pasos con batch de 8 y learning rate de 1e-5.

El modelo es relevante como ejemplo reproducible de entrenamiento de políticas ACT bimanuales con LeRobot 0.7.0, y como artefacto listo para desplegar en un `bi_so_follower`. No obstante, su alcance es muy acotado: una única tarea, un único robot y sin resultados de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.680.908 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; predice chunks de acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La arquitectura combina un codificador visual (procesa las tres cámaras), un codificador del estado del robot y un transformer que genera secuencias de acciones. El modelo tiene 51.680.908 parámetros y se distribuye en safetensors dentro de un repo de 0,2 GB.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `wolfL/bimanual_block_stacking_v2_clean`: 61 episodios, 22.824 fotogramas a 30 FPS, tarea "Place a block in front, then stack another block on top of it". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se especifica en la model card si hubo data augmentation, regularización o variantes del método (por ejemplo, temporal ensembling en inferencia).

## Capacidades

- Control robótico bimanual: genera acciones de 12 dimensiones para un robot `bi_so_follower`.
- Percepción visual multi-cámara: procesa tres flujos (`left_wrist`, `top`, `right_wrist`) a 640x480 o 480x640.
- Aprendizaje por imitación: reproduce la tarea de apilado de bloques a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Apilado de bloques en laboratorio: desplegar la política en un `bi_so_follower` para reproducir la tarea "Place a block in front, then stack another block on top of it" con `lerobot-rollout` y `--duration=60`.
- Base para fine-tuning bimanual: usar los pesos como inicialización y reentrenar con `lerobot-train` sobre un dataset propio del mismo robot y configuración de cámaras.
- Benchmark interno de políticas ACT: comparar la estabilidad y la tasa de éxito de esta política frente a otras variantes entrenadas con el mismo dataset.
- Docencia y reproducción de experimentos: ejemplo completo y ligero (0,2 GB) para enseñar el flujo de LeRobot desde la grabación hasta el despliegue.
- Validación de hardware: comprobar la calibración de cámaras y brazos de un `bi_so_follower` ejecutando una política conocida antes de entrenar tareas nuevas.
- Recolección de datos asistida: usar la política como política inicial para generar episodios adicionales y ampliar el dataset con intervenciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de trials/successes vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (51,7 M de parámetros) es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible; LeRobot permite `--policy.device=cuda` o CPU.
- ¿Cabe en GPU de consumo? No confirmado, aunque el tamaño del repo (0,2 GB) sugiere que sí.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con LeRobot 0.7.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos comparables en la información recibida.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único robot (`bi_so_follower`); no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Requiere que los nombres y la disposición de las cámaras coincidan exactamente con `left_wrist`, `top` y `right_wrist`.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real.
- Dataset pequeño (61 episodios, 22.824 fotogramas): riesgo de sobreajuste y baja robustez ante cambios de iluminación, posiciones u objetos.
- Licencia no especificada: no se puede confirmar el uso comercial.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento ni multilingüismo.
- No se documentan sesgos ni riesgos de alucinación en el sentido de LLM; el riesgo principal es fallo físico del robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_act_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v2_clean
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v2_clean
