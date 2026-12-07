# twanghcmut/openvla-7b-so101-left-arm-task3

## Resumen

OpenVLA-7B fine-tuned on SO-101 left arm, 3 tasks es un ajuste fino del modelo base openvla/openvla-7b, un modelo vision-language-action (VLA) de 7.541 millones de parametros desarrollado originalmente por el equipo OpenVLA. Este checkpoint concreto lo publica el usuario twanghcmut y adapta el modelo base al control del brazo izquierdo de un robot SO-101 mediante LoRA fusionado en los pesos finales. Resuelve el problema de generar acciones de control robotico de 6 dimensiones (5 articulaciones en grados mas apertura continua del gripper) a partir de una unica imagen de camara cenital y una instruccion de tarea en lenguaje natural.

El modelo parte de la arquitectura OpenVLA, un transformer de 7B construido sobre Llama 2 con un codificador visual SigLIP y un proyector que fusiona las representaciones visuales con el texto. Se ha entrenado sobre tres tareas especificas de manipulacion (sacar un cubo rojo de una olla y meterlo en un cubo hueco naranja, abrir un cajon y colocar un bloque cuadrado rojo, y apilar un cubo rojo sobre otro azul) con 159 episodios y 133.763 fotogramas a 30 fps. El ajuste se realizo con LoRA de rango 32 sobre todas las capas lineales, fusionado posteriormente en los pesos.

Es relevante porque demuestra el flujo de trabajo de adaptacion de un VLA generico a un brazo robotico concreto con recursos modestos: una sola H100 de 80 GB, 8 horas de entrenamiento y 24.000 pasos. Sin embargo, sus propias metricas de evaluacion en bucle abierto sobre datos de entrenamiento muestran que el modelo es peor que repetir la accion anterior un paso adelante, y no existe ningun resultado en robot real publicado para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA (OpenVLA): Llama 2 7B + codificador visual SigLIP + proyector |
| Parametros totales | 7.541.237.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt es una instruccion corta mas una imagen de 224x224) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16; el modelo base admite cuantizacion a 4 bits segun su repositorio original) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, con codigo personalizado trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del OpenVLA-7B original. La arquitectura combina un codificador visual SigLIP que procesa una imagen de 224x224 (redimensionada bicubicamente desde la camara cenital `top`), un proyector que mapea las caracteristicas visuales al espacio de embeddings del lenguaje, y un transformer decoder de 7B basado en Llama 2. La salida se genera como 6 tokens que codifican una accion absoluta de 6 dimensiones: 5 articulaciones en grados mas la apertura continua del gripper. No hay chunking de acciones: el modelo predice una unica accion por llamada y no recibe estado del robot como entrada.

El entrenamiento se realizo con LoRA de rango 32 sobre todas las capas lineales, con learning rate 5e-4 y AdamW, batch efectivo de 32 (16 por paso con 2 de acumulacion de gradiente), durante 24.000 pasos (768.000 muestras, aproximadamente 5,7 epocas). Se uso una H100 de 80 GB en bf16 con un pico de 58 GiB y 8 horas de entrenamiento (1,2 s por paso). La perdida bajo de 4,31 en el paso 10 a 1,21 en el 6.000, 0,65 en el 12.000 y 0,44 en el 24.000; la precision de token paso del 4 % al 84 %. Cada accion se normalizo a [-1, 1] usando los percentiles 1 y 99 del dataset (`BOUNDS_Q99`) con 256 bins por dimension, y el prompt sigue el formato `In: What action should the robot take to {task}?\nOut:`. El adaptador LoRA se fusiono en los pesos finales. El `config.json` conserva las `norm_stats` de Open X-Embodiment del modelo base, por lo que es necesario cargar `dataset_statistics.json` en `vla.norm_stats` y usar `unnorm_key="so101_left_arm_task3"` al predecir.

## Capacidades

