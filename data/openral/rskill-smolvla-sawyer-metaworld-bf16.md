# OpenRAL/rskill-smolvla-sawyer-metaworld-bf16

## Resumen

`rskill-smolvla-sawyer-metaworld-bf16` es un paquete de habilidad (rSkill) publicado por OpenRAL que empaqueta un modelo Vision-Language-Action (VLA) SmolVLA de aproximadamente 450 millones de parametros, afinado sobre el benchmark MetaWorld MT50 de manipulacion robotica. El modelo subyacente procede de `lerobot/smolvla_metaworld`, a su vez derivado de `lerobot/smolvla_base`, y se distribuye en precision bf16 con runtime PyTorch.

El paquete resuelve un problema de integracion: expone un checkpoint VLA multi-tarea (una sola serie de pesos cubre las 50 tareas de MetaWorld sobre un brazo Rethink Sawyer simulado en MuJoCo) junto con un manifiesto declarativo (`openral_core.RSkillManifest`) que fija el contrato de sensores, la normalizacion, el embodiment y el presupuesto de latencia (150 ms por chunk). Es relevante porque permite evaluar y ejecutar politicas VLA de forma reproducible mediante la CLI de OpenRAL, sin tener que reconstruir el pipeline de observaciones ni el mapeo de camaras.

La arquitectura es la de SmolVLA (paper arXiv:2506.01844), un modelo eficiente de vision-lenguaje-accion disenado para control robotico con requisitos computacionales reducidos. El idioma declarado es ingles y la licencia es Apache-2.0, con uso comercial permitido segun el manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) SmolVLA; backbone transformer con codificador visual y modulo de accion |
| Parametros totales | ~450 M (0,45 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica por chunk de accion, no de texto) |
| Tipos de cuantizacion | bf16 (dtype declarado en el manifiesto) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos PyTorch en safetensors servidos desde `hf://lerobot/smolvla_metaworld` (formato exacto de fichero no disponible) |

Datos adicionales del manifiesto: `version` 0.1.0, `role` s1, `runtime` pytorch, `latency_budget.per_chunk_ms` 150 ms, `evaluated_tasks` `["metaworld"]`, `is_commercial_use_allowed` true.

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un backbone de lenguaje compacto y una cabeza de prediccion de acciones por chunk. El checkpoint aqui publicado es un afinado sobre el conjunto de datos `lerobot/metaworld_mt50`, que contiene demostraciones de 50 tareas de manipulacion del benchmark MetaWorld ejecutadas sobre un brazo Rethink Sawyer simulado en MuJoCo a traves de lerobot.

