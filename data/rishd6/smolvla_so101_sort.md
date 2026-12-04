# rishd6/smolvla_so101_sort

## Resumen

SmolVLA SO101 Sort es un modelo de visión-lenguaje-acción (VLA) compacto, resultado del ajuste fino de `lerobot/smolvla_base` sobre un conjunto de datos propio de manipulación robótica. Lo desarrolla el usuario rishd6 y está pensado para controlar un brazo robótico de tipo `so_follower` (SO-101) en una tarea concreta de clasificación de cubos: colocar un cubo rojo o azul en una caja verde. El modelo consume el estado articular (6 dimensiones) y hasta cuatro flujos de imagen (dos cámaras de 256x256 y una de 480x640) y produce un vector de acción de 6 dimensiones.

La relevancia de este modelo radica en su tamaño reducido: 450.046.176 parámetros (aproximadamente 450 millones) en formato safetensors, con un repositorio de solo 0,9 GB. Esto lo sitúa en la categoría de políticas VLA desplegables en hardware de consumo, en línea con la filosofía del paper SmolVLA (arXiv:2506.01844), que busca rendimiento competitivo a coste computacional reducido.

Se trata de un ajuste fino de imitación (behavior cloning) entrenado con LeRobot 0.7.0 sobre 42 episodios y 22.494 fotogramas a 30 FPS. No es un modelo de propósito general: es una política especializada para una tarea y un robot concretos, y su utilidad práctica depende de replicar exactamente la configuración de hardware y las instrucciones de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, SmolVLA (transformers multimodal + cabeza de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo robótico; instrucciones de tarea en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Entradas | observation.state (6,), 2 camaras 256x256, 1 camara 480x640 |
| Salidas | action (6,) |
| Tamano del repositorio | 0,9 GB |
| Biblioteca | lerobot 0.7.0 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual, un modelo de lenguaje compacto y una cabeza de predicción de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844. El modelo procesa observaciones multimodales (imágenes de cámaras y estado propioceptivo del robot) junto con una instrucción en lenguaje natural, y genera directamente el vector de acción de 6 grados de libertad que controla el brazo. El ajuste fino parte de `lerobot/smolvla_base`, un checkpoint preentrenado de la familia SmolVLA.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `rishd6/so101_cube_sorting`: 42 episodios, 22.494 fotogramas a 30 FPS, con dos tareas ("Put the red cube in the green box." y "Put the blue cube in the green box."). La configuración fue de 2.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. Se trata de un ajuste por imitación supervisada (behavior cloning) sin indicios de RLHF ni DPO en la información disponible. El volumen de datos es reducido, lo que condiciona la generalización del modelo.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un brazo SO-101 (`so_follower`) a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa simultáneamente tres flujos de cámara (dos a 256x256 y uno a 480x640), lo que permite combinar vista frontal y de muñeca.
- Condicionamiento por instrucción en lenguaje natural: acepta tareas como "Put the red cube in the green box." o "Put the blue cube in the green box." para seleccionar el objeto objetivo.
- Ejecución de políticas de imitación en tiempo real: pensado para inferencia a 30 FPS sobre hardware de consumo.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre: es una política de acción, no un modelo conversacional.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el modelo coloca cubos rojos o azules en una caja verde, siendo adecuado para demostraciones de manipulación robótica con el SO-101 en entornos controlados.
- Prototipado rápido de pipelines de imitación: sirve como punto de partida para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en VLA de bajo coste: su tamaño de 450 M de parámetros y repositorio de 0,9 GB permiten experimentar con políticas VLA sin infraestructura de GPU de gama alta.
- Educación y formación en robótica: útil para enseñar behavior cloning y despliegue de políticas en brazos de bajo coste como el SO-101.
- Base para ajuste fino en tareas de sorting: al derivar de `smolvla_base`, puede reentrenarse con `lerobot-train` sobre nuevos datasets de clasificación con el mismo robot.
- Evaluación comparativa de políticas compactas: sirve como referencia para medir el rendimiento de SmolVLA frente a otras políticas de imitación en tareas de pick-and-place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (aproximadamente 1,8 GB en FP32 o 0,9 GB en FP16), cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; se espera compatibilidad con RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs modernas de gama media.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; el dataset se grabó a 30 FPS, lo que sugiere que la inferencia debe sostener esa frecuencia para un control fluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rishd6/smolvla_so101_sort | 450 M | no disponible | Sorting de cubos con SO-101 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para ajuste fino | no disponible | Hugging Face |
| Otras políticas LeRobot (ACT, Diffusion Policy) | variable | no disponible | Imitación robótica | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos de la familia LeRobot difieren en arquitectura y datos de entrenamiento, por lo que no se pueden confrontar cifras de rendimiento sin evaluaciones publicadas.

## Limitaciones y advertencias

- Especialización extrema: entrenado solo para dos tareas de sorting con un robot y una configuración de cámaras concretos; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Dataset muy reducido: 42 episodios y 22.494 fotogramas son insuficientes para una robustez alta; se espera sensibilidad a cambios de iluminación, posiciones de objetos y distractores.
- Sin evaluación publicada: no hay tasas de éxito reportadas, por lo que el rendimiento real en producción es desconocido.
- Dependencia de hardware: requiere un SO-101 (`so_follower`) y cámaras con los nombres e índices exactos usados en el entrenamiento (`front`, `wrist`, y las claves de observación documentadas).
- Riesgo de sobreajuste al entorno de grabación: cambios en la disposición de la mesa o en el fondo pueden degradar el comportamiento.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones propias que conviene revisar.
- No apto para tareas de seguridad crítica sin supervisión humana y validación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishd6/smolvla_so101_sort
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/rishd6/so101_cube_sorting
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rishd6/so101_cube_sorting
