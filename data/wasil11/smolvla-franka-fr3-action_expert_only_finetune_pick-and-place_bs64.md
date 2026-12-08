# wasil11/smolvla-franka-fr3-action_expert_only_finetune_pick-and-place_bs64

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y de estado, y producir acciones motrices. El modelo base `lerobot/smolvla_base` se publicó junto con el artículo SmolVLA (arXiv:2506.01844), que describe una arquitectura eficiente capaz de ejecutarse en hardware de consumo. Esta ficha concreta corresponde a un fine-tuning realizado por el usuario wasil11 sobre ese modelo base, especializado en una tarea única de pick-and-place en simulación.

El fine-tuning se ha entrenado sobre el dataset `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1`, compuesto por 306 episodios y 45.922 fotogramas a 15 FPS, para la tarea "pick up the red ball and place it on the green platform" sobre un robot Franka FR3 simulado en Unity3D. El modelo tiene 450 millones de parámetros, se distribuye en formato safetensors con licencia Apache 2.0 y está pensado para ejecutarse mediante la librería LeRobot.

Su relevancia actual radica en que demuestra el flujo completo de fine-tuning de políticas VLA compactas para robótica con hardware asequible, aunque su alcance es muy limitado: una sola tarea, un solo tipo de robot y un entorno simulado. No es un modelo de propósito general ni un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) basada en transformers, derivada de SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | No disponible (el modelo no es conversacional; procesa instrucciones de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | franka_fr3 |
| Cámaras de entrada | image, wrist_image (3 cámaras de 256x256 y 1 de 480x640) |
| Dimensión de estado | (6,) |
| Dimensión de acción | (8,) |
| Tamaño del repo | 0,9 GB |
| Librería | lerobot 0.7.1 |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

SmolVLA es una política VLA compacta que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, siguiendo el paradigma de los modelos vision-lenguaje-acción aplicados a imitación robótica. El modelo base fue preentrenado por Hugging Face y descrito en el artículo arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamaño y permitir despliegue en hardware de consumo. Esta variante concreta parte de `lerobot/smolvla_base` y se ha fine-tuneado únicamente sobre el dataset de simulación indicado.

El entrenamiento se realizó con LeRobot 0.7.1 durante 10.000 pasos, batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 1000. El dataset contiene 306 episodios y 45.922 fotogramas a 15 FPS de la tarea de recoger una bola roja y colocarla en una plataforma verde. La model card no detalla la composición exacta del preentrenamiento del modelo base ni si hubo RLHF o DPO; al tratarse de una política de imitación, el entrenamiento es de aprendizaje por imitación supervisado sobre demostraciones. El nombre del repositorio sugiere un fine-tuning del "action expert" únicamente, pero la model card no lo confirma explícitamente.

## Capacidades

- Control robótico de manipulación: genera acciones de 8 dimensiones a partir de observaciones de estado (6 dimensiones) y cuatro flujos de imagen.
- Percepción visual multi-cámara: procesa tres cámaras de 256x256 y una cámara adicional de 480x640 (posiblemente una cámara "vacía" o de contexto).
- Ejecución de una instrucción de tarea en lenguaje natural en inglés ("pick up the red ball and place it on the green platform").
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto libre.
- No es multilingüe ni conversacional; el "lenguaje" se limita a la instrucción de tarea.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida para estudiar cómo un VLA compacto aprende una tarea de pick-and-place en simulación, comparando curvas de entrenamiento y configuraciones de fine-tuning.
- Prototipado de pipelines de LeRobot: usar el modelo para validar el flujo completo de `lerobot-rollout` con un robot Franka FR3 antes de invertir en datasets propios.
- Benchmark de referencia en simulación Unity3D: evaluar la reproducibilidad de la tarea bola-plataforma con un modelo ya entrenado y 10.000 pasos documentados.
- Base para fine-tuning adicional: al partir de `lerobot/smolvla_base` y estar bajo Apache 2.0, puede reutilizarse como inicialización para tareas de manipulación similares con el mismo robot.
- Docencia y demos de robótica: ilustrar en un curso o taller el ciclo completo de captura de datos, entrenamiento y despliegue de una política VLA sin necesidad de GPU de datacenter.
- Pruebas de integración de cámaras: validar la configuración de múltiples cámaras (tres de 256x256 y una de 480x640) y la correspondencia de claves de observación en un entorno real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 450 millones de parámetros; en fp32 los pesos ocupan aproximadamente 1,8 GB y en fp16/bf16 unos 0,9 GB, a lo que hay que sumar las activaciones de las cuatro cámaras de entrada. Una estimación conservadora sitúa el consumo total en torno a 2-4 GB de VRAM, aunque no hay cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; se espera que funcione en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer modernas, dado el tamaño compacto del modelo y su orientación explícita a hardware de consumo según el artículo SmolVLA.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de acciones.
- Latencia y throughput: no disponibles. El dataset se grabó a 15 FPS, lo que da una referencia del ritmo de control esperado, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wasil11/smolvla-franka-fr3 (esta ficha) | 450 M | No disponible | Pick-and-place Franka FR3 en simulación | Apache 2.0 | Hugging Face, 40 descargas |
| lerobot/smolvla_base | No disponible en la información | No disponible | VLA general base para fine-tuning | Apache 2.0 | Hugging Face (modelo base) |
| Otros VLA de mayor tamaño (p. ej. familias tipo OpenVLA) | No disponible en la información | No disponible | Manipulación robótica general | No disponible | No disponible |

La comparación se limita al modelo base del que deriva, ya que la información proporcionada no incluye datos de benchmarks ni especificaciones de alternativas comparables. No se dispone de cifras de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con una tarea y un entorno sintético, el modelo está fuertemente sesgado hacia esa distribución y no generalizará fuera de ella.
- Riesgo de alucinación: en el contexto de políticas de imitación, el equivalente es la ejecución de acciones incorrectas o inseguras cuando la escena difiere de la distribución de entrenamiento; no hay evaluación que lo cuantifique.
- Limitaciones de contexto e idioma: la instrucción de tarea está en inglés y es fija; el modelo no procesa lenguaje libre ni otros idiomas.
- Dominio restringido: entrenado exclusivamente en simulación Unity3D con un Franka FR3; no hay evidencia de transferencia a robot real ni a otras posiciones de objetos, iluminación o distractores.
- Sin resultados de evaluación: la model card no reporta tasa de éxito, por lo que no se puede afirmar que la política funcione de forma fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del modelo base y del dataset, y asumir la responsabilidad sobre el despliegue físico.
- Caveat para producción: no se recomienda su uso en producción sin una evaluación propia exhaustiva en el entorno objetivo; el número de descargas (40) y la ausencia de likes sugieren un uso muy limitado y poca validación comunitaria.
- Fecha de creación y actualización (diciembre de 2026) posterior a la fecha habitual de referencia; conviene verificar la vigencia de los enlaces y del ecosistema LeRobot 0.7.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/smolvla-franka-fr3-action_expert_only_finetune_pick-and-place_bs64
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1
