# twanghcmut/evo1-so101-left-arm-task3

## Resumen

Evo-1 fine-tuned on SO-101 left arm, 3 tasks es un checkpoint de robótica de tipo vision-language-action (VLA) obtenido al ajustar el modelo base MINT-SJTU/Evo1_SO100 sobre tres tareas manipulativas de un brazo robótico SO-101. Lo desarrolla el usuario twanghcmut y resuelve el problema de traducir observaciones visuales (cámaras `top` y `wrist`) y el estado articular de 6 dimensiones en secuencias de acciones motoras absolutas para el brazo izquierdo. Es relevante porque demuestra la adaptación de un VLA de propósito general de 0,77B de parámetros a un robot de bajo coste con solo 159 episodios y 133.763 fotogramas, usando el repositorio oficial de Evo-1.

La arquitectura combina un codificador visual-lenguaje InternVL3-1B con una cabeza de acción basada en flow-matching con modulación cruzada. El entrenamiento se realizó sobre tres tareas específicas (sacar un cubo de un recipiente, manipular un cajón con un bloque y apilar cubos) y el checkpoint resultante es el paso final de 24.000 iteraciones. La licencia es MIT y el repositorio ocupa 1,6 GB.

El modelo no está pensado para inferencia de texto general, sino como política robótica: recibe imágenes y estado y emite acciones. No se han publicado idiomas soportados ni resultados de benchmarks convencionales, y no se ha probado en el robot real según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): codificador InternVL3-1B + cabeza de acción flow-matching con modulación cruzada |
| Parámetros totales | 0,77B (modelo base Evo1_SO100) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,6 GB, librería evo-1) |

## Arquitectura y entrenamiento

El modelo parte de Evo1_SO100, que integra un codificador visual-lenguaje InternVL3-1B con una cabeza de acción de flow-matching y modulación cruzada, con 0,77B de parámetros totales. La política usa dos vistas de cámara (`image_1: top` a 360x640 y `image_2: wrist` a 480x640), una tercera vista enmascarada ([1, 1, 0]), estado de 6 dimensiones (5 articulaciones en grados más apertura de pinza) y horizonte de 50 acciones. Las acciones son objetivos articulares absolutos (`use_delta_action: False`) con normalización por límites (`normalization_type: bounds`); el chunk se rellena a 24 dimensiones con una máscara de 6 dimensiones.

El ajuste se realizó con el repositorio oficial de Evo-1 (commit `5fd14b0`, `Evo_1/scripts/train.py`) sobre un merge local de tres datasets (159 episodios, 133.763 fotogramas a 30 fps). Receta: `--finetune_vlm --finetune_action_head --use_augmentation --lr 1e-5 --dropout 0.2 --weight_decay 1e-3 --image_size 448 --horizon 50 --num_layers 8 --grad_clip_norm 1.0 --warmup_steps 1000`, DeepSpeed ZeRO-2, bf16, batch 32 en una GPU. Se ejecutaron 24.000 pasos (768k muestras, unas 5,7 épocas) con warmup lineal de 1.000 pasos y decaimiento coseno hasta 0. El entrenamiento usó una H100 80GB con pico de 21,6 GB durante 45,5 horas a unos 6,9 s/paso, limitado por CPU al decodificar vídeo AV1 en 8 CPUs compartidas. La pérdida (MSE de velocidad) bajó de 0,47 en el paso 20 a 0,0135 en el 12k y 0,005 en el 24k (mejor registrada 0,0030).

## Capacidades

