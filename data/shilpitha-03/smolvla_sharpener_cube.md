# shilpitha-03/smolvla_sharpener_cube

## Resumen

SmolVLA Sharpener Cube es un modelo de visión-lenguaje-acción (VLA) compacto, resultado del fine-tuning del modelo base lerobot/smolvla_base sobre el conjunto de datos shilpitha-03/so101_sharpener_cube_lang. Lo desarrolla el usuario shilpitha-03 mediante la librería LeRobot de Hugging Face, y su propósito es controlar un brazo robótico SO-101 (tipo `so_follower`) para ejecutar tareas de manipulación pick-and-place guiadas por instrucciones en lenguaje natural.

El modelo resuelve el problema de traducir observaciones multimodales (estado articular de 6 dimensiones y hasta tres cámaras de 256x256 píxeles) en comandos de acción de 6 dimensiones, empleando instrucciones textuales como "Pick up the red cube and place it in the brown cup". Con 450 millones de parámetros, está diseñado para desplegarse en hardware de consumo, lo que lo hace relevante para prototipado rápido de políticas de imitación en robótica de bajo coste.

Se trata de un fine-tuning especializado, no de un modelo de propósito general: su dominio se limita a las tres tareas concretas del dataset de entrenamiento (cubo rojo, cubo amarillo y sacapuntas), y no se han publicado resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, un modelo VLA compacto que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones para producir comandos motores a partir de observaciones multimodales e instrucciones textuales. La política consume `observation.state` (vector de 6 dimensiones), tres flujos visuales de 256x256x3 y una instrucción de tarea, y emite un vector de acción de 6 dimensiones.

El fine-tuning se realizó sobre el modelo base lerobot/smolvla_base con 15.000 pasos de entrenamiento, batch size de 32, optimizador AdamW, learning rate de 1e-4 y semilla 1000, usando LeRobot 0.6.2. El dataset de entrenamiento contiene 125 episodios y 82.054 fotogramas a 30 FPS, con tres tareas de pick-and-place sobre un robot SO-101 equipado con cámara de muñeca. No se especifica en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones a partir de observaciones de estado y hasta tres cámaras.
- Comprensión de instrucciones en lenguaje natural para guiar la tarea (tres frases concretas de pick-and-place).
- Manipulación pick-and-place de objetos: cubo rojo, cubo amarillo y sacapuntas hacia recipientes (taza marrón y taza roja).
- Control de un brazo robótico SO-101 de tipo `so_follower` con cámara de muñeca.
- Ejecución de políticas de imitación entrenadas por behavior cloning sobre demostraciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la instrucción "Pick up the red cube and place it in the brown cup" sobre un SO-101, adecuado para validar pipelines de imitación en robótica de bajo coste.
- Clasificación y manipulación por color: las tres tareas del dataset permiten distinguir objetos por color (rojo, amarillo) y tipo (cubo, sacapuntas) y depositarlos en recipientes específicos.
- Prototipado de políticas VLA en hardware de consumo: al tener 450 M de parámetros, puede desplegarse en GPU de gama media para experimentación rápida sin infraestructura de datacenter.
- Investigación en behavior cloning: sirve como punto de partida para estudiar el efecto del número de episodios y la composición del dataset en el éxito de tareas de manipulación.
- Docencia y formación en robótica: el flujo `lerobot-rollout` con `--strategy.type=base` permite demostrar en clase cómo una política entrenada controla un robot real durante 60 segundos.
- Base para fine-tuning adicional: al derivar de lerobot/smolvla_base con licencia Apache 2.0, puede reentrenarse con nuevos datasets de tareas similares usando `lerobot-train`.
- Integración en bancos de pruebas de manipulación: útil para comparar políticas VLA compactas frente a alternativas mayores en escenarios controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en fp32 el peso ronda 1,8 GB, y en fp16 aproximadamente 0,9 GB, aunque la información proporcionada no confirma cuantizaciones soportadas.
- GPU recomendadas: no disponible; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: probable según la descripción del modelo base ("consumer-grade hardware"), aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_sharpener_cube (este) | 450 M | no disponible | VLA pick-and-place SO-101 | apache-2.0 | Hugging Face (15 descargas) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo se entrenó para tres tareas concretas (cubo rojo, cubo amarillo, sacapuntas) y no generalizará a objetos o instrucciones fuera de ese conjunto.
- Sin resultados de evaluación: la model card declara que no se han proporcionado métricas de éxito, por lo que se desconoce su fiabilidad real en el robot.
- Dependencia del hardware: requiere un robot SO-101 de tipo `so_follower` y cámaras configuradas con los mismos nombres de observación (`camera1`, `camera2`, `camera3`) usados en el entrenamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios de iluminación, posición de objetos o distractores pueden degradar el rendimiento, como advierte la propia plantilla de la model card.
- Idiomas: las instrucciones del dataset están en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en la información disponible.
- Riesgo de alucinación motora: al ser una política de imitación, puede generar acciones no válidas ante observaciones fuera de distribución.
- Sin información sobre sesgos: no se documentan sesgos conocidos ni análisis de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shilpitha-03/smolvla_sharpener_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/shilpitha-03/so101_sharpener_cube_lang
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=shilpitha-03/so101_sharpener_cube_lang
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
