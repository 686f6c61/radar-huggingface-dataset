# wolfL/bimanual_smolvla_v3

## Resumen

`wolfL/bimanual_smolvla_v3` es un modelo de vision-lenguaje-accion (VLA) compacto, desarrollado por el usuario wolfL sobre la base oficial `lerobot/smolvla_base` de Hugging Face, y entrenado con la libreria LeRobot. Su proposito es controlar un robot bimanual del tipo `bi_so_follower` (dos brazos seguidores) a partir de observaciones visuales de tres camaras y del estado articular de 12 dimensiones, produciendo comandos de accion tambien de 12 dimensiones. La tarea concreta para la que se ha ajustado es "Place a block in front, then stack another block on top of it".

El modelo hereda la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, pensada para reducir costes computacionales y poder ejecutarse en hardware de consumo. Cuenta con 450.046.176 parametros en pesos completos y un repositorio de 1,2 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0, lo que facilita su reutilizacion y modificacion.

Su relevancia radica en que demuestra un flujo completo de imitacion robotica bimanual reproducible con datos propios: 122 episodios y 56.045 fotogramas a 30 FPS, entrenados durante 20.000 pasos con AdamW. Es un caso practico de fine-tuning de un VLA pequeno para una tarea de manipulacion especifica, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) SmolVLA, segun arXiv:2506.01844 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | bi_so_follower (bimanual) |
| Camaras | left_wrist, top, right_wrist |
| Entrada de estado | observation.state, forma (12,) |
| Salida de accion | action, forma (12,) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, un VLA compacto que combina un codificador visual y de lenguaje con un cabezal de politica que emite acciones continuas. La politica consume tres imagenes (muneca izquierda a 640x480, camara superior a 480x640 y muneca derecha a 640x480) junto con el vector de estado de 12 dimensiones, y produce un vector de accion de 12 dimensiones, coherente con un robot de dos brazos. No se dispone de detalles adicionales sobre el backbone exacto, el numero de capas ni la composicion del dataset de preentrenamiento de SmolVLA en la informacion proporcionada.

El ajuste fino se realizo con LeRobot 0.7.0 sobre el dataset `wolfL/bimanual_block_stacking_v5`, compuesto por 122 episodios y 56.045 fotogramas grabados a 30 FPS. La configuracion de entrenamiento fue de 20.000 pasos, tamano de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No se indica en la model card si hubo tecnicas de RLHF, DPO u otras fases de alineacion, ni si se aplico decodificacion especulativa o algun mecanismo de atencion lineal.

## Capacidades

- Generacion de acciones motrices continuas para un robot bimanual a partir de observaciones multimodales (tres vistas de camara y estado articular).
- Control de tareas de manipulacion: la tarea entrenada es colocar un bloque delante y apilar otro encima.
- Fusion de vision y estado propioceptivo: integra imagenes de muneca izquierda, camara cenital y muneca derecha con el vector de estado de 12 dimensiones.
- Ejecucion en bucle cerrado mediante el comando `lerobot-rollout` con estrategia `base`.
- Soporte de condicionamiento por instruccion textual de tarea (parametro `--task`).
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes multi-paso, audio ni modo de pensamiento. El modelo es una politica robotica, no un asistente conversacional.
- Capacidades multilingues: no disponibles; la unica instruccion documentada esta en ingles.

## Casos de uso

- Apilado de bloques en laboratorio: el modelo ejecuta la secuencia "colocar un bloque delante y apilar otro encima" sobre un robot `bi_so_follower` con tres camaras, usando `lerobot-rollout` con la instruccion de tarea correspondiente. Es el escenario para el que fue entrenado.
- Investigacion en imitacion bimanual: sirve como punto de partida reproducible para estudiar coordinacion de dos brazos con 12 grados de accion y observacion visual multiple, gracias a que el dataset y la configuracion de entrenamiento estan publicados.
- Fine-tuning sobre nuevos datasets: al estar construido sobre `lerobot/smolvla_base` y documentarse el comando `lerobot-train`, puede reentrenarse con datos propios de otras tareas de manipulacion con la misma morfologia de robot.
- Prototipado en hardware de consumo: SmolVLA esta disenado para reducir costes computacionales y desplegarse en hardware de gama consumer, lo que lo hace adecuado para pruebas de concepto en laboratorios con presupuesto limitado.
- Evaluacion de politicas VLA en entornos controlados: util para comparar estrategias de recogida de datos (122 episodios, 56.045 fotogramas a 30 FPS) frente a otras configuraciones de entrenamiento.
- Docencia y formacion en robotica: el flujo completo (instalacion de LeRobot, calibracion de hardware, grabacion de datos, entrenamiento y rollout) esta documentado paso a paso, lo que facilita usarlo como ejemplo practico en cursos.
- Generacion de datos sinteticos o ampliacion de datasets: la politica puede ejecutarse en modo rollout sin grabacion (`--strategy.type=base`) para observar su comportamiento antes de integrarla en un pipeline de recogida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no se han proporcionado resultados de evaluacion para esta politica. No hay datos de tasa de exito en robot real, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 450 millones de parametros en safetensors implican aproximadamente 1,8 GB en precision de 32 bits y unos 0,9 GB en 16 bits, sin contar el coste de los codificadores visuales ni de los buffers de inferencia.
- GPU recomendadas: no disponible. La model card solo indica que SmolVLA puede desplegarse en hardware de consumo.
- Cabe en GPU de consumo: si, segun la afirmacion generica de SmolVLA sobre hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica de este tipo.
- Latencia y throughput estimados: no disponibles. La unica referencia temporal es la frecuencia de grabacion del dataset, 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfL/bimanual_smolvla_v3 | 450.046.176 | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| lerobot/smolvla_base | no disponible | no disponible | descrito como competitivo a coste reducido en el paper | no disponible en la informacion | Hugging Face |
| Otras politicas VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base `lerobot/smolvla_base`, del que este es un ajuste fino para una tarea y morfologia concretas. No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una politica entrenada con 122 episodios de una unica tarea, es previsible que generalice mal fuera de las condiciones de grabacion (posiciones de objetos, iluminacion, distractores), aunque no se documenta formalmente.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no se dispone de longitud de contexto ni de soporte multilingue. La instruccion de tarea documentada esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios. No se documentan restricciones adicionales.
- Caveats para produccion: no hay evaluacion publicada de tasa de exito; el modelo esta vinculado a una morfologia concreta (`bi_so_follower`) y a nombres de camara especificos (`left_wrist`, `top`, `right_wrist`) que deben coincidir con las claves de observacion; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; la fecha de creacion indicada en los metadatos es 2026-12-17, lo que conviene verificar antes de citarlo.
- El modelo no es un asistente de texto ni un modelo de proposito general: no debe emplearse para generacion de lenguaje, codigo o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_smolvla_v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v5
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
