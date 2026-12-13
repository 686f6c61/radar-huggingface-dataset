# SamShumChun/lerobot_sayhi_pose_c_smolvla_1

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y de estado, y publicado en el artículo arXiv 2506.01844. Este repositorio concreto, `SamShumChun/lerobot_sayhi_pose_c_smolvla_1`, es un fine-tuning del checkpoint base `lerobot/smolvla_base` realizado por un tercero (SamShumChun) sobre un dataset propio de 16 episodios para la tarea "sayhi", orientado a un robot tipo `so_follower` (SO-100/SO-101 de bajo coste).

El modelo resuelve el problema de la imitación visual-a-acción en hardware asequible: consume tres cámaras RGB de 256x256 y un vector de estado articular de 6 dimensiones, y emite un vector de acción de 6 dimensiones a 30 FPS. Con 450 millones de parámetros y pesos en safetensors, está pensado para inferencia en GPU de consumo, lo que lo hace relevante para prototipado rápido de políticas robóticas sin infraestructura de datacenter.

Es importante subrayar que se trata de una política de imitación altamente especializada, no de un modelo de propósito general: solo ejecuta la tarea para la que fue entrenada y su utilidad fuera de ese contexto es prácticamente nula. La licencia Apache 2.0 facilita su reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA); detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico de propósito general; la tarea se especifica como "sayhi") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Cámaras | front (la model card lista tres entradas visuales: camera1, camera2, camera3, 3x256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Tamaño del repositorio | 1,8 GB |
| Dataset de entrenamiento | SamShumChun/lerobot_sayhi_dataset_a_20261114_124837 (16 episodios, 6973 frames, 30 FPS) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina percepción visual y comprensión del lenguaje de la tarea con la generación directa de acciones motoras, siguiendo el enfoque descrito en el artículo arXiv 2506.01844. El objetivo declarado del método es alcanzar rendimiento competitivo con un coste computacional reducido, de forma que pueda desplegarse en hardware de consumo. La información disponible no detalla el número de capas, el codificador visual concreto ni el mecanismo de fusión multimodal, por lo que esos extremos quedan como no disponibles.

El fine-tuning de este repositorio se realizó con LeRobot 0.7.2 sobre el dataset `lerobot_sayhi_dataset_a_20261114_124837`, compuesto por 16 episodios y 6973 frames grabados a 30 FPS para la tarea "sayhi". La configuración de entrenamiento fue de 200 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. Se trata, por tanto, de un ajuste muy corto sobre el checkpoint base, no de un entrenamiento desde cero; no se documenta en la información proporcionada el uso de RLHF, DPO ni ninguna etapa de alineación adicional.

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual multivista: procesa tres cámaras RGB con resolución de entrada de 256x256 píxeles.
- Condicionamiento por tarea en lenguaje: la política recibe una descripción textual de la tarea (en este caso "sayhi") para seleccionar el comportamiento.
- Ejecución de la tarea "sayhi" (saludo) aprendida del dataset de demostraciones.
- Inferencia en hardware de consumo, según la motivación del método SmolVLA.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto, código ni matemáticas; no es un modelo de lenguaje de propósito general.

## Casos de uso

- Prototipado de políticas de imitación en robots SO-100/SO-101: sirve como punto de partida para validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) en un robot de bajo coste antes de invertir en datasets mayores.
- Demostración de saludo interactivo en ferias o laboratorios: la política ejecuta el gesto "sayhi" de forma autónoma durante una duración configurable con `--duration`, útil para exhibiciones de robótica educativa.
- Base para fine-tuning con datos propios: al estar publicada con Apache 2.0 y derivar de `lerobot/smolvla_base`, puede reentrenarse con `lerobot-train` sobre nuevos datasets y servir de plantilla de configuración (batch size, learning rate, pasos) para experimentos similares.
- Investigación en aprendizaje por imitación con pocos datos: con solo 16 episodios y 200 pasos de entrenamiento, es un caso de estudio reproducible sobre qué nivel de comportamiento se obtiene con datasets mínimos.
- Evaluación comparativa de métodos VLA: permite contrastar SmolVLA frente a otras políticas de LeRobot en la misma tarea y robot, midiendo tasa de éxito en el mundo real.
- Integración en pipelines de investigación reproducibles: al fijar semilla (1000), versión de LeRobot (0.7.2) y configuración de entrenamiento, el repositorio documenta los parámetros exactos necesarios para replicar el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet"), por lo que no existen tasas de éxito medidas en robot real para la tarea "sayhi".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (precisión probable de 16 bits, ~0,9 GB de pesos) y el repositorio de 1,8 GB, es esperable que quepa en GPUs de consumo con 8 GB o menos, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponible en la información proporcionada; el método SmolVLA se presenta como desplegable en hardware de consumo.
- Cabe en GPU de consumo: sí, según la motivación del método; modelos concretos no especificados.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` (estrategia `base`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el dataset y las cámaras operan a 30 FPS, lo que marca el ritmo de control esperado, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lerobot_sayhi_pose_c_smolvla_1 (este) | 450 M | no aplica | Política VLA para "sayhi" en so_follower | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información proporcionada | no aplica | Modelo base VLA de propósito general para fine-tuning | no disponible en la información proporcionada | Hugging Face |
| Otras políticas de LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no aplica | Políticas de imitación para robots | no disponible | Ecosistema LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "sayhi" con un robot `so_follower` y una configuración de cámaras concreta; no generaliza a otras tareas, objetos ni robots.
- Dataset muy reducido: 16 episodios y 6973 frames, con solo 200 pasos de entrenamiento, lo que limita la robustez frente a variaciones de iluminación, posición de objetos o distractores.
- Sin evaluación publicada: no hay tasas de éxito medidas, por lo que se desconoce su fiabilidad real en producción.
- Dependencia de la configuración de hardware: los nombres e índices de cámara deben coincidir exactamente con las claves de observación del entrenamiento (`observation.images.camera1/2/3`), y el robot debe ser `so_follower`; cualquier desviación invalida la política.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones erráticas o inseguras fuera de la distribución de los datos de entrenamiento; requiere supervisión y paradas de emergencia en robot real.
- Sesgos: no documentados en la información proporcionada; al derivar de un dataset de un único operador y entorno, es probable un sesgo hacia esas condiciones concretas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene verificar la licencia del modelo base `lerobot/smolvla_base` antes de un despliegue comercial.
- Idiomas: no aplica como modelo lingüístico; la única instrucción de tarea documentada es "sayhi".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c_smolvla_1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
