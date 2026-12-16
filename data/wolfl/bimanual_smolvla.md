# wolfL/bimanual_smolvla

## Resumen

`wolfL/bimanual_smolvla` es un policy de vision-lenguaje-accion (VLA) obtenido por fine-tuning de `lerobot/smolvla_base` mediante la libreria LeRobot. Su proposito es controlar un robot bimanual de tipo `bi_so_follower` equipado con tres camaras (`left_wrist`, `top`, `right_wrist`) para ejecutar la tarea "Place a block in front, then stack another block on top of it". El modelo consume el estado articular (vector de 12 dimensiones) y tres imagenes RGB y produce un vector de accion de 12 dimensiones a 30 FPS.

El modelo pesa 450.046.176 parametros (unos 450 millones) en formato safetensors, con un repositorio de 1,2 GB, lo que lo situa en el rango de modelos compactos desplegables en hardware de consumo, tal como reivindica la familia SmolVLA a la que pertenece. La relevancia actual radica en que demuestra el flujo completo de imitation learning en robotica open source: grabar un dataset, entrenar con LeRobot y desplegar el policy en un robot real con un solo comando.

Se trata de un modelo altamente especializado: no es un asistente conversacional ni un generador de texto general, sino una politica de control entrenada sobre un dataset concreto de 118 episodios y 56.970 frames. Su valor esta en servir como ejemplo reproducible de fine-tuning VLA bimanual y como base para experimentos similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) de la familia SmolVLA, implementada en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de control robotico, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | bi_so_follower (bimanual) |
| Camaras de entrada | left_wrist (3x640x480), top (3x480x640), right_wrist (3x640x480) |
| Entrada de estado | observation.state, shape (12,) |
| Salida de accion | action, shape (12,) |
| Frecuencia de datos | 30 FPS |
| Libreria | lerobot 0.7.0 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, descrita en el paper arXiv:2506.01844 como un modelo VLA compacto y eficiente que busca rendimiento competitivo con coste computacional reducido para poder desplegarse en hardware de consumo. La arquitectura combina un backbone de vision-lenguaje con un modulo de generacion de acciones que mapea observaciones multimodales (tres vistas de camara mas el estado articular) a comandos motores. La model card no detalla la composicion interna del backbone ni el numero de capas o dimensiones ocultas, por lo que esos datos figuran como no disponibles.

El entrenamiento es un fine-tuning supervisado desde `lerobot/smolvla_base` sobre el dataset `wolfL/bimanual_block_stacking_v3`, compuesto por 118 episodios y 56.970 frames a 30 FPS, con la tarea unica de colocar un bloque y apilar otro encima. La configuracion registrada es de 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, ejecutado con LeRobot 0.7.0. No se documenta en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de ajuste por preferencias, ni innovaciones especificas adicionales mas alla de las propias de SmolVLA.

## Capacidades

- Control robotico bimanual: genera acciones de 12 dimensiones para un robot `bi_so_follower` a partir de observaciones multimodales.
- Fusion de tres vistas de camara: procesa simultaneamente las vistas de muneca izquierda, cenital y muneca derecha.
- Condicionamiento por tarea en lenguaje natural: acepta un prompt de tarea (`--task="Place a block in front, then stack another block on top of it"`) para guiar la ejecucion.
- Imitation learning: reproduce comportamientos aprendidos de demostraciones humanas registradas en el dataset de entrenamiento.
- Ejecucion en bucle cerrado a 30 FPS: el policy consume observaciones y emite acciones de forma continua durante el rollout.
- Integracion nativa con LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.
- No dispone de capacidades de generacion de texto, razonamiento conversacional, codigo, matematicas, tool calling ni agentes multi-paso, al no ser ese su proposito.

## Casos de uso

- Apilado de bloques en robot bimanual: es el caso de uso directo para el que fue entrenado; el policy ejecuta la secuencia "colocar un bloque delante y apilar otro encima" usando las tres camaras y el estado articular como entrada.
- Banco de pruebas para imitation learning: sirve como referencia reproducible para validar el pipeline completo de LeRobot (grabacion, entrenamiento, rollout) antes de abordar tareas propias.
- Fine-tuning de nuevas tareas bimanuales: partiendo de `lerobot/smolvla_base` con el mismo comando `lerobot-train`, se puede sustituir el dataset por uno propio y reutilizar la configuracion de hiperparametros documentada.
- Investigacion en VLA compactos: con 450 millones de parametros y 1,2 GB de repositorio, permite estudiar el equilibrio entre tamano, coste computacional y desempeno en robotica sin requerir infraestructura de gran escala.
- Evaluacion de robustez de politicas de control: al estar documentadas las condiciones de entrenamiento (118 episodios, 30 FPS, tres camaras), es una base util para medir degradacion ante cambios de iluminacion, posicion de objetos o distracciones.
- Demostraciones y docencia en robotica open source: el flujo con `lerobot-rollout` y `--strategy.type=base` permite ejecutar el policy en un robot fisico con un solo comando, lo que facilita talleres y replicaciones.
- Prototipado de manipulacion de objetos pequenos: la tarea de apilado de bloques es representativa de pick-and-place con precision, un componente habitual en lineas de montaje y laboratorios de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no se han proporcionado resultados de evaluacion para este policy (`No evaluation results have been provided for this policy yet`), por lo que no existen tasas de exito en robot real ni comparativas numericas que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (1,2 GB de repositorio) el modelo es compatible con GPUs de consumo, en linea con la afirmacion de la familia SmolVLA de desplegarse en hardware de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo de entrenamiento usa `--policy.device=cuda`, lo que implica soporte CUDA.
- Cabe en GPU de consumo: si, segun la descripcion de SmolVLA como modelo compacto desplegable en hardware de consumo; no se especifican modelos concretos de GPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput: no disponible; el sistema opera a 30 FPS segun la frecuencia del dataset, pero no se reportan mediciones de latencia del policy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfL/bimanual_smolvla | 450.046.176 | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros policies VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base `lerobot/smolvla_base`, del que se conoce su identificador pero no sus especificaciones numericas. No se dispone de datos de benchmarks ni de otros modelos comparables en la misma categoria dentro del material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos del modelo.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero el policy puede generar trayectorias erroneas o inestables fuera de la distribucion de entrenamiento (posiciones de objetos, iluminacion o configuracion de camaras distintas a las del dataset).
- Limitaciones de contexto o idioma: el modelo esta entrenado para una unica tarea y un unico tipo de robot (`bi_so_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento. No se reportan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: no hay evaluacion publicada de tasa de exito en robot real; el modelo depende de que los nombres de camara y las resoluciones coincidan exactamente con las claves de observacion del entrenamiento; el despliegue requiere hardware robotico `bi_so_follower` calibrado y LeRobot 0.7.0 o compatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v3
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de imitation learning: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
