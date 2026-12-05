# taro2012/act_pick_place_v1

## Resumen

`taro2012/act_pick_place_v1` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers) para control robótico, publicada en Hugging Face Hub mediante la librería LeRobot de Hugging Face. El modelo aprende a ejecutar una tarea concreta de manipulación —"Pick and place block"— a partir de 20 episodios de teleoperación sobre un robot SO-101 (`so_follower`) con una única cámara frontal.

A diferencia de los modelos de lenguaje, este artefacto no genera texto: recibe el estado articular del robot (vector de 6 dimensiones) y una imagen RGB de 480x640, y emite un vector de acción de 6 dimensiones. Su relevancia es la de un ejemplo reproducible y ligero (unos 51,7 millones de parámetros, repo de 0,2 GB) de cómo entrenar y desplegar una política visuomotora con LeRobot 0.6.1 en hardware de bajo coste.

El modelo es de uso muy específico: no es un modelo generalista ni un modelo fundacional de robótica. Está entrenado para una única tarea, un único tipo de robot y una única configuración de cámara, por lo que su valor práctico fuera de ese contexto es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal definida por la configuración de observación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se pasa como cadena fija "Pick and place block") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower (SO-101) |
| Camaras | front (1 camara) |
| Entrada observation.state | STATE, shape (6,) |
| Entrada observation.images.front | VISUAL, shape (3, 480, 640) |
| Salida action | ACTION, shape (6,) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones en lugar de un único paso, lo que reduce el error de acumulación y suaviza el comportamiento. La arquitectura combina un codificador visual (procesa la imagen frontal de 480x640) con un transformer que atiende conjuntamente a la observación visual, al estado articular (6 dimensiones) y a las acciones previas del chunk, y un decodificador que emite el vector de acción de 6 dimensiones. La referencia metodológica es el paper arXiv:2304.13705 (Action Chunking with Transformers).

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `taro2012/so101_pick_place_v1_20261201_164847`: 20 episodios, 11.649 frames a 30 FPS, tarea "Pick and place block". Configuración: 5.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000. No se documenta composición adicional del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a este tipo de política). No se reportan innovaciones técnicas adicionales más allá del propio mecanismo de action chunking de ACT.

## Capacidades

- Control visuomotor de manipulación: dada una imagen frontal y el estado articular, predice acciones de 6 grados de libertad para ejecutar la tarea "Pick and place block".
- Aprendizaje por imitación a partir de demostraciones teleoperadas (20 episodios, 11.649 frames).
- Predicción de chunks de acciones, lo que aporta comportamiento más estable que el control paso a paso.
- Ejecución en tiempo real a 30 FPS sobre el robot SO-101 (`so_follower`).
- Integración con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo thinking: es una política robótica de tarea única, no un modelo de lenguaje.

## Casos de uso

- Demostración educativa de aprendizaje por imitación: sirve como ejemplo mínimo (51,7 M de parámetros, 0,2 GB) para que estudiantes reproduzcan el flujo completo de LeRobot, desde la grabación de datos hasta el despliegue con `lerobot-rollout`.
- Automatización de una celda pick-and-place de laboratorio: el modelo ejecuta la tarea de recoger y colocar un bloque con el SO-101 en un entorno controlado, adecuado para prototipos y pruebas de concepto.
- Base para fine-tuning con datos propios: al ser una política ACT entrenada con LeRobot, puede reentrenarse con `lerobot-train` sobre un dataset propio para adaptarla a nuevas posiciones de objeto o variantes de la tarea.
- Benchmark interno de pipelines de robótica: útil para validar la cadena de hardware (cámara, puerto del robot, calibración) y la latencia de inferencia antes de escalar a políticas más complejas.
- Investigación en generalización visuomotora: permite estudiar cómo varía la tasa de éxito al cambiar iluminación, posiciones del bloque o distracciones, comparando contra el modelo base.
- Pruebas de integración de LeRobot en CI: el repo pequeño y la licencia Apache-2.0 facilitan incluirlo en tests automatizados de despliegue de políticas en entornos simulados o de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en fp32 el modelo ocupa del orden de 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para entrenamiento, una GPU consumer moderna es suficiente dado el tamaño del dataset.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--strategy.type=base`; el entrenamiento se hace con `lerobot-train`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el sistema opera a 30 FPS según la configuración de captura, pero no se reportan métricas de latencia de inferencia ni de tasa de éxito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taro2012/act_pick_place_v1 | 51,7 M | imagen 480x640 + estado (6,) | pick and place sobre SO-101 | apache-2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot (referencia) | variable | imagen + estado | tareas de manipulación diversas | apache-2.0 | Hugging Face Hub / docs LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable | imagen + estado | manipulación por difusión de acciones | según repo | Hugging Face Hub / docs LeRobot |

No se dispone de datos de rendimiento comparativo (tasas de éxito, latencia) en la información proporcionada, por lo que la comparación se limita a parámetros, modalidad de entrada, licencia y disponibilidad.

## Limitaciones y advertencias

- Tarea única: entrenado exclusivamente para "Pick and place block"; no generaliza a otras tareas sin reentrenamiento.
- Robot y cámara específicos: diseñado para `so_follower` con una cámara `front`; cambiar el robot, la cámara o su montaje invalida la política.
- Dataset muy reducido: 20 episodios y 11.649 frames; la variabilidad de posiciones, iluminación y objetos es limitada, con riesgo alto de sobreajuste al entorno de grabación.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que no puede afirmarse su fiabilidad en producción.
- Sesgos conocidos: no documentados; en políticas de imitación los sesgos provienen del dataset (posiciones, colores, condiciones de luz de las demostraciones).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de idioma: no disponible; el modelo no procesa lenguaje natural.
- Licencia Apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; el uso en robots reales requiere supervisión y medidas de seguridad física.
- Para producción: es imprescindible validar la política con múltiples ensayos y condiciones antes de cualquier despliegue autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taro2012/act_pick_place_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/taro2012/so101_pick_place_v1_20261201_164847
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=taro2012/so101_pick_place_v1_20261201_164847
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
