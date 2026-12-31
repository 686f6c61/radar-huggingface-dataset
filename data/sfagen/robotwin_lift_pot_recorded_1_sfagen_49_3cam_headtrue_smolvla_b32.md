# SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue_smolvla_b32

## Resumen

Política de imitación robótica basada en SmolVLA (Small Vision-Language-Action), un modelo compacto de visión-lenguaje-acción desarrollado por Hugging Face y publicado en el paper arXiv:2506.01844. Este checkpoint concreto es un fine-tuning de `lerobot/smolvla_base` realizado por el usuario SFAgen sobre el dataset `robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue`, orientado a una única tarea: levantar una olla redonda de cocina con asas usando dos brazos.

El modelo consume observaciones multimodales (estado articular de 6 dimensiones y tres cámaras RGB de 256x256 píxeles) y produce un vector de acción de 14 dimensiones, apto para control bimanual. Con 450 millones de parámetros totales y un repositorio de 0,9 GB, está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y desarrolladores que necesitan validar políticas robóticas sin infraestructura de GPU de datacenter.

Su publicación se enmarca en el ecosistema LeRobot (versión 0.6.2), que estandariza el entrenamiento, la evaluación y el despliegue de políticas de imitación. La licencia Apache 2.0 facilita su reutilización comercial y académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA, transformer multimodal con codificador visual y cabeza de acciones |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por paso, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea son texto en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Entradas | `observation.state` (6,), `observation.images.camera1/2/3` (3, 256, 256) |
| Salidas | `action` (14,) |
| Tipo de robot | `arm` (bimanual, 14 dimensiones de acción) |
| Camaras | `cam_high`, `cam_left_wrist`, `cam_right_wrist` |
| Modelo base | `lerobot/smolvla_base` |
| Libreria | LeRobot 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es una política de visión-lenguaje-acción que combina un codificador visual (procesa tres cámaras RGB de 256x256), un componente de lenguaje que interpreta la instrucción de tarea en texto y una cabeza de predicción de acciones que genera un vector de 14 dimensiones por paso. El diseño prioriza la eficiencia computacional para permitir inferencia en hardware de consumo, en contraste con VLA de mayor escala como OpenVLA o RT-2. El paper de referencia (arXiv:2506.01844) describe el método completo; la model card no detalla la composición exacta del backbone ni el número de tokens de preentrenamiento.

El fine-tuning se realizó sobre el dataset `SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue`, con 50 episodios, 6.231 frames a 30 FPS y la tarea "Raise the round kitchenpot with handles using both arms". La configuración de entrenamiento fue: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000, ejecutado con LeRobot 0.6.2. No se documenta en la información disponible si hubo aumento de datos, currículum de entrenamiento ni fases de RLHF/DPO (poco habituales en políticas de imitación).

## Capacidades

- Control robótico bimanual: genera acciones de 14 dimensiones a partir de estado articular de 6 dimensiones y tres vistas de cámara.
- Imitación de tareas específicas: ejecuta la tarea "Raise the round kitchenpot with handles using both arms" aprendida por demostración.
- Percepción visual multi-cámara: procesa simultáneamente vista cenital (`cam_high`) y vistas de muñeca izquierda y derecha (`cam_left_wrist`, `cam_right_wrist`), lo que aporta información de profundidad y oclusión.
- Condicionamiento por instrucción textual: acepta una cadena de tarea (`--task`) que guía la política.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- Inferencia en hardware de consumo: el tamaño de 450 M permite ejecución en GPU de gama media.
- No dispone de tool calling, razonamiento multi-paso simbólico ni capacidades de generación de texto libre: es una política de acción, no un asistente conversacional.

## Casos de uso

