# SFAgen/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32` es un modelo de política viso-lenguaje-acción (VLA) basado en SmolVLA, publicado por el usuario SFAgen y entrenado con la librería LeRobot. Se trata de un fine-tuning de `lerobot/smolvla_base` orientado a una tarea robótica concreta: apilar dos cuencos de tamaño medio sobre una mesa, usando un brazo robótico con tres cámaras (una cenital y dos en las muñecas).

SmolVLA, presentado en el artículo arXiv 2506.01844, propone un VLA compacto que reduce el coste computacional y puede desplegarse en hardware de consumo, a diferencia de VLA de gran escala como OpenVLA o modelos basados en LLM de miles de millones de parámetros. Esta variante concreta cuenta con unos 450 millones de parámetros y un repositorio de 0,9 GB en formato safetensors.

Su relevancia actual radica en que ejemplifica el flujo completo de imitación robótica reproducible con LeRobot: dataset público, configuración de entrenamiento documentada (20.000 pasos, batch 32, AdamW, lr 1e-4) y comandos de despliegue listos para usar. Es una política de nicho, no un modelo de propósito general, y no incluye resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; transformer con encoder visual y flujo de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control por paso, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (precisión no especificada en la información) |
| Idiomas soportados | No disponibles (las instrucciones de tarea se proporcionan en inglés en el ejemplo de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot (versión de entrenamiento 0.6.2) |
| Pipeline | robotics |
| Tipo de robot | arm |
| Cámaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | 3 cámaras, shape (3, 256, 256) cada una |
| Salida de acción | action, shape (14,) |
| Dataset de entrenamiento | ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam |
| Episodios / frames | 49 episodios, 15.558 frames, 30 FPS |
| Tarea | "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it." |
| Pasos de entrenamiento | 20.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Seed | 1000 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, un VLA compacto de la familia SmolVLA descrita en el artículo arXiv 2506.01844. La arquitectura combina un encoder visual que procesa tres vistas de 256x256 píxeles, un componente de lenguaje para condicionar la tarea y un cabezal de política que genera un vector de acción de 14 dimensiones a partir del estado del robot (6 dimensiones) y de las imágenes. SmolVLA se caracteriza por su tamaño reducido y por estar diseñado para inferencia en hardware de consumo, algo poco habitual en VLA de gran escala.

El entrenamiento se realizó mediante imitación supervisada sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam`, con 49 episodios y 15.558 frames a 30 FPS (unos 8,6 minutos de datos de demostración). La configuración documentada es de 20.000 pasos con batch 32, optimizador AdamW y learning rate 1e-4, usando LeRobot 0.6.2. No se documenta en la información disponible si hubo aumentos de datos, regularización, fases de RLHF/DPO ni detalles del dataset más allá del conteo de episodios y frames. Tampoco se especifica la composición del dataset ni el número total de tokens o muestras efectivas vistas.

## Capacidades

- Control robótico de imitación: genera acciones de 14 dimensiones para un brazo robótico a partir de observaciones visuales y de estado.
- Percepción multi-cámara: consume simultáneamente tres vistas (cenital y dos de muñeca) de 256x256.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como texto en el campo `task` del comando de despliegue.
- Ejecución de una tarea específica: apilar dos cuencos de tamaño medio.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No dispone de capacidades de generación de texto libre, razonamiento general, código, matemáticas, tool calling, agentes multi-paso ni visión generalista fuera del bucle de control robótico.
- Capacidades multilingües: no disponibles; la tarea de ejemplo está en inglés.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de partida reproducible para estudiar el fine-tuning de SmolVLA en una tarea de manipulación concreta, con configuración de entrenamiento documentada y dataset público.
- Replicación de experimentos: permite reproducir el entrenamiento con `lerobot-train` y el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam` para validar resultados o comparar hiperparámetros.
- Benchmarking de políticas VLA compactas: al ser un fine-tuning de `lerobot/smolvla_base`, puede usarse como referencia para comparar variantes de SmolVLA en tareas de apilamiento.
- Despliegue en un brazo robótico de laboratorio: con `lerobot-rollout` y tres cámaras configuradas, se puede ejecutar la política en un brazo físico durante 60 segundos para observar el comportamiento en el mundo real.
- Base para transferencia a tareas relacionadas: el checkpoint puede servir como inicialización para fine-tunings en tareas de manipulación similares (apilamiento de objetos), reduciendo el coste de entrenamiento desde el modelo base.
- Docencia y formación en robótica: el flujo completo (dataset, entrenamiento, rollout) es un ejemplo didáctico de un pipeline de aprendizaje por imitación con LeRobot.
- Evaluación de robustez ante variaciones de escena: útil para estudiar cómo se degrada una política entrenada con 49 episodios ante cambios de posición, iluminación o distractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política. No hay datos de tasa de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros, una estimación razonable en fp16 ronda 1 GB de pesos, pero no se documenta la precisión de los pesos ni el consumo real.
- GPU recomendadas: no disponibles. SmolVLA se describe en el artículo como desplegable en hardware de consumo, pero la model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: plausible según la descripción de SmolVLA, pero sin datos verificados en esta ficha.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecución en robot; `lerobot-train` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas de inferencia de LLM, no de políticas VLA).
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS según la tasa de captura del dataset, pero no se confirma la frecuencia de inferencia real.
- Almacenamiento: repositorio de 0,9 GB en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / control | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32 | 450 M | Política por paso, 3 cámaras 256x256, acción (14,) | Sin evaluación publicada | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | No disponible en la información | Base SmolVLA | No disponible | No disponible en la información | Hugging Face |
| Otras políticas LeRobot fine-tuned | No disponible | Depende de la tarea | No disponible | Varía | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas como OpenVLA u otras políticas VLA; la información proporcionada solo cubre este checkpoint y su modelo base.

## Limitaciones y advertencias

- Entrenado con solo 49 episodios y 15.558 frames: alta probabilidad de sobreajuste a la escena y posiciones concretas del dataset.
- Sin resultados de evaluación publicados: no hay evidencia de tasa de éxito en el mundo real.
- Tarea única: la política está especializada en apilar dos cuencos de tamaño medio; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de las cámaras: requiere exactamente las tres vistas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) con los nombres y resolución de observación esperados; cambios en la configuración de cámaras invalidan la política.
- Dependencia del robot: entrenado para un tipo de robot `arm` con estado de 6 dimensiones y acción de 14 dimensiones; no es portable a otras morfologías sin fine-tuning.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras: como toda política de imitación, puede producir trayectorias fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Sesgos: no documentados; el dataset proviene de un único entorno de simulación o captura (RobotWin, según el nombre del dataset), lo que puede introducir sesgo de dominio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en esta información.
- Idiomas: la instrucción de tarea del ejemplo está en inglés; no se documenta soporte multilingüe.
- Repositorio sin tracción (0 descargas, 0 likes): no hay comunidad que haya validado el checkpoint.
- La model card incluye un comando de ejemplo con `--policy.path=ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32`, que no coincide con el ID del repositorio actual (`SFAgen/...`); conviene verificar la ruta antes de ejecutar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam
- Artículo SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
