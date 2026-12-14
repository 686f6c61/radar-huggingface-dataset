# twanghcmut/openpi-pi07-so101-left-arm-task3

## Resumen

`twanghcmut/openpi-pi07-so101-left-arm-task3` es un checkpoint de politica robotica de tipo vision-language-action (VLA) construido sobre `physical-intelligence/pi05_base` y afinado para el brazo izquierdo de un robot SO101 en tres tareas de manipulacion. Lo desarrolla el usuario de Hugging Face `twanghcmut` (repo de codigo asociado `hungho77/openpi`) como parte de un ablation study que compara la receta original de π0.5 con variantes inspiradas en π0.7, en concreto la incorporacion de real-time chunking (RTC) en tiempo de entrenamiento.

El modelo resuelve el problema de generar secuencias de acciones de 16 pasos (horizonte de accion) a partir de observaciones multimodales: dos camaras (`top` y `wrist`), un estado de 6 dimensiones (5 articulaciones mas pinza) y una instruccion de tarea en lenguaje natural. Su relevancia radica en que implementa una tecnica de continuidad de chunks (RTC) que permite al robot reutilizar un prefijo de acciones ya comprometidas durante la ejecucion, algo critico para control en tiempo real a 30 fps.

Arquitectura y tamano: se trata de un transformer VLA derivado de π0.5 con aproximadamente 3.617 millones de parametros (3,6 B), pesos en safetensors y bfloat16. No se especifica en la informacion disponible la longitud de contexto del modelo base, aunque el uso practico esta acotado por el horizonte de accion de 16 pasos y las dos imagenes de camara. El checkpoint es pequeno y desplegable en una sola GPU, lo que lo hace accesible para laboratorios con hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA (vision-language-action) derivado de π0.5, con flow matching y real-time chunking (RTC) en entrenamiento |
| Parametros totales | 3.616.757.520 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), mas `metadata.pt` y `norm_stats.json` |
| Modelo base | `physical-intelligence/pi05_base` |
| Horizonte de accion | 16 pasos |
| Frecuencia de control | 30 fps |
| Dimension estado/accion | 6 (5 articulaciones + pinza) |
| Camaras | `top` y `wrist` |
| Tamano del repo | 7,5 GB |

## Arquitectura y entrenamiento

El modelo es una politica π0.5 (implementacion openpi en PyTorch, convertida desde el checkpoint original y almacenada en bfloat16) que sigue el paradigma VLA: codifica las imagenes de las dos camaras y el estado del robot, los combina con la instruccion textual de la tarea y genera un chunk de 16 acciones mediante flow matching. La innovacion principal respecto al π0.5 estandar es la incorporacion de real-time chunking (RTC) en tiempo de entrenamiento, tomada de la receta de π0.7: durante el entrenamiento se proporciona al modelo un numero aleatorio de acciones lideres del chunk como prefijo comprometido, de modo que en inferencia pueda continuar un chunk que ya se esta ejecutando en el robot.

Los detalles de entrenamiento son concretos: 6.000 pasos con batch efectivo de 128 (32 x 4 de acumulacion de gradientes), learning rate pico de 2,5e-5 con schedule coseno y 1.000 pasos de warmup, sobre 1 GPU H100 de 80 GB durante aproximadamente 14 horas (8,5 s/paso). Se usaron 141 de las 159 episodios del dataset local `hungho77/so101-left-arm-task3` (133.763 frames en total), reservando 18 episodios (6 por tarea) para evaluacion. La configuracion RTC usa longitud de prefijo uniforme en 0..6, reemplazada por 0 con probabilidad 0,5 (aproximadamente el 57% de las muestras sin prefijo), ruido gaussiano de desviacion 0,15 en unidades normalizadas sobre el prefijo comprometido, prefijo limpio en flow time 0 y excluido de la loss. La loss descendio de 0,038 en el paso 0 a 0,0019 en el paso 6.000. Este checkpoint corresponde a la configuracion `pi05_so101_task3_p2b` del ablation (π0.5 baseline + RTC + knowledge insulation).

## Capacidades

- Generacion de acciones roboticas de 16 pasos para el brazo izquierdo de un SO101 a partir de observaciones visuales y de estado.
- Percepcion visual multimodal mediante dos camaras (`top` y `wrist`).
- Comprension de instrucciones de tarea en lenguaje natural (tres tareas especificas, ver abajo).
- Continuacion de chunks en tiempo real mediante RTC: acepta un prefijo de hasta 6 acciones ya en ejecucion como `obs["actions"]`.
- Control de pinza y cinco articulaciones con salida de 6 dimensiones.
- Ejecucion de tareas de pick-and-place, apertura/cierre de cajones y apilamiento de objetos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingues: no disponibles; las instrucciones estan definidas en ingles y deben pasarse literalmente.

Las tres tareas soportadas son:
- Tarea 0: `Take the red cube out of the steel pot and place it into the orange hollow cube.` (51 episodios).
- Tarea 1: `Use the left gripper to open the top drawer, pick up the red square block, place it inside the top drawer, and then close the drawer.` (57 episodios).
- Tarea 2: `Open the drawer, pick up the red cube then stack on the blue cube` (51 episodios).

## Casos de uso