- Automatización de pick-and-place bimanual en laboratorio: la política ejecuta la secuencia de agarre y elevación de una olla con asas usando dos brazos, útil para validar setups de investigación en manipulación bimanual antes de escalar a tareas más complejas.
- Benchmark de imitación en robótica: sirve como referencia reproducible para comparar algoritmos de imitación sobre el mismo dataset y configuración de entrenamiento (20.000 pasos, batch 32, AdamW), facilitando comparaciones controladas entre métodos.
- Prototipado rápido con LeRobot: el flujo `lerobot-rollout --policy.path=... --task="..."` permite poner la política en marcha en minutos sobre un brazo físico con cámaras OpenCV, lo que acelera ciclos de iteración en proyectos de robótica.
- Educación y formación en VLA: por su tamaño reducido y su licencia Apache 2.0, es adecuado para cursos y talleres donde se enseña el pipeline completo de grabación de datos, entrenamiento y despliegue de una política de visión-lenguaje-acción.
- Base para fine-tuning en tareas industriales específicas: al partir de `lerobot/smolvla_base`, se puede reentrenar con un dataset propio de 50-100 episodios para tareas de manipulación acotadas, reutilizando la configuración de hiperparámetros documentada.
- Investigación en percepción multi-cámara: las tres vistas (cenital y dos de muñeca) permiten estudiar cómo la fusión de observaciones mejora la precisión de agarre en entornos con oclusiones.
- Evaluación de robustez en simulación RobotWin: el nombre del dataset sugiere origen en el benchmark RobotWin, por lo que la política puede emplearse como línea base en experimentos de simulación antes de transferir a robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni en simulación, ni comparaciones con otras políticas sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en safetensors; en precisión completa (fp32) los 450 M de parámetros equivalen a ~1,8 GB de pesos, y en bf16/fp16 a ~0,9 GB. Sumando activaciones del codificador visual (tres imágenes de 256x256) y buffers, se estima un consumo de entre 2 y 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores. Para entrenamiento (batch 32) se recomienda al menos 12-16 GB, por ejemplo RTX 4080, RTX 4090 o A10.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores para inferencia; para entrenamiento conviene RTX 4090 o A100/H100 si se amplía el batch o se entrena con más datos.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial), y en general el stack de LeRobot sobre PyTorch. No se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica, es una política robótica).
- Latencia y throughput estimados: no disponible en la información proporcionada. La política opera a 30 FPS según el dataset de entrenamiento, pero no se publican mediciones de latencia por paso en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_lift_pot_..._smolvla_b32 (este) | ~450 M | 3 cámaras 256x256 + estado (6,) | Levantar olla bimanual | Apache 2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | ~450 M | multimodal VLA | Base preentrenada para fine-tuning | Apache 2.0 | Hugging Face |
| OpenVLA | ~7 B | imagen + instrucción | Manipulación generalista | no disponible en esta ficha | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | imagen + texto | Manipulación generalista | propietaria | no público |

La comparación se limita a alternativas de la misma categoría (VLA para robótica). SmolVLA destaca por su tamaño reducido (~450 M frente a ~7 B de OpenVLA), lo que reduce drásticamente los requisitos de hardware, a costa de estar especializado en tareas concretas tras el fine-tuning. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Raise the round kitchenpot with handles using both arms") y un tipo de robot concreto (`arm` bimanual); no generaliza a otras tareas ni objetos sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real ni en simulación, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 50 episodios y 6.231 frames son insuficientes para cubrir variabilidad de posiciones, iluminación, distractores o robots distintos; se espera degradación fuera de la distribución de entrenamiento.
- Dependencia de calibración y cámaras: las observaciones requieren tres cámaras con nombres y resoluciones exactos (`cam_high`, `cam_left_wrist`, `cam_right_wrist`, 256x256) y un estado articular de 6 dimensiones; una configuración distinta invalida la política.
- Sin soporte multilingüe documentado: la instrucción de tarea se pasa como texto en inglés en los ejemplos; no hay evidencia de robustez ante instrucciones en otros idiomas.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede generar trayectorias plausibles pero erróneas ante entradas fuera de distribución; se recomienda supervisión humana y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones; conviene verificar la licencia de `lerobot/smolvla_base` y del dataset antes de desplegar.
- Advertencia de seguridad física: la política controla un robot real; deben implementarse paradas de emergencia, límites de fuerza y validación en simulación antes de operar cerca de personas.
- Modelo recién publicado (creado y actualizado el 2026-12-31) con 0 descargas y 0 likes: no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue_smolvla_b32
- Dataset: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_headtrue
