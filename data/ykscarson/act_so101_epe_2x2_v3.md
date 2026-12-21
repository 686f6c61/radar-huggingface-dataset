# YKSCarson/act_so101_epe_2x2_v3

## Resumen

`YKSCarson/act_so101_epe_2x2_v3` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para un robot `so_follower` (SO-101). El modelo resuelve una tarea concreta de manipulación: recoger cuatro bloques de espuma EPE negros de una zona de preparación con soporte en L y colocarlos en una cuadrícula de 2x2. No es un modelo de lenguaje, sino un modelo de robótica que consume estado articular y dos cámaras y predice acciones de 6 dimensiones.

Tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, con pesos en formato safetensors. Fue entrenado durante 50.000 pasos con un dataset de 50 episodios y 69.389 fotogramas a 30 FPS. Su relevancia radica en que ejemplifica el flujo actual de LeRobot: entrenamiento de políticas de imitación reproducibles y despliegue directo en robots de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo consume `observation.state` de forma `(6,)` y dos imágenes de `(3, 480, 640)` procedentes de cámaras `overhead` y `wrist`, y produce una acción de forma `(6,)`.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `YKSCarson/so101_epe_2x2_v3_20261220_173639`, con 50 episodios, 69.389 fotogramas a 30 FPS y la tarea "Pick up the four black EPE foam blocks from the L-bracket staging area and place them into the 2x2 grid". Se usaron 50.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generación de acciones de 6 dimensiones para control robótico del robot `so_follower`.
- Política de imitación entrenada para una tarea concreta de pick-and-place de cuatro bloques en una cuadrícula 2x2.
- Fusión de estado articular y dos cámaras RGB (`overhead` y `wrist`) de 480x640.
- Predicción por chunks de acción, lo que favorece la estabilidad temporal.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger cuatro bloques de espuma EPE y colocarlos en una cuadrícula 2x2, adecuado porque fue entrenado específicamente para esa secuencia con 50 episodios teleoperados.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar ACT frente a otras políticas en el mismo robot SO-101 y dataset.
- Evaluación de pipelines de LeRobot: permite probar el flujo `lerobot-rollout` y `lerobot-train` con un modelo ya entrenado y un dataset público asociado.
- Prototipado de manipulación con dos cámaras: útil para validar la configuración `overhead` + `wrist` en robots de bajo coste antes de escalar a tareas más complejas.
- Benchmark interno de éxito en tareas de staging: puede emplearse como línea base al introducir variaciones de posición de objetos o iluminación, aunque no hay tasas de éxito publicadas.
- Formación y docencia en robótica: el modelo y su dataset permiten ilustrar el ciclo completo de teleoperación, grabación de episodios y entrenamiento de una política ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors, el modelo es pequeño, pero no se especifica el consumo real.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no hay confirmación en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con estrategia `base`), integración con el robot `so_follower` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni métricas para establecer una comparación.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único robot (`so_follower`); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin tasas de éxito publicadas: no hay evidencia cuantitativa de robustez en producción.
- Depende de la configuración exacta de cámaras (`overhead` y `wrist`) y de sus nombres de observación; un cambio de montaje o resolución puede degradar el rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Dataset pequeño (50 episodios, 69.389 fotogramas): riesgo de sobreajuste a posiciones, iluminación y condiciones de la escena de entrenamiento.
- No es un modelo de lenguaje ni multimodal general; no debe evaluarse con benchmarks de texto o razonamiento.
- Riesgo de fallo ante objetos, distracciones o posiciones fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YKSCarson/act_so101_epe_2x2_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/YKSCarson/so101_epe_2x2_v3_20261220_173639
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=YKSCarson/so101_epe_2x2_v3_20261220_173639
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
