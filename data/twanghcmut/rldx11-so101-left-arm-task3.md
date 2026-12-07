# twanghcmut/rldx11-so101-left-arm-task3

## Resumen

RLDX-1.1 (variante vídeo con 4 fotogramas) es un modelo de visión-lenguaje-acción (VLA) desarrollado por RLWRLD y ajustado por el usuario twanghcmut sobre el checkpoint base RLWRLD/RLDX-1.1-PT. Resuelve el problema del control robótico de manipulación: dado un conjunto de observaciones visuales y un estado de articulaciones, predice una secuencia de acciones motoras para un brazo robótico SO-101 izquierdo de 6 dimensiones (5 articulaciones en grados más pinza). El ajuste se ha realizado sobre tres tareas concretas de manipulación de cubos y cajones, lo que lo convierte en un ejemplo práctico de cómo adaptar un VLA generalista a un robot de bajo coste y a un conjunto reducido de tareas.

El modelo combina un codificador visual, un modelo de lenguaje y un módulo de acción basado en flow matching, con un módulo de movimiento que procesa cuatro fotogramas por cámara (en t-6, t-4, t-2 y t) para capturar información temporal. Con 6.636.784.320 parámetros y un repositorio de 13,3 GB en safetensors, está pensado para inferencia en GPU de gama alta (H100 en la evaluación) y no para despliegue en dispositivos de consumo.

Es relevante ahora porque demuestra la viabilidad de ajustar un VLA de gran tamaño con un presupuesto modesto (6.000 pasos, unas 5,7 épocas, 5,09 horas en una sola H100) y obtener un error medio absoluto de 0,6124 grados en evaluación open-loop in-sample, mejor que el checkpoint de imagen del mismo autor y que la línea base de mantener la acción anterior. La licencia es propietaria (rlwrld-model-license-v2.0), lo que limita su uso comercial sin revisión legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con flow matching y módulo de movimiento temporal; codificador visual + LLM + action transformer |
| Parametros totales | 6.636.784.320 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (entrada de 4 fotogramas por cámara en t-6, t-4, t-2, t; chunk de 16 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones en inglés según las tareas de la model card) |
| Licencia | rlwrld-model-license-v2.0 (propietaria, "other") |
| Formato de pesos | safetensors |
| Cámaras de entrada | `top` (256x256) y `wrist` (256x256), reescaladas desde 360x640 y 480x640 |
| Estado/acción | 6 dimensiones: 5 articulaciones (grados) + pinza |
| Representación de acción | `single_arm` relativa (objetivo menos estado al inicio del chunk), `gripper` absoluta |
| Chunk de acciones | 16 acciones (0,53 s a 30 fps) |
| Etiqueta de embodiment | `GENERAL_EMBODIMENT` |
| Modelo base | RLWRLD/RLDX-1.1-PT |
| Tamaño del repo | 13,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un VLA que combina un codificador visual, un modelo de lenguaje y un módulo de acción con flow matching. La variante aquí descrita procesa vídeo: cuatro fotogramas por cámara en los instantes t-6, t-4, t-2 y t (stride 2), con el módulo de movimiento activado. Este módulo reforma todas las vistas de un lote a una misma rejilla de parches, por lo que ambas cámaras deben tener el mismo tamaño (256x256); el modelo de imagen del mismo autor usa la misma vista para que ambas ejecuciones vean los mismos píxeles.

El ajuste fino se realizó con RLDX-1.1 v1.1.0 (commit 021f776) sobre un merge local de tres datasets de SO-101 con 159 episodios y 133.763 fotogramas a 30 fps. Se entrenaron 6.000 pasos con batch efectivo de 128 (micro-batch 16 x 8 de acumulación), lo que supone 768.000 muestras y unas 5,7 épocas. Se usó el optimizador por defecto de v1.1.0: lr 1e-4, cosine, 5% de warm-up. Como regularización se aplicó state dropout 0,3 y enmascaramiento de dimensiones de acción rellenadas en la pérdida. Solo se entrenaron el action transformer, el projector, la capa de normalización del VL y las 4 capas superiores del LLM; la torre de visión y el resto del LLM quedaron congelados. El entrenamiento se ejecutó con DeepSpeed 0.19.6 ZeRO-2 en una H100 de 80 GB, con un tiempo de pared de 5,09 horas. La pérdida evolucionó de 0,207 (paso 10) a 0,0064 (paso 6.000).

## Capacidades

