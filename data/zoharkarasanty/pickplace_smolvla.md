# zoharkarasanty/pickplace_smolvla

## Resumen

`zoharkarasanty/pickplace_smolvla` es un modelo de vision-lenguaje-accion (VLA) basado en SmolVLA, fine-tuneado por el usuario zoharkarasanty a partir del checkpoint base `lerobot/smolvla_base`. Resuelve una tarea robotica concreta de pick-and-place: "put the blue block into the red lid" y su tarea inversa "take the blue block out of the red lid". Se distribuye a traves de la libreria LeRobot de Hugging Face y esta pensado para ejecutarse sobre un robot WidowX AI follower con dos camaras (`third_person` y `wrist`).

El modelo tiene 450.046.176 parametros (aproximadamente 450 millones) y un repositorio de 0,9 GB en formato safetensors. Es relevante porque demuestra el flujo completo de imitation learning en robotica con LeRobot: partir de un VLA compacto preentrenado, grabar un dataset propio (290 episodios, 108.653 frames a 15 FPS) y obtener una politica desplegable en hardware de consumo, sin necesidad de modelos de miles de millones de parametros.

Licencia Apache 2.0 y sin datos de benchmarks publicados por el autor; su valor practico esta en servir como referencia reproducible de fine-tuning VLA para tareas de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun el paper SmolVLA (arXiv:2506.01844); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de politica robotica, no de chat) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion descrito en el paper arXiv:2506.01844 como un VLA compacto y eficiente, con rendimiento competitivo a coste computacional reducido y desplegable en hardware de consumo. Esta instancia concreta es un fine-tune de `lerobot/smolvla_base` con 450 millones de parametros, entrenado mediante imitation learning con LeRobot 0.6.0.

El entrenamiento se realizo sobre el dataset `zoharkarasanty/blue_block_pick_place_2026-12-16-17`: 290 episodios, 108.653 frames a 15 FPS, con dos tareas ("put the blue block into the red lid" y "take the blue block out of the red lid"). Configuracion: 20.000 pasos, batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la informacion disponible si hubo RLHF, DPO ni que innovaciones tecnicas especificas del paper se aplicaron en este fine-tune.

La politica consume `observation.state` de forma (6,), tres imagenes de (3, 256, 256) (`observation.images.camera1`, `camera2`, `camera3`) y produce una accion de forma (7,). El tipo de robot declarado es `widowxai_follower_robot` con camaras `third_person` y `wrist`.

## Capacidades

- Generacion de acciones de manipulacion robotica de 7 dimensiones a partir de observaciones visuales y de estado del robot.
- Control de pick-and-place entre un bloque azul y una tapa roja, en ambas direcciones (meter y sacar).
- Condicionamiento por instruccion textual en ingles (`--task="put the blue block into the red lid"`).
- Fusion de multiples vistas: tres entradas visuales de 256x256 (camara en tercera persona y camara en muneca, segun la model card).
- Ejecucion en bucle cerrado sobre el robot mediante `lerobot-rollout` con `--strategy.type=base`.
- Fine-tuning adicional sobre datasets propios con `lerobot-train`.
- No disponible: tool calling, function calling, agentes multi-paso, capacidades multilingues, modo thinking, audio o vision general fuera del bucle de control robotico.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea "put the blue block into the red lid" sobre un WidowX AI follower con dos camaras, usando la politica como controlador de bajo nivel en bucle cerrado a partir de las observaciones de estado (6,) y de las tres imagenes de 256x256.
- Base para fine-tuning en nuevas tareas de manipulacion: al estar construido sobre `lerobot/smolvla_base`, sirve como punto de partida reproducible para entrenar politicas propias con `lerobot-train` sobre datasets grabados con LeRobot, reutilizando la configuracion de 20.000 pasos y batch 64.
- Evaluacion comparativa de metodos de imitation learning: el repo documenta dataset, hiperparametros y version de LeRobot (0.6.0), lo que permite reproducir el experimento y medir tasas de exito frente a otras politicas VLA.
- Prototipado en hardware de consumo: al ser un VLA compacto de 450 millones de parametros y 0,9 GB de pesos, se puede desplegar en estaciones de trabajo con GPU consumer, sin servidores de inferencia de gran escala.
- Docencia y formacion en robotica: el flujo completo (instalacion de LeRobot, grabacion de datos, entrenamiento y rollout con `--duration=60`) sirve como ejemplo didactico de un pipeline VLA de extremo a extremo.
- Integracion en celdas de clasificacion de piezas: la politica puede adaptarse a tareas de recoger y depositar objetos en contenedores, cambiando el dataset de entrenamiento y la instruccion textual de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito en robot real, ni comparativas con otras politicas en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos en safetensors de 0,9 GB, el modelo cabe con holgura en GPUs consumer de 8 GB o superiores en precision completa o semi.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se ejecuta con `--policy.device=cuda`, por lo que se asume GPU NVIDIA.
- Cabe en GPU consumer: si, por tamano de pesos (0,9 GB) y numero de parametros (450 millones), aunque el requisito exacto depende de las tres entradas visuales de 256x256 y del bucle de control en tiempo real.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica.
- Latencia y throughput: no disponibles. El dataset de entrenamiento se grabo a 15 FPS, pero no se publica la frecuencia de control en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zoharkarasanty/pickplace_smolvla` | 450.046.176 | 3 imagenes 256x256 + estado (6,); salida accion (7,) | Sin evaluacion publicada | apache-2.0 | Hugging Face (LeRobot) |
| `lerobot/smolvla_base` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (LeRobot) |
| Otras politicas VLA (p. ej. OpenVLA, pi0) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible |

La unica comparativa directa documentada es con el checkpoint base `lerobot/smolvla_base`, del que este modelo es un fine-tune. No hay datos de rendimiento para establecer comparaciones cuantitativas con otras politicas VLA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado con 290 episodios de una unica tarea y un unico objeto (bloque azul y tapa roja), es probable que generalice mal a objetos, colores, posiciones o iluminacion distintos; la model card sugiere anotar en la evaluacion cualquier factor que afecte a la dificultad.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es ejecutar acciones incorrectas o inseguras ante observaciones fuera de distribucion.
- Limitaciones de contexto o idioma: las instrucciones de tarea estan en ingles y limitadas a las dos tareas del dataset; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el paper SmolVLA deberian citarse; la model card incluye una seccion de citation para LeRobot.
- Caveats para produccion: no hay evaluacion en robot real publicada, por lo que la tasa de exito es desconocida; las camaras y el puerto del robot deben coincidir con los nombres de observacion del entrenamiento (`third_person`, `wrist`); el tipo de robot esta fijado a `widowxai_follower_robot`; sin `--duration` el rollout se ejecuta indefinidamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoharkarasanty/pickplace_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/zoharkarasanty/blue_block_pick_place_2026-12-16-17
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=zoharkarasanty/blue_block_pick_place_2026-12-16-17
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
