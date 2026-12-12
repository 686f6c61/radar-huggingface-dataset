# tonifuc3m/hf_act_policy_so101-three-cams-v0-clean-50k

## Resumen

El modelo `hf_act_policy_so101-three-cams-v0-clean-50k` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers), publicada por el usuario tonifuc3m en Hugging Face. No es un modelo de lenguaje: es una política robótica que controla un brazo seguidor SO-101 (`so_follower`) a partir de tres cámaras (superior, muñeca y frontal) y el estado articular del robot. Predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que mejora la estabilidad y la tasa de éxito en tareas de manipulación.

El modelo se ha entrenado con LeRobot 0.6.2 sobre el conjunto de datos `tonifuc3m/so101-three-cams-v0-id-stratified`, compuesto por 125 episodios y 97.825 fotogramas a 30 FPS para una única tarea: coger un bloque de Lego y colocarlo completamente dentro de una caja fija. El checkpoint seleccionado es el paso 50.000 de un entrenamiento limpio de 100.000 pasos; el autor advierte explícitamente de que el primer entrenamiento, con curvas rotas, no debe usarse.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo real y reproducible de un pipeline completo de imitación en robótica de bajo coste con LeRobot; por otro, sirve para ilustrar las limitaciones de estas políticas (una sola tarea, un solo robot, sin evaluación publicada) frente a los modelos fundacionales de robótica más generales. El tamaño del repositorio (12,4 GB) contrasta con los apenas 51,7 millones de parámetros del modelo, lo que indica que la mayor parte del peso corresponde a otros artefactos del entrenamiento (checkpoints, optimizador, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación definida por el chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo no lingüístico) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual (típicamente ResNet) para procesar las tres cámaras de entrada con un transformer encoder-decoder que predice un chunk de acciones futuras. La entrada son tres imágenes RGB de 480x640 (cámaras `top`, `wrist` y `front`) más un vector de estado articular de 6 dimensiones; la salida es un vector de acción de 6 dimensiones. El chunking de acciones reduce el error de acumulación y suaviza la política en tiempo real.

El entrenamiento se realizó con LeRobot 0.6.2 durante 100.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre 125 episodios (97.825 fotogramas a 30 FPS) de una única tarea. El autor seleccionó el checkpoint 50.000 como versión final ("clean"). No se documenta en la información disponible el uso de RLHF, DPO ni aumentos de datos, ni la composición exacta del dataset más allá del número de episodios y la tarea.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 grados de libertad para un brazo SO-101 a partir de observaciones visuales y propioceptivas.
- Fusión multimodal de tres cámaras (superior, muñeca y frontal) con estado articular.
- Ejecución de una tarea concreta de pick-and-place: coger un bloque de Lego y depositarlo dentro de una caja fija.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere recompensa explícita).
- Predicción de chunks de acciones, lo que permite un control más suave y estable que políticas paso a paso.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento lingüístico: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un bloque de Lego y dejarlo en una caja fija, útil como banco de pruebas reproducible para comparar políticas de imitación con LeRobot.
- Docencia y formación en robótica de imitación: sirve como ejemplo completo de pipeline (grabación de datos, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) para cursos y talleres.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT entrenado con tres cámaras, se puede reentrenar con nuevos datasets del mismo robot para adaptarlo a otras posiciones de objeto o contenedores.
- Evaluación de infraestructura de inferencia robótica: permite medir latencia y throughput de un policy ACT en hardware consumer (GPU modesta) antes de escalar a modelos mayores.
- Investigación en robustez visual: al usar tres cámaras, facilita experimentos sobre oclusiones, cambios de iluminación y distractores en tareas de manipulación.
- Comparación de métodos de imitación: sirve como referencia ACT frente a otros métodos (Diffusion Policy, VQ-BeT) en el mismo robot y dataset.
- Prototipado de células de montaje simples: en entornos controlados, puede integrarse en una celda con un SO-101 para tareas repetitivas de recogida y depósito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni de comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el número de parámetros (51,7 M) y el uso de tres cámaras a 480x640, es esperable que quepa en GPUs consumer modestas, pero no se confirma.
- GPU recomendadas: no disponible; el comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU consumer? Probablemente sí por tamaño de parámetros, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=...`), con soporte de cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tonifuc3m/hf_act_policy_so101-three-cams-v0-clean-50k | ACT (imitación) | 51,7 M | no aplica | no disponible | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | ACT (imitación) | no disponible | no aplica | no disponible | Paper y código de referencia |
| Diffusion Policy | Política de difusión | no disponible | no aplica | no disponible | Repositorios de investigación |
| Modelos fundacionales de robótica (p. ej. RT-2, OpenVLA) | VLA | miles de millones | variable | variable | Principalmente investigación |

No se dispone de datos numéricos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea ("Pick up the Lego block and place it fully inside the fixed bin"); no generaliza a otras tareas sin reentrenamiento.
- Dependiente de un robot concreto (`so_follower`) y de una configuración exacta de tres cámaras con nombres `top`, `wrist` y `front`; cambiar la disposición o los índices invalida la política.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez ante cambios de iluminación, posición de objetos o distractores.
- El autor advierte de que el primer entrenamiento (curvas rotas) no debe usarse; solo el checkpoint 50.000 del entrenamiento limpio es válido.
- Licencia no especificada ("More Information Needed"): no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste al dataset de 125 episodios y a la posición concreta de la caja y del bloque.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- El tamaño del repositorio (12,4 GB) es mucho mayor que el de los pesos del modelo, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonifuc3m/hf_act_policy_so101-three-cams-v0-clean-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/tonifuc3m/so101-three-cams-v0-id-stratified
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=tonifuc3m/so101-three-cams-v0-id-stratified
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
