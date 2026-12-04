# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_frozenvision-steps30k-decay30k

## Resumen

Este repositorio contiene una política de robótica entrenada mediante aprendizaje por imitación sobre el modelo base π₀.₅ (Pi05) de Physical Intelligence, adaptado a la librería LeRobot de Hugging Face. Se trata de un modelo visión-lenguaje-acción (VLA) especializado en una única tarea de manipulación móvil: lanzar una lata de tomate a una papelera. El autor es el equipo team-sobits, que ha publicado el modelo junto con el dataset de entrenamiento asociado.

El modelo parte de `lerobot/pi05_base` y se ha afinado con 200 episodios (48.141 fotogramas a 10 FPS) grabados en simulación con un manipulador móvil dotado de dos cámaras (cabeza y mano izquierda). La configuración de entrenamiento incluye 30.000 pasos, batch de 20, optimizador AdamW y learning rate de 2,5e-05, con una estrategia de ajuste fino que congela la torre de visión (frozen vision) y aplica LoRA sobre el componente de lenguaje-visión (vlmlora).

Es relevante como ejemplo práctico de flujo de trabajo LeRobot para políticas VLA de manipulación robótica: muestra cómo adaptar un modelo fundacional de acción a una tarea concreta con pocos datos y publicar el resultado en el Hub. No obstante, es un modelo de nicho, sin métricas de evaluación publicadas y con un alcance muy limitado a la tarea y el robot específicos para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), transformer con adaptadores LoRA y torre de visión congelada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (Pi05), un modelo visión-lenguaje-acción de Physical Intelligence diseñado para generalización en entornos abiertos, que evoluciona π₀ para generalizar a situaciones y entornos no vistos durante el entrenamiento. La implementación utilizada es la adaptación de LeRobot, derivada del repositorio OpenPI de Physical Intelligence. La variante concreta de este repositorio aplica LoRA sobre el componente visión-lenguaje (vlmlora) y congela la torre de visión (frozenvision), lo que reduce el coste de ajuste fino sobre el modelo base.

El entrenamiento se realizó sobre el dataset `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, compuesto por 200 episodios y 48.141 fotogramas a 10 FPS de la tarea "Throw the tomato can into the trash bin" en simulación. La configuración empleó 30.000 pasos de entrenamiento, batch de 20, optimizador AdamW, learning rate de 2,5e-05, semilla 1000 y LeRobot 0.6.1. No se especifica el número total de tokens ni la composición detallada del dataset más allá de la tarea y el tipo de robot.

## Capacidades

- Control robótico de manipulación móvil: genera acciones de 20 dimensiones (`action` de forma `(20,)`) a partir del estado del robot (`observation.state` de forma `(20,)`) y de dos cámaras.
- Percepción visual multi-cámara: consume imágenes de cámara de cabeza (`(3, 480, 640)`) y de mano izquierda (`(3, 400, 640)`).
- Ejecución de una tarea concreta de pick-and-place: "Throw the tomato can into the trash bin".
- Aprendizaje por imitación: política entrenada para reproducir la tarea demostrada en el dataset.
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable mediante `lerobot-train`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modo thinking.

## Casos de uso

- Automatización de tareas de recogida y eliminación de residuos en entornos simulados: el modelo ejecuta la secuencia de coger una lata y lanzarla a una papelera, adecuado para validar pipelines de manipulación móvil antes de trasladarlos a un robot real.
- Prototipado rápido de políticas VLA con LeRobot: sirve como plantilla para afinar `lerobot/pi05_base` sobre un dataset propio y comparar configuraciones de LoRA y congelación de visión.
- Investigación en aprendizaje por imitación: permite reproducir el entrenamiento con 200 episodios y 30.000 pasos como referencia de bajo coste computacional.
- Evaluación de generalización de π₀.₅ en simulación: útil para estudiar cómo se comporta el modelo base en una tarea concreta con pocos datos.
- Docencia y demostraciones de robótica: ejemplo completo de flujo LeRobot desde la grabación de datos hasta el despliegue con `lerobot-rollout`.
- Benchmark interno de infraestructura de inferencia robótica: permite medir latencia y throughput de una política VLA en un manipulador móvil con dos cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1,9 GB, lo que da una cota inferior del espacio en disco de los pesos, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. Al tratarse de una política VLA con dos flujos de imagen y un transformer de visión-lenguaje, se recomienda una GPU con soporte CUDA; el modelo base π₀.₅ suele requerir GPUs de gama alta, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_frozenvision-steps30k-decay30k | no disponible | no disponible | Lanzar lata a papelera (simulación) | apache-2.0 | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | Modelo base VLA generalista | no disponible en la información | Hugging Face |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA generalista | no disponible en la información | OpenPI (open source) |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para la tarea "Throw the tomato can into the trash bin" en simulación; no se espera que generalice a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni resultados de benchmarks, por lo que se desconoce su fiabilidad real.
- Dependencia del robot y las cámaras: las claves de observación (`head_camera`, `hand_left_camera`) y las dimensiones de estado y acción (20) deben coincidir exactamente con el hardware de destino.
- Entrenado en simulación: el salto a un robot físico (sim-to-real) puede degradar el rendimiento y no está documentado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones no válidas fuera de la distribución de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `lerobot/pi05_base` y de π₀.₅, no detallada en la información disponible.
- Sin datos de idiomas ni de capacidades de texto: no debe emplearse como modelo de lenguaje general.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_frozenvision-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Pi05): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
