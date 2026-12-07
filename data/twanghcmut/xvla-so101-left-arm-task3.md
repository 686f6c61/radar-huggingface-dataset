# twanghcmut/xvla-so101-left-arm-task3

## Resumen

X-VLA fine-tuned on SO-101 left arm, 3 tasks es un punto de control de visión-lenguaje-acción (VLA) obtenido al ajustar el modelo base 2toINF/X-VLA-Pt sobre tres tareas de manipulación robótica con un brazo SO-101 izquierdo. Lo publica el usuario twanghcmut y está pensado para control de robots manipuladores de bajo coste: recibe imágenes de dos cámaras (top y wrist), el estado propioceptivo de 6 dimensiones y una instrucción en lenguaje natural, y genera una secuencia de 30 acciones a 30 fps (un segundo de control).

El modelo base X-VLA combina un codificador visual-lenguaje Florence-2-large con un transformer de acciones entrenado por flow matching con soft prompts, sumando unos 0,9B parámetros. Este ajuste concreto parte de 159 episodios y 133.763 fotogramas repartidos en tres tareas: sacar un cubo rojo de una olla y meterlo en un cubo hueco naranja, abrir un cajón y colocar un bloque cuadrado rojo dentro, y abrir un cajón y apilar un cubo rojo sobre uno azul.

Su relevancia es doble: por un lado demuestra que un VLA de tamaño moderado se puede ajustar en una sola GPU H100 en unas cuatro horas y media; por otro, publica una evaluación en bucle abierto contra alternativas como GR00T N1.6/N1.7, pi0.5 y Cosmos3-Edge sobre el mismo conjunto de datos, con la advertencia explícita de que no es una comparación homogénea porque X-VLA recibe como propiocepción la acción anterior en lugar del estado medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: encoder Florence-2-large + transformer de acciones con flow matching y soft prompts |
| Parametros totales | 879.738.545 (0,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código custom) |

## Arquitectura y entrenamiento

El modelo sigue la receta de X-VLA: un codificador visual-lenguaje Florence-2-large que procesa las imágenes de las cámaras y la instrucción de tarea, y un transformer de acciones que genera trayectorias mediante flow matching condicionado por soft prompts. La dimensión real de acción es 6 (5 articulaciones en grados más apertura del gripper), con un máximo de 20 dimensiones de acción y pérdida MSE multiplicada por 100 sobre las 6 dimensiones reales. El gripper se modela como apertura continua. El handler `so_follower` (domain id 19) usa las cámaras `top` (360x640) y `wrist` (480x640) más una tercera vista a cero; las articulaciones 0-4 se predicen como deltas respecto a la propiocepción y el gripper como objetivo absoluto, con normalización min-max a [-1, 1] usando las estadísticas del dataset. La propiocepción es la acción anterior (`action[t-1]`), no `observation.state`, y el chunk de salida es de 30 pasos sobre 1 segundo.

El ajuste se hizo con el repositorio oficial de X-VLA (commit `6bc2513`) y el comando `accelerate launch --mixed_precision bf16 train.py --learning_rate 1e-4 --learning_coef 0.1 --freeze_steps 1000 --warmup_steps 2000`, con batch 32 en una sola GPU. Se ejecutaron 24.000 iteraciones (768k muestras, unas 5,7 pasadas sobre los 133.763 fotogramas). El VLM y el núcleo del transformer estuvieron congelados 1.000 pasos, con warmup lineal de 2.000 pasos y después tasa constante; el VLM y los soft prompts usan un factor 0,1 sobre la tasa base. El entrenamiento completo llevó 4 h 24 min en una H100 de 80 GB (unos 0,65 s por paso). La pérdida bajó de 10,7 en el paso 20 a 0,32 en el 2.000, con una media de 0,082 en los últimos 1.000 pasos.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones (5 articulaciones más gripper) a partir de imágenes y una instrucción en lenguaje natural, con horizonte de 30 pasos por chunk a 30 fps.
- Control de un brazo SO-101 izquierdo con dos vistas de cámara (top y wrist).
- Ejecución de tres tareas concretas de manipulación: trasvase de cubo rojo entre recipientes, apertura de cajón con colocación de bloque y apilamiento de cubos.
- Condicionamiento por instrucción de tarea: la cadena de tarea debe pasarse literalmente, incluido el punto final cuando lo lleve.
- Integración con el ecosistema transformers mediante código custom (`custom_code`) y con el repositorio de entrenamiento de X-VLA.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio o vídeo más allá de las imágenes de entrada.
- Capacidades multilingües: no disponibles; las instrucciones de tarea están en inglés.

