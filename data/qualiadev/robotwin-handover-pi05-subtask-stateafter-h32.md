# qualiadev/robotwin-handover-pi05-subtask-stateafter-h32

## Resumen

El modelo `qualiadev/robotwin-handover-pi05-subtask-stateafter-h32` es un ajuste fino experimental de pi0.5 (pi05), la vision-language-action (VLA) desarrollada por Physical Intelligence, publicado por el usuario qualiadev. Se trata de una variante jerarquica concebida para el benchmark RoboTwin 2.0: primero genera la subtarea de la etapa experta a partir de las imagenes y la instruccion de tarea (sin estado del robot) y despues produce las acciones incorporando el estado. El checkpoint final corresponde al paso 9999 y se ha entrenado sobre 50 demostraciones del task `handover_block` en simulacion, con el embodiment aloha-agilex.

El modelo parte de `lerobot/pi05_base` y se distribuye en formato safetensors bajo la libreria openpi. Su relevancia es acotada: sirve como referencia para comparar politicas de investigacion (q-research) dentro del simulador RoboTwin, no como modelo de proposito general. El repositorio ocupa 122,8 GB, coherente con un VLA de gran tamano y pesos en precision alta.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la documentacion proporcionada. El modelo es exclusivamente de simulacion, una sola tarea y escenas limpias no aleatorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 jerarquico; genera subtarea y despues acciones en espacio de articulaciones (joint-space delta actions) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en los prompts de entrenamiento) |
| Licencia | other |
| Formato de pesos | safetensors |
| Libreria | openpi |
| Modelo base | lerobot/pi05_base (fine-tune) |
| Embodiment | aloha_agilex (dos brazos, camaras head + dos wrist) |
| Dataset de entrenamiento | qualiadev/robotwin2-handover-block-clean50-subtasks (50 demostraciones) |
| Tamano del repositorio | 122,8 GB |
| Checkpoint | paso 9999 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un VLA que combina un codificador visual con un modelo de lenguaje y un cabezal de acciones. En esta variante jerarquica, el modelo genera primero la subtarea de la etapa experta a partir de las imagenes (camaras `base_0_rgb`, `left_wrist_0_rgb` y `right_wrist_0_rgb`) y de la instruccion de tarea, sin acceso al estado del robot; posteriormente produce las acciones condicionadas tambien por el estado. Las acciones son deltas en espacio de articulaciones (joint-space delta actions) para el robot `aloha_agilex`.

El entrenamiento se realizo sobre 50 demostraciones del task `handover_block` de RoboTwin 2.0 en simulacion, con escenas limpias (no aleatorizadas) y el ajuste `demo_clean`. El dataset esta dividido en subtareas y los prompts se condicionaron por frame: la model card lista 17 prompts distintos (indices 0 a 16), cada uno asociado a un numero variable de frames y episodios. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset mas alla de estas demostraciones, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio de articulaciones para un robot bimanual aloha-agilex en simulacion.
- Razonamiento jerarquico en dos etapas: prediccion de subtarea a partir de imagenes e instruccion, y prediccion de acciones con estado del robot.
- Procesamiento de tres camaras simultaneas (head y dos wrist) en el orden de slots `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`.
- Condicionamiento por instruccion de tarea en lenguaje natural (prompts en ingles), con rechazo de prompts no vistos por el servidor.
- Ejecucion del task `handover_block`: coger un bloque rojo con el brazo izquierdo, pasarlo al brazo derecho y colocarlo en una almohadilla azul.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Evaluacion comparativa de politicas de investigacion en RoboTwin 2.0: el modelo sirve como referencia (baseline) para medir el rendimiento de otras politicas q-research en el task `handover_block` bajo el ajuste `demo_clean`.
- Estudio de arquitecturas jerarquicas en VLA: permite analizar el efecto de separar la prediccion de subtarea de la prediccion de acciones, comparando con variantes no jerarquicas de pi0.5.
- Analisis de condicionamiento por prompt: al aceptar solo los 17 prompts exactos de entrenamiento, facilita experimentos controlados sobre la sensibilidad a la formulacion de la instruccion.
- Reproduccion de experimentos en simulacion: el checkpoint del paso 9999 y los datos de entrenamiento publicados permiten reproducir los resultados en el simulador.
- Investigacion sobre control bimanual en espacio de articulaciones: util para estudiar la coordinacion entre brazos en tareas de handover.
- Docencia y formacion en robotica: sirve como ejemplo practico de fine-tuning de un VLA sobre un dataset pequeno y especifico en simulacion.
- No es adecuado para despliegue en robot real ni para tareas distintas de `handover_block`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 122,8 GB sugiere pesos en precision alta que requieren multiples GPU para cargarse sin cuantizar.
- GPU recomendadas: no disponible en la documentacion; por el tamano del repositorio se anticipa la necesidad de GPU de centro de datos (A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible; el tamano del repositorio hace improbable la carga completa en GPU de consumo sin cuantizacion.
- Opciones de despliegue: libreria openpi (servidor de inferencia que rechaza prompts no entrenados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-handover-pi05-subtask-stateafter-h32 | no disponible | no disponible | handover_block en RoboTwin 2.0 (aloha-agilex) | other | Hugging Face (openpi) |
| lerobot/pi05_base | no disponible | no disponible | VLA base de proposito general | no disponible | Hugging Face |
| Otras variantes pi05 de qualiadev | no disponible | no disponible | variantes del mismo benchmark | other | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo simulacion: no ha sido entrenado ni probado en robot real; no debe desplegarse en hardware.
- Una unica tarea (`handover_block`) y un unico embodiment (aloha-agilex).
- Entrenado sobre 50 demostraciones en escenas limpias no aleatorizadas (`demo_clean`), por lo que no generaliza a escenas con randomizacion.
- El servidor de inferencia rechaza cualquier prompt distinto de los 17 prompts exactos de entrenamiento, lo que limita la variabilidad de instrucciones.
- Riesgo de sobreajuste a las condiciones del dataset y de alucinacion de subtareas fuera de distribucion.
- Licencia "other": es necesario revisar los terminos concretos antes de cualquier uso, incluido el comercial.
- No se documentan sesgos, idiomas soportados ni requisitos de hardware; estos datos deben considerarse no disponibles.
- Modelo experimental sin descargas ni likes en el momento de la consulta; no debe tratarse como referencia estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-handover-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-handover-block-clean50-subtasks
- Libreria openpi: no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Repositorio RoboTwin 2.0: no disponible en la informacion proporcionada
