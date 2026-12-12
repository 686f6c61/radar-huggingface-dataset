# robosta-tr01/act_so101_pick_place

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación. El modelo `act_so101_pick_place`, publicado por el usuario robosta-tr01, es una política entrenada con LeRobot sobre el robot `so_follower` (SO-101) para la tarea concreta de coger un vial y colocarlo en una gradilla.

Se trata de un modelo pequeño, de 51,6 millones de parámetros, con dos entradas visuales (cámara frontal y cámara de muñeca a 480x640) y una entrada de estado propioceptivo de 6 dimensiones, que produce acciones de 6 dimensiones. No es un modelo de lenguaje: es una política de control motor entrenada sobre un dataset muy reducido de 10 episodios y 7194 fotogramas a 30 FPS.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para grabar datos con teleoperación, entrenar una política ACT y desplegarla en un robot de bajo coste. Es útil como referencia reproducible para quien quiera replicar el pipeline en su propio SO-101, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por fotograma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT sigue el paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (arXiv:2304.13705). La política combina un codificador visual (procesa las dos cámaras, `front` y `wrist`, a 480x640) con un transformer que fusiona la observación visual y el estado del robot de 6 dimensiones, y un decodificador que emite chunks de acciones de 6 dimensiones. Predecir chunks en lugar de pasos aislados mitiga el error de composición y mejora la estabilidad en tareas de precisión como coger y colocar objetos.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `robosta-tr01/so101_pick_place`: 10 episodios, 7194 fotogramas a 30 FPS, una única tarea ("Pick up the vial and place it in the rack"). La configuración fue de 2000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta uso de RLHF, DPO ni aumentos de datos; es aprendizaje por imitación supervisado a partir de teleoperación.

## Capacidades

- Control motor por imitación para manipulación pick-and-place sobre el robot SO-101 (`so_follower`).
- Percepción visual multimodal con dos cámaras simultáneas (frontal y de muñeca).
- Fusión de estado propioceptivo de 6 dimensiones con observaciones visuales.
- Predicción de chunks de acciones de 6 dimensiones para ejecución estable.
- Ejecución autónoma de una tarea concreta mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Replicación del pipeline LeRobot: sirve como ejemplo reproducible para grabar un dataset con teleoperación, entrenar una política ACT y desplegarla en un SO-101, verificando cada etapa con la CLI de LeRobot.
- Automatización de pick-and-place en laboratorio: el modelo coge un vial y lo coloca en una gradilla, tarea típica en entornos de biotecnología o química de bajo volumen.
- Base para fine-tuning en tareas similares: al ser un checkpoint pequeño y con licencia Apache 2.0, se puede reentrenar con nuevos datasets para variantes de la misma manipulación.
- Docencia y formación en robótica de imitación: su tamaño reducido (0,2 GB) y su configuración documentada lo hacen adecuado para prácticas de aprendizaje por imitación.
- Pruebas de integración hardware-software: permite validar cámaras, calibración y puertos del SO-101 antes de invertir en datasets mayores.
- Benchmark interno de políticas: sirve como línea base para comparar nuevas políticas ACT o Diffusion Policy sobre el mismo robot y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,6 millones de parámetros en safetensors el modelo ocupa del orden de 0,2 GB en pesos, por lo que cabe en GPUs consumer de gama baja e incluso podría ejecutarse en CPU para pruebas.
- GPU recomendadas: cualquier GPU con CUDA viable para LeRobot; una RTX 3060 o superior es suficiente para inferencia y para reentrenar con batch size 8.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 4-6 GB de VRAM para inferencia y margen para el codificador visual.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de `--policy.device=cuda` para entrenamiento e inferencia.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del robot, las cámaras y el hardware de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_pick_place | 51,6 M | no aplica | Pick-and-place SO-101 | apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | no aplica | Manipulación por difusión | no disponible | LeRobot |
| Otras políticas ACT de LeRobot | variable | no aplica | Manipulación con SO-101 | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado con solo 10 episodios y 7194 fotogramas: la generalización es muy limitada y probablemente fallará ante cambios de posición, iluminación, objetos o distracciones.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Específico para el robot `so_follower` y para la tarea "Pick up the vial and place it in the rack"; no es transferible a otros robots sin reentrenamiento.
- Requiere que los nombres de cámara (`front`, `wrist`) coincidan con las claves de observación del entrenamiento; un desajuste impide el despliegue.
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe presentarse como modelo de propósito general.
- Riesgo de sobreajuste al dataset reducido y de comportamiento frágil ante perturbaciones físicas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar en el entorno real antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr01/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr01/so101_pick_place
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr01/so101_pick_place