El modelo es multi-tarea: un unico conjunto de pesos cubre toda la familia MetaWorld, por lo que el manifiesto lo habilita mediante la entrada de familia `evaluated_tasks: ["metaworld"]`, que cubre todos los identificadores `metaworld/<task>-v3` y el identificador de escena `metaworld`. El contrato de observaciones esta verificado contra el checkpoint de lerobot: estado de propriocepcion de 4 dimensiones, una unica entrada RGB `observation.images.camera1` (resolucion minima 224x224, mapeada desde la camara de esquina `corner2` de 480x480 nativos) y estadisticas de normalizacion. No se aplica volteo de imagen en el adaptador porque `MetaworldEnv` de lerobot ya corrige la inversion de 180 grados de la camara de esquina. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica por chunk a partir de observaciones visuales y de propriocepcion (politica VLA).
- Control multi-tarea: una sola politica cubre las 50 tareas del benchmark MetaWorld MT50 (y, por extension, las 10 de MT10).
- Entrada visual unica RGB (`observation.images.camera1`) con estado de propriocepcion de 4 dimensiones.
- Ejecucion en simulacion MuJoCo mediante lerobot (`MetaworldEnv`).
- Integracion con el runtime de OpenRAL mediante manifiesto rSkill y CLI de evaluacion (`openral benchmark scene`, `openral benchmark run`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Modo thinking, vision generativa, audio: no disponibles.

## Casos de uso

- Evaluacion reproducible de politicas VLA en investigacion: ejecutar `openral benchmark run --suite metaworld_mt50 --rskill rskills/smolvla-metaworld` para obtener un JSON de resultados con `reproduced_locally=true`, util como linea base antes de entrenar variantes propias.
- Prototipado de control de manipulacion en simulacion: usar las cinco escenas de demostracion (`scenes/benchmark/metaworld_*.yaml`) para validar el pipeline de observaciones y el mapeo de camaras en minutos, sin entrenar nada.
- Comparacion de metodos de afinado: al ser un checkpoint multi-tarea de 450 M con licencia Apache-2.0, sirve como punto de partida para experimentos de fine-tuning sobre subconjuntos de tareas de MetaWorld y medir transferencia entre tareas.
- Docencia y formacion en robotica: el coste computacional reducido (bf16, ~450 M de parametros, presupuesto de 150 ms por chunk) permite ejecutar episodios completos en una GPU de consumo y mostrar el ciclo percepcion-accion en clases o talleres.
- Integracion en pipelines de evaluacion continua: la CLI de OpenRAL y el manifiesto versionado permiten fijar una version de habilidad concreta (`0.1.0`) y ejecutar suites MT10/MT50 como smoke test de regresion tras cambios en el entorno o en el runtime.
- Base para despliegue en el arnes de OpenRAL: el manifiesto declara runtime, dtype, contrato de sensores y latencia, de modo que un orquestador puede cargar la habilidad mediante `rSkill.from_yaml(...)` y encadenarla con otras habilidades del mismo ecosistema.
- Referencia para validacion de contratos de sensores: el paquete documenta y verifica el mapeo `corner2` (480x480) a `observation.images.camera1` (224x224) y la inversion de 180 grados, lo que resulta util como plantilla al portar otros checkpoints de lerobot.

## Benchmarks y rendimiento

Resultados publicados en la model card, reproducidos localmente por el autor del paquete:

| Suite | Tareas | Protocolo | Resultado |
|---|---|---|---|
| MetaWorld MT50 | 50 | 1 episodio / semilla 0 / `max_steps=200` | 15/50 resueltas, media 0,30 |

Tareas resueltas con tasa de exito 1,0 en la semilla 0: `assembly-v3`, `button-press-topdown-v3`, `button-press-v3`, `coffee-button-v3`, `door-close-v3`, `door-lock-v3`, `drawer-close-v3`, `faucet-close-v3`, `handle-press-side-v3`, `handle-press-v3`, `pick-place-v3`, `pick-place-wall-v3`, `plate-slide-back-side-v3`, `plate-slide-side-v3`, `push-v3`.

Advertencia del propio autor: las cifras de un episodio por semilla son un smoke test barato del conjunto principal, no una afirmacion equivalente a la del paper; el exito por tarea en las tareas mas dificiles es sensible a la semilla. Para una cifra comparable a la del paper hay que aumentar `n_episodes` (50 objetivos por tarea). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita (`min_vram_gb: null` en el manifiesto). Como referencia orientativa a partir del tamano (~450 M de parametros en bf16, es decir, del orden de 0,9 GB solo en pesos), el modelo deberia caber holgadamente en GPU de consumo, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano y el dtype bf16, pero no hay confirmacion en la model card.
- Opciones de despliegue: runtime PyTorch con la libreria `lerobot` y el cargador `openral_rskill` (`rSkill.from_yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica VLA de este tipo.
- Latencia y throughput: presupuesto declarado de 150 ms por chunk (`latency_budget.per_chunk_ms: 150.0`). No se publican medidas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRAL/rskill-smolvla-sawyer-metaworld-bf16 | ~450 M | no disponible | MT50: 15/50, media 0,30 (1 episodio, semilla 0) | Apache-2.0 | Hugging Face, via OpenRAL rSkill |
| lerobot/smolvla_metaworld | ~450 M | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | ~450 M | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

Las tres entradas comparten arquitectura y familia; el paquete de OpenRAL se diferencia por anadir manifiesto rSkill, contrato de sensores verificado, escenas de demostracion y resultados de evaluacion reproducidos localmente. No se dispone de datos de modelos VLA alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para el embodiment `sawyer` en simulacion MetaWorld; los tags `libero` y `so100_follower` se excluyen de forma intencionada y no se garantiza su funcionamiento en Franka Panda ni en SO-100.
- Las cifras de evaluacion corresponden a 1 episodio por tarea con semilla 0 y `max_steps=200`; el propio autor advierte que son un smoke test y que el exito en tareas dificiles es sensible a la semilla. No deben citarse como resultado equivalente al del paper.
- El campo `inference: false` aparece en los metadatos de la model card; la ejecucion se realiza a traves del runtime de OpenRAL y lerobot, no mediante la Inference API de Hugging Face.
- El modelo opera sobre simulacion MuJoCo; no hay evidencia en la informacion disponible de transferencia a un brazo Sawyer fisico.
- La resolucion de entrada se especifica como minima de 224x224 y el mapeo desde `corner2` (480x480) depende de que `MetaworldEnv` aplique la correccion de 180 grados; usar otro entorno sin esa correccion invalidaria el contrato de observaciones.
- El estado de propriocepcion debe ser de 4 dimensiones y las estadisticas de normalizacion deben coincidir con las del checkpoint de lerobot; cualquier desviacion degrada el rendimiento.
- El modelo declara unicamente ingles y no se documentan capacidades de texto general, razonamiento o tool calling.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez fuera de MetaWorld en la informacion disponible.
- Licencia Apache-2.0 con `is_commercial_use_allowed: true`, pero el uso comercial en un robot fisico requeriria validacion propia, dado que el entrenamiento es exclusivamente simulado.
- La fecha de creacion del repositorio es 2026-06-04 y la de actualizacion 2026-12-01; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-smolvla-sawyer-metaworld-bf16
- Modelo upstream: https://huggingface.co/lerobot/smolvla_metaworld
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Benchmark MetaWorld: https://meta-world.github.io/
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/metaworld_mt50
- Portal de habilidades OpenRAL: https://openral.com/rskills
- Video de ejemplo (button): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/metaworld-button_smolvla_success/full.mp4
- Video de ejemplo (door): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/metaworld-door_smolvla_success/full.mp4
