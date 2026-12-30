# SFAgen/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos_smolvla_b32

## Resumen

Robotwin_handover_block es un policy de robótica de tipo vision-language-action (VLA) publicado por el usuario SFAgen en Hugging Face, obtenido mediante ajuste fino del modelo base lerobot/smolvla_base. Implementa la arquitectura SmolVLA, un modelo compacto de visión-lenguaje-acción presentado en el paper arXiv 2506.01844, diseñado para ejecutar tareas de manipulación robótica con costes computacionales reducidos y despliegue viable en hardware de consumo. El checkpoint tiene aproximadamente 450 millones de parámetros y un tamaño de repositorio de 0,9 GB en formato safetensors.

La tarea concreta que resuelve es una maniobra de handover de bloques con dos brazos: el brazo izquierdo coge un bloque rojo, se lo pasa al brazo derecho y este lo deposita sobre una superficie azul. El modelo se ha entrenado sobre 110 episodios (31.280 fotogramas a 30 FPS) del conjunto de datos ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos, que combina datos reales y simulados con aumento.

Su relevancia actual reside en que demuestra que un VLA de menos de 500 millones de parámetros puede ajustarse con LeRobot 0.6.2 para una tarea de manipulación bimanual concreta y ejecutarse en brazos robóticos ALOHA con tres cámaras, sin necesidad de infraestructura de entrenamiento ni de inferencia a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA, ajuste fino de lerobot/smolvla_base |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA descrita en el paper arXiv 2506.01844: un modelo de visión-lenguaje-acción compacto que combina un codificador visual, un modelo de lenguaje preentrenado de pequeño tamaño y un cabeza de acción que produce comandos motores. El checkpoint consume como entradas el estado de las articulaciones (`observation.state`, vector de dimensión 6) y tres cámaras de imagen RGB de 256x256 píxeles (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), y emite un vector de acción continuo de dimensión 14, correspondiente a los dos brazos del robot ALOHA.

El ajuste fino se realizó con LeRobot 0.6.2 sobre 110 episodios y 31.280 fotogramas a 30 FPS del dataset ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos, que incluye datos de origen real y simulación aumentada. La configuración de entrenamiento emplea 20.000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No se informa en la model card de uso de RLHF, DPO ni de técnicas como decodificación especulativa o atención lineal en este checkpoint concreto.

## Capacidades

- Control robótico de manipulación bimanual: ejecuta la tarea de recoger un bloque rojo con el brazo izquierdo, transferirlo al brazo derecho y depositarlo sobre la superficie azul.
- Condicionado por instrucción en lenguaje natural: admite múltiples formulaciones de la tarea (diez variantes de prompt documentadas en el dataset) para la misma política.
- Política de imitación extremo a extremo: transforma observaciones visuales y de estado en acciones continuas de 14 dimensiones a partir de demonstraciones.
- Fusión multimodal: integra tres vistas de cámara (vista superior y muñecas izquierda y derecha) junto al estado articular.
- Ejecución en tiempo real a 30 FPS sobre hardware de consumo, según las afirmaciones del paper de SmolVLA.
- No se documentan capacidades de tool calling, agentes, matemáticas, generación de texto libre, visión general ni audio en este checkpoint.

## Casos de uso

- Automatización de una celda de ensamblaje bimanual con robots ALOHA: el policy ejecuta la secuencia completa de handover y colocación tras recibir la instrucción textual de la tarea, sustituyendo a la programación manual de trayectorias.
- Investigación en imitación robótica: sirve como punto de partida reproducible para estudiar el efecto de datos simulados aumentados frente a datos reales en una tarea de manipulación bimanual concreta.
- Evaluación de generalización bimanual en simulación: al estar entrenado con datos reales y simulados, el checkpoint puede desplegarse en entornos simulados tipo RoboTwin para comparar transferencia real-sim.
- Generación de datos sintéticos de manipulación: ejecutando el policy en simulación se pueden recolectar trayectorias adicionales para entrenar otros modelos o aumentar el dataset original.
- Benchmark de modelos VLA compactos: al ajustarse a una tarea acotada con 450 millones de parámetros, permite comparar la eficiencia de SmolVLA frente a VLA más grandes en el mismo escenario de handover.
- Despliegue en robótica de bajo coste: la ventana de 0,9 GB permite cargar el modelo en GPU de consumo (por ejemplo, RTX 4090) para demostraciones de laboratorio y prototipos.
- Formación y docencia en aprendizaje por imitación: el flujo `lerobot-train` y `lerobot-rollout` documentado permite reproducir el ajuste fino completo con la configuración publicada (20.000 pasos, lote 32, lr 0,0001).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de éxito de tarea, ni métricas de comparación frente a otros checkpoints; únicamente apunta al paper de SmolVLA (arXiv 2506.01844) para la evaluación del modelo base.

