# twanghcmut/gr00t-n1d6-so101-left-arm-task3

## Resumen

El modelo `gr00t-n1d6-so101-left-arm-task3`, publicado por el usuario twanghcmut, es un ajuste fino de NVIDIA Isaac GR00T N1.6 3B, un modelo visión-lenguaje-acción (VLA) orientado al control de robots. Concretamente, se ha entrenado para que un brazo robótico SO101 (izquierdo) ejecute tres tareas de manipulación distintas seleccionables mediante instrucción en lenguaje natural: sacar un cubo rojo de una olla y depositarlo en un cubo hueco naranja, abrir un cajón y guardar un bloque cuadrado rojo, y abrir un cajón para apilar un cubo rojo sobre uno azul.

El modelo parte de la arquitectura GR00T N1.6 de 3B parámetros (3.286.608.832 según los pesos en safetensors) y se distribuye en formato LeRobot con pesos safetensors, en un repositorio de 9,8 GB. No se trata de un modelo de propósito general: es un checkpoint de robótica de nicho, pensado para ser servido mediante el servidor de Isaac-GR00T y consultado por un cliente que envía observaciones multimodales (dos cámaras RGB y el estado articular) y recibe acciones de 16 pasos de horizonte.

Su relevancia es doble. Por un lado, demuestra el flujo de trabajo de ajuste fino de un VLA de NVIDIA sobre un embodiment concreto (SO101) con un presupuesto de entrenamiento modesto: 6.000 pasos en una sola H100 durante algo más de 9 horas. Por otro, publica una evaluación open-loop comparativa frente a GR00T N1.7 y π0.5 sobre el mismo conjunto de datos, lo que permite hacerse una idea del rendimiento relativo de estas tres familias de modelos en una tarea de manipulación muy concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en NVIDIA Isaac GR00T N1.6: torre de visión, LLM y cabeza de difusión para acciones |
| Parámetros totales | 3.286.608.832 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (las instrucciones de las tareas están en inglés) |
| Licencia | NVIDIA License (nvidia-license), derivada de `nvidia/GR00T-N1.6-3B` |
| Formato de pesos | safetensors (repositorio LeRobot, 9,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.6: un VLA que combina una torre de visión para procesar las imágenes de cámara, un modelo de lenguaje como columna vertebral y una cabeza de difusión que genera secuencias de acciones. En este ajuste fino se entrenaron únicamente el proyector, la cabeza de difusión y las 4 capas superiores del LLM; la torre de visión y el resto del LLM permanecieron congelados. El entrenamiento se realizó sobre el conjunto local `hungho77/so101-left-arm-task3`, una fusión de tres datasets del Hub con 159 episodios y 133.763 fotogramas a 30 fps en formato LeRobot v2.1.

El presupuesto de entrenamiento fue de 6.000 pasos con batch global de 128 (32 × 4 de acumulación de gradiente), lo que equivale a 768.000 muestras y unas 5,7 épocas sobre los 133.763 fotogramas. Se usó una tasa de aprendizaje de 1e-4 con 5 % de warmup y weight decay de 1e-5, y aumentación de color (brillo 0,3, contraste 0,4, saturación 0,5, tono 0,08). Todo el entrenamiento se ejecutó en una única H100 de 80 GB durante 9 horas y 13 minutos, con la pérdida final de entrenamiento en 0,0148 (media de los pasos 5.760 a 6.000). La evolución de la pérdida fue 0,054 en el paso 500, 0,044 en el 1.000, 0,034 en el 2.000, 0,022 en el 3.000, 0,018 en el 4.000, 0,016 en el 5.000 y 0,015 en el 6.000.

El embodiment está definido mediante la etiqueta `NEW_EMBODIMENT` y una configuración de modalidad `so101_config.py`. El estado y la acción tienen dimensión 6: cinco articulaciones del brazo (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll) más el gripper. Las cámaras de entrada son `top` (360×640) y `wrist` (480×640) en RGB; `observation.images.top_depth` no se utiliza. El horizonte de acción es de 16 pasos, con representación relativa para el brazo (delta respecto al estado actual) y absoluta para el gripper; `get_action` devuelve objetivos absolutos.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales (dos cámaras RGB) y del estado articular, con un horizonte de 16 pasos.
- Selección de tarea mediante instrucción en lenguaje natural: un único modelo cubre las tres tareas y la frase de instrucción determina cuál ejecutar.
- Manipulación de objetos rígidos en escenarios de sobremesa: agarre de cubos, apertura y cierre de cajones, apilamiento y colocación en recipientes.
- Control de un brazo SO101 de 5 grados de libertad más gripper, con acciones relativas para las articulaciones y absolutas para el gripper.
- Integración con el ecosistema LeRobot y con el servidor de Isaac-GR00T mediante un cliente que envía observaciones anidadas y recibe acciones.
- Soporte de despliegue como motores TensorRT a través de VLA-RT, según indica la model card.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, matemáticas, código ni otros idiomas distintos del de las instrucciones de entrenamiento (inglés).

## Casos de uso

- Automatización de picking and placing en laboratorio: el modelo recibe las imágenes de las cámaras `top` y `wrist` y el estado del brazo, y devuelve 16 acciones para sacar un cubo de una olla y depositarlo en un recipiente hueco. Es adecuado porque está entrenado específicamente sobre esa secuencia con 51 episodios.
- Manipulación de cajones en entornos de escritorio: abrir el cajón superior, extraer un bloque y volver a cerrarlo, usando la instrucción exacta de la tarea 1. El modelo cubre la secuencia completa con 57 episodios de entrenamiento.
- Apilamiento de objetos: abrir un cajón, coger un cubo rojo y apilarlo sobre uno azul, una tarea de precisión relativa que el modelo resuelve con acciones delta sobre las articulaciones.
- Base para ajuste fino en otros embodiments SO101: al estar construido sobre GR00T N1.6 y公开 el script de lanzamiento (`run_so101_task3_n16.sh`), sirve como punto de partida para reentrenar con nuevos datasets manteniendo la receta.
- Evaluación comparativa de VLA: el checkpoint y sus logs de evaluación open-loop permiten reproducir la comparación frente a GR00T N1.7 y π0.5 sobre las mismas trayectorias.
- Prototipado de pipelines de control en tiempo real: con datos a 30 fps y un cliente que interpola entre pasos del modelo (`smooth_step = control_hz / 30`), se puede integrar en un bucle de control de un robot real o simulado.
- Despliegue acelerado con TensorRT: mediante VLA-RT se pueden generar motores TensorRT para reducir la latencia de inferencia en producción.

## Benchmarks y rendimiento

La model card publica una evaluación open-loop sobre dos trayectorias por tarea (hasta 400 pasos, horizonte de acción 16) contra los datos de entrenamiento. La métrica es MAE en las unidades de acción del dataset.

| Trayectoria | Tarea | MAE | GR00T N1.7 | π0.5 |
|---|---|---|---|---|
| 0 | 0: cubo rojo, olla a cubo hueco | 1,242 | 1,406 | 1,286 |
| 25 | 0: cubo rojo, olla a cubo hueco | 1,476 | 1,542 | 1,690 |
| 51 | 1: cajón + bloque rojo | 1,211 | 1,359 | 1,239 |
| 80 | 1: cajón + bloque rojo | 1,531 | 1,601 | 1,704 |
| 108 | 2: cajón, apilar rojo sobre azul | 1,262 | 1,245 | 1,345 |
| 133 | 2: cajón, apilar rojo sobre azul | 1,347 | 1,486 | 1,488 |
| Media | | 1,345 (MSE 5,18) | 1,440 (MSE 5,47) | 1,459 (MSE 5,08) |

Dividido por la desviación estándar absoluta de las acciones (29,97), el MAE medio representa un 4,49 % de la escala de acción en horizonte 16, frente al 4,80 % de GR00T N1.7 y el 4,87 % de π0.5. El modelo es el mejor en 5 de las 6 trayectorias; π0.5 mantiene un MSE ligeramente inferior (5,08 frente a 5,18). El dato de π0.5 procede del script open-loop propio de openpi.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,29 mil millones de parámetros en safetensors (9,8 GB de repositorio), la inferencia en precisión completa requiere del orden de 7-10 GB de VRAM para pesos, más memoria para activaciones y las dos cámaras de entrada.
- GPU recomendadas: H100 de 80 GB para entrenamiento (la model card confirma 9 h 13 min en una sola H100); para inferencia se puede usar una GPU con al menos 16 GB de VRAM, aunque no se documentan configuraciones concretas.
- ¿Cabe en GPU de consumo? No se especifica. Por tamaño de pesos, cabría en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB) en precisión completa, pero no hay confirmación del autor ni datos de latencia.
- Opciones de despliegue: servidor de Isaac-GR00T (`gr00t/eval/run_gr00t_server.py`, commit `7786639`) y VLA-RT para servir como motores TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un VLA de robótica de este tipo.
- Latencia y throughput: no disponibles. La model card solo advierte que los datos están a 30 fps y que el cliente debe interpolar con `smooth_step = control_hz / 30`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento open-loop (MAE medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1d6-so101-left-arm-task3 | 3,29 B | no disponible | 1,345 (MSE 5,18) | NVIDIA License | Hugging Face |
| GR00T N1.7 (referencia en la model card) | no disponible | no disponible | 1,440 (MSE 5,47) | no disponible | no disponible |
| π0.5 (referencia en la model card) | no disponible | no disponible | 1,459 (MSE 5,08) | no disponible | no disponible |
| twanghcmut/gr00t-n1d7-so101-left-arm-task3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| twanghcmut/pi05-so101-left-arm-task3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los datos publicados en la propia model card. No se dispone de parámetros, contexto ni licencia de GR00T N1.7 ni de π0.5 en la información proporcionada, y los checkpoints hermanos del mismo autor no incluyen cifras de rendimiento en la información disponible.

## Limitaciones y advertencias

- No hay partición de validación: los 159 episodios se usaron íntegramente para entrenamiento, por lo que las cifras open-loop miden ajuste sobre los datos de entrenamiento, no generalización, y no son una tasa de éxito.
- Solo se evaluaron dos trayectorias por tarea, una muestra muy pequeña para extraer conclusiones robustas.
- El checkpoint no se ha ejecutado en el robot real, según indica el propio autor.
- El modelo está entrenado para tres tareas concretas y espera instrucciones con la redacción exacta, incluida la puntuación final; variaciones en la frase pueden degradar el comportamiento.
- Solo se documenta el inglés como idioma de las instrucciones; no hay información sobre otros idiomas.
- El embodiment está fijado a SO101 con dos cámaras concretas (`top` 360×640 y `wrist` 480×640) y 6 dimensiones de estado/acción; no es directamente reutilizable en otro robot sin reentrenamiento.
- La licencia NVIDIA License impone restricciones que deben revisarse antes de cualquier uso comercial; el modelo es una obra derivada de `nvidia/GR00T-N1.6-3B`.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos, pero al ser un modelo de acción sobre datos limitados de un único entorno, es probable que falle ante cambios de iluminación, posiciones de objetos o fondos no representados en el dataset.
- El repositorio tiene 50 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Checkpoint hermano GR00T N1.7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint hermano π0.5: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint multitarea de 11 tareas: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-multitask
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- VLA-RT (despliegue TensorRT): https://github.com/VLAOpt/VLA-RT
