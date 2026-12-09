# ujheo/my_policy

## Resumen

`ujheo/my_policy` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario ujheo en Hugging Face mediante la librería LeRobot de Hugging Face, y está diseñado para controlar un robot seguidor de tipo `so_follower` equipado con dos cámaras (frontal y superior).

El modelo resuelve una tarea concreta y muy acotada: mover un bolígrafo sobre una mesa hasta una bandeja amarilla. Se entrenó a partir de un dataset de teleoperación de solo cinco episodios (2943 fotogramas a 30 FPS), por lo que debe entenderse como una política experimental de un único task, no como un modelo generalista de robótica.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo real de extremo a extremo del flujo de trabajo de LeRobot (grabación de datos, entrenamiento, publicación y despliegue); por otro, permite evaluar con rigor qué esperar de una política ACT con tan pocos datos. El checkpoint contiene 51.668.614 parámetros en formato safetensors y ocupa 1,7 GB en el repositorio. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; recibe instrucción de tarea como texto fijo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer diseñada para aprendizaje por imitación que predice *chunks* de acciones (secuencias cortas de comandos) en lugar de una única acción por paso, lo que reduce el error de acumulación y mejora la estabilidad del control. La política consume como entrada el estado del robot (`observation.state`, vector de 6 dimensiones) y dos flujos visuales de 480x640 píxeles (`observation.images.front` y `observation.images.top`), y produce una acción de 6 dimensiones. El modelo se entrenó con LeRobot 0.6.2 durante 8000 pasos, con batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000.

El dataset de entrenamiento es `ujheo/pen_one_20261023_161302`, compuesto por 5 episodios y 2943 fotogramas a 30 FPS, todos correspondientes a la tarea "Move one pen on desk into yellow tray". No se documenta composición adicional del dataset, aumento de datos ni fases de RLHF o DPO (no aplicables en este paradigma). La innovación técnica principal es precisamente el *action chunking* descrito en el paper de ACT, que permite al modelo generar trayectorias coherentes a partir de demostraciones escasas.

## Capacidades

- Control robótico de imitación para una tarea específica: mover un bolígrafo a una bandeja amarilla.
- Procesamiento multimodal de entrada: estado propioceptivo de 6 dimensiones más dos imágenes RGB de 480x640.
- Predicción de acciones de 6 dimensiones (típicamente articulaciones o efector final del `so_follower`).
- Ejecución autónoma en bucle mediante `lerobot-rollout` con la estrategia base.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de una celda de pick-and-place sencilla: la política puede recoger un objeto alargado (bolígrafo) y depositarlo en un contenedor designado, siempre que la escena y la iluminación se parezcan a las del dataset de entrenamiento.
- Prototipado rápido de flujos de imitación con LeRobot: sirve como referencia para validar la cadena completa de grabación, entrenamiento y despliegue en un robot `so_follower` antes de escalar a tareas más complejas.
- Docencia y divulgación en robótica: un ejemplo reproducible de ACT con solo cinco episodios permite explicar en clase los límites y el funcionamiento del aprendizaje por imitación.
- Benchmark interno de infraestructura: útil para medir latencia de inferencia, throughput de cámaras y estabilidad del bucle de control en un entorno real.
- Base para *fine-tuning*: el checkpoint puede servir como inicialización para tareas de manipulación similares con más datos, aprovechando que la licencia Apache 2.0 permite uso comercial y modificación.
- Pruebas de robustez y análisis de fallos: al ser una política con datos escasos, es un caso útil para estudiar cómo varía la tasa de éxito ante cambios de posición, iluminación o distracciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (ni número de ensayos, ni tasa de éxito). No se deben inferir cifras de rendimiento a partir del paper de ACT, ya que corresponden a otros datasets y configuraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en precisión completa (FP32) el peso ronda los 0,2 GB, y en FP16 aproximadamente 0,1 GB, por lo que el cuello de botella real es el procesamiento de las dos imágenes de 480x640, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia; se recomienda una RTX 3060/4060 o superior para mantener 30 FPS estables con dos cámaras.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 8 GB o más.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) es el método documentado; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de cámara y de la frecuencia de control del robot (el dataset se grabó a 30 FPS).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ujheo/my_policy | ACT | 51,7 M | estado (6) + 2 imágenes 480x640 | Apache 2.0 | Hugging Face, LeRobot |
| Políticas ACT de referencia en LeRobot | ACT | variable según configuración | estado + imágenes | Apache 2.0 | Hugging Face, LeRobot |
| Políticas Diffusion Policy | Diffusion Policy | variable | estado + imágenes | según implementación | Hugging Face, LeRobot |
| Políticas VLA (p. ej. familias tipo RT/pi) | transformer visión-lenguaje-acción | cientos de M a miles de M | imágenes + instrucción en lenguaje | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Entrenada con solo 5 episodios y 2943 fotogramas: la generalización es muy limitada y se espera un sobreajuste a posiciones, iluminación y fondo concretos.
- No hay evaluación publicada en robot real, por lo que la tasa de éxito es desconocida.
- La tarea está fijada a "Move one pen on desk into yellow tray"; no acepta instrucciones nuevas en lenguaje natural.
- Sensible a cambios de cámara, calibración del robot o disposición de la escena respecto a las demostraciones.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de acciones incoherentes o fuera de distribución.
- No hay información sobre sesgos demográficos o culturales porque no procesa lenguaje ni datos personales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no hay garantías del autor sobre seguridad física del robot.
- Para producción se recomienda validación exhaustiva en entorno real, límites de par y paradas de emergencia, dado que el modelo no incluye mecanismos de seguridad propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ujheo/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/ujheo/pen_one_20261023_161302
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ujheo/pen_one_20261023_161302
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