- Predicción de acciones motoras para un brazo SO-101 izquierdo de 6 dimensiones (5 articulaciones más pinza) a partir de observaciones visuales de dos cámaras y del estado de las articulaciones.
- Procesamiento temporal de vídeo con 4 fotogramas por cámara (t-6, t-4, t-2, t) y módulo de movimiento activado.
- Generación de chunks de 16 acciones (0,53 s a 30 fps) por llamada de política.
- Ejecución de tres tareas específicas de manipulación: sacar un cubo rojo de una olla y colocarlo en un cubo hueco naranja; abrir el cajón superior, coger un bloque cuadrado rojo, colocarlo dentro y cerrar el cajón; abrir el cajón, coger el cubo rojo y apilarlo sobre el cubo azul.
- Representación mixta de acciones: relativa para las articulaciones y absoluta para la pinza.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, razonamiento general ni multilingüismo; el modelo está especializado en control robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede ejecutar la secuencia de sacar un cubo de un recipiente y depositarlo en otro, usando las dos cámaras (top y wrist) para localizar el objeto y la pinza, y generando chunks de 16 acciones que cubren 0,53 s de movimiento.
- Manipulación de cajones en entornos de oficina o domésticos: la tarea 1 (abrir cajón, coger bloque, colocarlo dentro y cerrar) demuestra que el modelo puede encadenar apertura, agarre, colocación y cierre en una sola política, lo que sirve como base para robots de asistencia en tareas de ordenación.
- Apilamiento de objetos: la tarea 2 (abrir cajón, coger cubo rojo y apilarlo sobre el azul) es un caso concreto de ensamblaje simple que puede trasladarse a líneas de montaje ligeras o a demostraciones educativas de robótica.
- Investigación en VLA con robots de bajo coste: al estar ajustado sobre SO-101, un brazo de bajo coste, el modelo permite a grupos de investigación reproducir experimentos de imitación con una sola GPU H100 y un presupuesto de entrenamiento de 5 horas.
- Evaluación comparativa de arquitecturas: al existir un checkpoint de imagen (1 fotograma, sin módulo de movimiento) del mismo autor y con los mismos datos y presupuesto, el modelo sirve para estudiar el impacto de la información temporal en el error de predicción de acciones (0,6124 frente a 0,6484 de MAE).
- Generación de datos sintéticos de trayectorias: las predicciones del modelo pueden usarse para aumentar datasets de imitación en tareas de manipulación, comparando las acciones predichas con las grabadas y filtrando por error.
- Prototipado de políticas en simulación o en banco de pruebas: con una latencia de unos 61 ms por llamada en H100 (eager, 4 pasos de denoising), el modelo puede integrarse en bucles de control de baja frecuencia para validar secuencias antes de desplegar en el robot real.

## Benchmarks y rendimiento

Evaluación open-loop in-sample con `so101/open_loop_eval_task3.py`: 6 episodios de entrenamiento (2 por tarea: 0, 25, 51, 80, 108, 133), primeros 400 fotogramas, política llamada cada 16 fotogramas sobre observaciones grabadas, primeras 16 acciones predichas comparadas con las grabadas. MAE y MSE en unidades del dataset (grados para las articulaciones); % = MAE / 29,97 (desviación estándar absoluta de las acciones del conjunto).

| Checkpoint | MAE | % | MSE |
|---|---|---|---|
| Este: vídeo, 4 fotogramas + motion | 0,6124 | 2,04 | 1,832 |
| twanghcmut/rldx11-img-so101-left-arm-task3: imagen, 1 fotograma | 0,6484 | 2,16 | 1,933 |
| Mantener la acción grabada del primer fotograma del chunk | 2,043 | no disponible | 20,42 |
| Mantener el estado grabado del primer fotograma del chunk | 3,694 | no disponible | 41,74 |

Por trayectoria (este checkpoint):

| Episodio | MAE | MSE | MAE mantener acción | MAE mantener estado |
|---|---|---|---|---|
| 0 | 0,539 | 0,801 | 1,807 | 3,361 |
| 25 | 0,754 | 2,938 | 2,386 | 4,516 |
| 51 | 0,497 | 0,584 | 1,543 | 2,959 |
| 80 | 0,695 | 3,009 | 1,750 | 3,349 |
| 108 | 0,640 | 2,795 | 2,018 | 3,514 |
| 133 | 0,549 | 0,863 | 2,756 | 4,466 |

MAE por dimensión (5 articulaciones, pinza): 0,437, 0,689, 0,849, 0,959, 0,483, 0,257. Latencia de aproximadamente 61 ms por llamada en H100 (eager, 4 pasos de denoising por defecto).

Otros checkpoints task3 sobre los mismos episodios, fotogramas y horizonte (cada uno puntuado por el script de su propio framework):

