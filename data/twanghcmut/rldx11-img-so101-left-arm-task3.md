# twanghcmut/rldx11-img-so101-left-arm-task3

## Resumen

RLDX-1.1-IMG (1 frame) es un modelo de tipo vision-language-action (VLA) especializado en robótica, publicado por el usuario twanghcmut en Hugging Face. Se trata de un fine-tuning del modelo base RLWRLD/RLDX-1.1-PT-IMG sobre un conjunto de datos propio de manipulación con un brazo robótico SO-101 izquierdo, compuesto por tres tareas concretas de pick-and-place y apertura de cajones. El modelo resuelve el problema de traducir observaciones visuales y el estado de las articulaciones en comandos de acción de baja dimensión para controlar un brazo robótico de 6 grados de libertad (5 articulaciones más pinza).

La arquitectura combina un codificador visual, un modelo de lenguaje y un transformer de acciones entrenado con flow matching, con un total de 6.634.661.440 parámetros. A diferencia de su checkpoint hermano (la variante de vídeo con 4 frames y módulo de movimiento), esta versión utiliza una única imagen por cámara y no incorpora módulo de movimiento, lo que simplifica la inferencia a costa de una ligera pérdida de precisión en la evaluación open-loop.

Es relevante ahora porque demuestra el flujo de trabajo completo de fine-tuning de un VLA preentrenado sobre hardware asequible (un único H100 de 80 GB durante 2,53 horas) y datos de teleoperación modestos (159 episodios, 133.763 frames), con evaluación comparativa frente a alternativas como Cosmos3-Edge, OpenDM DM0.5 o TurboVLA sobre las mismas tareas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con flow matching; codificador visual + LLM + transformer de acciones |
| Parámetros totales | 6.634.661.440 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa 1 frame por cámara y estado de una sola frame; horizonte de acción de 16 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | rlwrld-model-license-v2.0 (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de RLWRLD/RLDX-1.1-PT-IMG y se fine-tunea con el framework RLDX-1.1 (v1.1.0, commit 021f776). La arquitectura es un VLA que combina un codificador visual con un modelo de lenguaje y un transformer de acciones entrenado mediante flow matching, que genera chunks de 16 acciones (0,53 s a 30 fps). En esta variante de imagen se usa una sola frame por cámara y se desactiva el módulo de movimiento presente en la variante de vídeo. Las cámaras (`top` a 360x640 y `wrist` a 480x640) se reencodean a 256x256 con deformación de aspecto y sin recorte; los clientes deben aplicar el mismo redimensionado. La representación de acción es relativa para las articulaciones (objetivo menos estado al inicio del chunk) y absoluta para la pinza, con estado de 6 dimensiones (5 articulaciones en grados más pinza).

El entrenamiento se realizó sobre tres datasets fusionados localmente (159 episodios, 133.763 frames a 30 fps) durante 6.000 pasos con batch efectivo de 128 (micro-batch 32 × 4 acumulaciones), lo que supone unos 768.000 samples y aproximadamente 5,7 épocas. Se usó el optimizador por defecto de v1.1.0 (lr 1e-4, cosine, 5% warm-up), dropout de estado de 0,3 y enmascaramiento de dimensiones de acción con padding en la pérdida. Solo se entrenaron el transformer de acciones, el proyector, la capa de normalización del VL y las 4 capas superiores del LLM; la torre de visión y el resto del LLM permanecieron congelados. El entrenamiento se ejecutó con DeepSpeed 0.19.6 ZeRO-2 sobre 1 × H100 80 GB en 2,53 horas de wall time. La pérdida evolucionó de 0,225 (paso 10) a 0,0082 (paso 6.000).

## Capacidades

- Control de brazo robótico SO-101 izquierdo de 6 dimensiones (5 articulaciones en grados más pinza).
- Generación de chunks de acción de 16 pasos con flow matching (4 pasos de denoising por defecto).
- Percepción visual desde dos cámaras simultáneas (`top` y `wrist`) reescaladas a 256x256.
- Ejecución de tres tareas concretas de manipulación: sacar un cubo rojo de una olla y colocarlo en un cubo hueco naranja; abrir el cajón superior, coger un bloque cuadrado rojo, colocarlo dentro y cerrar el cajón; abrir el cajón, coger el cubo rojo y apilarlo sobre el cubo azul.
- Condicionamiento por estado de las articulaciones en la frame actual (sin seguimiento del estado predicho).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido de los LLM de texto: es un modelo de política robótica.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera del dominio de control robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede ejecutar la tarea de sacar un cubo rojo de una olla y depositarlo en un cubo hueco naranja, útil para prototipos de manipulación diestra con el brazo SO-101 en entornos controlados.
- Manipulación de cajones en entornos de almacén simulado: la tarea de abrir el cajón superior, coger un bloque y cerrarlo se puede usar para validar políticas de manipulación articulada antes de escalar a hardware industrial.
- Apilamiento de objetos: la tarea de apilar un cubo rojo sobre uno azul sirve como banco de pruebas para evaluación de precisión de posicionamiento y control de pinza.
- Investigación en aprendizaje por imitación: el checkpoint permite reproducir el pipeline de fine-tuning de RLDX-1.1 sobre datos propios y comparar variantes de imagen frente a vídeo con el mismo presupuesto y evaluación.
- Evaluación open-loop de políticas VLA: con 61 ms por llamada en H100, se puede integrar en scripts de evaluación que comparan acciones predichas con acciones grabadas sobre episodios de validación.
- Base para fine-tuning en nuevas tareas con SO-101: al estar entrenado sobre tres tareas con el mismo embodiment (`GENERAL_EMBODIMENT`), sirve como punto de partida para añadir tareas adicionales con presupuestos de cómputo modestos (unas 2,5 horas en una H100).
- Docencia y demostraciones de VLA: el tamaño del repo (13,3 GB) y el hardware requerido permiten desplegar el modelo en un solo servidor con GPU para prácticas de robótica de manipulación.

## Benchmarks y rendimiento

Evaluación open-loop in-sample sobre 6 episodios de entrenamiento (2 por tarea: 0, 25, 51, 80, 108, 133), primeros 400 frames, política llamada cada 16 frames, comparando las primeras 16 acciones predichas con las grabadas. MAE/MSE en unidades del dataset (grados para las articulaciones); % = MAE / 29,97 (desviación estándar de acción absoluta del conjunto).

| Checkpoint | MAE | % | MSE |
|---|---|---|---|
| RLDX-1.1 vídeo (4 frames + movimiento) | 0,6124 | 2,04 | 1,832 |
| RLDX-1.1-IMG (este, 1 frame) | 0,6484 | 2,16 | 1,933 |
| Mantener la acción grabada del primer frame del chunk | 2,043 | — | 20,42 |
| Mantener el estado grabado del primer frame del chunk | 3,694 | — | 41,74 |

Desglose por trayectoria (este checkpoint):

| Episodio | MAE | MSE | MAE mantener acción | MAE mantener estado |
|---|---|---|---|---|
| 0 | 0,606 | 1,240 | 1,807 | 3,361 |
| 25 | 0,731 | 1,764 | 2,386 | 4,516 |
| 51 | 0,568 | 1,568 | 1,543 | 2,959 |
| 80 | 0,714 | 3,005 | 1,750 | 3,349 |
| 108 | 0,682 | 2,844 | 2,018 | 3,514 |
| 133 | 0,589 | 1,180 | 2,756 | 4,466 |

MAE por dimensión (5 articulaciones, pinza): 0,466, 0,732, 0,874, 1,026, 0,472, 0,320. Latencia de aproximadamente 61 ms por llamada en H100 (modo eager, 4 pasos de denoising por defecto).

Comparativa con otros checkpoints task3 sobre los mismos episodios, frames y horizonte (cada uno evaluado con el script de su propio framework):

| Modelo | MAE |
|---|---|
| Cosmos3-Edge, 32.000 pasos | 0,536 |
| RLDX-1.1 vídeo | 0,612 |
| RLDX-1.1-IMG (este) | 0,648 |
| OpenDM DM0.5, fine-tune completo | 0,683 |
| TurboVLA | 0,909 |

## Requisitos de hardware

- El entrenamiento reportado usó 1 × H100 80 GB con DeepSpeed ZeRO-2; la inferencia cabe presumiblemente en GPUs de menor VRAM, aunque no se publican cifras exactas.
- VRAM estimada para inferencia: no disponible de forma explícita; con 6.634.661.440 parámetros en safetensors, el repo ocupa 13,3 GB, lo que sugiere pesos en fp16/bf16 (aproximadamente 13,3 GB de VRAM como mínimo para cargar el modelo sin cuantizar).
- GPU recomendadas: H100 para reproducir la latencia reportada (61 ms por llamada); A100 80 GB o GPUs con al menos 16-24 GB de VRAM para inferencia en fp16, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo (RTX 4090, 24 GB) si se carga en fp16/bf16; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: el modelo se carga mediante `rldx.serving.policy.load_policy` del repositorio RLDX-1.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un VLA de este tipo.
- Latencia: aproximadamente 61 ms por llamada en H100 (eager, 4 pasos de denoising). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | MAE (open-loop) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-IMG (este) | 6.634.661.440 | 1 frame, chunk de 16 acciones | 0,648 | rlwrld-model-license-v2.0 | Hugging Face |
| RLDX-1.1 vídeo | no disponible | 4 frames + módulo de movimiento, chunk de 16 | 0,612 | rlwrld-model-license-v2.0 | Hugging Face |
| Cosmos3-Edge | no disponible | no disponible | 0,536 | no disponible | Hugging Face |
| OpenDM DM0.5 | no disponible | no disponible | 0,683 | no disponible | Hugging Face |
| TurboVLA | no disponible | no disponible | 0,909 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Evaluación exclusivamente open-loop e in-sample: la política se llama sobre observaciones grabadas y el estado nunca sigue al modelo, por lo que los resultados no garantizan comportamiento correcto en bucle cerrado sobre el robot real.
- El modelo está especializado en tres tareas concretas con un único embodiment (SO-101 izquierdo); no generaliza a otras tareas, brazos u objetos sin fine-tuning adicional.
- Requiere que el cliente redimensione ambas cámaras a 256x256 con el mismo método (deformación de aspecto, sin recorte) que el usado en entrenamiento; cualquier desviación degrada el rendimiento.
- Solo procesa una frame por cámara y el estado de la frame actual; no hay módulo de movimiento ni memoria temporal más allá del chunk de 16 acciones.
- Licencia rlwrld-model-license-v2.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el modelo no es un LLM de texto; su dominio es el control robótico.
- El checkpoint se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- El tamaño del repo (13,3 GB) y la ausencia de cuantizaciones documentadas limitan el despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/rldx11-img-so101-left-arm-task3
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT-IMG
- Checkpoint hermano (vídeo, 4 frames + módulo de movimiento): https://huggingface.co/twanghcmut/rldx11-so101-left-arm-task3
- Repositorio RLDX-1.1 (v1.1.0): https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Cosmos3-Edge task3: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
- OpenDM DM0.5 task3: https://huggingface.co/twanghcmut/opendm-dm05-so101-left-arm-task3
- TurboVLA task3: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