- Generación de acciones motoras para un brazo SO-101 izquierdo: 5 articulaciones en grados más apertura de pinza, en objetivos absolutos.
- Percepción visual multimodal mediante dos cámaras (vista superior y vista de muñeca) a 360x640 y 480x640.
- Ejecución de tres tareas manipulativas concretas: sacar un cubo rojo de un recipiente metálico e introducirlo en un cubo hueco naranja; abrir el cajón superior, coger un bloque cuadrado rojo, colocarlo dentro y cerrar el cajón; abrir el cajón, coger el cubo rojo y apilarlo sobre el cubo azul.
- Condicionamiento por cadena de tarea: la instrucción debe pasarse literalmente, incluido el punto final cuando lo lleva.
- Predicción de chunks de 50 acciones con reejecución cada 16 pasos en la evaluación.
- No dispone de tool calling, function calling ni razonamiento multi-paso general: es una política robótica, no un asistente conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Manipulación de laboratorio con SO-101: el modelo puede controlar el brazo izquierdo en las tres tareas entrenadas, recibiendo las imágenes de las cámaras `top` y `wrist` y emitiendo objetivos articulares absolutos cada 16 pasos.
- Investigación en aprendizaje por imitación: sirve como referencia para estudiar cómo se adapta un VLA de 0,77B a un robot de bajo coste con solo 159 episodios, comparando la receta de ajuste con otros frameworks.
- Evaluación comparativa de políticas VLA: el checkpoint permite reproducir la evaluación open-loop del autor sobre las seis trayectorias de referencia y contrastar MAE con GR00T N1.6, π0.5, MolmoAct2 o X-VLA.
- Automatización de tareas de pick-and-place con objetos pequeños: las tareas de cubo y bloque son representativas de operaciones de recogida y colocación en entornos de mesa, adecuadas para validar pipelines de percepción-acción.
- Docencia y prototipado en robótica: al ser MIT y de 1,6 GB, puede desplegarse en un laboratorio con una sola GPU para demostrar flujos VLA completos sin depender de modelos propietarios.
- Generación de datos sintéticos o aumentados: la política puede usarse para etiquetar trayectorias o comparar la distribución de acciones predichas frente a las humanas en las tareas de cajón y apilado.
- Integración en pipelines de evaluación continua: el script `eval_so101_open_loop.py` permite medir MAE por paso de chunk y detectar deriva, útil para monitorizar regresiones al reentrenar.

## Benchmarks y rendimiento

Evaluación open-loop en muestra (6 trayectorias de entrenamiento, 2 por tarea, política llamada cada 16 pasos, primeros 16 de los 50 pasos predichos comparados con las acciones reales, hasta 400 pasos por trayectoria, MAE en unidades del dataset):

| Trayectoria | Tarea | MAE | MSE |
|---|---|---|---|
| 0 | 0 | 1,862 | 6,46 |
| 25 | 0 | 2,291 | 11,71 |
| 51 | 1 | 1,999 | 7,36 |
| 80 | 1 | 2,331 | 11,00 |
| 108 | 2 | 1,754 | 6,64 |
| 133 | 2 | 2,003 | 9,11 |
| **Media** | | **2,040** | **8,72** |

MAE normalizado: 6,81% (dividiendo por la desviación estándar absoluta de acción de 29,97). El error es en su mayoría un desplazamiento constante más que deriva: MAE 1,77 en el paso 0 del chunk, 1,93 en el 4, 2,09 en el 8 y 2,17 en el 14. En el paso 4.000 la misma evaluación daba 17,4%.

Comparativa con otros checkpoints sobre las mismas trayectorias y horizonte (cada uno puntuado con el script de su propio framework):

| Modelo | MAE | Checkpoint |
|---|---|---|
| GR00T N1.6 | 1,345 | twanghcmut/gr00t-n1d6-so101-left-arm-task3 |
| π0.7-style π0.5 (RTC) | 1,366 | twanghcmut/openpi-pi07-so101-left-arm-task3 |
| GR00T N1.7 | 1,440 | twanghcmut/gr00t-n1d7-so101-left-arm-task3 |
| π0.5 | 1,459 | twanghcmut/pi05-so101-left-arm-task3 |
| MolmoAct2 | 1,877 | twanghcmut/molmoact2-so101-left-arm-task3 |
| **Evo-1 (este)** | **2,040** | |
| X-VLA | 0,997 (proprio = acción previa, no comparable) | twanghcmut/xvla-so101-left-arm-task3 |

