# team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-200ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

Sobot Light sim-pnp tomato trash mix es una política de vision-lenguaje-acción (VLA) afinada a partir de `lerobot/smolvla_base`, desarrollada por el equipo team-sobits. El modelo resuelve una tarea concreta de manipulación robótica: coger una lata de tomate y arrojarla a una papelera. Se trata de un fine-tuning de SmolVLA, un modelo compacto y eficiente de VLA presentado en el paper arXiv 2506.01844 que busca rendimiento competitivo con costes computacionales reducidos y despliegue en hardware de consumo.

El modelo tiene 450.046.176 parámetros totales (unos 450 millones) y se distribuye en formato safetensors a través de la librería LeRobot. La política opera sobre un robot de tipo `mobile_manipulator` con dos cámaras (cabeza y mano), consumiendo estado de 11 dimensiones e imágenes de 480x640 y 480x848, y produciendo acciones de 11 dimensiones. Está entrenado sobre un dataset simulado de 200 episodios y 74.009 frames a 10 FPS.

Su relevancia radica en que ejemplifica el flujo de trabajo de imitación de bajo coste en robótica: un modelo base preentrenado, un dataset específico de una tarea y un fine-tuning corto (30.000 pasos) que produce una política desplegable con el CLI de LeRobot. Es un caso de referencia para quienes quieran replicar pipelines de VLA en simulación antes de pasar a robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con codificador visual y decodificador de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones, no a texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción compacto que combina un codificador visual con un modelo de lenguaje y una cabeza de predicción de acciones, siguiendo el paradigma de los VLA. La política consume observaciones multimodales (estado del robot de 11 dimensiones y dos flujos de imagen: cámara de cabeza a 480x640 y cámara de mano a 480x848) y emite un vector de acción de 11 dimensiones. El modelo base `lerobot/smolvla_base` actúa como punto de partida preentrenado y este checkpoint es un fine-tuning sobre él.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-200ep`, compuesto por 200 episodios y 74.009 frames a 10 FPS, con la tarea "Throw the tomato can into the trash bin". La configuración reportada incluye 30.000 pasos de entrenamiento, batch size de 20, optimizador AdamW, learning rate de 0.0001 y semilla 1000. No se documentan en la información disponible detalles sobre composición del dataset más allá del número de episodios ni sobre el uso de RLHF o DPO (en robótica de imitación no es el enfoque habitual).

## Capacidades

- Control robótico de manipulación móvil: genera acciones de 11 dimensiones para un robot `mobile_manipulator` a partir de observaciones de estado e imagen.
- Percepción visual multimodal: procesa simultáneamente cámara de cabeza (480x640) y cámara de mano (480x848).
- Ejecución de una tarea específica: "Throw the tomato can into the trash bin" (coger una lata de tomate y arrojarla a una papelera).
- Política de imitación entrenada por comportamiento clonado sobre demostraciones scripted.
- Despliegue mediante `lerobot-rollout` con estrategia base para ejecución en robot.
- Reentrenamiento y fine-tuning mediante `lerobot-train` desde el modelo base.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícito; es un modelo de acción, no de texto general.

## Casos de uso

- Automatización de tareas de recogida de residuos en simulación: la política está entrenada exactamente para arrojar una lata de tomate a una papelera, por lo que sirve como referencia para validar pipelines de manipulación móvil antes de trasladarlos a robot real.
- Banco de pruebas para fine-tuning de SmolVLA: al partir de `lerobot/smolvla_base` y entrenar con 30.000 pasos, es un ejemplo reproducible de cómo adaptar un VLA compacto a una tarea nueva con un dataset de 200 episodios.
- Evaluación de imitación de bajo coste: con 450 millones de parámetros y licencia Apache 2.0, permite medir si un modelo pequeño es suficiente para una tarea de pick-and-place con dos cámaras.
- Docencia y formación en robótica: el flujo completo (grabar dataset, entrenar, desplegar con `lerobot-rollout`) es un caso didáctico cerrado y documentado.
- Integración en pipelines de LeRobot: sirve como checkpoint de referencia para probar versiones de la librería, comandos CLI y compatibilidad de formatos de observación.
- Base para experimentos de sim-a-real: al estar entrenado en simulación (`sim-pnp`), es un punto de partida para estudiar transferencia a robot físico y ajustar dominio.
- Prototipado de control por lenguaje: la tarea se especifica con una cadena de texto en el rollout, lo que permite probar variantes de instrucción sobre la misma política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y repo de 4,8 GB, la inferencia en precisión nativa requiere del orden de 2-4 GB de VRAM, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible. El paper de SmolVLA indica despliegue en hardware de consumo, pero no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: probable según la naturaleza compacta del modelo base, pero no confirmado en la documentación de este checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sobot Light sim-pnp tomato trash mix (este) | 450 M | no disponible | Manipulación móvil (lata a papelera) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base preentrenado | no disponible en la información | Hugging Face |
| Otros VLA de manipulación (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo entrenado para una única tarea ("Throw the tomato can into the trash bin"); no generaliza a otras tareas sin reentrenamiento.
- Entrenado en simulación (`sim-pnp`), por lo que el rendimiento en robot real puede degradarse por diferencias de dominio (iluminación, texturas, dinámica).
- No se han publicado resultados de evaluación; se desconoce la tasa de éxito real de la política.
- Depende de la configuración exacta de cámaras y claves de observación (`head_camera`, `hand_camera`); un cambio de nombres o resolución rompe la inferencia.
- Requiere un robot de tipo `mobile_manipulator` con estado de 11 dimensiones y acciones de 11 dimensiones; no es portable a otras morfologías sin adaptación.
- Sesgos conocidos: no disponibles; al ser un modelo de acción entrenado con demostraciones scripted, puede reproducir los sesgos de la política de scripting usada para generar los datos.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad en el despliegue físico recae en el integrador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-200ep-smolvla_expert_600k-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-200ep
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-200ep
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
