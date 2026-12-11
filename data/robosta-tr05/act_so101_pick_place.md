# robosta-tr05/act_so101_pick_place

## Resumen

`act_so101_pick_place` es una politica de aprendizaje por imitacion basada en ACT (Action Chunking with Transformers) publicada en Hugging Face por el usuario robosta-tr05. No es un modelo de lenguaje: es un controlador visuomotor entrenado para una tarea robotica concreta, "Pick up the vial and place it in the rack", sobre un robot de tipo `so_follower` (SO-101) con dos camaras (`front` y `wrist`). El modelo consume el estado articular de 6 dimensiones y dos imagenes RGB de 480x640, y produce acciones de 6 dimensiones.

ACT predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y permite ejecutar politicas de imitacion con tasas de exito razonables a partir de datos de teleoperacion. El modelo tiene 51.668.614 parametros y se distribuye en formato safetensors dentro de la libreria LeRobot, con un tamano de repositorio de 0,2 GB.

Es relevante como ejemplo reproducible del flujo completo de LeRobot: grabacion de datos, entrenamiento de una politica ACT y despliegue en robot real mediante `lerobot-rollout`. Su utilidad practica esta acotada a la tarea y al hardware para el que fue entrenado, y no se han publicado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica visuomotora; ventana de observacion definida por la configuracion ACT, no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `front`, `wrist` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | `observation.images.front` y `observation.images.wrist`, forma `(3, 480, 640)` |
| Salida | `action`, forma `(6,)` |
| Libreria | LeRobot 0.7.0 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que combina un codificador visual (transformers sobre las imagenes de las camaras `front` y `wrist`) con un transformer que decodifica secuencias de acciones. En lugar de predecir una unica accion por paso, el modelo genera un chunk de acciones futuras, lo que mejora la estabilidad del control y mitiga el problema de la acumulacion de errores en horizontes largos. El estado articular de 6 dimensiones se concatena con las representaciones visuales para condicionar la prediccion.

El entrenamiento se realizo con LeRobot 0.7.0 sobre el dataset `robosta-tr05/so101_pick_place`, compuesto por 10 episodios y 12.557 fotogramas a 30 FPS, todos ellos de la tarea "Pick up the vial and place it in the rack". La configuracion fue de 2.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje supervisado a partir de demostraciones teleoperadas. El volumen de datos es reducido, lo que condiciona la generalizacion del modelo.

## Capacidades

- Control visuomotor de un brazo robotico SO-101 para la tarea de recoger un vial y colocarlo en un soporte.
- Prediccion de chunks de acciones de 6 dimensiones a partir de estado articular e imagenes de dos camaras.
- Ejecucion autonoma en bucle mediante `lerobot-rollout` con `--strategy.type=base`.
- Aprendizaje por imitacion a partir de datos teleoperados; no requiere definicion manual de recompensas.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues.
- No dispone de modo de razonamiento, vision general, audio ni generacion de texto.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recogida y colocacion de viales en un soporte, adecuado para tareas repetitivas de manipulacion con objetos pequenos en un entorno controlado.
- Prototipado rapido de politicas con LeRobot: sirve como referencia para validar el pipeline completo (grabacion, entrenamiento, despliegue) antes de escalar a tareas mas complejas.
- Banco de pruebas de hardware SO-101: permite verificar calibracion de camaras y articulaciones comparando el comportamiento del modelo con la tarea esperada.
- Docencia y divulgacion en robotica de imitacion: ejemplo reproducible de ACT con configuracion y comandos documentados, util para cursos y talleres.
- Base para fine-tuning en tareas similares: al compartir arquitectura y formato LeRobot, puede reentrenarse con nuevos datasets de pick-and-place para adaptarlo a otros objetos o posiciones.
- Investigacion en chunking de acciones: permite comparar el comportamiento de ACT frente a otras politicas (Diffusion Policy, VQ-BeT) sobre el mismo robot y dataset.
- Validacion de estrategias de aumento de datos: con solo 10 episodios, es un caso de estudio para medir como afectan variaciones de iluminacion, posicion o distractores a la tasa de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parametros en safetensors (fp32) el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; una RTX 3060 o superior permite ejecutar la politica sin problemas. Para entrenamiento se recomienda al menos una RTX 4090 o una A100 si se amplia el dataset.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch en CUDA o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La politica opera a 30 FPS segun la tasa de captura del dataset, pero no se publican mediciones de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robosta-tr05/act_so101_pick_place` | 51.668.614 | ACT (LeRobot) | Estado 6D + 2 imagenes 480x640 | no disponible | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | ACT (referencia) | Configurable | codigo abierto (repositorio original) | Paper y repositorio |
| Diffusion Policy | no disponible | Politica por difusion | Configurable | codigo abierto | Repositorio publico |
| Otras politicas LeRobot (p. ej. VQ-BeT, TDMPC) | variable | Multiples | Configurable | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada, por lo que la comparacion se limita a aspectos estructurales.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea "Pick up the vial and place it in the rack"; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido (10 episodios, 12.557 fotogramas), lo que aumenta el riesgo de sobreajuste y de fallos ante cambios de posicion, iluminacion o distractores.
- Sin resultados de evaluacion publicados: se desconoce la tasa de exito real en robot fisico.
- Dependencia del hardware exacto: el modelo asume un robot `so_follower` con camaras `front` y `wrist` en las posiciones y calibracion usadas durante la grabacion.
- Licencia no especificada ("More Information Needed"), lo que impide confirmar si se permite uso comercial.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones en lenguaje natural ni soporta tool calling.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de acciones incorrectas o inseguras ante observaciones fuera de distribucion.
- Para uso en produccion se recomienda validar en entorno controlado, anadir paradas de seguridad y monitorizar la ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr05/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr05/so101_pick_place
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr05/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
