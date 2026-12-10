# SamShumChun/lerobot_sayhi_pose_c_smolvla

## Resumen

`SamShumChun/lerobot_sayhi_pose_c_smolvla` es una política de visión-lenguaje-acción (VLA) compacta, un fine-tuning del modelo base `lerobot/smolvla_base`, entrenada con la librería LeRobot de Hugging Face. El modelo resuelve el problema de control robótico por imitación: recibe el estado articular y las imágenes de tres cámaras y emite un vector de acción de 6 dimensiones. Su interés radica en que SmolVLA está diseñado explícitamente para desplegarse en hardware de consumo, con un coste computacional reducido frente a VLA de mayor tamaño.

El checkpoint tiene 450 millones de parámetros (0,45 B) en formato safetensors y un repositorio de 0,9 GB. Está especializado en una única tarea, "SaiHi" (saludar), sobre un robot `so_follower` (SO-100/SO-101 de LeRobot) con una sola cámara frontal declarada en los metadatos, aunque la política consume tres entradas visuales de 256×256. La licencia es Apache 2.0.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, publicado el 10 de diciembre de 2026. Es relevante como ejemplo reproducible del flujo de fine-tuning de SmolVLA con LeRobot 0.6.2 y como punto de partida para quien quiera adaptar una política VLA pequeña a un robot de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; transformer multimodal con política de imitación |
| Parametros totales | 450.046.176 (0,45 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; la tarea se etiqueta como "SaiHi") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | front (metadatos); entradas visuales camera1, camera2, camera3 |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.camera1/2/3, shape (3, 256, 256) |
| Salida | action, shape (6,) |
| Tamano del repositorio | 0,9 GB |
| Dataset de entrenamiento | SamShumChun/lerobot_sayhi_dataset_a_20261114_124837 |
| Episodios / frames | 30 episodios, 13.017 frames a 30 FPS |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

La política se basa en SmolVLA, un VLA compacto presentado en el paper arXiv:2506.01844. Combina un codificador visual que procesa tres cámaras a 256×256 con un codificador del estado articular de 6 dimensiones y un decodificador de acciones que emite un vector de 6 componentes. El modelo base `lerobot/smolvla_base` se distribuye preentrenado y este checkpoint lo especializa por fine-tuning supervisado (imitación) sobre un dataset propio.

El entrenamiento se realizó con LeRobot 0.6.2 durante 20.000 pasos, batch de 8, AdamW con learning rate 1e-4 y semilla 1000. El dataset contiene 30 episodios y 13.017 frames a 30 FPS de la tarea "SaiHi", lo que supone aproximadamente 7 minutos de demostraciones. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es aprendizaje por imitación puro. No se especifican los detalles internos de la arquitectura más allá de lo indicado en el paper de SmolVLA.

## Capacidades

- Control robótico por imitación: genera acciones de 6 grados de libertad a partir de estado articular e imágenes.
- Percepción visual multi-cámara: consume tres flujos de imagen de 256×256 píxeles.
- Ejecución de una tarea concreta ("SaiHi", saludar) sobre el robot `so_follower`.
- Despliegue en hardware de consumo, según las características de SmolVLA.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de robótica y no de un LLM.

## Casos de uso

- Demostración de saludo robótico: ejecutar la política sobre un SO-100/SO-101 para que el robot salude a un visitante, usando `lerobot-rollout` con la tarea "SaiHi" y una duración acotada.
- Base para fine-tuning de tareas de interacción social: partir de este checkpoint para adaptar gestos de bienvenida o señalización en entornos de recepción.
- Validación de pipelines de imitación en LeRobot: usar el repo como referencia de configuración (20.000 pasos, batch 8, AdamW 1e-4) para reproducir el flujo de entrenamiento con datasets propios.
- Pruebas de despliegue en hardware de bajo coste: verificar que un VLA de 0,45 B puede ejecutarse en una GPU de consumo junto con las cámaras a 30 FPS.
- Docencia y talleres de robótica: ejemplo mínimo y reproducible de VLA con dataset pequeño (30 episodios) para enseñar el ciclo completo de grabación, entrenamiento y rollout.
- Benchmark interno de latencia: medir el coste de inferencia de un VLA compacto con tres cámaras frente a alternativas mayores en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 0,45 B de parámetros en fp32 el peso ronda 1,8 GB, y en fp16 aproximadamente 0,9 GB, más el coste de los tres codificadores visuales.
- GPU recomendadas: no especificadas por el autor; SmolVLA está pensado para hardware de consumo, por lo que una RTX 3060/4060 o superior debería ser suficiente en fp16.
- Cabe en GPU de consumo: sí, según la premisa de diseño de SmolVLA; no hay mediciones publicadas para este checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con `--policy.device=cuda` para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas VLA.
- Latencia y throughput: no disponibles; el dataset se grabó a 30 FPS, pero no se reporta la frecuencia de control alcanzada en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamShumChun/lerobot_sayhi_pose_c_smolvla | 0,45 B | VLA (SmolVLA fine-tuned) | "SaiHi" en so_follower | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | VLA (SmolVLA base) | Preentrenado, multi-tarea | no disponible en la informacion | Hugging Face |
| OpenVLA | no disponible en la informacion | VLA | Manipulacion general | no disponible en la informacion | no disponible en la informacion |
| RT-2 | no disponible en la informacion | VLA | Manipulacion general | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo para este checkpoint. La comparación se limita a la categoría y al modelo base del que deriva.

## Limitaciones y advertencias

- Especialización extrema: entrenado solo para la tarea "SaiHi" con 30 episodios; no generaliza a otras tareas sin nuevo fine-tuning.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real documentadas, por lo que el rendimiento real es desconocido.
- Dataset pequeño: 13.017 frames y 30 episodios pueden provocar sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o del propio robot.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento; un montaje distinto invalida la política.
- Sin datos de sesgos, alucinación o multilingüismo: al ser un modelo de control, estos conceptos no aplican directamente, pero no hay información sobre robustez frente a distribuciones fuera de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene citar el paper de SmolVLA y LeRobot.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
