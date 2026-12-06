# Triz1/act_so101_v3

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control roboticos que predice fragmentos cortos de acciones en lugar de pasos individuales, reduciendo el error de composicion que afecta a las politicas paso a paso. Este repositorio, `Triz1/act_so101_v3`, es una politica concreta entrenada con LeRobot sobre el dataset `Triz1/so101_v5` para una unica tarea de manipulacion: introducir un cubo amarillo en una caja tipo metro. El modelo consume el estado articular de 6 dimensiones y dos flujos de imagen (camara frontal y de muneca a 480x640) y produce un vector de accion de 6 dimensiones.

Se trata de un modelo de 51.668.614 parametros (aproximadamente 51,7 M) almacenado en safetensors, con un repositorio de 0,6 GB. No es un modelo de lenguaje: no procesa texto ni genera lenguaje natural, sino que mapea observaciones sensoriales a comandos motores. Su relevancia es practica para quien trabaja con brazos roboticos tipo SO-101 y quiera reproducir o adaptar un pipeline de imitation learning con LeRobot 0.7.0.

La ficha se basa exclusivamente en la model card y los metadatos publicados. No hay resultados de evaluacion en robot real, la licencia no esta declarada y el autor no ha publicado informacion sobre sesgos, limites o composicion ampliada del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal definida por la configuracion de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo robotico; la tarea se especifica en ingles: "Put the yellow cube into the subway box.") |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |
| Entradas | `observation.state` (6,), `observation.images.front` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Camaras | `front`, `wrist` |
| Frecuencia de datos | 30 FPS |
| Dataset de entrenamiento | Triz1/so101_v5 (182 episodios, 88.126 frames) |
| Pasos de entrenamiento | 12.000 |
| Batch size | 4 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.0 |
| Tamano del repositorio | 0,6 GB |
| Descargas | 82 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imagenes) con un transformer encoder-decoder que, en lugar de predecir una unica accion por paso, emite un chunk de acciones futuras. Esta formulacion, descrita en el paper arXiv:2304.13705, mitiga el problema de los errores de composicion en politicas de imitacion y permite tasas de exito mas altas en tareas de manipulacion con datos de teleoperacion. En este repositorio la politica recibe dos imagenes RGB de 480x640 (camara frontal y de muneca) y el estado articular de 6 dimensiones, y devuelve un vector de accion de 6 dimensiones.

El entrenamiento se realizo con LeRobot 0.7.0 sobre 182 episodios y 88.126 frames grabados a 30 FPS, durante 12.000 pasos con batch size 4, AdamW y learning rate 1e-05. La model card no detalla la composicion del dataset mas alla del nombre de la tarea, ni indica si hubo aumento de datos, normalizacion especifica o tecnicas de regularizacion. Tampoco se documenta si se aplico RLHF/DPO (no aplicable en este contexto) ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Control roboticos por imitacion: genera comandos de accion de 6 dimensiones a partir de estado articular e imagenes.
- Percepcion visual multimodal: procesa simultaneamente dos camaras (frontal y de muneca) a 480x640.
- Prediccion de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos aislados, lo que reduce el error acumulado.
- Ejecucion de una tarea especifica: "Put the yellow cube into the subway box.".
- Integracion con el ecosistema LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, generacion de texto, codigo, matematicas, vision general, audio ni modo thinking. Es un modelo puramente motor.

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de introducir un cubo amarillo en una caja tipo metro sobre un brazo SO-101, sirviendo como referencia reproducible para validar un montaje hardware antes de escalar a tareas propias.
- Base para fine-tuning con datos propios: partiendo de estos pesos, un equipo puede reentrenar con `lerobot-train` sobre su propio dataset si mantiene el mismo esquema de observaciones (estado de 6 dimensiones y dos camaras a 480x640).
- Benchmark interno de imitation learning: util para comparar la tasa de exito de ACT frente a otras politicas (Diffusion Policy, VQ-BeT) en el mismo robot y dataset, aunque el autor no publique evaluacion.
- Docencia y formacion en robotica: ejemplo completo y ligero (0,6 GB) para ensenar el flujo teleoperacion-grabacion-entrenamiento-despliegue con LeRobot.
- Pruebas de integracion de pipeline: validar `lerobot-rollout` con `--strategy.type=base` y `--duration=60` en un entorno controlado antes de invertir en datasets mayores.
- Replicacion de experimentos: al estar entrenado con semilla 1000 y configuracion documentada, permite reproducir el entrenamiento y estudiar la variabilidad de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota literal de que no se han proporcionado resultados para esta politica. No hay tasas de exito en robot real, ni comparaciones con otras politicas sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parametros; en FP32 ocupa aproximadamente 0,2 GB de pesos y en FP16 unos 0,1 GB. Sumando buffers de activacion para dos imagenes de 480x640, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento con batch size 4 y dos camaras se recomienda 8-16 GB (RTX 3060/4060 Ti, RTX 4070, RTX 4090) o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien podria ejecutarse en CPU para inferencia a baja frecuencia, aunque no se documenta latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el camino oficial; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. La politica esta pensada para operar a 30 FPS, pero no se publican mediciones de latencia por chunk ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triz1/act_so101_v3 | 51,7 M | 2 imagenes 480x640 + estado (6,) | Pick-and-place cubo amarillo | no disponible | Hugging Face, 82 descargas |
| ACT original (paper 2304.13705) | no disponible en la informacion | no disponible | Manipulacion general por imitacion | no disponible | Paper y codigo de referencia |
| Diffusion Policy | no disponible en la informacion | no disponible | Manipulacion por imitacion | no disponible | Implementaciones publicas en LeRobot |
| VQ-BeT | no disponible en la informacion | no disponible | Manipulacion por imitacion | no disponible | Implementacion en LeRobot |

No se dispone de datos de rendimiento comparables entre estas politicas en el mismo dataset, por lo que la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Tarea unica y muy especifica: el modelo solo ha sido entrenado para "Put the yellow cube into the subway box."; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasa de exito medida en robot real, por lo que se desconoce su robustez ante variaciones de posicion, iluminacion o distractores.
- Dependencia del hardware exacto: las camaras deben llamarse `front` y `wrist` y producir imagenes de 480x640 a 30 FPS; cambios en el montaje o la calibracion pueden degradar el comportamiento.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Dataset pequeno: 182 episodios y 88.126 frames son limitados para cubrir variabilidad; el riesgo de sobreajuste al entorno de grabacion es alto.
- Riesgo de alucinacion en el sentido de acciones erroneas: al ser una politica de imitacion sin mecanismo de verificacion, puede ejecutar movimientos incorrectos si la observacion se sale de la distribucion de entrenamiento.
- Sin informacion sobre sesgos: no se documenta la composicion demografica ni la variabilidad de condiciones del dataset.
- Sin cuantizaciones publicadas: solo hay pesos safetensors; no se ofrecen variantes optimizadas para despliegue en hardware embebido.
- Repositorio con pocas descargas y sin likes: menor validacion comunitaria y menor probabilidad de que se hayan reportado fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Triz1/act_so101_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Triz1/so101_v5
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Triz1/so101_v5
