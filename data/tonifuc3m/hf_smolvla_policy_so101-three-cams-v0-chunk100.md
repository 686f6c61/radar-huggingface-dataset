# tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face, disenado para control robótico mediante aprendizaje por imitación. Esta ficha concreta corresponde a un fine-tuning del checkpoint base `lerobot/smolvla_base`, entrenado por el usuario tonifuc3m sobre el dataset `so101-three-cams-v0-id-stratified` para una tarea específica de manipulación con el robot SO-101: recoger un bloque de Lego y colocarlo dentro de un contenedor fijo. El checkpoint seleccionado de la historia de entrenamiento es el paso 006000.

El modelo combina un codificador visual, un modelo de lenguaje compacto y un decodificador de acciones, lo que permite mapear observaciones multimodales (tres cámaras a 640x480 más el estado de las articulaciones) directamente a comandos de acción de 6 dimensiones. Con 450 millones de parámetros, está pensado para ejecutarse en hardware de consumo, lo que reduce la barrera de entrada para experimentación en robótica.

Este fine-tuning es relevante como ejemplo de política de imitación reproducible y de bajo coste: parte de un modelo base abierto (Apache 2.0), se entrena con LeRobot 0.6.2 sobre 125 episodios y 97.825 fotogramas a 30 FPS, y se publica con la configuración completa de entrenamiento. No obstante, es una política específica de una tarea y un robot, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA): codificador visual + modelo de lenguaje + decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA compacto que integra percepción visual y comprensión del lenguaje en un único transformer para generar acciones motoras. La política recibe tres flujos de imagen de 3x480x640 píxeles (cámaras `top`, `wrist` y `front`) junto con un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones. El entrenamiento se realizó mediante aprendizaje por imitación supervisado sobre el dataset `so101-three-cams-v0-id-stratified`, que contiene 125 episodios y 97.825 fotogramas a 30 FPS de la tarea "Pick up the Lego block and place it fully inside the fixed bin".

La configuración de entrenamiento documentada es: 20.000 pasos, batch size de 32, optimizador AdamW, learning rate de 1e-4, semilla 1000 y LeRobot 0.6.2. El checkpoint publicado corresponde al paso 006000, seleccionado como el mejor de la historia de entrenamiento. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición del dataset más allá de la tarea, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto de imitación). La innovación principal es la eficiencia: un modelo de 450 M de parámetros desplegable en hardware de consumo.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones para el robot SO-101 a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa simultáneamente tres cámaras (superior, muñeca y frontal) a 640x480 y 30 FPS.
- Ejecución de una tarea específica: "Pick up the Lego block and place it fully inside the fixed bin".
- Integración con el ecosistema LeRobot: roll-out y entrenamiento mediante comandos CLI (`lerobot-rollout`, `lerobot-train`).
- Despliegue en hardware de consumo gracias a su reducido tamaño (450 M de parámetros).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto general; su ámbito es exclusivamente el control motor.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política ejecuta la tarea de recoger un bloque de Lego y depositarlo en un contenedor fijo, útil como banco de pruebas para experimentos de aprendizaje por imitación.
- Base para fine-tuning en nuevas tareas: partiendo de `lerobot/smolvla_base`, se puede reentrenar con un dataset propio para otras tareas de manipulación, siguiendo el flujo `lerobot-train` documentado.
- Docencia y formación en robótica: su tamaño reducido y su licencia Apache 2.0 permiten desplegarlo en aulas con GPUs de consumo para enseñar VLA e imitación.
- Investigación en eficiencia de modelos VLA: sirve como referencia reproducible para comparar técnicas de compresión, cuantización o destilación en robótica.
- Prototipado rápido de pipelines de robot learning: la integración con LeRobot y la publicación de la configuración completa facilitan reproducir el entrenamiento y validar variantes.
- Evaluación de robustez visual: al usar tres cámaras, permite estudiar cómo afectan cambios de iluminación, oclusión o posición de objetos al rendimiento de la política.
- Automatización de tareas repetitivas de bajo coste: en entornos controlados, puede desplegarse sobre el SO-101 para tareas de clasificación o traslado de piezas pequeñas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política. El autor menciona en la historia de entrenamiento que en el testset físico quedaron 14 de 42 episodios, pero no se detalla la métrica de éxito ni el protocolo, por lo que no se presenta como benchmark formal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros, en FP16 rondaría 1-2 GB de pesos, más el coste de procesar tres imágenes de 640x480.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de dispositivos CUDA según la configuración de entrenamiento (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tuning (SmolVLA SO-101) | 450 M | no disponible | Pick-and-place Lego en SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | 450 M (aprox.) | no disponible | VLA base para fine-tuning | Apache 2.0 | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible | no disponible | Imitación robótica genérica | según checkpoint | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "Pick up the Lego block and place it fully inside the fixed bin" con el robot SO-101 y tres cámaras concretas; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación formal publicada: no hay tasa de éxito documentada en robot real, lo que impide estimar su fiabilidad en producción.
- Dependencia del hardware: requiere el robot SO-101 y la configuración exacta de cámaras (`top`, `wrist`, `front`) con las que se entrenó; cambios en la disposición o calibración degradarán el rendimiento.
- Riesgo de sobreajuste al dataset: con 125 episodios y una sola tarea, es probable que la política sea sensible a variaciones de iluminación, posición de objetos o distractores.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado con datos limitados de un entorno concreto, hereda las condiciones de ese entorno.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los componentes base y del dataset.
- No apto para generación de texto ni tareas de lenguaje general: es un modelo de control motor, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tonifuc3m/so101-three-cams-v0-id-stratified
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=tonifuc3m/so101-three-cams-v0-id-stratified
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
