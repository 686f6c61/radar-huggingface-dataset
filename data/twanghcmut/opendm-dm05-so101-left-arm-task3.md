# twanghcmut/opendm-dm05-so101-left-arm-task3

## Resumen

OpenDM DM0.5 SO-101 left arm task3 es un ajuste fino completo del modelo vision-language-action DM0.5 de Dexmal sobre tres tareas de manipulacion robotica con un brazo SO-101 izquierdo. Lo publica el usuario twanghcmut y esta pensado como referencia reproducible de entrenamiento single-GPU: el autor documenta con detalle hiperparametros, curvas de perdida y evaluacion en bucle abierto, algo poco habitual en modelos de robotica de este tamano.

El modelo parte de Dexmal/DM05, un VLA de 5.160 millones de parametros con disposicion tipo pi-0.5: un VLM Gemma3-4B (con vision SigLIP a 448 px) acoplado a un experto de accion basado en flow matching que lee la cache KV del VLM. Predice fragmentos de 50 acciones (1,67 s a 30 fps) a partir de dos imagenes, una instruccion en lenguaje natural y el estado del robot codificado como tokens de texto.

Su relevancia es doble. Por un lado, demuestra que un ajuste fino completo de un VLA de 5B puede hacerse en una sola H100 80 GB en 33,5 horas, con trucos de memoria documentados. Por otro lado, ofrece una comparativa homogenea contra otros seis VLA (Cosmos3-Edge, TurboVLA, Long-WAM, GR00T N1.6/N1.7, OpenVLA-OFT, pi-0.5) sobre exactamente las mismas trayectorias, lo que permite situar el rendimiento relativo con una metrica comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: VLM Gemma3-4B (SigLIP 448 px) + experto de accion con flow matching |
| Parametros totales | 5.157.859.728 (5,16B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 640 tokens de prompt (model_max_length); prompts reales de 590-610 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (las instrucciones de las tareas estan en ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (model.safetensors, 20,6 GB, fp32) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema pi-0.5: un VLM Gemma3-4B procesa dos imagenes (camara `top` como "Head" y camara `wrist` como "Left wrist", redimensionadas a 448 px sin aumentacion) junto con la instruccion y el estado del robot escrito como tokens de texto. Un experto de accion separado, entrenado con flow matching, lee la cache KV del VLM y genera un chunk de 50 acciones mediante 10 pasos de Euler en inferencia. La representacion de accion son articulaciones relativas (accion menos estado actual) con gripper absoluto, normalizadas q01/q99 a [-1, 1] con recorte segun `norm_stats.json`. El estado y la accion son de 6 dimensiones: 5 articulaciones en grados mas gripper.

El ajuste fino es completo sobre Dexmal/DM05 con el framework OpenDM (commit 03f7991), usando los hiperparametros oficiales de `playground/dm05_sft_demo.py` pero en una sola GPU en lugar de FSDP sobre 8 GPUs. Se entrenan 4,49B de los 5,16B parametros (todo excepto el embedding de tokens del VLM). Precision `fp32_mixed` (pesos maestros fp32, autocast bf16), AdamW fusionado con lr 2,5e-5, betas 0,9/0,95, weight decay 1e-10, warm-up de 1.000 pasos, coseno hasta el 10%, grad clip 1,0 y sin EMA. Batch global 64 (micro-batch 4 x 16 acumulaciones), 12.000 pasos equivalentes a 768k muestras y unas 5,7 epocas sobre 159 episodios y 133.763 frames a 30 fps. El entrenamiento consumio 33,5 horas en una H100 80 GB con pico de 75,0 GiB. La perdida bajo de 0,182 en el paso 10 a 0,0042 en el paso 12.000. Los ajustes para single-GPU (desactivar la cache de pesos de autocast, reatar `lm_head` a `embed_tokens`, corregir la doble division de la perdida en transformers 5.3.0 + accelerate 1.14.0) no alteran las matematicas.

## Capacidades

- Generacion de acciones roboticas de 6 dimensiones (5 articulaciones mas gripper) condicionadas por dos vistas de camara, instruccion textual y estado actual.
- Prediccion de chunks de 50 acciones con 10 pasos de Euler, lo que da 1,67 s de trayectoria por llamada a 30 fps.
- Comprension de instrucciones en lenguaje natural para tareas de manipulacion (coger, colocar, apilar, abrir y cerrar cajones).
- Percepcion visual dual: vista cenital (`top`) y vista de muneca (`wrist`), ambas a 448 px.
- Razonamiento viso-linguistico heredado del VLM Gemma3-4B subyacente.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponible; las instrucciones de entrenamiento estan en ingles.
- Modo thinking: no disponible.

## Casos de uso

- Manipulacion robotica de pick-and-place con un SO-101: el modelo ejecuta la tarea "sacar el cubo rojo de la olla de acero y meterlo en el cubo hueco naranja" generando chunks de 50 acciones a partir de las dos camaras y la instruccion, adecuado porque fue entrenado especificamente sobre esa tarea.
- Automatizacion de apertura y cierre de cajones con recogida de objetos: la tarea 1 (abrir el cajon superior, coger el bloque cuadrado rojo, meterlo y cerrar) demuestra la capacidad de encadenar subtareas dentro de un mismo chunk de acciones.
- Apilamiento de objetos (stacking): la tarea 2 (abrir cajon, coger cubo rojo y apilarlo sobre el cubo azul) es un caso clasico de precision posicional que se beneficia de la representacion de articulaciones relativas.
- Base para ajuste fino en nuevos brazos SO-101: al ser un full fine-tune documentado con hiperparametros oficiales y scripts de entrenamiento single-GPU, sirve como punto de partida reproducible para quien quiera adaptar DM0.5 a otras tareas con presupuesto de una sola GPU.
- Referencia de evaluacion en bucle abierto: el script `eval_open_loop.py` y las metricas MAE/MSE publicadas permiten comparar nuevas variantes contra un baseline conocido sobre las mismas seis trayectorias (episodios 0, 25, 51, 80, 108, 133).
- Investigacion en VLA y flow matching: el modelo y su configuracion permiten estudiar el acoplamiento VLM-experto de accion, la representacion de estado como texto y el efecto del numero de epocas (comparando checkpoints de 4k, 8k y 12k pasos).
- Docencia y divulgacion: la model card detalla perdidas, tiempos, memoria y trucos de optimizacion, lo que lo hace util como ejemplo didactico de entrenamiento de un VLA de 5B en una sola GPU.

## Benchmarks y rendimiento

Evaluacion en bucle abierto, in-sample (las 159 trayectorias se usaron en entrenamiento, sin split de validacion). Se comparan las primeras 16 de las 50 acciones predichas contra las grabadas, con la politica llamada cada 16 pasos sobre los primeros 400 frames. MAE en unidades del dataset; % = MAE / 29,97.

| Checkpoint | MAE | % | MSE |
|---|---|---|---|
| Paso 4.000 | 1,497 | 5,00 | 6,97 |
| Paso 8.000 | 0,942 | 3,14 | 3,11 |
| Paso 12.000 (este checkpoint) | 0,683 | 2,28 | 1,89 |

Comparativa con otros VLA sobre las mismas trayectorias y horizonte:

| Modelo | MAE | MSE | Epocas sobre los datos |
|---|---|---|---|
| Cosmos3-Edge, 32.000 pasos | 0,536 | 2,20 | ~31 |
| DM0.5 full fine-tune (este) | 0,683 | 1,89 | ~6 |
| TurboVLA | 0,909 | no disponible | ~19 |
| Long-WAM | 1,183 | 3,18 | ~5 |
| GR00T N1.6 | 1,345 | 5,18 | ~6 |
| OpenVLA-OFT | 1,396 | no disponible | ~6 |
| GR00T N1.7 | 1,440 | 5,47 | ~6 |
| pi-0.5 | 1,459 | 5,08 | ~6 |

Por trayectoria en el paso 12.000 (MAE / MSE): episodio 0: 0,681 / 1,26; episodio 25: 0,779 / 2,28; episodio 51: 0,540 / 0,68; episodio 80: 0,671 / 1,72; episodio 108: 0,683 / 2,74; episodio 133: 0,742 / 2,64. Inferencia de aproximadamente 0,22 s por llamada en una H100.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 20,6 GB; en bf16 serian unos 10,3 GB, pero no se publican pesos en bf16 ni cuantizaciones.
- GPU recomendadas: H100 80 GB para entrenamiento (pico real de 75,0 GiB) e inferencia sin problemas; A100 80 GB como alternativa comoda.
- Cabe en GPU de consumo: no confirmado. Con pesos fp32 de 20,6 GB no cabe en GPUs de 16-24 GB; en bf16 (no publicado) quedaria cerca del limite de una RTX 4090 de 24 GB, pero el pico de activaciones durante la inferencia no esta documentado.
- Opciones de despliegue: la ruta oficial es el script de OpenDM (`eval_open_loop.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser un VLA con experto de accion probablemente requiera el stack propio del framework.
- Latencia y throughput: 0,22 s por llamada en H100 (un chunk de 50 acciones, es decir, 1,67 s de trayectoria), lo que da un factor de tiempo real de aproximadamente 7,6x sobre la duracion del chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (misma eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DM0.5 full fine-tune (este) | 5,16B | 640 tokens de prompt | 0,683 | gemma | Hugging Face |
| Cosmos3-Edge | no disponible | no disponible | 0,536 | no disponible | Hugging Face (twanghcmut) |
| GR00T N1.7 | no disponible | no disponible | 1,440 | no disponible | Hugging Face (twanghcmut) |
| pi-0.5 | no disponible | no disponible | 1,459 | no disponible | Hugging Face (twanghcmut) |
| OpenVLA-OFT | no disponible | no disponible | 1,396 | no disponible | Hugging Face (twanghcmut) |

La comparativa es homogenea en datos y metrica, pero conviene leerla con cautela: cada checkpoint fue puntuado con el script de su propio framework y el numero de epocas sobre los datos varia mucho (de ~5 a ~31), por lo que no aisla el efecto de la arquitectura.

## Limitaciones y advertencias

- Sobreajuste severo: las 159 trayectorias se usaron integras en entrenamiento, sin split de validacion. Las metricas MAE/MSE miden ajuste a los datos de entrenamiento, no generalizacion, y no equivalen a una tasa de exito.
- El checkpoint no se ha probado en el robot real; toda la evaluacion es en bucle abierto sobre acciones grabadas.
- Alcance muy estrecho: solo tres tareas concretas con un brazo SO-101 izquierdo, dos camaras fijas y seis dimensiones de estado/accion. No es un modelo de proposito general.
- Idiomas: las instrucciones de entrenamiento estan en ingles; no hay evidencia de funcionamiento con instrucciones en castellano.
- Licencia `gemma`: hereda las restricciones de la licencia Gemma, que incluyen obligaciones de uso aceptable y condiciones especificas para uso comercial; conviene revisarlas antes de desplegar en produccion.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede generar trayectorias fisicamente invalidas fuera de la distribucion de entrenamiento (posiciones de objeto, iluminacion o fondo distintos).
- Pesos en fp32 (20,6 GB) sin versiones bf16 ni cuantizadas publicadas, lo que complica el despliegue en hardware modesto.
- Dependencia del stack OpenDM (commit 03f7991) y de versiones concretas de transformers (5.3.0) y accelerate (1.14.0); cambios de version pueden alterar el comportamiento.
- Sin datos de sesgos, seguridad fisica ni evaluacion con usuarios humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/opendm-dm05-so101-left-arm-task3
- Modelo base: https://huggingface.co/Dexmal/DM05
- Framework OpenDM: https://github.com/dexmal/opendm
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint comparable Cosmos3-Edge: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
- Checkpoint comparable TurboVLA: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
- Checkpoint comparable Long-WAM: https://huggingface.co/twanghcmut/longwam-so101-left-arm-task3
- Checkpoint comparable GR00T N1.6: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Checkpoint comparable GR00T N1.7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint comparable OpenVLA-OFT: https://huggingface.co/twanghcmut/openvla-oft-so101-left-arm-task3
- Checkpoint comparable pi-0.5: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
