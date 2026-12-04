# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_lerobot_default-steps30k-decay30k

## Resumen

Este repositorio contiene un fine-tuning de π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado por Physical Intelligence, adaptado a la librería LeRobot de Hugging Face. El modelo ha sido especializado por team-sobits para una única tarea de manipulación robótica: lanzar una lata de tomate a una papelera, sobre un robot de tipo manipulador móvil con dos cámaras (cabeza y mano izquierda). Se trata, por tanto, de una política de imitación entrenada sobre 200 episodios de demostración simulada, no de un modelo de lenguaje de propósito general.

El interés de esta ficha es doble: por un lado, documenta un caso concreto de despliegue de π₀.₅ en un dominio acotado; por otro, sirve como ejemplo de cómo se publican políticas LeRobot en el Hub con su dataset asociado, configuración de entrenamiento y pipeline de ejecución. El modelo base π₀.₅ está diseñado por Physical Intelligence para generalización en entornos abiertos, pero este checkpoint concreto hereda esa arquitectura y la restringe a la distribución de datos del dataset de entrenamiento.

El checkpoint se entrenó durante 30 000 pasos con batch size 20, learning rate 2,5e-05 y optimizador AdamW, partiendo de `lerobot/pi05_base`. La licencia es Apache 2.0 y el formato de pesos es safetensors dentro del ecosistema LeRobot. No se han publicado resultados de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅, implementación LeRobot adaptada de OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot soporta carga en FP32/BF16 según dispositivo) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo LeRobot) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | mobile_manipulator |
| Camaras | head_camera (3, 480, 640), hand_left_camera (3, 400, 640) |
| Entrada de estado | observation.state, shape (20,) |
| Salida de accion | action, shape (20,) |
| Dataset de entrenamiento | team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep |
| Episodios / frames | 200 episodios, 48 141 frames, 10 FPS |
| Tarea | "Throw the tomato can into the trash bin" |
| Pasos de entrenamiento | 30 000 |
| Batch size | 20 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Seed | 1000 |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del VLA π₀.₅ de Physical Intelligence, cuya implementación en LeRobot se adapta del repositorio OpenPI. π₀.₅ es la evolución de π₀ orientada a generalización en entornos abiertos: combina un backbone de visión-lenguaje con un cabezal de acciones que produce vectores de control continuo. En este checkpoint, la entrada son dos flujos de imagen (cámara de cabeza a 480×640 y cámara de mano izquierda a 400×640) más un vector de estado de 20 dimensiones, y la salida es un vector de acción de 20 dimensiones, típico de un manipulador móvil con base, brazo y pinza.

El entrenamiento es de imitación supervisada sobre 200 episodios (48 141 frames a 10 FPS) de una única tarea simulada. No hay indicios en la model card de RLHF, DPO ni de mezcla con datasets adicionales: es un fine-tuning puro desde `lerobot/pi05_base`. La configuración es la estándar por defecto de LeRobot para π₀.₅ (AdamW, lr 2,5e-05, batch 20, 30 000 pasos), lo que sugiere un ajuste sin búsqueda extensa de hiperparámetros. La model card no documenta innovaciones técnicas adicionales ni detalles del backbone más allá de la referencia al blog de π₀.₅ y a OpenPI.

## Capacidades

- Control robótico de manipulador móvil: genera acciones de 20 dimensiones a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente cámara de cabeza y cámara de mano izquierda.
- Ejecución de una tarea específica de pick-and-place: "Throw the tomato can into the trash bin".
- Política de imitación entrenada en simulación (sim-pnp), pensada para evaluación en el mismo entorno simulado.
- Integración nativa con LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras capacidades fuera del pipeline VLA.

## Casos de uso

- Evaluación de políticas VLA en simulación: usar `lerobot-rollout` con `--strategy.type=base` para ejecutar la política durante un tiempo acotado (`--duration=60`) y medir la tasa de éxito en la tarea de lanzar la lata a la papelera.
- Reproducción de experimentos de imitación: servir como referencia reproducible de un fine-tuning de π₀.₅ con 200 episodios y 30 000 pasos, útil para comparar configuraciones de entrenamiento en LeRobot.
- Benchmark interno de pipelines de datos: el dataset asociado (48 141 frames, 10 FPS) permite probar herramientas de visualización y curación de datos robóticos antes de escalar a datasets mayores.
- Base para fine-tuning posterior: al partir de `lerobot/pi05_base` y estar en formato LeRobot, se puede reutilizar como inicialización para tareas de manipulación relacionadas con recogida y depósito de objetos.
- Docencia y formación en robótica de imitación: ejemplo completo de model card, dataset y comandos CLI para enseñar el flujo end-to-end de LeRobot.
- Pruebas de integración hardware-software: validar la conexión de cámaras, la calibración del manipulador móvil y el matching de nombres de cámaras con las claves de observación del modelo.
- Prototipado de tareas de recogida de residuos: punto de partida para políticas de clasificación y depósito de objetos en entornos simulados de hogar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación con la plantilla vacía y la frase "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del tamaño del backbone π₀.₅ y del tipo de precisión (FP32/BF16). El repo ocupa 0,0 GB en el Hub, lo que sugiere pesos ligeros o aún no materializados, pero no permite estimar VRAM con rigor.
- GPU recomendadas: no disponible. Para VLA con dos flujos de imagen a 480×640 y 400×640 se recomienda, como mínimo, una GPU con suficiente memoria para el backbone y los dos encoders visuales; sin datos oficiales no se puede concretar modelo.
- ¿Cabe en GPU de consumo? no disponible. LeRobot soporta `--policy.device=cuda`, por lo que una GPU NVIDIA consumer con VRAM suficiente podría ejecutarlo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`), con soporte de `--policy.device=cuda`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La frecuencia de entrenamiento es 10 FPS, pero no se especifica la frecuencia de control en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/...pi05...tomato_trash | no disponible | no disponible | Lanzar lata a papelera (sim) | Apache 2.0 | Hugging Face (25 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista (base) | no disponible en la informacion | Hugging Face |
| π₀ (Pi0) original | no disponible | no disponible | VLA generalista | no disponible en la informacion | OpenPI / Physical Intelligence |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no se han publicado métricas de éxito ni especificaciones de parámetros para este checkpoint ni para el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea ("Throw the tomato can into the trash bin") y sobre datos simulados; no se espera generalización a objetos, posiciones o entornos no vistos.
- Sin resultados de evaluación publicados: no hay evidencia de tasa de éxito ni de robustez ante cambios de iluminación, distractores o posiciones iniciales.
- Dependencia estricta de los nombres y formas de las cámaras (`head_camera`, `hand_left_camera`) y del vector de estado de 20 dimensiones; un robot con otra configuración requerirá reentrenamiento o adaptación.
- Riesgo de sobreajuste al dataset de 200 episodios y a la física del simulador; el sufijo "sim-pnp" indica simulación, no despliegue real validado.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código, matemáticas ni tareas de razonamiento simbólico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y la implementación OpenPI pueden tener condiciones propias que conviene revisar antes de producción.
- Sin información sobre sesgos, alucinación (en el sentido de acciones erróneas) ni limitaciones idiomáticas; al ser un modelo de control, el riesgo relevante es la ejecución de acciones inseguras en el robot.
- Repo con 0,0 GB y 0 likes: señales de un artefacto reciente o incompleto; conviene verificar la integridad de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_lerobot_default-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
