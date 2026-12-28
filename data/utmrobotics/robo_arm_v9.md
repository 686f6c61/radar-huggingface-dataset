# utmRobotics/ROBO_ARM_v9

## Resumen

ROBO_ARM_v9 es una política de imitación (imitation learning) basada en Action Chunking with Transformers (ACT), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario utmRobotics. El modelo no es un modelo de lenguaje: es un controlador robótico que, a partir de una imagen de muñeca de 240x320 píxeles y del estado articular de 9 dimensiones de un brazo SO-101, predice un chunk de acciones de 6 dimensiones para ejecutar la tarea de clasificación de cubos por color.

Su relevancia es práctica y acotada: demuestra el flujo completo de entrenamiento de políticas con LeRobot sobre hardware asequible (robot `so101_follower`) y datos teleoperados propios (480 episodios, 35 026 frames a 30 FPS). ACT es un método consolidado (arXiv 2304.13705) que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación.

El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51 671 686 parámetros de pesos completos. No hay licencia, idiomas ni resultados de evaluación declarados, ni tampoco descargas o likes, lo que indica que es un artefacto experimental recién subido (creado y actualizado el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.671.686 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada visual fija 3x240x320 más estado de 9 dimensiones) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so101_follower |
| Camaras | wrist (3x240x320) |
| Entrada | observation.state (9), observation.images.wrist (3x240x320) |
| Salida | action (6) |
| Dataset de entrenamiento | utmRobotics/so101_color_sort_v9 (480 episodios, 35 026 frames, 30 FPS) |
| Tarea | "Sort the coral red, teal, and royal blue cubes into their matching colored zones." |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice chunks de acciones cortas en lugar de un único paso. La política consume una observación compuesta: el estado articular del brazo `so101_follower` (vector de 9 dimensiones) y una imagen de la cámara de muñeca (`wrist`, 3 canales x 240 x 320 píxeles), y produce un vector de acción de 6 dimensiones. El entrenamiento se realizó con LeRobot 0.7.1 durante 35 000 pasos, con batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000.

Los datos provienen de teleoperación sobre el dataset `utmRobotics/so101_color_sort_v9`: 480 episodios, 35 026 frames a 30 FPS, dedicados a una única tarea de clasificación de cubos por color (coral red, teal y royal blue). No se documentan detalles sobre composición del dataset, aumentos de datos, uso de RLHF/DPO (no aplica en este paradigma) ni innovaciones adicionales más allá del chunking de acciones descrito en el paper de ACT.

## Capacidades

- Generación de acciones robóticas en chunks (no paso a paso) para el brazo `so101_follower`.
- Control de manipulación a partir de una única cámara de muñeca (`wrist`) y del estado articular de 9 dimensiones.
- Ejecución de una tarea concreta: clasificar cubos de color (coral red, teal, royal blue) en sus zonas correspondientes.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta thinking mode, visión genérica, audio ni otras modalidades más allá de la imagen de muñeca.

## Casos de uso

- Clasificación de objetos por color en laboratorio: el modelo ejecuta la tarea de ordenar cubos coral red, teal y royal blue en sus zonas, usando la imagen de muñeca y el estado del brazo para generar acciones de 6 dimensiones. Es adecuado porque el dataset de entrenamiento cubre exactamente esa tarea con 480 episodios.
- Reproducción de experimentos de imitation learning con LeRobot: sirve como punto de partida para validar el pipeline `lerobot-train` y `lerobot-rollout` en hardware SO-101 antes de escalar a tareas propias.
- Benchmark de políticas ACT en robótica de bajo coste: permite comparar curvas de entrenamiento y comportamiento del brazo SO-101 frente a otras políticas entrenadas con el mismo dataset o configuraciones similares.
- Prototipado de pick-and-place con una sola cámara: al depender solo de la vista de muñeca, se puede desplegar en montajes donde no hay cámara externa, simplificando la instalación física.
- Educación y demostraciones: el modelo se ejecuta con el comando `lerobot-rollout` y una duración configurable (por ejemplo 60 s), lo que facilita demostraciones reproducibles en clase o talleres.
- Reentrenamiento con datos propios: la configuración de entrenamiento (35 000 pasos, batch 32, lr 1e-05, AdamW) sirve como receta base para entrenar políticas ACT sobre nuevos datasets de teleoperación del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas del mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada. Con 51 671 686 parámetros en safetensors (0,2 GB de repositorio), la huella en memoria de los pesos es del orden de cientos de MB en fp32; la activación adicional depende del tamaño del chunk y del batch, no especificados.
- GPU recomendadas: no disponible. El autor no indica GPU concreta; la configuración de entrenamiento usa `--policy.device=cuda`.
- Cabida en GPU de consumo: por el tamaño de pesos (0,2 GB), es razonable esperar que quepa en GPU de consumo con varios GB de VRAM, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=utmRobotics/ROBO_ARM_v9`); no se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponible. La única referencia temporal es la tasa de captura del dataset (30 FPS) y la duración de ejemplo de 60 s en el comando de rollout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| utmRobotics/ROBO_ARM_v9 (ACT) | 51.671.686 | Imagen 3x240x320 + estado 9 | Sin evaluación publicada | No disponible | Hub de Hugging Face (0 descargas, 0 likes) |
| Políticas ACT de referencia en LeRobot | no disponible | Configurable | No disponible en esta ficha | Según repositorio | Documentación y ejemplos de LeRobot |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | Configurable | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos de benchmarks ni de parámetros de modelos comparables en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: la model card marca "[More Information Needed]", por lo que el uso comercial queda sin marco legal claro hasta que el autor la defina.
- Sin evaluación: no hay tasa de éxito ni número de trials, así que no se puede afirmar robustez en robot real.
- Tarea única: entrenado solo para clasificar cubos coral red, teal y royal blue; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Dependencia de una sola cámara de muñeca: la percepción se limita a la vista `wrist` a 240x320, sensible a oclusiones y cambios de iluminación no representados en el dataset.
- Sin idiomas ni capacidades de lenguaje: no debe usarse como modelo conversacional, de código ni de razonamiento.
- Riesgo de alucinación en el sentido de acciones erróneas: como política de imitación, puede producir trayectorias fuera de distribución ante posiciones de objetos o distractores no vistos en los 480 episodios.
- Configuración del entorno: el comando de despliegue requiere ajustar `--robot.port` y los nombres/índices de cámara a la máquina local; los nombres de cámara deben coincidir con las claves de observación del entrenamiento (`wrist`).
- Repositorio recién creado con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni incidencias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v9
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v9
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v9
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