- Generacion de acciones de control robotico de 6 dimensiones (5 articulaciones mas gripper) a partir de una imagen cenital y una instruccion textual.
- Ejecucion de tres tareas de manipulacion especificas: sacar un cubo rojo de una olla y colocarlo en un cubo hueco naranja; abrir el cajon superior, coger un bloque cuadrado rojo, colocarlo dentro y cerrar el cajon; abrir el cajon, coger el cubo rojo y apilarlo sobre el cubo azul.
- Comprension de instrucciones en lenguaje natural en ingles (se pasa la cadena de tarea literal, convertida a minusculas en el prompt).
- Prediccion de acciones absolutas en el espacio de articulaciones, sin necesidad de estado previo del robot como entrada.
- No soporta tool calling, function calling, agentes multi-paso, vision mas alla de la imagen cenital, audio ni modo thinking.
- No utiliza la camara de muneca; solo la camara `top`.
- No genera chunks de acciones: una accion por llamada.

## Casos de uso

- Investigacion en aprendizaje por imitacion sobre el brazo SO-101: el checkpoint sirve como punto de partida para reproducir el flujo de ajuste fino de OpenVLA con LoRA sobre un brazo de bajo coste, usando los scripts `so101/` incluidos en el repositorio.
- Evaluacion comparativa de recetas de ajuste fino: permite contrastar la receta de 3 tareas con la de 11 tareas del mismo autor (`twanghcmut/OpenVLA-7B-SO101-LeftArm-Multitask`) y medir el efecto del numero de tareas en el error de prediccion de acciones.
- Pruebas de bucle abierto sobre datos de entrenamiento: el script `eval_so101_task3_open_loop.py` permite calcular MAE de prediccion frente a acciones ground-truth en las seis trayectorias de validacion, util para diagnosticar sobreajuste o problemas de espacio de acciones.
- Prototipado de pipelines de robotica con VLA-RT: el modelo puede servirse con VLA-RT (sin RTC ni bucle asincrono) para integrarlo en una pila de inferencia robotica estandar.
- Demostracion docente de VLA en robos de bajo coste: con 7.541 millones de parametros y pesos en bf16, el modelo se puede cargar en una GPU de 80 GB y ejecutar en un laboratorio con un unico SO-101.
- Analisis de sensibilidad al rango articular: el caso de la trayectoria 51 (error de `wrist_roll` de 57 por recorte del espacio de acciones) sirve para estudiar como los limites percentilicos afectan a la capacidad del modelo de reproducir movimientos extremos.
- Generacion de datos sinteticos de accion para aumento de dataset: las predicciones del modelo sobre fotogramas nuevos pueden usarse como pseudoetiquetas para preentrenar variantes, siempre con validacion posterior en robot real.

## Benchmarks y rendimiento

Evaluacion en bucle abierto sobre datos de entrenamiento (6 trayectorias: 0, 25, 51, 80, 108 y 133; primeros 400 fotogramas; decodificacion greedy). Normalizado = MAE / 29,97.

| Metrica | MAE | Normalizado |
|---|---|---|
| 1-step (cada 4 fotogramas, frente a la accion ground-truth) | 2,015 | 6,72 % |
| Baseline: accion ground-truth anterior | 0,274 | 0,91 % |
| Baseline: copiar el estado actual | 1,786 | 5,96 % |
| hold-16 (accion repetida 16 pasos, 150 anclas) | 3,619 | 12,07 % |
| Baseline: accion ground-truth en el ancla repetida 16 pasos | 2,043 | 6,82 % |

Desglose por trayectoria:

| Trayectoria | Tarea | MAE 1-step | MAE hold-16 |
|---|---|---|---|
| 0 | 0 | 0,416 | 1,672 |
| 25 | 0 | 0,610 | 2,476 |
| 51 | 1 | 9,896 | 10,909 |
| 80 | 1 | 0,416 | 1,747 |
| 108 | 2 | 0,368 | 2,025 |
| 133 | 2 | 0,382 | 2,884 |

