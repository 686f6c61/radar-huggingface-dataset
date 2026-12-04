# TommasoL/my_pi05_policy_pick_place

## Resumen

`TommasoL/my_pi05_policy_pick_place` es un modelo de tipo Vision-Language-Action (VLA) obtenido por ajuste fino del modelo base `lerobot/pi05_base`, que a su vez implementa la arquitectura pi0.5 (Pi05) de Physical Intelligence. El modelo está empaquetado con la librería LeRobot y se distribuye como una política robótica lista para ejecutar en un brazo Kinova Gen3. Resuelve una tarea de manipulación concreta: recoger un objeto (manzana verde o botella de ketchup) y colocarlo en una caja (azul o roja), condicionado por una instrucción en lenguaje natural.

El modelo tiene 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) y consume dos flujos de vídeo RGB de 480x640 píxeles (cámaras `side` y `wrist`) junto con un vector de estado de 7 dimensiones, produciendo una acción de 7 dimensiones por paso. Se entrenó sobre el dataset `TommasoL/Kinova_pick_place`, compuesto por 192 episodios y 63.040 fotogramas a 10 FPS, durante 72.000 pasos con batch de 16 y learning rate de 2,5e-05.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para ajustar un VLA preentrenado a un robot y una tarea concretos, publicando los pesos en formato safetensors con licencia Apache 2.0. No obstante, es un modelo de nicho, con muy pocas descargas (25) y sin resultados de evaluación publicados, por lo que debe tratarse como un artefacto experimental más que como una política validada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) pi0.5 (Pi05), implementación LeRobot adaptada de OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea del dataset están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | kinova_gen3 |
| Entradas | observation.images.side (3, 480, 640), observation.images.wrist (3, 480, 640), observation.state (7,) |
| Salidas | action (7,) |
| Dataset de entrenamiento | TommasoL/Kinova_pick_place (192 episodios, 63.040 fotogramas, 10 FPS) |
| Pasos de entrenamiento | 72.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.1 |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo es un VLA pi0.5 (Pi05), la evolución de pi0 de Physical Intelligence orientada a la generalización en entornos abiertos. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La arquitectura combina un codificador visual para las dos cámaras con un modelo de lenguaje que procesa la instrucción de tarea, y una cabeza de acción que emite vectores de 7 dimensiones correspondientes al estado del robot Kinova Gen3. La model card no detalla la composición interna del transformer ni el número de tokens de entrenamiento del preentrenamiento base.

El ajuste fino se realizó sobre el dataset `TommasoL/Kinova_pick_place`, con 192 episodios y 63.040 fotogramas capturados a 10 FPS, que cubren cuatro tareas de pick-and-place. El entrenamiento usó 72.000 pasos, batch de 16, AdamW con learning rate de 2,5e-05, semilla 1000 y LeRobot 0.6.1. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores, ni innovaciones técnicas específicas del ajuste.

## Capacidades

- Control robótico de manipulación pick-and-place: genera acciones de 7 dimensiones para un brazo Kinova Gen3 a partir de observaciones visuales y de estado.
- Condicionamiento por instrucción en lenguaje natural: acepta tareas como "pick the green apple and place it in the blue box" o "pick the small red ketchup bottle and place it in the red box".
- Percepción multimodal: procesa simultáneamente dos cámaras RGB (vista lateral y vista de muñeca) a 480x640.
- Generalización a entornos no vistos: hereda del modelo base pi05 la orientación a generalizar a situaciones y entornos nuevos, aunque no hay evaluación que lo confirme en este ajuste.
- Integración con el ecosistema LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.
- Soporte de tool calling / function calling: no aplica ni está documentado.
- Soporte de agentes y razonamiento multi-paso: no aplica ni está documentado.
- Capacidades multilingües: no documentadas; las instrucciones del dataset están en inglés.
- Capacidades especiales (thinking mode, visión, audio): visión sí; thinking mode y audio no disponibles.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la política sobre un Kinova Gen3 para recoger manzanas verdes o botellas de ketchup y depositarlas en cajas azules o rojas, usando `lerobot-rollout` con la tarea indicada en `--task`.
- Base para ajuste fino en nuevas tareas de manipulación: partir de `lerobot/pi05_base` o de este checkpoint y reentrenar con `lerobot-train` sobre un dataset propio, aprovechando el pipeline documentado.
- Prototipado de flujos de imitación con LeRobot: usar el modelo como referencia de un pipeline completo (grabación de datos, entrenamiento, despliegue) en proyectos de investigación.
- Evaluación de VLA en robótica de investigación: comparar el comportamiento de pi05 ajustado frente a otras políticas sobre el mismo robot y conjunto de objetos.
- Docencia y demostraciones de aprendizaje por imitación: mostrar cómo un modelo de 4,1 mil millones de parámetros controla un brazo real a partir de dos cámaras y un vector de estado.
- Pruebas de robustez ante variaciones de posición y color: el dataset incluye cuatro combinaciones de objeto y caja, lo que permite estudiar la sensibilidad de la política a cambios de instrucción.
- Integración en cadenas de automatización con ROS u otros frameworks: consumir las acciones de 7 dimensiones como comandos de control, siempre que se respete el esquema de observaciones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política. No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,14 mil millones de parámetros en safetensors, el peso en precisión completa ronda los 8-9 GB, y en cuantización de 8 bits o 4 bits sería menor, pero no hay datos oficiales de cuantización ni de memoria medida.
- GPU recomendadas: no documentadas. Por tamaño del modelo, se requeriría una GPU con al menos 8-12 GB de VRAM en precisión completa, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090), pero no está verificado ni documentado.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un VLA de control robótico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TommasoL/my_pi05_policy_pick_place | 4.143.404.816 | no disponible | Pick-and-place Kinova Gen3 | Apache 2.0 | Hugging Face, 25 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base pi05 | no disponible en la información | Hugging Face |
| Otras políticas LeRobot ajustadas | no disponible | no disponible | Manipulación robótica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: la model card indica que no hay resultados de éxito, por lo que no se puede afirmar que la política funcione de forma fiable.
- Especialización estrecha: entrenada solo para cuatro tareas de pick-and-place con objetos y cajas concretos (manzana verde, botella de ketchup, caja azul, caja roja); es probable que no generalice fuera de ese dominio.
- Dependencia del hardware: requiere un Kinova Gen3 y dos cámaras con los nombres `side` y `wrist`; cualquier cambio de robot o de configuración de cámaras invalida el modelo.
- Dataset pequeño: 192 episodios y 63.040 fotogramas a 10 FPS es un volumen reducido, lo que limita la robustez ante variaciones de iluminación, posición o distractores.
- Idiomas: las instrucciones de tarea están en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: en un VLA el equivalente es la ejecución de acciones incorrectas o inseguras; no hay análisis de fallos ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `lerobot/pi05_base` y la implementación OpenPI pueden tener condiciones adicionales que conviene revisar.
- Madurez: 25 descargas y 0 likes indican un artefacto experimental, no una política validada para producción.
- Fecha de creación: el repositorio figura creado el 2026-11-30, dato que conviene verificar en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TommasoL/my_pi05_policy_pick_place
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/TommasoL/Kinova_pick_place
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=TommasoL/Kinova_pick_place
- Blog de Physical Intelligence sobre pi0.5: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
