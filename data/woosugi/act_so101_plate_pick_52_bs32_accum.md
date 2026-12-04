# woosugi/act_so101_plate_pick_52_bs32_accum

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. Este checkpoint concreto, publicado por el usuario woosugi bajo el identificador `act_so101_plate_pick_52_bs32_accum`, es una politica entrenada con LeRobot sobre el dataset `so101_plate_pick_50` para la tarea de recoger un plato con el brazo robotico SO-101. No es un modelo de lenguaje: es una politica visomotora que mapea observaciones (imagenes de camara y estado de las articulaciones) a comandos de actuacion.

El modelo tiene 51.668.614 parametros y un peso en disco de aproximadamente 0,2 GB en formato safetensors, lo que lo hace extremadamente ligero y desplegable en hardware modesto. Se distribuye bajo licencia Apache 2.0 y emplea la libreria LeRobot para entrenamiento e inferencia. Su relevancia radica en ser un ejemplo reproducible de pipeline completo de imitation learning sobre un robot de bajo coste (SO-101), util para quien quiera replicar el flujo de trabajo o adaptarlo a otras tareas de manipulacion.

La informacion disponible es limitada: no hay model card extendida, no se publican curvas de entrenamiento ni resultados de evaluacion, y el repositorio solo contiene los pesos y la configuracion minima generada por LeRobot. Por tanto, muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), politica visomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observacion definidas en la configuracion de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de robotica, no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Dataset de entrenamiento | woosugi/so101_plate_pick_50 |
| Tamano del repositorio | 0,2 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que recibe como entrada las observaciones del robot (imagenes de camara y estado de las articulaciones) y predice un chunk de acciones futuras de una sola vez. La innovacion clave del metodo original es la prediccion de chunks con un mecanismo de ensamblado temporal (temporal ensembling) que suaviza las transiciones entre chunks consecutivos y reduce el error de compounding que afecta a las politicas que predicen un solo paso. El modelo incluye una cabeza de estilo CVAE que modela la variabilidad de las demostraciones humanas durante el entrenamiento.

El checkpoint se entreno con LeRobot sobre el dataset `woosugi/so101_plate_pick_50`, que segun el nombre contiene aproximadamente 50 episodios de teleoperacion de la tarea de recoger un plato con el robot SO-101. El identificador del modelo sugiere un batch size de 32 y acumulacion de gradientes (`bs32_accum`), y el sufijo `52` podria referirse al numero de epochs o a un identificador de ejecucion; no se especifica en la informacion disponible. No se documentan el numero total de tokens de entrenamiento (no aplica en el sentido de LLM), la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en imitation learning).

## Capacidades

- Control visomotor para manipulacion robotica: predice comandos de articulacion a partir de imagenes y estado proprioceptivo.
- Ejecucion de la tarea especifica de recoger un plato con el brazo SO-101.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- Prediccion de chunks de acciones con ensamblado temporal para movimientos suaves.
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades cognitivas.

## Casos de uso

- Replicacion de la tarea de pick-and-place: el modelo se puede ejecutar con `lerobot-record` apuntando a `--policy.path=woosugi/act_so101_plate_pick_52_bs32_accum` para recoger un plato con el SO-101, sirviendo como referencia funcional del pipeline completo.
- Punto de partida para fine-tuning: dado su tamano reducido (51,7 M de parametros) y licencia Apache 2.0, es un candidato para reentrenar sobre nuevos datasets de tareas similares con `lerobot-train`.
- Docencia y formacion en robotica: permite ilustrar de forma practica el flujo de imitation learning con ACT sin requerir GPUs de gran capacidad.
- Benchmark interno de politicas: util como baseline de comparacion frente a otras politicas (Diffusion Policy, VQ-BeT, etc.) sobre el mismo robot y dataset.
- Prototipado rapido en laboratorio: al ocupar 0,2 GB, se puede desplegar en un equipo de sobremesa con GPU consumer para iterar sobre variaciones de la tarea.
- Validacion de hardware SO-101: sirve para verificar que la cadena de teleoperacion, grabacion y reproduccion funciona correctamente antes de abordar tareas mas complejas.
- Demostracion de despliegue en robot de bajo coste: adecuado para talleres o demos donde se quiera mostrar manipulacion aprendida sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tasas de exito, curvas de perdida ni evaluaciones comparativas sobre el dataset `so101_plate_pick_50`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (51,7 M de parametros, ~0,2 GB en safetensors); en la practica el cuello de botella es el preprocesado de imagenes y el control del robot, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado y evaluado tipicamente en GPUs consumer (RTX 3060, RTX 4090) o en CPU para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-eval`), integracion directa con el stack de control del SO-101; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la frecuencia de control del robot y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_plate_pick_52_bs32_accum (este) | 51,7 M | ACT (imitation learning) | no aplica | Apache 2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | ACT | no aplica | codigo abierto (ver paper) | paper + repo |
| Diffusion Policy (Chi et al., 2023) | no disponible | diffusion policy | no aplica | codigo abierto | paper + repo |
| Otras politicas LeRobot (p. ej. VQ-BeT, TDMPC) | variable | imitation/RL | no aplica | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas politicas en la informacion proporcionada; la comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (recoger un plato con SO-101); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Entrenado sobre un dataset pequeno (~50 episodios segun el nombre); riesgo de sobreajuste y de baja robustez ante variaciones de iluminacion, posicion del objeto o del robot.
- No hay evaluacion publicada: se desconoce la tasa de exito real en produccion.
- No procesa lenguaje ni tiene capacidades cognitivas; no debe presentarse como un modelo de IA generativa.
- Riesgo de fallos fisicos en el robot si se despliega sin supervision; se recomienda entorno controlado y parada de emergencia.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la licencia del dataset `woosugi/so101_plate_pick_50` y del hardware/software asociado.
- No se documentan sesgos, pero al ser un modelo entrenado con demostraciones humanas puede heredar sesgos de la politica de teleoperacion del autor.
- La fecha de creacion indicada (2026-11-29) es futura respecto a la fecha habitual de publicacion; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woosugi/act_so101_plate_pick_52_bs32_accum
- Dataset de entrenamiento: https://huggingface.co/datasets/woosugi/so101_plate_pick_50
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