| Modelo | MAE |
|---|---|
| Cosmos3-Edge, 32.000 pasos | 0,536 |
| RLDX-1.1 vídeo (este) | 0,612 |
| RLDX-1.1-IMG | 0,648 |
| OpenDM DM0.5, full fine-tune | no disponible (dato truncado en la información) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,64 mil millones de parámetros en safetensors y un repo de 13,3 GB, la inferencia en precisión completa requiere del orden de 13-14 GB solo para pesos, más memoria para activaciones y el codificador visual; en cuantización de 8 bits podría situarse en torno a 7-8 GB, pero no se documentan cuantizaciones.
- GPU recomendadas: H100 de 80 GB es la GPU usada en entrenamiento y evaluación; para inferencia se puede usar una GPU con al menos 16-24 GB de VRAM si se dispone de una versión cuantizada, aunque no se confirma en la información.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; con 6,64 mil millones de parámetros, una RTX 4090 de 24 GB podría alojar los pesos en FP16, pero las activaciones del procesamiento de vídeo (4 fotogramas por dos cámaras a 256x256) y el codificador visual podrían exceder la memoria; no se documenta.
- Opciones de despliegue: el modelo se carga con `rldx.serving.policy.load_policy` del repositorio RLDX-1.1; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para un VLA con flow matching.
- Latencia y throughput: aproximadamente 61 ms por llamada en H100 (eager, 4 pasos de denoising por defecto); no se documenta throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | MAE (open-loop, mismos episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1 vídeo (este) | 6,64 mil millones | 4 fotogramas por cámara, chunk de 16 acciones | 0,612 | rlwrld-model-license-v2.0 (propietaria) | Hugging Face, 0 descargas |
| RLDX-1.1-IMG (mismo autor) | no disponible | 1 fotograma, sin módulo de movimiento | 0,648 | no disponible | Hugging Face |
| Cosmos3-Edge (32.000 pasos) | no disponible | no disponible | 0,536 | no disponible | Hugging Face |
| OpenDM DM0.5 (full fine-tune) | no disponible | no disponible | no disponible (dato truncado) | no disponible | Hugging Face |

La comparativa se limita a los checkpoints listados en la model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada. Cosmos3-Edge obtiene mejor MAE (0,536) que este modelo (0,612), mientras que RLDX-1.1 vídeo supera a la variante de imagen del mismo autor (0,648).

## Limitaciones y advertencias

- Evaluación open-loop in-sample: los resultados se obtienen sobre episodios de entrenamiento y con observaciones grabadas (el estado nunca sigue al modelo), por lo que no miden el rendimiento en bucle cerrado ni la generalización a escenas nuevas.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con 159 episodios de un único brazo SO-101 y tres tareas concretas, el modelo probablemente se degrade fuera de esas condiciones (objetos, posiciones, iluminación o robots distintos).
- Riesgo de alucinación motora: como todo modelo generativo de acciones, puede predecir trayectorias plausibles pero incorrectas; la comparación con mantener la acción anterior (MAE 2,043) muestra que mejora la línea base, pero el error por dimensión llega a 0,959 grados en una articulación, lo que puede acumularse en tareas de precisión.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados ni capacidades multilingües; las instrucciones de las tareas están en inglés y el modelo está especializado en control robótico, no en diálogo general.
- Restricciones de licencia: la licencia rlwrld-model-license-v2.0 es propietaria ("other"); es necesario revisar LICENSE.md antes de cualquier uso comercial, y el modelo base RLWRLD/RLDX-1.1-PT puede imponer condiciones adicionales.
- Requisito de preprocesado estricto: los clientes deben redimensionar ambas cámaras a 256x256 con el mismo método (`so101/build_view_256.sh`), sin recorte y con aspecto comprimido; cualquier desviación cambia los píxeles de entrada y puede invalidar el rendimiento.
- Dependencia del chunk y de la frecuencia: el modelo genera 16 acciones (0,53 s a 30 fps) y se llamó cada 16 fotogramas en la evaluación; usarlo con otra frecuencia o sin respetar la representación relativa/absoluta puede producir acciones incorrectas.
- Sin datos de cuantización ni de despliegue en GPU de consumo: no se confirma que el modelo pueda ejecutarse en hardware asequible, lo que limita su adopción fuera de entornos con H100 o similares.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/rldx11-so101-left-arm-task3
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Checkpoint de imagen compañero: https://huggingface.co/twanghcmut/rldx11-img-so101-left-arm-task3
- Checkpoint Cosmos3-Edge: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
- Checkpoint OpenDM DM0.5: https://huggingface.co/twanghcmut/opendm-dm05-so
- Repositorio RLDX-1.1 (v1.1.0): https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