No hay split de validación: los 159 episodios se usaron para entrenamiento, por lo que estas cifras miden ajuste, no generalización, y no son una tasa de éxito. El checkpoint no se ha ejecutado en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento tuvo un pico de 21,6 GB en una H100 80GB, por lo que la inferencia en bf16 debería caber holgadamente en GPUs de 24 GB o menos, aunque el dato no está confirmado.
- GPU recomendadas: H100 80GB para entrenamiento (la usada por el autor); para inferencia, cualquier GPU con suficiente memoria para un modelo de 0,77B más el codificador visual a 448 píxeles.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, aunque no hay cifras publicadas.
- Opciones de despliegue: el repositorio oficial de Evo-1 (github.com/MINT-SJTU/Evo-1) con la librería `evo-1`; scripts `so101/run_so101_task3_evo1.sh` y `so101/eval_so101_task3_evo1.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento fue limitado por CPU (decodificación AV1), lo que sugiere que el preprocesado de vídeo puede ser el cuello de botella en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | MAE (mismas trayectorias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evo-1 (este) | 0,77B | horizonte 50 | 2,040 | MIT | Hugging Face |
| GR00T N1.6 | no disponible | no disponible | 1,345 | no disponible | twanghcmut/gr00t-n1d6-so101-left-arm-task3 |
| π0.5 | no disponible | no disponible | 1,459 | no disponible | twanghcmut/pi05-so101-left-arm-task3 |
| MolmoAct2 | no disponible | no disponible | 1,877 | no disponible | twanghcmut/molmoact2-so101-left-arm-task3 |
| X-VLA | no disponible | no disponible | 0,997 (no comparable) | no disponible | twanghcmut/xvla-so101-left-arm-task3 |

Los parámetros y contextos de los modelos comparables no están disponibles en la información proporcionada. En MAE, Evo-1 queda por detrás de GR00T N1.6, π0.7-style π0.5, GR00T N1.7, π0.5 y MolmoAct2 en estas trayectorias concretas, aunque la comparación entre frameworks distintos debe tomarse con cautela.

## Limitaciones y advertencias

- No hay split de validación: los 159 episodios se usaron para entrenamiento, por lo que las métricas miden ajuste y no generalización.
- El checkpoint no se ha probado en el robot real; solo hay evaluación open-loop en muestra.
- El error es mayoritariamente un desplazamiento constante (MAE 1,77 en el paso 0 del chunk), lo que puede requerir calibración o compensación en despliegue.
- El modelo solo cubre tres tareas y un brazo izquierdo SO-101; no generaliza a otras tareas, robots ni configuraciones de cámara sin reentrenamiento.
- La instrucción de tarea debe pasarse literalmente, incluido el punto final, lo que introduce fragilidad en la interfaz.
- Idiomas soportados no disponibles; no es un modelo de texto general.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base Evo1_SO100 y los datasets de origen pueden tener sus propias condiciones que conviene verificar.
- El entrenamiento estuvo limitado por CPU al decodificar vídeo AV1, lo que puede afectar a la reproducibilidad y a los tiempos de reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/evo1-so101-left-arm-task3
- Modelo base: https://huggingface.co/MINT-SJTU/Evo1_SO100
- Repositorio oficial de Evo-1: https://github.com/MINT-SJTU/Evo-1
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint multitarea de 11 tareas: https://huggingface.co/twanghcmut/Evo-1-SO101-LeftArm-Multitask
- Checkpoint GR00T N1.6: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Checkpoint GR00T N1.7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint π0.7-style π0.5 (RTC): https://huggingface.co/twanghcmut/openpi-pi07-so101-left-arm-task3
- Checkpoint π0.5: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint MolmoAct2: https://huggingface.co/twanghcmut/molmoact2-so101-left-arm-task3
- Checkpoint X-VLA: https://huggingface.co/twanghcmut/xvla-so101-left-arm-task3
