# syun88/base-dual-scorpion-pick_and_place-final-research-follower

## Resumen

`base-dual-scorpion-pick_and_place-final-research-follower` es una política de imitación para robótica publicada por el usuario `syun88` en Hugging Face, entrenada con la librería LeRobot. Implementa el método ACT (Action Chunking with Transformers, arXiv:2304.13705), que en lugar de predecir una acción por paso predice bloques o "chunks" de acciones cortas, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación real.

El modelo está especializado en una única tarea: "Pick and Place the cube", ejecutada por un robot de tipo `dual_scorpion_follower` con tres cámaras (`head`, `wrist_right`, `wrist_left`). Consume el estado del robot (vector de 16 dimensiones) y tres imágenes RGB de 480x640, y produce un vector de acción de 16 dimensiones. Los pesos suman aproximadamente 51,7 millones de parámetros y el repositorio ocupa unos 0,2 GB.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generalista, sino una política de robótica de nicho, entrenada sobre 100 episodios (31.930 fotogramas a 30 FPS) y sin resultados de evaluación publicados. Resulta útil como referencia reproducible para quien quiera replicar el pipeline de entrenamiento de ACT con LeRobot sobre un robot dual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.689.104 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `dual_scorpion_follower` |
| Cámaras | `head`, `wrist_right`, `wrist_left` |
| Entrada de estado | `observation.state` (16,) |
| Entrada visual | 3 x (3, 480, 640) |
| Salida de acción | `action` (16,) |
| Tarea | "Pick and Place the cube" |
| Librería | LeRobot 0.7.0 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en un transformer que predice secuencias cortas de acciones (chunks) en lugar de acciones individuales. La política recibe observaciones multimodales (estado propioceptivo del robot e imágenes de tres cámaras) y genera un vector de acción de 16 dimensiones destinado al robot `dual_scorpion_follower`. El uso de chunks de acción mitiga el problema de la acumulación de errores típico de políticas paso a paso y suele traducirse en tasas de éxito más altas en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `syun88/base-dual-scorpion-pick_and_place-final-research-follower_20261214_192739`, compuesto por 100 episodios y 31.930 fotogramas a 30 FPS. La configuración registrada en la model card es: 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 42. No se documentan detalles sobre aumentos de datos, número de tokens ni procesos de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Predicción de acciones de manipulación en bloques (action chunking) para un robot dual.
- Fusión de estado propioceptivo (16 dimensiones) con tres vistas de cámara RGB de 480x640.
- Ejecución de una tarea concreta de pick and place sobre un cubo.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Compatible con el pipeline `robotics` de Hugging Face.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento, visión general ni audio fuera del pipeline de observación robótica.

## Casos de uso

- Replicación de experimentos de ACT: el modelo sirve como referencia reproducible para validar el pipeline de entrenamiento de LeRobot sobre un robot dual, dado que la configuración de entrenamiento está documentada (100.000 pasos, batch 8, AdamW, lr 1e-5).
- Automatización de pick and place en laboratorio: se puede desplegar con `lerobot-rollout` sobre el robot `dual_scorpion_follower` para ejecutar la tarea "Pick and Place the cube" durante sesiones de 60 segundos o continuas.
- Base para fine-tuning en tareas similares: al estar entrenado sobre 100 episodios de manipulación con tres cámaras, puede servir como punto de partida para adaptar la política a objetos o posiciones cercanas.
- Investigación en aprendizaje por imitación: útil para comparar el rendimiento de ACT frente a otras políticas (diffusion policy, etc.) en un entorno controlado con datos teleoperados.
- Evaluación de infraestructura de robótica: permite probar el flujo completo de LeRobot (instalación, calibración, rollout) antes de entrenar políticas propias.
- Docencia y formación: ejemplo didáctico de una política ACT completa, con dataset, configuración y comandos de ejecución documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros, la huella de pesos en fp32 sería de aproximadamente 0,2 GB, pero no se documenta el consumo real con las tres cámaras de entrada.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card utiliza `--policy.device=cuda`, lo que implica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado explícitamente, pero el tamaño del repositorio (0,2 GB) sugiere que sí cabría en GPUs de consumo; no obstante, no se especifica.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial queda sin aclarar y requiere contactar con el autor.
- Sin resultados de evaluación: la model card indica que no hay resultados de éxito publicados, por lo que no se puede verificar el rendimiento real de la política.
- Tarea única y muy específica: entrenada solo para "Pick and Place the cube"; no se espera generalización a otras tareas sin reentrenamiento.
- Dataset pequeño: 100 episodios y 31.930 fotogramas; posible sobreajuste a las condiciones de captura (posiciones, iluminación, objetos).
- Dependencia de hardware concreto: requiere el robot `dual_scorpion_follower` y tres cámaras con los nombres `head`, `wrist_right` y `wrist_left`; no es portable a otros robots sin adaptación.
- Sin datos de sesgo ni de alucinación: no aplica en el sentido habitual, pero no hay información sobre robustez ante cambios de entorno.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación en 2026: los metadatos indican creación el 2026-12-15, lo que puede reflejar un experimento reciente o un artefacto de investigación sin madurar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syun88/base-dual-scorpion-pick_and_place-final-research-follower
- Dataset de entrenamiento: https://huggingface.co/datasets/syun88/base-dual-scorpion-pick_and_place-final-research-follower_20261214_192739
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=syun88/base-dual-scorpion-pick_and_place-final-research-follower_20261214_192739
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
