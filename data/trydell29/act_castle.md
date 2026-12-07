# trydell29/act_castle

## Resumen

`act_castle` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face Hub mediante la librería LeRobot. La desarrolla el usuario trydell29 y resuelve una tarea muy concreta de manipulación: "Castle kingside" sobre un robot `so_follower` (el seguidor del SO-100/LeRobot) con una única cámara en la muñeca. No es un modelo de lenguaje: es un controlador visuomotor que consume el estado articular y una imagen y emite comandos de acción.

El modelo tiene 51.668.614 parámetros y un repositorio de 0,2 GB, lo que lo sitúa en la liga de políticas ligeras que caben en cualquier GPU consumer e incluso pueden ejecutarse en tiempo real en CPU. ACT predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control, tal como describe el paper arXiv:2304.13705.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitation learning con LeRobot 0.7.0, desde la grabación de datos (29 episodios, 15.579 frames a 30 FPS) hasta el despliegue con `lerobot-rollout`. No obstante, es un modelo de un solo autor, sin licencia declarada, sin evaluación publicada y entrenado con un dataset muy pequeño, por lo que debe tratarse como una prueba de concepto y no como un componente de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el historial de observación es de un solo frame; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `wrist` (una cámara, 3×480×640) |
| Entrada de estado | `observation.state`, shape `(6,)` |
| Salida de acción | `action`, shape `(6,)` |
| Tarea entrenada | "Castle kingside" |
| Dataset de entrenamiento | trydell29/castle_20261207_131555 (29 episodios, 15.579 frames, 30 FPS) |
| Pasos de entrenamiento | 10.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visuomotora que predice secuencias cortas de acciones (chunks) condicionadas por la observación actual. La política combina un backbone visual que procesa la imagen de la muñeca (3×480×640) con un encoder del estado articular de 6 dimensiones, y un decoder que genera el chunk de acciones de 6 dimensiones. Esta formulación de chunking, descrita en arXiv:2304.13705, mitiga el problema de la predicción paso a paso, donde pequeños errores se acumulan y desestabilizan el control.

El entrenamiento se realizó con LeRobot 0.7.0 durante 10.000 pasos, batch de 8, AdamW con learning rate 1e-05 y semilla 1000, sobre el dataset `trydell29/castle_20261207_131555`. Ese dataset contiene 29 episodios y 15.579 frames grabados a 30 FPS mediante teleoperación, todos correspondientes a la tarea "Castle kingside". No se documenta el uso de RLHF, DPO ni aumento de datos, ni se especifica la composición exacta del dataset más allá de esos totales. Tampoco se detalla la innovación concreta de esta instancia (por ejemplo, si se aplicó decodificación especulativa o variantes de atención), por lo que debe asumirse la implementación estándar de ACT en LeRobot.

## Capacidades

- Control visuomotor de un robot `so_follower` a partir de una imagen de muñeca y el estado articular de 6 dimensiones.
- Predicción de chunks de acción de 6 dimensiones, lo que aporta estabilidad frente a la predicción paso a paso.
- Ejecución de la tarea concreta "Castle kingside" para la que fue entrenado; no generaliza a otras tareas sin reentrenamiento.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- Soporte de ejecución en tiempo real a 30 FPS (frecuencia de grabación del dataset).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de la tarea "Castle kingside" en un SO-100/LeRobot: el modelo ejecuta la política entrenada con `lerobot-rollout --policy.path=trydell29/act_castle --task="Castle kingside"`, adecuado para validar el pipeline completo de imitación en un banco de pruebas.
- Docencia y formación en imitation learning: sirve como ejemplo real y ligero (51,7 M de parámetros) para explicar ACT, el formato de datasets de LeRobot y el flujo de entrenamiento con `lerobot-train`.
- Prototipado rápido de nuevas tareas: partiendo de este repositorio como plantilla, se puede sustituir el dataset por uno propio y reentrenar con la misma configuración (10.000 pasos, batch 8, lr 1e-05) para una tarea distinta.
- Benchmark interno de políticas ligeras: al caber en GPU consumer, permite comparar latencia y estabilidad de ACT frente a otras políticas de LeRobot en el mismo hardware.
- Investigación sobre chunking de acciones: útil para estudiar empíricamente cómo el tamaño del chunk afecta a la estabilidad del control en robots de bajo coste.
- Demostración de manipulación en ferias o laboratorios: el modelo puede ejecutarse durante 60 segundos con `--duration=60` para mostrar la política en un robot físico sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 si se comparte con otros procesos, aunque es sobredimensionado para este modelo.
- Cabe en GPU consumer: sí, en prácticamente todas; incluso es viable en CPU para inferencia a 30 FPS dada la baja carga computacional.
- Opciones de despliegue: `lerobot-rollout` (vía LeRobot 0.7.0) es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones. El dataset se grabó a 30 FPS, lo que sugiere que el control debe operar a esa frecuencia, pero no se confirma el rendimiento real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_castle (este) | 51,7 M | 1 imagen 3×480×640 + estado (6,) | "Castle kingside" en `so_follower` | no disponible | Hugging Face, 0 descargas, 0 likes |
| ACT original (paper 2304.13705) | no disponible | no disponible | Manipulación genérica con teleoperación | no disponible | Paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, SmolVLA) | no disponible | no disponible | Manipulación con LeRobot | varía según repositorio | Hugging Face Hub |

No se dispone de datos de benchmarks ni de comparaciones cuantitativas con alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros estructurales y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 29 episodios de un único operador y una única tarea, la política hereda los sesgos de esa demostración (posiciones, velocidades y estilo de manipulación).
- Riesgo de sobreajuste: 15.579 frames y 29 episodios son un volumen muy reducido; es probable que el modelo no generalice a cambios de iluminación, posiciones de objetos o un robot distinto del mismo tipo.
- Sin evaluación publicada: no hay tasa de éxito ni número de ensayos, por lo que no se puede afirmar su fiabilidad en producción.
- Licencia no declarada: la model card indica "More Information Needed"; no se puede asumir uso comercial sin consultar al autor.
- Dependencia de hardware concreto: entrenado para `so_follower` con una cámara `wrist`; los nombres y shapes de las observaciones deben coincidir exactamente con los del repo.
- Sin capacidades lingüísticas ni de razonamiento: no es adecuado para tareas de texto, código, matemáticas o agentes conversacionales.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o inseguras si el modelo se ejecuta fuera de la distribución de entrenamiento.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trydell29/act_castle
- Dataset de entrenamiento: https://huggingface.co/datasets/trydell29/castle_20261207_131555
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=trydell29/castle_20261207_131555
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
