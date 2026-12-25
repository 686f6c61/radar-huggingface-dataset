# swagatk/smolvla_so101_task1_99ep_fixed_bs32

## Resumen

`swagatk/smolvla_so101_task1_99ep_fixed_bs32` es un policy de robotica basado en SmolVLA, un modelo vision-language-action (VLA) compacto desarrollado en el marco de LeRobot de Hugging Face. Se trata de un fine-tuning de `lerobot/smolvla_base` sobre un dataset propio de pick-and-place con el brazo SO-101 (`so_follower`), con 99 episodios y 45.481 frames a 30 FPS para la tarea "Pick up the cube and place it in the green box".

El modelo consume el estado articular de 6 dimensiones y cuatro entradas visuales (tres camaras de 256x256 y una camara de 480x640) y produce un vector de accion de 6 dimensiones. Con 450 millones de parametros, SmolVLA esta disenado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y proyectos de robotica con presupuesto limitado que quieren reproducir pipelines de imitation learning de extremo a extremo.

La relevancia de esta ficha concreta es acotada: es un policy especializado y de autoria individual, con 0 descargas y sin resultados de evaluacion publicados, por lo que debe tratarse como un ejemplo reproducible de entrenamiento mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action compacta y eficiente, segun la descripcion de la model card, que logra rendimiento competitivo con costes computacionales reducidos y puede desplegarse en hardware de consumo. Los detalles internos (backbone de vision, codificador de lenguaje, cabecera de acciones) no se especifican en la informacion disponible; el paper asociado es arXiv:2506.01844.

El fine-tuning se realizo con LeRobot version 0.7.1 sobre el dataset `swagatk/so101_pick_place_task1_99ep_fixed`: 99 episodios, 45.481 frames a 30 FPS, una unica tarea de pick-and-place. La configuracion de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica si hubo tecnicas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Control de brazo robotico `so_follower` (SO-101) en tareas de pick-and-place.
- Fusion de multiples camaras: tres entradas de 256x256 y una de 480x640.
- Ejecucion condicionada por instruccion en lenguaje natural (`--task="Pick up the cube and place it in the green box"`).
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Sin capacidades documentadas de tool calling, agentes, razonamiento multi-paso ni generacion de texto conversacional.

## Casos de uso

- Pick-and-place en laboratorio: ejecutar la tarea entrenada ("Pick up the cube and place it in the green box") sobre el brazo SO-101 mediante `lerobot-rollout` con `--strategy.type=base`, util como referencia reproducible de imitation learning.
- Evaluacion de pipelines de LeRobot: usar el policy como ejemplo funcional para validar la instalacion, la calibracion de camaras y el flujo de rollout antes de entrenar policies propios.
- Reentrenamiento y fine-tuning: partir del mismo esqueleto de configuracion (AdamW, lr 1e-4, 20.000 pasos, batch 16) para adaptar SmolVLA a nuevas tareas o posiciones de objetos.
- Prototipado de robotica de bajo coste: desplegar un modelo VLA de 450 millones de parametros en GPU de consumo para demostraciones academicas o docentes.
- Generacion de datasets: usar el policy para explorar el espacio de estados y comparar trayectorias frente a las 99 demostraciones del dataset original.
- Investigacion en generalizacion: evaluar la sensibilidad del modelo a cambios de iluminacion, posicion de objetos o distractores, dado que la model card sugiere reportar esas condiciones en la evaluacion.
- Benchmark interno de VLA: servir como linea base cuantitativa (tasas de exito por tarea) frente a otros policies entrenados sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 450 millones de parametros, la inferencia en FP32 ronda los 1,8 GB de pesos y en BF16/FP16 unos 0,9 GB, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; la model card solo afirma que SmolVLA puede desplegarse en hardware de consumo.
- Compatibilidad con GPU de consumo: si, segun la afirmacion generica de la model card; no se enumeran modelos concretos.
- Opciones de despliegue: LeRobot CLI (`lerobot-rollout`) es el unico metodo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `swagatk/smolvla_so101_task1_99ep_fixed_bs32` | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face, 0 descargas |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | apache-2.0 (segun el modelo base citado) | Hugging Face |
| Otros policies VLA (p. ej. variantes de OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables evaluados sobre el mismo dataset en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea ("Pick up the cube and place it in the green box") y sobre un unico tipo de robot (`so_follower`); no se espera generalizacion a otras tareas o morfologias.
- Sin evaluacion cuantitativa publicada: la tasa de exito real es desconocida.
- El modelo espera cuatro entradas visuales con nombres concretos; las tres camaras de 256x256 y la de 480x640 deben coincidir con las keys de observacion del entrenamiento.
- El repo ocupa 52,0 GB, muy superior al tamano de los pesos de 450 millones de parametros, lo que apunta a checkpoints o artefactos adicionales; conviene revisar antes de descargar.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas en ejecucion fisica: no hay red de seguridad documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; hay que conservar avisos y atribuciones del modelo base.
- Advertencia general de uso: un policy de robotica sin evaluacion debe probarse en entornos controlados y con paradas de emergencia antes de cualquier uso que implique cerca de personas u objetos fragiles.
- El autor tiene 0 descargas y 0 likes; no hay evidencia externa de calidad ni mantenimiento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/swagatk/smolvla_so101_task1_99ep_fixed_bs32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/swagatk/so101_pick_place_task1_99ep_fixed
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=swagatk/so101_pick_place_task1_99ep_fixed
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
