# vis22/dagger1_x3_30fps_30demo_sim_cube

## Resumen

Dagger1_x3_30fps_30demo_sim_cube es una política de visión-lenguaje-acción (VLA) para robótica, un fine-tuning del modelo base SmolVLA de Hugging Face (lerobot/smolvla_base) publicado por el usuario vis22. El modelo resuelve una tarea concreta de manipulación: coger un cubo y depositarlo en una papelera, entrenada sobre un conjunto de datos de demostraciones en simulación con el robot piper_mujoco. Con 450 millones de parámetros, se enmarca en la categoría de VLA compactos diseñados para ejecutarse en hardware de consumo, en línea con la propuesta del paper SmolVLA (arXiv:2506.01844) de conseguir un rendimiento competitivo con un coste computacional reducido.

El modelo consume el estado del robot (vector de 6 dimensiones) junto con tres cámaras de 256x256 píxeles y produce un vector de acción de 7 dimensiones. Se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema LeRobot, lo que permite tanto ejecutarlo sobre un robot real o simulado como reentrenarlo con nuevos datos. Es relevante como ejemplo práctico de fine-tuning de un VLA para una tarea de manipulación concreta y como punto de partida para flujos de imitación y DAgger en robótica.

No se han publicado resultados de evaluación en la información disponible, y el repositorio no registra descargas ni interacciones, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; transformer multimodal con codificador visual y cabeza de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se especifica en inglés: "pick the cube and place it in the bin") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | piper_mujoco |
| Camaras | cam_global, cam_gripper |
| Entradas | observation.state (6,), observation.images.camera1/2/3 (3, 256, 256) |
| Salidas | action (7,) |
| Tamano del repositorio | 0.9 GB |
| Libreria | lerobot |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SmolVLA, un VLA compacto que combina un codificador visual con un modelo de lenguaje y una cabeza de predicción de acciones. La política consume tres flujos visuales de 256x256 píxeles junto con el estado proprioceptivo del robot (6 dimensiones) y emite directamente un vector de acción de 7 dimensiones, sin un bucle de planificación explícito. La arquitectura sigue el diseño descrito en el paper SmolVLA (arXiv:2506.01844), orientado a reducir el coste computacional manteniendo un rendimiento competitivo y permitiendo el despliegue en hardware de consumo.

El entrenamiento se realizó sobre el dataset vis22/dagger1_x3_30fps_30demo_sim_cube, con 147 episodios y 35.457 fotogramas a 30 FPS, para la tarea "pick the cube and place it in the bin". La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-4, semilla 1000 y LeRobot 0.6.1. El nombre del dataset sugiere la recogida de datos con DAgger (intervenciones humanas sobre la política), aunque la model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales y de estado del robot.
- Control visomotor para la tarea de coger un objeto y colocarlo en un contenedor.
- Procesamiento de tres cámaras simultáneas de 256x256 píxeles (vista global y de pinza).
- Predicción de acciones de 7 dimensiones (típicamente posición y orientación del efector final más apertura de pinza).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Compatibilidad con flujos de imitación y DAgger para recoger nuevos datos.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, visión general, audio ni multilingüismo más allá de la instrucción de tarea en inglés.

## Casos de uso

- Manipulación pick-and-place en simulación: el modelo ejecuta la tarea de coger el cubo y dejarlo en la papelera sobre el robot piper_mujoco, sirviendo como referencia para comparar políticas en entornos simulados.
- Base para experimentos de imitación: al estar finetuneado desde lerobot/smolvla_base, puede usarse como punto de partida para nuevas tareas con datasets propios mediante lerobot-train.
- Recogida de datos con DAgger: el nombre del dataset sugiere intervenciones humanas; el modelo puede integrarse en bucles de DAgger para mejorar la política con correcciones del operador.
- Evaluación de VLA compactos en hardware de consumo: sus 450 millones de parámetros permiten probar políticas VLA en GPUs de gama media, útil para investigación con presupuesto limitado.
- Docencia y formación en robótica: ejemplo completo y reproducible de un pipeline LeRobot que abarca grabación de datos, entrenamiento y despliegue.
- Prototipado de control visomotor: sirve como línea base para comparar arquitecturas o configuraciones de cámaras en tareas de manipulación simples.
- Pruebas de robustez en simulación: permite estudiar el comportamiento de la política ante cambios de posición de objetos, iluminación o distractores, aunque no se han publicado resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en precisión FP32 el peso ocupa aproximadamente 1,8 GB, y en FP16/BF16 alrededor de 0,9 GB, a lo que hay que sumar el coste del codificador visual y de las tres cámaras de 256x256.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente para inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial ni cifras de latencia.
- Opciones de despliegue: LeRobot mediante el comando lerobot-rollout con --policy.path=vis22/dagger1_x3_30fps_30demo_sim_cube; también puede cargarse desde el ecosistema Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/dagger1_x3_30fps_30demo_sim_cube | 450 M | no disponible | Pick-and-place en piper_mujoco | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face |
| Otros VLA de referencia (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | Manipulación general | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base lerobot/smolvla_base del que deriva.

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para "pick the cube and place it in the bin"; no generaliza a otras tareas sin reentrenamiento.
- Dominio simulado: los datos provienen de simulación con piper_mujoco, por lo que el rendimiento en un robot real no está validado.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas de robustez, lo que impide estimar su fiabilidad.
- Riesgo de sobreajuste al entorno de entrenamiento: cambios en posiciones, iluminación o disposición de cámaras pueden degradar el comportamiento.
- Dependencia de la configuración de cámaras: las claves de observación (camera1, camera2, camera3) deben coincidir con las usadas en el entrenamiento.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor y con la obligación habitual de atribución.
- Artefacto experimental: cero descargas y cero likes en el momento de la ficha; no debe tratarse como modelo listo para producción.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es el fallo de la política en el mundo físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/dagger1_x3_30fps_30demo_sim_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/dagger1_x3_30fps_30demo_sim_cube
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/dagger1_x3_30fps_30demo_sim_cube
