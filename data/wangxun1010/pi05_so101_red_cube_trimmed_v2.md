# wangxun1010/pi05_so101_red_cube_trimmed_v2

## Resumen

pi05_so101_red_cube_trimmed_v2 es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario wangxun1010 en Hugging Face. Se trata de un fine-tuning del modelo base pi05_so101_red_cube, que a su vez deriva de π₀.₅ (Pi05) de Physical Intelligence, un modelo diseñado para generalización en entornos abiertos que evoluciona π₀ hacia situaciones y entornos no vistos durante el entrenamiento. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence.

El modelo está especializado en una única tarea de manipulación robótica: "Pick the red cube and place it to the black area" (coger el cubo rojo y colocarlo en la zona negra), ejecutada sobre un robot SO-101 (so_follower) con dos cámaras (muñeca y vista superior). Consume observaciones de estado de 6 dimensiones e imágenes de 480x640 y produce acciones de 6 dimensiones. Con 4.143.404.816 parámetros y un tamaño de repositorio de 9,4 GB, es un modelo de gran tamaño para robótica de imitación.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación derivado de un fine-tuning con solo 50 episodios y 19.627 fotogramas a 30 FPS, sin resultados de evaluación publicados. No es un modelo de propósito general ni un modelo de lenguaje; es una política de control robótico entrenada para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), implementación LeRobot/OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (Pi05), un modelo de visión-lenguaje-acción de Physical Intelligence orientado a la generalización en entornos abiertos. La implementación concreta es la de LeRobot, adaptada del repositorio OpenPI. La arquitectura combina percepción visual (dos cámaras: muñeca y vista superior, con entradas de 3x480x640), estado propioceptivo del robot (vector de 6 dimensiones) y generación de acciones (vector de 6 dimensiones). No se dispone de detalles sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset original de Pi05.

El fine-tuning se realizó sobre el dataset wangxun1010/so101-red-cube_trimmed_v2, compuesto por 50 episodios y 19.627 fotogramas a 30 FPS, con una única tarea. La configuración de entrenamiento fue: 1500 pasos, batch size de 8, optimizador AdamW, learning rate de 1e-05, semilla 1000 y LeRobot versión 0.7.1. No se especifica si hubo RLHF, DPO u otras técnicas de alineación; al tratarse de imitación robótica, lo habitual sería aprendizaje por imitación supervisado, pero no se confirma en la información disponible.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot SO-101 (so_follower) a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente imágenes de muñeca y vista superior a 480x640.
- Ejecución de una tarea específica de pick-and-place: "Pick the red cube and place it to the black area".
- Aprendizaje por imitación: política entrenada a partir de demostraciones humanas (50 episodios).
- Integración con LeRobot: compatible con las herramientas lerobot-rollout y lerobot-train.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking, visión general o audio.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como ejemplo reproducible de fine-tuning de π₀.₅ sobre un robot SO-101 con un dataset pequeño, útil para estudiar el flujo completo de LeRobot (grabación, entrenamiento, despliegue).
- Automatización de pick-and-place en laboratorio: ejecución de la tarea de coger un cubo rojo y depositarlo en una zona negra en un entorno controlado, con dos cámaras para percepción.
- Benchmark de políticas VLA: comparación de la calidad de políticas entrenadas con distintos datasets o hiperparámetros sobre la misma tarea y robot.
- Docencia y formación en robótica: ejemplo práctico de pipeline de imitación con LeRobot para estudiantes que dispongan de un SO-101.
- Prototipado de control visual: validación de la integración de cámaras de muñeca y vista superior en un lazo de control a 30 FPS.
- Base para nuevos fine-tunings: punto de partida (junto con el modelo base pi05_so101_red_cube) para entrenar variantes sobre otras tareas u objetos.
- Reproducción de experimentos: al estar publicados dataset, configuración y comandos, permite reproducir el entrenamiento y el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.143.404.816 parámetros en safetensors (probablemente fp32 o bf16), el peso de los parámetros ronda los 8-16 GB, por lo que se requiere una GPU con al menos 16-24 GB de VRAM para inferencia en precisión nativa, sin contar activaciones ni el modelo visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB), A100 (40/80 GB) o H100 serían adecuadas.
- ¿Cabe en consumer GPU? Probablemente en GPUs de gama alta con 24 GB o más (RTX 3090/4090), aunque no está confirmado ni se documentan cuantizaciones.
- Opciones de despliegue: LeRobot (lerobot-rollout para ejecución, lerobot-train para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de política robótica de este tipo.
- Latencia y throughput: no disponibles. El dataset se grabó a 30 FPS, lo que sugiere que el lazo de control opera a esa frecuencia, pero no se confirma el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_so101_red_cube_trimmed_v2 | 4.143.404.816 | no disponible | Pick-and-place cubo rojo (SO-101) | gemma | Hugging Face |
| pi05_so101_red_cube (modelo base) | no disponible | no disponible | Pick-and-place cubo rojo (SO-101) | gemma | Hugging Face |
| π₀.₅ (Pi05) original | no disponible | no disponible | VLA generalista | no disponible | OpenPI / Physical Intelligence |

No se dispone de datos de rendimiento comparativo entre estos modelos. La comparativa se limita a la relación de fine-tuning y a la tarea objetivo.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("Pick the red cube and place it to the black area") y no generaliza a otras tareas sin nuevo fine-tuning.
- Dataset muy pequeño: solo 50 episodios y 19.627 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación, objetos o distractores.
- Sin evaluación publicada: no hay tasas de éxito ni resultados de benchmarks, por lo que se desconoce su fiabilidad real en producción.
- Dependencia de hardware específico: requiere un robot SO-101 (so_follower) y dos cámaras con nombres e índices concretos (wrist y top) a 480x640 y 30 FPS.
- Licencia gemma: conviene revisar los términos de la licencia Gemma para uso comercial y redistribución, ya que impone restricciones y obligaciones específicas.
- Riesgo de alucinación y fallos de control: como política de imitación, puede producir acciones erróneas ante entradas fuera de distribución; no hay mecanismos de seguridad documentados.
- Idiomas: no aplica ni se documenta soporte lingüístico; la tarea se especifica en inglés en los comandos.
- Sin información sobre cuantización ni despliegue optimizado: no se documentan alternativas de bajo consumo de VRAM.
- Repositorio con 0 descargas y 0 likes: modelo de muy reciente creación y sin validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wangxun1010/pi05_so101_red_cube_trimmed_v2
- Modelo base: https://huggingface.co/wangxun1010/pi05_so101_red_cube
- Dataset: https://huggingface.co/datasets/wangxun1010/so101-red-cube_trimmed_v2
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wangxun1010/so101-red-cube_trimmed_v2
- Blog de π₀.₅ (Pi05): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
