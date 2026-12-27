# utmRobotics/ROBO_ARM_v7

## Resumen

ROBO_ARM_v7 es una politica de imitacion (policy) de tipo ACT (Action Chunking with Transformers) entrenada con LeRobot 0.7.1 por el usuario utmRobotics para el brazo robotico `so101_follower` con una unica camara de muneca. El modelo consume el estado articular de 6 dimensiones y una imagen RGB de 480x640, y predice un vector de accion de 6 dimensiones; en lugar de emitir una accion por paso, predice bloques (chunks) de acciones, lo que reduce el error de composicion y mejora la estabilidad de la ejecucion en robot real.

Se entrena de forma supervisada sobre 400 episodios (37.895 fotogramas a 30 FPS) de una tarea concreta: clasificar cubos de color coral rojo, verde azulado y azul real en sus zonas correspondientes. Con 51,67 millones de parametros y 0,2 GB de pesos en safetensors, es un modelo pequeno, de 0,2 GB, disenado para ejecutarse en tiempo real en hardware de consumo junto al robot.

Su relevancia radica en que ejemplifica el flujo actual de robotica de codigo abierto con LeRobot: un pipeline reproducible de grabacion teleoperada, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`, con todos los hiperparametros publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de imitacion por fotograma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |
| Entradas | `observation.state` (6,), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Robot objetivo | `so101_follower` |
| Camaras | `wrist` |
| Pasos de entrenamiento | 15.000 |
| Batch size | 32 |
| Optimizador | AdamW, learning rate 1e-5 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que predice chunks de acciones (una secuencia corta de comandos futuros) a partir de la observacion actual, en lugar de predecir un unico paso. La arquitectura combina un codificador visual tipo ResNet para procesar la imagen de la camara de muneca con un transformer que fusiona la representacion visual con el estado articular de 6 dimensiones y genera el chunk de acciones mediante un decodificador autorregresivo con tokens de consulta. El modelo se entrena de forma supervisada (behavior cloning) sobre pares observacion-accion procedentes de teleoperacion, sin RLHF ni DPO.

Los datos provienen del dataset `utmRobotics/so101_color_sort_v7`: 400 episodios, 37.895 fotogramas a 30 FPS, con la tarea "Sort the coral red, teal, and royal blue cubes into their matching colored zones". El entrenamiento se realizo con `lerobot-train`, 15.000 pasos, batch 32, AdamW con learning rate 1e-5 y semilla 1000. No se documentan aumentos de datos, tecnicas de regularizacion adicionales ni detalles sobre la composicion exacta del dataset (variacion de posiciones, iluminacion o distractores).

## Capacidades

- Generacion de comandos de accion de 6 dimensiones para el brazo `so101_follower` a partir de imagen y estado articular.
- Prediccion de chunks de acciones, lo que aporta suavidad y consistencia temporal en el control.
- Percepcion visual limitada a una camara de muneca a 480x640.
- Ejecucion de una unica tarea de clasificacion de cubos por color.
- Integracion con el ecosistema LeRobot: `lerobot-rollout` para inferencia en robot real y `lerobot-train` para reentrenamiento.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision general ni audio.
- No es multilingue ni procesa texto libre: la tarea se pasa como cadena de texto fija al rollout.

## Casos de uso

- Clasificacion de piezas por color en una celula de laboratorio: el modelo ejecuta la tarea de ordenar cubos coral rojo, verde azulado y azul real en sus zonas, util como banco de pruebas de manipulacion visual.
- Reproduccion de experimentos academicos: permite replicar el pipeline ACT de LeRobot con hiperparametros y dataset publicados, util para comparar metodos de imitacion.
- Base para fine-tuning en tareas de picking-and-placing: al estar entrenado sobre 37.895 fotogramas de manipulacion con camara de muneca, sirve como inicializacion para tareas similares con datos propios.
- Prototipado rapido de politicas en robot de bajo coste: 0,2 GB de pesos y 51,7 M de parametros permiten inferencia en una GPU de consumo o incluso en CPU para pruebas lentas.
- Educacion y formacion en robotica de codigo abierto: los comandos de `lerobot-rollout` con parametros explicitos facilitan demostraciones en aula.
- Evaluacion de robustez de ACT ante variaciones de iluminacion y posicion: el modelo es un caso concreto para medir la sensibilidad de ACT en tareas de clasificacion por color.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por tamano (51,7 M de parametros, 0,2 GB en safetensors) cabe holgadamente en cualquier GPU con 4 GB o mas, y es viable en CPU para pruebas.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU NVIDIA con CUDA (desde RTX 3060 en adelante) es suficiente para inferencia en tiempo real a 30 FPS.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna; tambien en CPU para ejecucion lenta.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=utmRobotics/ROBO_ARM_v7` y `--strategy.type=base`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de politica).
- Latencia y throughput: no disponibles; el entrenamiento se hizo en CUDA y la inferencia debe mantener 30 FPS para el control, pero no hay cifras publicadas.
- Hardware adicional: robot `so101_follower`, puerto serie y camara OpenCV a 640x480 y 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| utmRobotics/ROBO_ARM_v7 (ACT) | 51,7 M | no aplica | Clasificacion de cubos por color con `so101_follower` | no disponible | Hugging Face, LeRobot |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | Imitacion general en manipulacion | no disponible | Paper arXiv:2304.13705 |
| Otras politicas LeRobot (p. ej. Diffusion Policy, TDMPC) | no disponible | no aplica | Manipulacion via LeRobot Hub | variable | Hugging Face, LeRobot |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre esta politica y alternativas de la misma tarea.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Entrenada para una unica tarea y un unico robot (`so101_follower`) con una camara `wrist`; no generaliza a otras tareas ni configuraciones sin reentrenamiento.
- Sensible a cambios de iluminacion, posicion de objetos, fondo y a la calibracion de la camara; no hay evaluacion publicada que cuantifique esta robustez.
- Sin resultados de evaluacion en robot real: la tasa de exito es desconocida.
- No es un modelo de lenguaje: no entiende instrucciones en texto libre ni soporta tool calling.
- Riesgo de alucinacion en el sentido de acciones incorrectas ante observaciones fuera de distribucion; conviene supervisar la ejecucion y limitar la duracion con `--duration`.
- El espacio de acciones asume 6 dimensiones y una camara; discrepancias en los nombres de camara rompen la ejecucion.
- Dataset de 400 episodios puede ser insuficiente para generalizacion amplia; no se documenta diversidad de escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v7
- Dataset: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v7
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v7
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de entrenamiento ACT: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