La trayectoria 51 domina la media: su error de `wrist_roll` es de 57 (el resto de dimensiones entre 0,01 y 0,87). En el episodio 51 la articulacion registrada alcanza 118,5, mientras que los percentiles 1/99 del dataset son -83,0 / 34,9, por lo que el espacio de acciones `BOUNDS_Q99` la recorta y el modelo no puede emitirla. En las otras cinco trayectorias el MAE 1-step esta entre 0,37 y 0,61. Aun asi, un paso adelante el modelo es peor que repetir la accion anterior, igual que en el conjunto de 11 tareas. Son comprobaciones de ajuste sobre datos de entrenamiento, no tasas de exito; no existe ningun resultado en robot real para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15 GB solo para pesos (7.541 millones de parametros x 2 bytes), mas overhead de activaciones y cache; en la practica se recomienda una GPU con al menos 24-32 GB para margen comodo.
- GPU recomendadas: H100 80 GB (usada en entrenamiento, con pico de 58 GiB), A100 80 GB, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) si se aplica cuantizacion o se gestiona con cuidado el uso de memoria.
- Cabe en GPU consumer: si, en RTX 3090/4090 de 24 GB en bf16 con margen ajustado; en GPUs de 16 GB requeriria cuantizacion (no documentada en esta ficha).
- Opciones de despliegue: transformers con `AutoModelForVision2Seq` y `trust_remote_code=True` (metodo oficial documentado); VLA-RT para servir OpenVLA (sin RTC ni bucle asincrono). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento se ejecuto a 1,2 s por paso con batch 32 en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twanghcmut/openvla-7b-so101-left-arm-task3 (este) | 7.541 M | no disponible | 3 tareas SO-101 brazo izquierdo | MIT | Hugging Face |
| twanghcmut/OpenVLA-7B-SO101-LeftArm-Multitask | no disponible | no disponible | 11 tareas SO-101 brazo izquierdo | no disponible | Hugging Face |
| openvla/openvla-7b (base) | 7.541 M | no disponible | generico Open X-Embodiment | no disponible en esta ficha | Hugging Face |

La comparativa con otros VLA de la misma categoria (por ejemplo, RT-2, Octo o pi0) no esta disponible en la informacion proporcionada. El modelo base openvla/openvla-7b comparte arquitectura y numero de parametros, pero el ajuste de 3 tareas esta especializado en el brazo izquierdo del SO-101 y no conserva las capacidades generales del modelo original.

## Limitaciones y advertencias

- No existe ningun resultado en robot real para este modelo; todas las metricas son comprobaciones de ajuste en bucle abierto sobre datos de entrenamiento.
- Un paso adelante el modelo es peor que repetir la accion ground-truth anterior (MAE 2,015 frente a 0,274), lo que indica que la prediccion no supera un baseline trivial de persistencia.
- El espacio de acciones `BOUNDS_Q99` recorta movimientos fuera de los percentiles 1/99 del dataset; la trayectoria 51 muestra un fallo grave de `wrist_roll` (error de 57) por este motivo.
- Solo usa la camara cenital `top`; la camara de muneca no se emplea, lo que limita la percepcion en tareas que requieren precision cercana.
- No recibe estado del robot como entrada y predice una unica accion absoluta por llamada, sin chunking; esto puede degradar la estabilidad en control continuo.
- Especializado en tres tareas concretas con objetos y posiciones especificos; no generaliza a otras tareas ni a otros brazos roboticos.
- Las instrucciones de tarea estan en ingles y se pasan literalmente; no se documenta soporte multilingue.
- Riesgo de alucinacion de acciones en fotogramas fuera de la distribucion de entrenamiento; no hay validacion fuera de muestra.
- Licencia MIT, lo que permite uso comercial, pero el modelo base openvla/openvla-7b tiene su propia licencia que debe verificarse por separado.
- El repositorio incluye codigo personalizado (`trust_remote_code=True`), lo que implica ejecutar codigo del autor al cargar el modelo; conviene auditar los scripts `so101/` antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/openvla-7b-so101-left-arm-task3
- Modelo base: https://huggingface.co/openvla/openvla-7b
- Repositorio oficial de OpenVLA: https://github.com/openvla/openvla
- Variante de 11 tareas del mismo autor: https://huggingface.co/twanghcmut/OpenVLA-7B-SO101-LeftArm-Multitask
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
