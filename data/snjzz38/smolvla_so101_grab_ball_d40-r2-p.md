# snjzz38/smolvla_so101_grab_ball_D40-R2-P

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Esta ficha concreta, `snjzz38/smolvla_so101_grab_ball_D40-R2-P`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de demostraciones teleoperadas para la tarea "grab the ball D40-R2-P" con un robot SO-101 (tipo `so_follower`).

El modelo resuelve el problema de la imitación visual-motora de bajo coste: convierte dos flujos de cámara (frontal y de muñeca) y un vector de estado de 6 dimensiones en un vector de acción de 6 dimensiones a 30 FPS, todo con 450 millones de parámetros y pesos en safetensors. Su relevancia radica en que demuestra que es posible entrenar políticas robóticas útiles en hardware de consumo, sin necesidad de infraestructura de gran escala, y desplegarlas con el CLI de LeRobot.

La ficha documenta un artefacto de investigación reproducible: 80 episodios, 21.694 fotogramas, 10.000 pasos de entrenamiento y licencia Apache 2.0. No obstante, el autor no ha publicado resultados de evaluación en robot real, por lo que su rendimiento efectivo debe validarse antes de cualquier uso serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA): codificador visual + modelo de lenguaje compacto + cabeza de acciones (flow matching) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural libre; recibe una instrucción de tarea fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.6.2 |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Camaras | front, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 2,4 GB |
| Descargas | 36 |
| Fecha de creacion | 2026-10-17 |

## Arquitectura y entrenamiento

SmolVLA combina un codificador visual que procesa las dos cámaras (frontal y de muñeca) con un backbone de lenguaje compacto que condiciona la generación de acciones sobre la instrucción de tarea. La cabeza de acciones produce un vector de 6 dimensiones mediante un esquema de flow matching, la innovación central del paper (arXiv:2506.01844), que permite generar trayectorias continuas y multimodales con un coste computacional reducido frente a políticas de difusión clásicas. El modelo completo cabe en 450 millones de parámetros, lo que lo sitúa en el rango de despliegue en GPU de consumo.

El ajuste fino se realizó sobre el dataset `snjzz38/so101_grab_ball_D40-R2-P_20261004_161317`, compuesto por 80 episodios y 21.694 fotogramas grabados a 30 FPS para la tarea "grab the ball D40-R2-P". La configuración de entrenamiento fue de 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.2. No se documenta composición del dataset más allá de la tarea, ni si hubo aumento de datos, RLHF o DPO (no aplicable en imitación supervisada). Tampoco se especifica el número de tokens de entrenamiento del backbone de lenguaje.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 grados de libertad a partir de dos vistas de cámara y del estado articular.
- Percepción visual multimodal: procesa simultáneamente cámara frontal y cámara de muñeca a resolución 480x640.
- Condicionamiento por instrucción de tarea: acepta un prompt textual fijo ("grab the ball D40-R2-P") que guía la política.
- Ejecución en tiempo real: entrenado para operar a 30 FPS, adecuado para control de brazos manipuladores.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros permite inferencia en GPU de gama media.
- Integración con el ecosistema LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, razonamiento multi-paso ni conversación multilingüe: es una política de acción, no un modelo de lenguaje general.

## Casos de uso

- Recogida de objetos en línea de montaje: la política está entrenada específicamente para "grab the ball D40-R2-P" con un SO-101; puede integrarse en una celda de pick-and-place donde el robot debe localizar y agarrar una pelota en posiciones variables dentro del espacio de entrenamiento.
- Investigación en imitación visual-motora: sirve como punto de partida reproducible para estudiar generalización, ya que el dataset y la configuración de entrenamiento están publicados y son replicables con LeRobot.
- Prototipado rápido de políticas robóticas: un equipo puede ajustar el modelo base con sus propios 80 episodios y obtener una política funcional en horas de GPU de consumo, sin infraestructura de gran escala.
- Docencia y formación en robótica: el bajo coste del hardware (SO-101) y del modelo permite montar prácticas de aprendizaje por imitación en laboratorios universitarios.
- Benchmark de referencia para comparar métodos de VLA: al ser un ajuste fino público con configuración conocida, sirve como baseline frente a políticas de difusión o transformers de acción.
- Despliegue en robots de bajo coste en entornos controlados: tareas de manipulación repetitiva con iluminación y posiciones acotadas, donde el dominio de entrenamiento cubre la variabilidad esperada.
- Recolección de datos aumentada: usar la política para generar rollouts y ampliar el dataset con correcciones humanas (DAgger), aunque esto requiere infraestructura adicional no incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni comparaciones con otras políticas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en FP32 los pesos ocupan aproximadamente 1,8 GB, por lo que se estima un consumo de 2-4 GB incluyendo activaciones y buffers de las dos cámaras a 480x640.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; se espera funcionamiento en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch en CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas VLA).
- Latencia y throughput: no disponibles; el modelo está entrenado para operar a 30 FPS (33 ms por paso), pero no se publica la latencia real medida en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| smolvla_so101_grab_ball_D40-R2-P (este) | 450 M | Política VLA para "grab the ball" en SO-101 | Apache 2.0 | Hugging Face, 36 descargas |
| lerobot/smolvla_base | no disponible | Política VLA base, ajustable a cualquier tarea | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras políticas VLA de la familia SmolVLA | no disponible | Distintas tareas y robots | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real; el rendimiento es desconocido y debe medirse antes de cualquier despliegue.
- Dominio muy estrecho: entrenado solo para la tarea "grab the ball D40-R2-P" con un SO-101 y una configuración de cámaras concreta; no generalizará a otros objetos, robots o disposiciones de cámara sin reentrenamiento.
- Dependencia de la instrucción de tarea: el prompt debe coincidir con el usado en entrenamiento; instrucciones distintas pueden degradar la política.
- Sensibilidad a condiciones de captura: iluminación, fondo, posición de las cámaras y calibración del robot afectan al rendimiento; no se documenta robustez frente a distractores.
- Sesgos del dataset: 80 episodios y 21.694 fotogramas son un volumen pequeño; los sesgos de las demostraciones (posiciones, velocidades, agarre) se heredan en la política.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones plausibles pero incorrectas fuera de la distribución de entrenamiento, con riesgo físico para el robot y el entorno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el uso en producción requiere validación propia y cumplimiento de normativa de seguridad robótica.
- Idiomas: no aplica; el modelo no es multilingüe ni conversacional.
- Mantenimiento: repositorio con 0 likes y 36 descargas, actualizado por última vez en 2026-10-26; sin garantía de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snjzz38/smolvla_so101_grab_ball_D40-R2-P
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/snjzz38/so101_grab_ball_D40-R2-P_20261004_161317
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=snjzz38/so101_grab_ball_D40-R2-P_20261004_161317
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
