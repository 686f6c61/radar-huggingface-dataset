# samuelajala01/so101-red-cube-act-150-30k

## Resumen

`so101-red-cube-act-150-30k` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario samuelajala01. El modelo aprende a resolver una única tarea de manipulación con un brazo robótico SO-101: coger un cubo rojo y depositarlo en una caja verde. En lugar de predecir una acción por paso, ACT predice fragmentos («chunks») de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad de la ejecución en robots reales.

La política consume el estado articular del robot (vector de 6 dimensiones) junto con dos cámaras (frontal y de muñeca, 480x640 RGB) y devuelve un vector de acción de 6 dimensiones a 30 FPS. Se entrenó durante 30 000 pasos sobre un dataset de 150 episodios y 26 688 frames teleoperados. Es relevante ahora porque ejemplifica el flujo completo de imitación extremo a extremo en hardware de bajo coste (SO-101), reproducible con los comandos de `lerobot-train` y `lerobot-rollout`, aunque su alcance es muy limitado: una sola tarea, un solo tipo de robot y sin métricas de evaluación publicadas.

El repositorio ocupa 3,7 GB y los pesos están en formato safetensors. No se especifican licencia ni idiomas, y no hay resultados de benchmarks ni tasas de éxito reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual y decodificador de acciones |
| Parametros totales | no disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (política de horizonte de acción por chunks; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entradas visión + estado) |
| Licencia | no disponible (la model card indica «More Information Needed») |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `front`, `wrist` (3, 480, 640) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Frecuencia de datos | 30 FPS |
| Pasos de entrenamiento | 30 000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer con codificación visual (dos vistas de cámara) y un decodificador que produce chunks de acciones de varios pasos en lugar de una acción individual. Esta formulación, propuesta en el paper arXiv:2304.13705, mitiga el problema de la predicción de una sola acción y suaviza el comportamiento del brazo al ejecutar trayectorias. La política está configurada para el robot `so_follower` con dos cámaras (`front` y `wrist`) y una salida de acción de 6 componentes, coherente con los grados de libertad del SO-101.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `samuelajala01/so101-red-cube-pick-150`: 150 episodios teleoperados, 26 688 frames a 30 FPS, con la tarea «Put the red cube in the green box». La configuración fue de 30 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composición adicional del dataset, aumento de datos, ni fases de RLHF/DPO (no aplicables en este tipo de política). Tampoco se detalla si se aplicó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Control robótico de manipulación para una tarea concreta: coger un cubo rojo y colocarlo en una caja verde.
- Política de imitación entrenada sobre datos teleoperados (no aprendizaje por refuerzo).
- Entrada multimodal: estado articular (6,) más dos imágenes RGB de 480x640 (cámara frontal y de muñeca).
- Salida de acciones continuas de 6 dimensiones a 30 FPS, adecuada para el brazo SO-101.
- Predicción por chunks de acciones (ACT), que aporta ejecución más estable que políticas paso a paso.
- Integración directa con LeRobot: `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No dispone de capacidades de lenguaje natural, tool calling, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Automatización de pick-and-place de laboratorio: el modelo recoge un cubo rojo y lo deja en una caja verde con el SO-101, reproduciendo la tarea para la que fue entrenado sin escribir controladores cinemáticos.
- Prototipado de pipelines de imitación extremo a extremo: sirve como referencia reproducible para validar el flujo de LeRobot (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`).
- Investigación en aprendizaje por imitación: punto de partida para comparar ACT frente a otras políticas (por ejemplo, difusión) sobre el mismo dataset de 150 episodios y 26 688 frames.
- Docencia y formación en robótica de bajo coste: permite mostrar a estudiantes cómo una política entrenada con teleoperación ejecuta una tarea real en un brazo SO-101.
- Base para fine-tuning en tareas similares: reentrenando con `lerobot-train` sobre nuevos datasets se puede adaptar el mismo pipeline a variantes de la tarea (posiciones, objetos, iluminación).
- Validación de hardware y calibración: usar la política como prueba de humo para verificar que el robot, las cámaras y los puertos están correctamente configurados antes de abordar tareas más complejas.
- Benchmark interno de latencia y estabilidad: al ser una tarea sencilla y acotada, facilita medir throughput de inferencia y comportamiento del controlador en el SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política (ni tasa de éxito, ni número de ensayos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 3,7 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible en la model card; al ser una política de imitación pequeña basada en transformer con dos cámaras, es habitual ejecutarla en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado por el autor; el pipeline de LeRobot permite `--policy.device=cuda` en el entrenamiento, lo que sugiere compatibilidad con GPU NVIDIA, sin modelo concreto especificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento), con soporte de cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponibles. La ejecución está pensada para 30 FPS, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `so101-red-cube-act-150-30k` (este) | ACT (transformer de imitación) | Pick-and-place de cubo rojo en caja verde con SO-101 | Estado (6,) + 2 cámaras 480x640 | no disponible | Hugging Face Hub, 0 descargas |
| Políticas ACT de LeRobot (referencia) | ACT | Tareas de manipulación diversas con SO-100/SO-101 | Estado + cámaras según configuración | según repositorio | Hugging Face Hub / LeRobot |
| Políticas de difusión de LeRobot | Diffusion Policy | Manipulación con datos teleoperados | Estado + cámaras | según repositorio | Hugging Face Hub / LeRobot |
| Otros modelos del mismo autor (`samuelajala01`) | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub |

No se dispone de cifras de rendimiento comparativas para este modelo ni para alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado para una única tarea («Put the red cube in the green box») y un único tipo de robot (`so_follower`). No generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito ni ensayos en robot real; el rendimiento en producción es desconocido.
- Licencia no especificada: la model card marca la licencia como «More Information Needed», por lo que el uso comercial no está autorizado de forma explícita.
- Dependencia de las cámaras y del estado articular: la política espera exactamente dos cámaras (`front`, `wrist`) a 480x640 y 30 FPS, y un vector de estado de 6 dimensiones; cambios en la configuración de hardware o en los nombres de las cámaras rompen la inferencia.
- Sensibilidad a condiciones no vistas: al entrenarse sobre 150 episodios, es probable que degrade con cambios de iluminación, posiciones de objetos, distractores o un robot distinto.
- Riesgo de alucinación en sentido amplio: como política de imitación puede ejecutar acciones erróneas o inseguras fuera de la distribución de entrenamiento; requiere supervisión en robot real.
- Sin soporte de lenguaje natural: no acepta instrucciones en texto ni ofrece explicaciones; el parámetro `--task` de `lerobot-rollout` es una etiqueta de tarea, no un prompt.
- Idiomas no aplicables: el modelo no procesa texto; la información de idiomas no está disponible porque no es relevante para su modalidad.
- Repositorio de 3,7 GB: conviene tener en cuenta el espacio en disco y el ancho de banda al descargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelajala01/so101-red-cube-act-150-30k
- Dataset de entrenamiento: https://huggingface.co/datasets/samuelajala01/so101-red-cube-pick-150
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=samuelajala01/so101-red-cube-pick-150
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento (IL): https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