## Requisitos de hardware

- Tamaño del checkpoint: 450 millones de parámetros y 0,9 GB en safetensors; en fp16 el peso ocupa aproximadamente 0,9 GB y en fp32 unos 1,8 GB, sin contar overhead de carga.
- VRAM estimada para inferencia: por debajo de 4 GB en fp16 si se dispone de activaciones moderadas y batch pequeño, cifra coherente con la afirmación del paper de que es desplegable en hardware de consumo; no se publican mediciones exactas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090). Para entrenamiento con lote 32, la model card sugiere `--policy.device=cuda`; tarjetas A100 o H100 son holgadas, pero no se especifica el mínimo por la autora.
- Cabida en GPU de consumo: sí, el tamaño de 0,9 GB de pesos y el redimensionado de las cámaras a 256x256 apuntan a que una RTX 3060 o superior es suficiente para inferencia en tiempo real.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=...`), integración con `lerobot-train` para ajuste fino. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de acción robótica.
- Latencia y throughput: no disponible. La model card solo documenta la frecuencia del dataset (30 FPS), no la latencia de inferencia del checkpoint.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|---|
| SFAgen/robotwin_handover_block_..._smolvla_b32 | VLA (política robótica) | 450.046.176 | no disponible | apache-2.0 | Hugging Face, LeRobot | Checkpoint objeto de esta ficha, ajustado a una tarea de handover con ALOHA |
| lerobot/smolvla_base | VLA base | no disponible en esta ficha | no disponible | apache-2.0 (según repo base) | Hugging Face, LeRobot | Modelo base de SFAgen; sin ajuste específico para la tarea de handover |
| Modelos VLA más grandes (p. ej. OpenVLA) | VLA | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |
| Otros checkpoints LeRobot para ALOHA | VLA (políticas robóticas) | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Alcance muy restringido: la política está ajustada a una única tarea (handover de bloque rojo entre brazos y colocación en pad azul) con configuración de robot ALOHA y tres cámaras específicas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`); no se documenta generalización a otras tareas, objetos o morfologías.
- Dependencia de las observaciones: las claves de cámara deben coincidir exactamente con las del entrenamiento; un cambio de réplica (por ejemplo, `camera1` frente a `cam_high`) puede provocar fallos de ejecución.
- Dataset pequeño: 110 episodios y 31.280 fotogramas limitan la robustez frente a variaciones de iluminación, posición de objetos y fricción; no se informa de evaluación cuantitativa de éxito por parte del autor.
- Riesgo de alucinación motora y ejecución errónea: como toda política de imitación, puede generar trayectorias fuera de distribución sin señal de alerta; conviene supervisión humana o límites de seguridad de par en el brazo.
- Sesgos: no se documenta el sesgo del dataset (posiciones iniciales, objetos, condiciones de laboratorio) ni su distribución demográfica, al tratarse de una tarea de manipulación sin datos humanos.
- Licencia apache-2.0: permite uso comercial con atribución y concesión de patente, pero el autor no publica los términos del dataset ethanCSL/robotwin_handover_block_...; conviene verificarlos antes de producción.
- Idiomas: no se especifican idiomas soportados; las instrucciones de tarea documentadas están en inglés y no hay evidencia de generalización a otros idiomas.
- Contexto y cuantización: no se documentan mecanismos de cuantización ni longitud máxima de contexto; el despliegue debería realizarse en fp16 con las dependencias exactas de LeRobot 0.6.2.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el checkpoint no ha sido validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_Dpos
- Paper SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