## Casos de uso

- Automatización de pick-and-place en laboratorio: con las tres tareas ajustadas, el modelo puede recoger un cubo de un recipiente y depositarlo en otro, útil para prototipos de líneas de montaje o entornos de investigación con robots de bajo coste.
- Manipulación de cajones en entornos domésticos simulados: el modelo ejecuta la secuencia abrir cajón, colocar bloque y cerrar, lo que sirve como base para tareas de ordenación en robótica de servicio.
- Apilamiento de objetos: la tarea de apilar un cubo rojo sobre uno azul permite evaluar precisión de posicionamiento y control fino del gripper en un brazo de 5 grados de libertad.
- Investigación en aprendizaje por imitación: el checkpoint es un punto de partida reproducible (receta, datos y scripts publicados) para comparar variantes de VLA sobre el mismo conjunto SO-101.
- Evaluación comparativa de políticas robóticas: sirve como referencia en estudios que midan MAE en bucle abierto frente a GR00T, pi0.5 o Cosmos3-Edge usando el script de evaluación incluido.
- Docencia y formación en robótica: el tamaño de 0,88B y el entrenamiento en una sola H100 lo hacen asequible para cursos prácticos de VLA con un brazo SO-101 real o simulado.
- Base para fine-tuning en nuevas tareas: al estar bajo Apache 2.0 y con el pipeline de entrenamiento documentado, se puede reajustar con datos propios de otras tareas del mismo robot.

## Benchmarks y rendimiento

Evaluación en bucle abierto sobre 6 trayectorias de entrenamiento (2 por tarea, episodios 0, 25, 51, 80, 108 y 133), política invocada cada 16 pasos, comparando los primeros 16 de los 30 pasos predichos con las acciones reales, hasta 400 pasos por trayectoria y 10 pasos de denoising. MAE en unidades del dataset; la MAE normalizada se obtiene dividiendo por la desviación estándar absoluta de las acciones (29,97). Son trayectorias del conjunto de entrenamiento, así que miden ajuste, no generalización.

| Trayectoria | Tarea | MAE | MSE |
|---|---|---|---|
| 0 | 0 | 0,872 | 1,85 |
| 25 | 0 | 1,090 | 3,07 |
| 51 | 1 | 0,940 | 1,99 |
| 80 | 1 | 0,967 | 2,15 |
| 108 | 2 | 1,065 | 4,40 |
| 133 | 2 | 1,045 | 3,74 |
| **Media** | | **0,997** | **2,87** |

MAE normalizada: 3,33%. Mantener la acción anterior durante 16 pasos en las mismas trayectorias da 2,313 (7,72%). El error crece con la posición en el chunk: 0,41 en el paso 0, 0,82 en el 4, 1,11 en el 8 y 1,32 en el 14.

Comparación con otros modelos sobre el mismo dataset (6 trayectorias, 400 pasos, horizonte 16):

| Modelo | MAE | Entrada de estado | Checkpoint |
|---|---|---|---|
| X-VLA (este) | 0,997 | acción anterior | este repositorio |
| GR00T N1.6 | 1,345 | `observation.state` | no disponible |
| GR00T N1.7 | 1,440 | `observation.state` | twanghcmut/gr00t-n1d7-so101-left-arm-task3 |
| pi0.5 | 1,459 | `observation.state` | twanghcmut/pi05-so101-left-arm-task3 |
| Cosmos3-Edge | 1,911 | `observation.state` | twanghcmut/cosmos3-edge-so101-left-arm-task3 |

