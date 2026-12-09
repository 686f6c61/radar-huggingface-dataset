# twanghcmut/turbovla-so101-left-arm-task3

## Resumen

TurboVLA SO-101 left arm, 3 tasks es un checkpoint de vision-language-action (VLA) ajustado por el usuario twanghcmut sobre el modelo base H-EmbodVis/TurboVLA. Está especializado en el brazo izquierdo de un robot SO-101 y resuelve tres tareas de manipulación (sacar un cubo rojo de una olla y meterlo en un cubo hueco naranja, abrir un cajón y colocar un bloque cuadrado rojo, y apilar un cubo rojo sobre uno azul). El modelo usa la instrucción en lenguaje natural para seleccionar la tarea, de modo que un único checkpoint cubre las tres.

El entrenamiento se hizo con el repositorio oficial de TurboVLA sobre una mezcla local de tres datasets (159 episodios, 133.763 fotogramas a 30 fps). La arquitectura combina un backbone visual DINOv3 ViT-B entrenado, un codificador de texto BERT base congelado y una pila de fusión inicializada desde GroundingDINO, con un horizonte de acción de 16 pasos y 6 dimensiones de estado/acción (cinco articulaciones más pinza).

Es relevante porque ofrece una receta reproducible y un checkpoint ligero (0,9 GB) para políticas VLA en hardware de bajo coste como el SO-101, con métricas de error en bucle abierto que superan a alternativas como GR00T N1.6/N1.7, π0.5, MolmoAct2 y Evo-1 en el mismo conjunto de trayectorias. No obstante, el propio autor advierte que no hay partición de validación y que el checkpoint no se ha probado en el robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action: DINOv3 ViT-B (visual, entrenado) + BERT base (texto, congelado) + pila de fusión inicializada desde GroundingDINO |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 16 pasos, ~0,53 s a 30 fps) |
| Tipos de cuantización | no disponible (se sirve como TensorRT en VLA-RT) |
| Idiomas soportados | no disponible (instrucciones en inglés en las tareas documentadas) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt: `checkpoints/steps_20000_ema_pytorch_model.pt`) |

## Arquitectura y entrenamiento

El modelo es un VLA multimodal que procesa dos cámaras (`top` a 360x640 y `wrist` a 480x640, ambas redimensionadas a 224x224) y una instrucción de texto para predecir acciones de 6 dimensiones: `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll` y `gripper`. La normalización es `min_max` sobre las seis dimensiones, incluida la pinza como apertura continua, y las predicciones se devuelven normalizadas; es obligatorio desnormalizarlas con `dataset_statistics.json` antes de enviarlas al robot. La atención usa `sdpa` y las pesos publicados son los de EMA (0,999).

El ajuste se realizó sobre 159 episodios y 133.763 fotogramas a 30 fps, con 20.000 pasos y batch de 128 (2,56 millones de muestras, unas 19 épocas) en una sola H100 con DeepSpeed ZeRO-2, learning rate 5e-5 con 1.000 pasos de warmup y esquema `warmup_constant_with_factor`. El entrenamiento duró 4 h 59 min (unas 1,1 iteraciones/s, con el data loader limitado por CPU en 8 núcleos). La pérdida de acción bajó de 0,36 en el paso 50 a 0,10 en el 300 y aproximadamente 0,013 al final. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales y estado propioceptivo.
- Ejecución de tres tareas diferenciadas mediante instrucción en lenguaje natural: manipulación de cubos, apertura/cierre de cajones y apilamiento.
- Control de un brazo SO-101 con pinza de apertura continua (6 dimensiones de acción).
- Predicción de secuencias de acción con horizonte de 16 pasos.
- Fusión visión-lenguaje para grounding de objetos (inicialización desde GroundingDINO).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, matemáticas, código ni audio.
- Capacidades multilingües: no disponibles; las instrucciones documentadas están en inglés.

## Casos de uso

- Manipulación de pick-and-place en laboratorio: el modelo toma un cubo rojo de una olla y lo deposita en un cubo hueco naranja, útil para prototipos de investigación en robótica de manipulación con el SO-101.
- Automatización de tareas de cajón: abrir el cajón superior, extraer un bloque cuadrado rojo, colocarlo dentro y cerrar el cajón, aplicable a demostraciones de manipulación articulada.
- Apilamiento de objetos: abrir un cajón, coger un cubo rojo y apilarlo sobre uno azul, como base para tareas de ensamblaje sencillo.
- Investigación en imitación learning: servir de checkpoint de referencia para comparar recetas de entrenamiento VLA sobre el mismo conjunto de datos y reproducir los resultados publicados.
- Evaluación en bucle abierto: usar `eval_so101_open_loop.py` para medir el MAE de las predicciones frente a las acciones grabadas antes de desplegar en hardware.
- Despliegue embebido con VLA-RT: servir el modelo como motores TensorRT (32 ms por llamada en AGX Orin) para inferencia en tiempo real en robots con recursos limitados.
- Benchmarking de políticas VLA: comparar TurboVLA con GR00T, π0.5, MolmoAct2, Evo-1 o X-VLA sobre las mismas trayectorias y el mismo protocolo de evaluación.

## Benchmarks y rendimiento

