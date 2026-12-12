# padmavathi241/act_pick_and_place_v4_front

## Resumen

El modelo `act_pick_and_place_v4_front` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. Lo desarrolla el usuario padmavathi241 y se distribuye a través de LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. La política resuelve una tarea concreta de manipulación: coger y colocar un objeto ("Pick and place object") con un robot de tipo `so_follower` (el seguidor del brazo SO-100/SO-101 de bajo coste).

A diferencia de un modelo de lenguaje, esta política no genera texto: consume el estado articular del robot (vector de 6 dimensiones) y una imagen frontal de 240x320 píxeles, y produce un vector de acción de 6 dimensiones. Su relevancia es la de un artefacto de referencia reproducible: incluye la configuración exacta de entrenamiento (50.000 pasos, batch de 8, AdamW con learning rate 1e-5) y el dataset asociado, lo que permite replicar el flujo completo de LeRobot con hardware asequible.

El modelo es muy pequeño (51,67 millones de parámetros, repositorio de 0,2 GB) y está pensado para ejecutarse en tiempo real a 30 FPS sobre una GPU de consumo. No obstante, es un modelo de nicho, sin resultados de evaluación publicados y sin licencia declarada, por lo que debe tratarse como una demostración técnica más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | `so_follower` |
| Camaras | `front` (una sola cámara frontal) |
| Entrada `observation.state` | STATE, shape `(6,)` |
| Entrada `observation.images.front` | VISUAL, shape `(3, 240, 320)` |
| Salida `action` | ACTION, shape `(6,)` |
| Frecuencia de datos | 30 FPS |
| Dataset de entrenamiento | `padmavathi241/pick_and_place_v4_front` (49 episodios, 43.957 frames) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos de acción ("action chunks") en lugar de pasos individuales. La arquitectura combina un codificador visual (que procesa la imagen frontal de 240x320) con un transformer que fusiona la representación visual y el estado articular de 6 dimensiones para generar una secuencia de acciones de 6 dimensiones. El chunking de acciones reduce el error de acumulación típico de las políticas paso a paso y mitiga el problema de la varianza temporal en datos teleoperados.

El entrenamiento se realizó sobre 49 episodios y 43.957 frames grabados a 30 FPS con un único robot `so_follower` y una cámara frontal, para la tarea "Pick and place object". Se ejecutaron 50.000 pasos con batch de 8, optimizador AdamW, learning rate de 1e-5 y semilla 1000, usando LeRobot 0.7.2. La model card no documenta el uso de RLHF, DPO ni ningún proceso de refinamiento posterior; es aprendizaje supervisado puro sobre demostraciones. Tampoco se detalla la composición del dataset más allá del número de episodios y frames, ni si hubo aumentos de datos o variaciones de posición, iluminación o distractores.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower` a partir de estado articular e imagen frontal.
- Aprendizaje por imitación: reproduce la tarea "Pick and place object" aprendida de 49 episodios teleoperados.
- Predicción por chunks de acción: emite secuencias cortas de acciones en lugar de pasos aislados, lo que mejora la estabilidad temporal.
- Entrada multimodal limitada: una imagen RGB frontal de 240x320 y un vector de estado de 6 dimensiones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión general, audio ni otras capacidades especiales.
- Integración nativa con LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.

## Casos de uso

- Demostración reproducible de ACT con LeRobot: sirve como ejemplo completo de política entrenada y publicada en el Hub, con dataset, configuración y comandos de ejecución, para que un desarrollador nuevo en LeRobot replique el flujo de principio a fin.
- Prototipado de pick-and-place en laboratorio: con un brazo SO-100/SO-101 y una cámara frontal, el modelo ejecuta la tarea de coger y colocar un objeto, lo que permite validar la cadena hardware-software antes de invertir en datos propios.
- Base para fine-tuning con datos propios: al estar entrenado con LeRobot 0.7.2, se puede reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio del mismo formato y robot, usando esta política como punto de partida.
- Docencia y formación en aprendizaje por imitación: el tamaño reducido (51,67 M de parámetros) y la configuración documentada lo hacen adecuado para explicar el pipeline de teleoperación, grabación, entrenamiento y despliegue en un curso de robótica.
- Validación de infraestructura de inferencia en tiempo real: permite medir latencia y throughput a 30 FPS sobre una GPU de consumo y comprobar si el hardware cumple los requisitos de un bucle de control cerrado.
- Pruebas de integración con el ecosistema Hugging Face: útil para verificar la carga de políticas `lerobot` desde el Hub, la gestión de safetensors y la compatibilidad con los scripts `lerobot-rollout` en un entorno CI.
- Referencia para comparar variantes de ACT: al tener una configuración fija y conocida, sirve como línea base al evaluar cambios de arquitectura, aumentos de datos o distintas cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet") y no incluye tablas de tasa de éxito, MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,67 M de parámetros en safetensors, los pesos ocupan aproximadamente 0,2 GB en FP32. En la práctica, la VRAM vendrá dominada por el codificador visual y los buffers de inferencia, no por los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060, RTX 4060 o superior es más que adecuada. No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (script oficial de LeRobot), con `--policy.path=padmavathi241/act_pick_and_place_v4_front`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El modelo está pensado para operar a 30 FPS (frecuencia del dataset), pero no se publican mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `padmavathi241/act_pick_and_place_v4_front` | 51,67 M | ACT (LeRobot) | Pick and place, robot `so_follower` | no aplica | no disponible | Hugging Face Hub |
| Políticas ACT de referencia de LeRobot | no disponible | ACT (LeRobot) | Tareas diversas de manipulación | no aplica | según repositorio | Hugging Face Hub |
| Políticas Diffusion Policy | no disponible | Diffusion Policy | Manipulación visomotora | no aplica | según repositorio | Hugging Face Hub / papers |

No se dispone de datos de rendimiento comparables (tasas de éxito, latencia) para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, tipo de método y disponibilidad.

## Limitaciones y advertencias

- Sin licencia declarada: la model card indica "More Information Needed", por lo que no se puede asumir permiso para uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Sin evaluación publicada: no hay tasas de éxito en robot real, ni número de ensayos, ni condiciones de dificultad documentadas. No se puede afirmar que la política funcione de forma fiable.
- Sesgo de dataset: entrenada con 49 episodios de una única tarea, un único robot `so_follower` y una única cámara frontal. Es probable que no generalice a nuevas posiciones de objetos, iluminación, distractores u otros robots del mismo tipo.
- Dependencia de la cámara: la observación visual es una imagen frontal de 240x320; cambios de calibración, montaje o resolución pueden degradar el rendimiento.
- Sin capacidades de lenguaje: no es un modelo de texto, por lo que no aplican consideraciones de alucinación lingüística, pero sí el riesgo de acciones erróneas o inseguras en el robot.
- Riesgo físico: al tratarse de una política de control robótico, una ejecución incorrecta puede provocar colisiones o daños. Se recomienda supervisión humana y límites de seguridad en el robot.
- Fecha de creación futura en los metadatos (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.
- Sin datos de cuantización: no se documentan variantes GGUF, INT8 ni otras, lo que limita opciones de despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padmavathi241/act_pick_and_place_v4_front
- Dataset de entrenamiento: https://huggingface.co/datasets/padmavathi241/pick_and_place_v4_front
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=padmavathi241/pick_and_place_v4_front
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