La propia model card advierte que no es una comparación homogénea: X-VLA recibe la acción registrada en `t-1` como propiocepción y los demás el estado articular medido, que en este dataset difieren 1,83 unidades de media, de modo que X-VLA parte de un ancla exacta que los otros no tienen. La comparación decisiva sería en bucle cerrado o en robot real, y este checkpoint no se ha probado en el robot físico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,88B parámetros en bf16 los pesos ocupan aproximadamente 1,8 GB, más el coste del encoder Florence-2-large y de las activaciones de las dos cámaras.
- GPU recomendadas: el entrenamiento se hizo en una H100 de 80 GB con batch 32; para inferencia basta una GPU con suficiente memoria para el encoder visual y el transformer de acciones, aunque el dato concreto no está publicado.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos (unos 1,8 GB en bf16) es plausible en tarjetas de 8-16 GB, pero no hay cifras publicadas.
- Opciones de despliegue: transformers con código custom, siguiendo el repositorio oficial de X-VLA y el handler `so101/so101.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones.
- Latencia y throughput: no disponibles; el chunk de salida es de 30 pasos sobre 1 segundo y la evaluación usó 10 pasos de denoising, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (bucle abierto, mismo dataset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA SO-101 (este) | 0,88B | no disponible | 0,997 | Apache 2.0 | Hugging Face, código custom |
| GR00T N1.7 | no disponible | no disponible | 1,440 | no disponible | Hugging Face (twanghcmut/gr00t-n1d7-so101-left-arm-task3) |
| pi0.5 | no disponible | no disponible | 1,459 | no disponible | Hugging Face (twanghcmut/pi05-so101-left-arm-task3) |
| Cosmos3-Edge | no disponible | no disponible | 1,911 | no disponible | Hugging Face (twanghcmut/cosmos3-edge-so101-left-arm-task3) |

Las cifras de MAE proceden de la model card de este checkpoint y no son estrictamente comparables por la diferencia en la entrada de propiocepción descrita arriba. Los parámetros, contexto y licencias de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con tres tareas y un único brazo SO-101, el modelo está fuertemente especializado y no generalizará a otras tareas, objetos o morfologías sin reajuste.
- Riesgo de alucinación: en un modelo de acciones se traduce en trayectorias plausibles pero incorrectas; la evaluación publicada es en bucle abierto y sobre trayectorias de entrenamiento, por lo que no mide generalización ni robustez ante cambios de iluminación, posición de objetos o cámaras.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; las instrucciones de tarea deben pasarse literalmente en inglés, con el punto final cuando corresponda, y solo existen tres cadenas válidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base 2toINF/X-VLA-Pt y el encoder Florence-2-large pueden tener condiciones adicionales que conviene revisar antes de producción.
- Caveat de producción: la propiocepción es la acción anterior (`action[t-1]`), no el estado medido; en inferencia hay que alimentar la última acción comandada, y un error en ese anclaje se propaga al chunk completo.
- El checkpoint no se ha ejecutado en el robot real; el error crece con la posición dentro del chunk (0,41 en el paso 0 frente a 1,32 en el 14), lo que aconseja replanificar con frecuencia.
- La comparación con GR00T, pi0.5 y Cosmos3-Edge no es homogénea por la diferencia entre acción anterior y estado medido (1,83 unidades de media en este dataset).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/xvla-so101-left-arm-task3
- Modelo base: https://huggingface.co/2toINF/X-VLA-Pt
- Repositorio oficial de X-VLA: https://github.com/2toinf/X-VLA (commit `6bc2513`)
- Checkpoint multitarea de 11 tareas: https://huggingface.co/twanghcmut/X-VLA-SO101-LeftArm-Multitask
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint GR00T N1.7 comparable: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint pi0.5 comparable: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint Cosmos3-Edge comparable: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