Evaluación en bucle abierto, in-sample, sobre seis trayectorias (dos por tarea; episodios 0, 25, 51, 80, 108 y 133), hasta 400 pasos, política invocada cada 16 pasos, comparando los primeros 16 pasos predichos con las acciones registradas. MAE en unidades del dataset; % = MAE / 29,97.

| Trayectoria | Tarea | MAE (EMA) |
|---|---|---|
| 0 | 0 | 0,702 |
| 25 | 0 | 0,764 |
| 51 | 1 | 0,722 |
| 80 | 1 | 0,629 |
| 108 | 2 | 1,312 |
| 133 | 2 | 1,326 |
| **Media** | | **0,909 (3,03 %)** |

Los pesos sin EMA en el mismo paso dan 1,163 (3,88 %). Comparativa con otros checkpoints sobre las mismas trayectorias, cada uno puntuado con el script de su propio framework:

| Modelo | MAE | Checkpoint |
|---|---|---|
| **TurboVLA (este)** | **0,909** | — |
| X-VLA | 0,997 (proprio = acción previa, no comparable) | `twanghcmut/xvla-so101-left-arm-task3` |
| GR00T N1.6 | 1,345 | `twanghcmut/gr00t-n1d6-so101-left-arm-task3` |
| π0.7-style π0.5 (RTC) | 1,366 | `twanghcmut/openpi-pi07-so101-left-arm-task3` |
| GR00T N1.7 | 1,440 | `twanghcmut/gr00t-n1d7-so101-left-arm-task3` |
| π0.5 | 1,459 | `twanghcmut/pi05-so101-left-arm-task3` |
| MolmoAct2 | 1,877 | `twanghcmut/molmoact2-so101-left-arm-task3` |
| Evo-1 | 2,040 | `twanghcmut/evo1-so101-left-arm-task3` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,9 GB, lo que sugiere un modelo pequeño, pero no se confirma el tamaño en parámetros.
- GPU de entrenamiento documentada: una NVIDIA H100 con DeepSpeed ZeRO-2 (20.000 pasos, batch 128).
- GPU recomendadas para inferencia: no disponibles; el despliegue documentado usa TensorRT en AGX Orin (32 ms por llamada).
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del repo es plausible, pero no hay datos oficiales.
- Opciones de despliegue: VLA-RT (motores TensorRT), scripts de evaluación del propio repo (`eval_so101_open_loop.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32 ms por llamada en AGX Orin con TensorRT; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | MAE (mismas trayectorias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurboVLA (este) | no disponible | horizonte 16 | 0,909 | apache-2.0 | Hugging Face |
| GR00T N1.6 | no disponible | no disponible | 1,345 | no disponible | Hugging Face (`twanghcmut/gr00t-n1d6-so101-left-arm-task3`) |
| π0.5 | no disponible | no disponible | 1,459 | no disponible | Hugging Face (`twanghcmut/pi05-so101-left-arm-task3`) |
| MolmoAct2 | no disponible | no disponible | 1,877 | no disponible | Hugging Face (`twanghcmut/molmoact2-so101-left-arm-task3`) |

Los MAE no son estrictamente comparables entre frameworks porque cada uno se puntuó con su propio script; el propio autor señala que X-VLA usa la acción previa como propiocepción y no es comparable.

## Limitaciones y advertencias

- No hay partición de validación: los 159 episodios se usaron para entrenamiento, por lo que las métricas miden ajuste, no generalización, y no son una tasa de éxito.
- Un checkpoint hermano de SmolVLA con una cifra de bucle abierto comparable en el conjunto de 11 tareas obtuvo un 0 % en el robot real; este checkpoint no se ha ejecutado en el robot real.
- Las predicciones se devuelven normalizadas; es imprescindible desnormalizarlas con `dataset_statistics.json` antes de enviar acciones al robot.
- El parámetro `CONTINUOUS_MASK` de `eval_so101_open_loop.py` debe coincidir con el esquema de normalización usado.
- El modelo está especializado en tres tareas concretas del brazo izquierdo del SO-101; no se documenta generalización a otras tareas, objetos o robots.
- Idiomas soportados no disponibles; las instrucciones documentadas están en inglés.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es la discrepancia entre el rendimiento en bucle abierto y el comportamiento real.
- Licencia apache-2.0, que permite uso comercial, pero el autor no garantiza el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
- Modelo base: https://huggingface.co/H-EmbodVis/TurboVLA
- Repositorio TurboVLA: https://github.com/H-EmbodVis/TurboVLA
- Checkpoint multitarea de 11 tareas: https://huggingface.co/twanghcmut/TurboVLA-SO101-LeftArm-Multitask
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint GR00T N1.6: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Checkpoint GR00T N1.7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint π0.5: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint π0.7-style π0.5 (RTC): https://huggingface.co/twanghcmut/openpi-pi07-so101-left-arm-task3
- Checkpoint MolmoAct2: https://huggingface.co/twanghcmut/molmoact2-so101-left-arm-task3
- Checkpoint Evo-1: https://huggingface.co/twanghcmut/evo1-so101-left-arm-task3
- Checkpoint X-VLA: https://huggingface.co/twanghcmut/xvla-so101-left-arm-task3
- VLA-RT (despliegue TensorRT): https://github.com/VLAOpt/VLA-RT