- Investigacion en politicas VLA: servir como checkpoint de referencia para reproducir el ablation π0.5 vs π0.7 (RTC + knowledge insulation) en un brazo SO101, comparando MAE y MSE en episodios retenidos.
- Manipulacion pick-and-place en laboratorio: la tarea 0 (sacar un cubo de una olla y depositarlo en un cubo hueco) es un escenario clasico de grasping y placing que el modelo resuelve con un error de place de 0,82 en la metrica de articulaciones.
- Automatizacion de tareas de cajon: la tarea 1 combina apertura de cajon, picking, colocacion y cierre, util para evaluar politicas que encadenan subtareas con la pinza.
- Apilamiento de objetos: la tarea 2 (apilar un cubo rojo sobre uno azul tras abrir el cajon) permite probar precision en colocacion y control de fuerza con la pinza.
- Control en tiempo real con RTC: integrable en bucles de control a 30 fps donde el robot ya esta ejecutando un chunk y necesita continuidad; el prefijo de hasta 6 acciones suaviza las transiciones entre chunks (salto de 0,32 frente a 3,21 sin prefijo).
- Benchmarking de modelos roboticos: comparar este checkpoint con π0.5, GR00T N1.6 y GR00T N1.7 sobre el mismo dataset y las mismas metricas open-loop.
- Prototipado en hardware limitado: al tener 3,6 B de parametros y pesos en bfloat16, puede desplegarse en una sola GPU para experimentation sin clúster.

## Benchmarks y rendimiento

Evaluacion open-loop: la politica se invoca cada 16 pasos desde los frames del dataset y `observation.state`, comparando las primeras 16 acciones predichas con las registradas. MAE en unidades de accion del dataset; % = MAE / 29,97.

Seis trayectorias estandar (0, 25, 51, 80, 108, 133; 400 pasos; en el conjunto de entrenamiento):

| Modelo | MAE | Tray. 0 / 25 (tarea 0) |
|---|---|---|
| Este (P2b) | 1,366 (4,56%) | 1,191 / 1,504 |
| π0.5 baseline, mismo split (P1) | 1,423 | 1,274 / 1,687 |
| π0.5 (los 159 episodios) | 1,459 | 1,286 / 1,690 |
| GR00T N1.6 | 1,345 | 1,242 / 1,476 |
| GR00T N1.7 | 1,440 | 1,406 / 1,542 |

18 episodios retenidos (no vistos en entrenamiento):

| Modelo | MAE | MSE | Paso 1 | Paso 16 | Grasp | Place | Tarea 0 place |
|---|---|---|---|---|---|---|---|
| Este (P2b), sin prefijo | 2,389 | 16,99 | 1,13 | 3,53 | 2,07 | 2,33 | 0,82 |
| π0.5 baseline (P1) | 2,354 | 16,42 | 1,12 | 3,54 | 1,90 | 2,31 | 0,83 |
| Este, chunk previo como prefijo de 3 acciones | 3,393 | 32,08 | 3,97 | 3,90 | 2,64 | 3,01 | 1,22 |

Nota del autor: mantener la accion actual durante 16 pasos obtiene MAE 2,07 en el conjunto retenido, por lo que el MAE de episodio completo por si solo no ordena estos modelos; recomienda usar MSE y los errores de grasp/place. No se han publicado resultados en robot real ni en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,6 B de parametros en bfloat16 los pesos ocupan aproximadamente 7,2 GB, mas overhead de activaciones y dos imagenes de camara.
- GPU de entrenamiento usada: 1 x H100 80 GB, aproximadamente 14 horas para 6.000 pasos (8,5 s/paso).
- GPU recomendadas para inferencia: H100, A100 80 GB o cualquier GPU con al menos 16-24 GB de VRAM para pesos en bf16/fp16.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: libreria `openpi` (PyTorch); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el control opera a 30 fps y el chunk es de 16 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (18 retenidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (P2b, π0.5 + RTC) | 3,6 B | no disponible | 2,389 | Apache 2.0 | Hugging Face |
| π0.5 baseline (P1) | ~3,6 B | no disponible | 2,354 | Apache 2.0 | Hugging Face |
| π0.5 (159 episodios) | ~3,6 B | no disponible | 1,459 (6 tray.) | Apache 2.0 | Hugging Face |
| GR00T N1.6 | no disponible | no disponible | 1,345 (6 tray.) | no disponible | Hugging Face |
| GR00T N1.7 | no disponible | no disponible | 1,440 (6 tray.) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se han publicado metricas open-loop; no existen resultados en robot real ni en bucle cerrado, por lo que el rendimiento en ejecucion fisica es incierto.
- El modelo esta especializado en tres tareas concretas y un unico brazo (SO101 izquierdo); no generaliza a otras tareas sin reentrenamiento.
- Las instrucciones de tarea deben pasarse literalmente; variaciones en el texto pueden degradar el comportamiento.
- Con su propio chunk previo como prefijo, el error open-loop sube (MAE 3,393) porque en replay del dataset el estado no sigue las acciones del modelo; variantes RTC anteriores derivaron mucho mas (hasta 17,8 con knowledge insulation).
- El MAE de episodio completo no ordena bien los modelos; el autor recomienda MSE y errores de grasp/place, y advierte que mantener la accion actual ya obtiene MAE 2,07.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `pi05_base` puede tener sus propios terminos que deben verificarse.
- El dataset de entrenamiento es pequeno (141 episodios utiles) y de un solo entorno, lo que limita la robustez ante cambios de iluminacion, posicion de objetos o hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/openpi-pi07-so101-left-arm-task3
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Codigo (fork openpi): https://github.com/hungho77/openpi
- π0.5 comparable: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- GR00T N1.6 comparable: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- GR00T N1.7 comparable: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
