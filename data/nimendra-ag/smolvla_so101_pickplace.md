# nimendra-ag/smolvla_so101_pickplace

## Resumen

`nimendra-ag/smolvla_so101_pickplace` es un policy de robotica basado en SmolVLA, un modelo vision-language-action (VLA) compacto desarrollado en el ecosistema LeRobot de Hugging Face. El modelo ha sido afinado desde `lerobot/smolvla_base` por el usuario `nimendra-ag` para una tarea concreta de manipulacion: recoger un bloque negro y depositarlo en un cuenco, sobre un robot `so_follower` (SO-101).

SmolVLA combina percepcion visual, comprension de instrucciones en lenguaje natural y generacion de acciones motoras en un unico modelo de unos 450 millones de parametros, disenado para ejecutarse en hardware de consumo. Este checkpoint concreto es un fine-tuning de imitacion con 50 episodios y 29.142 frames a 30 FPS, entrenado durante 600 pasos con AdamW.

Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de politicas VLA de bajo coste: un modelo base abierto, un dataset pequeno y un comando de rollout para ejecutarlo en un brazo robotico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) SmolVLA, basada en transformers con modulo de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,9 GB) |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset: "Pick up the black block and place it in the bowl.") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Robot | so_follower (SO-101) |
| Camaras | wrist, top (3 entradas visuales de 3x256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Dataset de entrenamiento | nimendra-ag/so101_stemlink_pickplace (50 episodios, 29.142 frames, 30 FPS) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que procesa observaciones multimodales (imagenes de camaras e estado proprioceptivo del robot) junto con una instruccion textual, y produce un vector de acciones de 6 dimensiones para el control del brazo. La arquitectura sigue el diseno descrito en el paper arXiv:2506.01844, orientado a reducir coste computacional frente a VLA de mayor tamano manteniendo rendimiento competitivo y permitiendo despliegue en hardware de consumo.

El entrenamiento de este checkpoint es un fine-tuning de imitacion supervisada desde `lerobot/smolvla_base` sobre el dataset `nimendra-ag/so101_stemlink_pickplace`. La configuracion registrada es: 600 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.7.1. El dataset contiene 50 episodios y 29.142 frames a 30 FPS de una unica tarea de pick-and-place. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones para un brazo robotico SO-101 (`so_follower`).
- Percepcion visual multimodal a partir de tres entradas de imagen de 3x256x256 (camaras wrist y top).
- Condicionamiento por instruccion en lenguaje natural (task prompt en ingles).
- Fusion de estado proprioceptivo del robot (vector de 6 componentes) con observaciones visuales.
- Ejecucion de politicas de imitacion en tiempo real a 30 FPS mediante `lerobot-rollout`.
- Fine-tuning adicional desde el modelo base con `lerobot-train`.
- No es un modelo de proposito general: no genera texto libre, codigo ni matematicas; su salida es exclusivamente el vector de accion.

## Casos de uso

- Pick-and-place en laboratorio: ejecutar la tarea "Pick up the black block and place it in the bowl." sobre un SO-101 real con `lerobot-rollout --strategy.type=base`, usando las camaras wrist y top calibradas. Es el caso para el que fue entrenado.
- Prototipado rapido de politicas VLA: servir como referencia de fine-tuning de SmolVLA con un dataset pequeno (50 episodios) para validar el pipeline completo antes de escalar a tareas mas complejas.
- Educacion e investigacion en robotica: demostrar el ciclo registro de datos, entrenamiento y despliegue con LeRobot en hardware de bajo coste.
- Evaluacion de generalizacion: probar el policy con posiciones de objeto, iluminacion o distractores distintos a los del dataset para medir robustez (no hay resultados publicados de evaluacion).
- Base para transferencia a otras tareas: reutilizar el checkpoint como punto de partida para fine-tuning en tareas relacionadas de manipulacion con el mismo robot.
- Integracion en pipelines de robotica reproducible: el modelo y el dataset estan versionados en el Hub y se ejecutan con comandos CLI de LeRobot, lo que facilita reproducir experimentos en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion en robot real para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos en safetensors (repo de 0,9 GB), el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible en la informacion; SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base; no se especifican modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) para ejecucion en robot; `lerobot-train` para fine-tuning con `--policy.device=cuda`.
- Latencia y throughput: no disponible; la captura de datos y la ejecucion se realizan a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimendra-ag/smolvla_so101_pickplace | 450 M | no disponible | Pick-and-place SO-101 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible | no disponible | VLA base generalista | no disponible en la informacion | Hugging Face |
| Otros VLA de robotica (p. ej. OpenVLA, pi0) | no disponible | no disponible | Manipulacion robotica | no disponible en la informacion | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se proporcionan datos de otros VLA en la informacion disponible.

## Limitaciones y advertencias

- Entrenado para una unica tarea y un unico robot (`so_follower`); no se espera generalizacion a otras tareas sin fine-tuning.
- No hay resultados de evaluacion publicados: el exito real en robot no esta cuantificado.
- El dataset de entrenamiento es pequeno (50 episodios, 29.142 frames), lo que limita la robustez ante variaciones de posicion, iluminacion o distractores.
- Las instrucciones del dataset estan en ingles; no se documenta soporte multilingue.
- Las camaras deben coincidir con las claves de observacion entrenadas (wrist, top) y calibrarse correctamente para que el policy funcione.
- Riesgo de sobreajuste a la configuracion fisica concreta del montaje usado para grabar el dataset.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas aqui.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimendra-ag/smolvla_so101_pickplace
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/nimendra-ag/so101_stemlink_pickplace
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nimendra-ag/so101_stemlink_pickplace
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Registro de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
