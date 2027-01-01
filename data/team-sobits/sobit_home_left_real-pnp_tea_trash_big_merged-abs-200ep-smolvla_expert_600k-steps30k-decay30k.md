# team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

`sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_expert_600k-steps30k-decay30k` es un policy de vision-lenguaje-accion (VLA) para robotica, publicado por team-sobits y entrenado con LeRobot. Se trata de un fine-tuning de `lerobot/smolvla_base`, el modelo compacto de SmolVLA (paper arXiv:2506.01844), especializado en una unica tarea de manipulacion movil: coger una botella de plastico y arrojarla a una papelera.

El modelo consume estado propioceptivo de 20 dimensiones y dos imagenes de camara (cabeza y mano izquierda, 480x640), y produce un vector de accion continuo de 20 dimensiones. Con 450 millones de parametros, esta disenado para ejecutarse en hardware orientado al consumidor, lo que reduce la barrera para desplegar politicas de imitacion en robots de tipo manipulador movil.

Su relevancia es acotada: no es un modelo generalista, sino un policy de tarea unica entrenado sobre 200 episodios y 42.390 frames a 10 FPS. La nomenclatura indica 30.000 pasos de entrenamiento con decaimiento a partir del paso 30k. El repositorio tiene 0 descargas y 0 likes, y no incluye resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades de lenguaje reportadas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA: un modelo vision-language-action compacto que combina un codificador visual y un lenguaje de tareas con un modulo generador de acciones. La entrada es multimodal (estado de 20 dimensiones mas dos imagenes de 480x640) y la salida es un vector de accion de 20 dimensiones. No se ha publicado el detalle de la composicion interna ni la longitud de contexto efectiva en la informacion disponible.

El fine-tuning se realizo con LeRobot 0.6.1 sobre el dataset `team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep`, con 200 episodios, 42.390 frames a 10 FPS y la tarea "Throw the plastic bottle into the trash bin". La configuracion reportada es 30.000 pasos, batch size 20, optimizador AdamW, learning rate 0,0001 y seed 1000. El nombre del modelo sugiere un regimen de decaimiento de learning rate a partir del paso 30k, aunque no se detalla en la model card.

## Capacidades

- Generacion de acciones de control para un manipulador movil (`mobile_manipulator`) a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instruccion textual de tarea ("Throw the plastic bottle into the trash bin").
- Procesamiento de dos vistas de camara simultaneas (`head_camera` y `hand_left_camera`).
- Salida de acciones continuas de 20 dimensiones compatible con el pipeline de rollout de LeRobot.
- No se reportan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes, multilingue, vision general ni audio.

## Casos de uso

- Recogida automatizada de residuos en entornos domesticos: el policy esta entrenado especificamente para coger una botella de plastico y arrojarla a la papelera en un montaje con manipulador movil.
- Demostracion de fine-tuning de SmolVLA en LeRobot: sirve como referencia reproducible de un pipeline completo (dataset, entrenamiento, rollout) para equipos que quieran adaptar el modelo base a una tarea propia.
- Investigacion en imitation learning con acciones absolutas: la nomenclatura "abs" indica acciones en espacio absoluto, util para estudiar el efecto de la representacion de acciones en politicas VLA.
- Validacion de despliegue en hardware de consumo: con 450M de parametros, es un candidato para probar inferencia en GPU RTX de gama media en un laboratorio de robotica.
- Baseline en estudios de generalizacion: al estar entrenado sobre 200 episodios de una sola tarea, sirve como punto de partida para medir degradacion ante cambios de iluminacion, posicion de objetos o distractores.
- Prototipado de tareas de "pick and place" en educacion: el flujo documentado de LeRobot (instalacion, hardware, grabacion de datos, entrenamiento) permite usarlo como caso practico docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros y pesos safetensors en un repo de 4,8 GB, el modelo es desplegable en GPU de consumo segun la descripcion de SmolVLA.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabida en GPU de consumo: SmolVLA se describe como apto para hardware de gama consumidor, pero no se especifican modelos concretos.
- Opciones de despliegue: LeRobot mediante el comando `lerobot-rollout` con el policy cargado desde el Hub; el entrenamiento se realiza con `lerobot-train`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/...smolvla_expert (este modelo) | 450.046.176 | no disponible | Manipulacion movil de tarea unica | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | Base VLA preentrenado | no disponible | Hugging Face |
| Otros policies VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea unica: el policy esta entrenado solo para "Throw the plastic bottle into the trash bin"; no se espera generalizacion a otras tareas.
- Sin evaluacion publicada: no hay tasas de exito ni condiciones de prueba reportadas, por lo que no se puede verificar su rendimiento real.
- Dataset pequeno: 200 episodios y 42.390 frames limitan la robustez ante variaciones de entorno, iluminacion o posicion de objetos.
- Dependencia de la configuracion de sensores: las observaciones esperan exactamente `observation.state` de 20 dimensiones y dos camaras de 480x640; cambios en el robot o las camaras invalidan el policy.
- Sesgos: no se reportan sesgos especificos, aunque el modelo hereda los del modelo base `lerobot/smolvla_base` y del dataset de grabacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas o inseguras en ejecucion fisica; se recomienda supervision humana.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no cubre la responsabilidad por danos fisicos en despliegue robotico.
- Idiomas: no se reportan capacidades multilingues; el condicionamiento textual depende de la instruccion de tarea usada en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_expert_600k-steps30k-decay30k
- Dataset: https://huggingface.co/datasets/team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Tutorial de imitation learning: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
