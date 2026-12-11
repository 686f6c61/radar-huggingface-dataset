# schronn/policy_lab_test_v3_merged_v3_smolvla

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Esta ficha concreta corresponde a un fine-tuning de `lerobot/smolvla_base` realizado por el usuario schronn para una tarea específica de laboratorio químico, publicada bajo licencia Apache 2.0.

El modelo consume tres cámaras (256x256 píxeles cada una) más un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones que se ejecuta sobre un robot `so_follower` (típicamente un SO-100/SO-101 de bajo coste). Con 450 millones de parámetros y un repositorio de 0,9 GB en formato safetensors, está pensado para desplegarse en hardware de consumo, no en clústeres de GPU.

La relevancia de esta variante es acotada: es una política de imitación entrenada sobre 50 episodios (70.498 frames a 30 FPS) para una secuencia concreta de manipulación de material de laboratorio. No es un modelo generalista, sino un artefacto reproducible de investigación que demuestra el flujo de trabajo de LeRobot para fine-tuning de políticas VLA en tareas de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acción robótica, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), 3 imágenes RGB (3, 256, 256) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` |
| Cámaras | `front`, `side` (3 cámaras en la definición de features) |
| Librería | LeRobot 0.6.1 |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un modelo de lenguaje de pequeño tamaño y un cabezal de acciones, según el paper arXiv:2506.01844. El modelo original está diseñado explícitamente para lograr rendimiento competitivo con un coste computacional reducido, de modo que pueda ejecutarse en hardware de consumo. Esta variante hereda esa arquitectura del checkpoint base `lerobot/smolvla_base` y la especializa mediante fine-tuning supervisado.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `schronn/lab_test_v3_merged_v3`, compuesto por 50 episodios y 70.498 frames a 30 FPS. La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 64, optimizador AdamW, learning rate 1e-4 y semilla 1000. Se trata de aprendizaje por imitación (behavior cloning) sobre demostraciones teleoperadas, no de RLHF ni DPO. La tarea entrenada es una secuencia de laboratorio: retirar la tapa azul de un tubo Falcon, verter el tubo en un vaso sobre un agitador magnético, colocar el tubo en un soporte azul, depositar la barra agitadora en el vaso y girar el mando derecho.

## Capacidades

- Generación de acciones motoras de 6 dimensiones condicionadas a observaciones visuales multi-cámara y estado propioceptivo.
- Ejecución de secuencias de manipulación de precisión (vertido, inserción, giro de mandos) en entornos de laboratorio.
- Fusión de tres vistas de cámara simultáneas para estimación de pose y contexto espacial.
- Control reactivo en bucle cerrado a 30 FPS, compatible con el stack de rollout de LeRobot.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües ni de generación de texto libre.
- No incorpora modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Automatización de protocolos de laboratorio químico: la política ejecuta la secuencia completa de vertido y manipulación de tubos Falcon sobre un agitador magnético, adecuada porque fue entrenada exactamente sobre esa tarea y ese utillaje.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de fine-tuning de SmolVLA con LeRobot, ya que la model card documenta dataset, hiperparámetros y comandos de entrenamiento.
- Benchmarking de políticas VLA en hardware de bajo coste: al ejecutarse sobre un `so_follower`, permite comparar variantes de SmolVLA sin acceso a robots industriales.
- Prototipado de flujos teleoperados: el comando `lerobot-rollout` permite validar la política en un robot real antes de escalar a producción, con duración configurable.
- Generación de datos sintéticos de evaluación: la política puede emplearse para estudiar fallos de manipulación en condiciones de iluminación u oclusión variables.
- Docencia y formación en robótica de manipulación: el modelo y su dataset asociado permiten ilustrar el ciclo completo de grabación, entrenamiento y despliegue de una política VLA.
- Reentrenamiento sobre nuevas tareas: al partir de `lerobot/smolvla_base`, puede reutilizarse como punto de partida para otras secuencias de laboratorio con pocos episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros en safetensors, la inferencia en precisión nativa requiere del orden de 1-2 GB de memoria, aunque el dato exacto no está confirmado.
- GPU recomendadas: no especificadas por el autor. SmolVLA está diseñado para hardware de consumo, por lo que una GPU de gama media con soporte CUDA es suficiente en principio.
- Compatibilidad con GPU de consumo: sí, por diseño del modelo base (orientado a hardware asequible), aunque no se documenta una lista concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`) y `lerobot-train` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El control opera a 30 FPS según la tasa de frames del dataset, pero no se reportan métricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schronn/policy_lab_test_v3_merged_v3_smolvla | 450 M | no disponible | Manipulación de laboratorio (fine-tuning) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en esta búsqueda | no disponible | VLA generalista base | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Imitación robótica | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política altamente especializada: entrenada para una única secuencia de laboratorio con utillaje y disposición concretos; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que se desconoce su fiabilidad en producción.
- Dataset pequeño: 50 episodios y 70.498 frames son suficientes para imitación pero limitan la robustez ante variaciones de iluminación, posición de objetos o distractores.
- Dependencia de hardware específico: requiere un robot `so_follower` y tres cámaras con nombres e índices que coincidan con las claves de observación del entrenamiento.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural más allá del condicionamiento de tarea usado en el entrenamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios en la mesa, el agitador o los recipientes pueden degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y la especificidad de la tarea desaconsejan su despliegue directo sin validación previa.
- No se documentan sesgos ni riesgos de alucinación en el sentido de los LLM; el riesgo principal es fallo físico de manipulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schronn/policy_lab_test_v3_merged_v3_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/schronn/lab_test_v3_merged_v3
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=schronn/lab_test_v3_merged_v3
