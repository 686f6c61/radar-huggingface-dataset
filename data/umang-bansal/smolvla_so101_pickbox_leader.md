# Umang-Bansal/smolvla_so101_pickbox_leader

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y estado proprioceptivo. Este repositorio concreto, `Umang-Bansal/smolvla_so101_pickbox_leader`, es un ajuste fino del modelo base `lerobot/smolvla_base` para una tarea especifica de manipulacion: recoger un bloque y depositarlo en una caja con el robot SO-101 (variante follower).

El modelo resuelve el problema de la politica de imitacion end-to-end en robotica de bajo coste: consume tres imagenes de camara a 256x256 y un vector de estado de 6 dimensiones, y produce un vector de accion de 6 dimensiones a 30 FPS. Con 450 millones de parametros, esta pensado para desplegarse en hardware de consumo, lo que lo hace relevante para laboratorios y aficionados que no disponen de GPUs de datacenter.

La relevancia actual radica en su tamano reducido y su integracion nativa con LeRobot 0.6.1, que permite entrenar y ejecutar politicas roboticas con comandos CLI estandarizados. El modelo esta publicado bajo licencia Apache 2.0 y se apoya en el paper SmolVLA (arXiv:2506.01844).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, tipo transformer multimodal |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada de estado | `observation.state` de forma (6,) |
| Entradas visuales | 3 camaras de (3, 256, 256) |
| Salida de accion | `action` de forma (6,) |
| Tipo de robot | `so_follower` (SO-101 follower) |
| Frecuencia de datos | 30 FPS |
| Libreria | lerobot 0.6.1 |
| Modelo base | lerobot/smolvla_base |
| Tamano del repo | 5.3 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA compacto que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en una unica red. El modelo consume observaciones multimodales (tres flujos de imagen de 256x256 y un vector de estado de 6 dimensiones) y emite directamente un vector de accion de 6 dimensiones, sin modulo de planificacion separado. La arquitectura sigue el diseno descrito en el paper SmolVLA (arXiv:2506.01844), orientado a reducir coste computacional manteniendo rendimiento competitivo en tareas de manipulacion.

El ajuste fino se realizo sobre el dataset `Umang-Bansal/so101_pickbox_leader_clean`, compuesto por 61 episodios y 17.324 fotogramas a 30 FPS para la tarea "Pick up the block and place it in the box". La configuracion de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW con learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.1. No se dispone de informacion sobre el volumen total de datos de preentrenamiento del modelo base, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control de robot manipulador SO-101 (follower) mediante politica de imitacion end-to-end.
- Percepcion visual multimodal con tres camaras simultaneas (front y wrist, segun la model card).
- Fusion de estado proprioceptivo de 6 dimensiones con observaciones visuales.
- Generacion de acciones continuas de 6 dimensiones a 30 FPS.
- Ejecucion de una tarea especifica de pick-and-place: "Pick up the block and place it in the box".
- Despliegue en hardware de consumo gracias a sus 450 M de parametros.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto general.

## Casos de uso

- **Automatizacion de pick-and-place en laboratorio**: el modelo ejecuta la tarea de recoger un bloque y colocarlo en una caja con el robot SO-101, adecuado para prototipos de investigacion en manipulacion.
- **Benchmark de politicas de imitacion**: sirve como referencia reproducible para comparar tecnicas de imitation learning sobre el mismo dataset y robot.
- **Educacion en robotica**: al ejecutarse en hardware de consumo y con comandos CLI de LeRobot, es util para cursos y talleres donde se ensena VLA sin infraestructura de datacenter.
- **Base para ajuste fino en tareas similares**: al derivar de `lerobot/smolvla_base`, puede reentrenarse con `lerobot-train` sobre nuevos datasets de pick-and-place con el mismo robot.
- **Validacion de pipelines LeRobot**: permite probar el flujo completo de `lerobot-rollout` con `--strategy.type=base` para verificar hardware, camaras y calibracion antes de entrenar politicas propias.
- **Investigacion en robotica de bajo coste**: su tamano de 450 M de parametros y licencia Apache 2.0 facilitan experimentos academicos con presupuesto limitado.
- **Pruebas de robustez visual**: al depender de tres camaras, permite estudiar como afectan cambios de iluminacion, posicion de objetos o distractores al exito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito en robot real, latencia medida ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (5.3 GB de repo), la inferencia en fp32 requeriria aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y vision.
- GPU recomendadas: no especificadas por el autor; el paper del modelo base indica despliegue en hardware de consumo.
- Compatibilidad con GPU de consumo: probable en GPUs con al menos 4-8 GB de VRAM, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=Umang-Bansal/smolvla_so101_pickbox_leader` y `--strategy.type=base`; entrenamiento con `lerobot-train` usando `--policy.device=cuda`.
- Latencia y throughput: no disponibles; los datos de entrenamiento estan a 30 FPS, pero no se confirma que la inferencia alcance esa frecuencia en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Umang-Bansal/smolvla_so101_pickbox_leader | 450 M | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para ajuste fino | no disponible en la informacion | Hugging Face |
| Otros modelos VLA de la familia SmolVLA | no disponible | no disponible | Manipulacion robotica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea ("Pick up the block and place it in the box") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- No se han publicado evaluaciones de tasa de exito, por lo que se desconoce su robustez en condiciones reales.
- Depende de la configuracion exacta de camaras (nombres e indices) con la que fue entrenado; un cambio en la disposicion o calibracion puede degradar el rendimiento.
- Riesgo de sobreajuste al dataset de 61 episodios y 17.324 fotogramas, que es reducido.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- No se dispone de informacion sobre sesgos, ya que el modelo opera sobre percepcion visual robotica y no sobre texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Umang-Bansal/smolvla_so101_pickbox_leader
- Dataset de entrenamiento: https://huggingface.co/datasets/Umang-Bansal/so101_pickbox_leader_clean
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Umang-Bansal/so101_pickbox_leader_clean
