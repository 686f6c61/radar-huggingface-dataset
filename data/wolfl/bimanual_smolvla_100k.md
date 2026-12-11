# wolfL/bimanual_smolvla_100k

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante aprendizaje por imitación. Esta ficha concreta, `wolfL/bimanual_smolvla_100k`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de apilamiento de bloques con un robot bimanual de tipo `bi_so_follower`. El modelo consume el estado articular (12 dimensiones) y tres cámaras (muñeca izquierda, vista superior y muñeca derecha) y produce una acción de 12 dimensiones a 30 FPS.

La relevancia de SmolVLA radica en que demuestra que un VLA de apenas 450 millones de parámetros puede ejecutar políticas de manipulación sobre hardware de consumo, reduciendo drásticamente el coste computacional frente a modelos VLA de mayor tamaño. Este checkpoint concreto está entrenado durante 100.000 pasos con batch de 32 sobre 61 episodios (22.824 fotogramas) de una única tarea: colocar un bloque delante y apilar otro encima.

Se trata de un modelo de investigación, sin resultados de evaluación publicados por el autor, por lo que debe tratarse como una política experimental de imitación y no como un sistema listo para producción. La licencia Apache 2.0 permite uso comercial, pero la ausencia de métricas de éxito reales limita su adopción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, segun paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un VLA compacto que combina un codificador visual, un componente de lenguaje y una cabeza de acciones, orientado a políticas de imitación en robotica. El checkpoint parte del modelo base `lerobot/smolvla_base` y se ajusta de forma supervisada sobre el dataset `wolfL/bimanual_block_stacking_v2_clean`. La entrada combina `observation.state` (vector de 12 dimensiones) con tres flujos visuales: `left_wrist` (3, 640, 480), `top` (3, 480, 640) y `right_wrist` (3, 640, 480). La salida es un vector de acción de 12 dimensiones, coherente con un robot bimanual de tipo `bi_so_follower`.

El entrenamiento se realizó con LeRobot 0.7.0 durante 100.000 pasos, batch de 32, optimizador AdamW, learning rate 0.0001 y semilla 1000. El dataset contiene 61 episodios y 22.824 fotogramas a 30 FPS de una única tarea ("Place a block in front, then stack another block on top of it"). No se documenta en la model card el uso de RLHF, DPO ni otras fases de alineación; se trata de aprendizaje por imitación puro sobre demostraciones.

## Capacidades

- Control robótico bimanual: genera acciones de 12 dimensiones para un robot `bi_so_follower` a partir de estado articular y tres cámaras.
- Manipulación visual guiada: integra percepción visual (muñeca izquierda, vista superior, muñeca derecha) con el estado del robot para ejecutar la tarea de apilamiento.
- Ejecución de una tarea específica: "Place a block in front, then stack another block on top of it".
- Aprendizaje por imitación: reproducible y reentrenable con `lerobot-train` sobre nuevos datasets.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros y el diseño compacto de SmolVLA permiten inferencia en GPUs de gama consumer.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento lingüístico general ni multilingüismo; es un modelo de robótica, no un LLM de propósito general.

## Casos de uso

- Apilamiento de bloques en laboratorio: el modelo ejecuta directamente la tarea para la que fue entrenado sobre un robot `bi_so_follower`, sirviendo como referencia de política de imitación bimanual.
- Prototipado rápido de políticas VLA: al partir de `lerobot/smolvla_base` y requerir solo 61 episodios, es útil para validar pipelines de captura de datos y entrenamiento en robótica.
- Investigación en aprendizaje por imitación: permite reproducir el flujo completo de LeRobot (grabación, entrenamiento, rollout) con un caso concreto y acotado.
- Benchmark interno de hardware: su tamaño de 450 M permite medir latencia y throughput en GPUs de consumo antes de escalar a modelos VLA mayores.
- Base para ajuste fino en tareas bimanuales: sirve como punto de partida para nuevos datasets de manipulación con dos brazos y varias cámaras.
- Docencia y demostraciones: útil para mostrar el ciclo completo de un VLA compacto en cursos o talleres de robótica con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros, los pesos en precisión completa ocupan aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste de los tres flujos visuales.
- GPU recomendadas: no especificadas por el autor; el paper de SmolVLA indica despliegue en hardware de consumo, por lo que una RTX 4090 o superior es un objetivo razonable.
- Cabe en GPU consumer: sí, según la premisa de SmolVLA de "consumer-grade hardware"; no se detalla una GPU mínima concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA (`--policy.device=cuda`) para entrenamiento e inferencia.
- Latencia y throughput estimados: no disponibles; la política opera a 30 FPS en el dataset, pero no se publica latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfL/bimanual_smolvla_100k | 450 M | no disponible | Apilamiento bimanual | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base multi-tarea | apache-2.0 (segun repo base) | Hugging Face |
| Modelos VLA de mayor escala (p. ej. familias tipo OpenVLA) | no disponible en la informacion | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: la model card indica que no hay resultados de éxito en robot real, por lo que se desconoce la tasa de acierto de la tarea.
- Dataset muy reducido y de una sola tarea: 61 episodios y 22.824 fotogramas limitan la generalización a posiciones, iluminación u objetos distintos.
- Especificidad de hardware: entrenado para `bi_so_follower` con cámaras `left_wrist`, `top` y `right_wrist`; cambiar la configuración o los nombres de cámara invalida la política.
- Riesgo de sobreajuste al escenario de demostración: al ser imitación pura sin refuerzo, puede fallar ante distribuciones fuera del dataset.
- Sin capacidades lingüísticas generales: no es un LLM; no debe usarse para texto, código o razonamiento.
- Sesgos: no documentados, pero heredables de los datos de demostración (posiciones, objetos y entorno concretos).
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de métricas de fiabilidad desaconseja su uso en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_smolvla_100k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v2_clean
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v2_clean
