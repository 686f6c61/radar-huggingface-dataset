# twanghcmut/longwam-so101-left-arm-task3

## Resumen
Long-WAM fine-tuned on SO-101 left arm, 3 tasks es un checkpoint de robótica publicado por el usuario twanghcmut que adapta el modelo world-action Long-WAM (de NVlabs, sobre LongLive) a un brazo robótico SO-101. El modelo parte de Efficient-Large-Model/LongLive2.0-Robot-S y se ha afinado sobre un merge local de tres datasets de episodios de manipulación con el brazo izquierdo del SO-101, con 159 episodios y 133.763 fotogramas a 30 fps.

La arquitectura es un world-action model: un DiT de vídeo Wan2.2-TI2V-5B (inicializado desde LongLive2.0-Robot-S) y un ActionDiT de 30 capas que comparten atención, con unos 6B parámetros en total. A partir de 48 fotogramas de historial (muestreo cada 4 fotogramas, cámaras top y wrist en paralelo a 224x448), la instrucción codificada con T5 y el estado actual, el modelo predice latentes de vídeo futuro y un chunk de 32 acciones.

Su relevancia es acotada: es un checkpoint de investigación para tres tareas concretas de un brazo SO-101, entrenado con la receta LIBERO IDM del repositorio y evaluado únicamente en bucle abierto sobre trayectorias de entrenamiento. No se ha probado en el robot real y no constituye un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model: DiT de vídeo Wan2.2-TI2V-5B + ActionDiT de 30 capas con atención compartida |
| Parametros totales | ~6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 fotogramas de historial (1,6 s a 30 fps); chunk de acción de 32 pasos (1,07 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en las tareas documentadas) |
| Licencia | other (longlive-robot-s-upstream-terms) |
| Formato de pesos | checkpoint PyTorch (`step_005230.pt`) y `config.yaml` |

## Arquitectura y entrenamiento
El modelo combina un DiT de vídeo Wan2.2-TI2V-5B, inicializado desde LongLive2.0-Robot-S, con un ActionDiT de 30 capas cuyo backbone se construye a partir de tensores de Robot-S mediante la herramienta del repositorio; las capas de entrada y salida de 6 dimensiones se inicializan aleatoriamente. Ambos comparten atención, y el conjunto ronda los 6B parámetros. La entrada son 48 fotogramas de historial (uno de cada cuatro, cámaras top y wrist lado a lado a 224x448), la instrucción codificada con T5 y el estado actual; la salida son latentes de vídeo futuro y un chunk de 32 acciones. Se emplea la receta LIBERO IDM: primero se desruidan 2 fotogramas latentes futuros y después las acciones.

El entrenamiento usó la receta oficial LIBERO IDM con batch global 128 (8 x 16 de acumulación), lr 1e-4 coseno con 5% de warmup, AdamW betas 0.9/0.95, weight decay 0.01, bf16 y grad clip 1.0. Se ejecutaron 5 épocas (5.230 pasos, unos 670k muestras) frente a las 10 épocas de la receta oficial, en una H100 de 80 GB (pico de 75,6 GB) durante 37,8 h a 25,9 s/paso. La pérdida de acción bajó de 0,153 (paso 100) a 0,0012 (paso 5.230); la de vídeo pasó de 0,30 a un rango ruidoso de 0,04-0,25. Los datos son una copia LeRobot v2.1 con ambas cámaras a 224x224 H.264 (redimensionado simple) y acciones como objetivos articulares absolutos más gripper, sin delta, con normalización min/max según `dataset_stats.json`.

## Capacidades
- Predicción de acciones robóticas: genera chunks de 32 pasos de acción (5 articulaciones en grados más gripper) para el brazo izquierdo de un SO-101.
- Predicción de vídeo futuro: genera latentes de vídeo de los fotogramas siguientes como parte del proceso world-action.
- Condicionamiento por instrucción en lenguaje natural mediante codificador T5.
- Fusión multimodal de dos cámaras (top y wrist) con el estado del robot.
- Ejecución de tres tareas concretas de manipulación (ver tabla de tareas en la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, visión general ni audio.

## Casos de uso
- Investigación en world-action models: sirve como referencia reproducible para estudiar cómo un DiT de vídeo compartido con un ActionDiT predice acciones y vídeo futuro en manipulación con un solo brazo.
- Benchmark de políticas robóticas en SO-101: permite comparar, con el mismo conjunto de trayectorias y horizonte, frente a TurboVLA, GR00T N1.6/N1.7, π0.5, OpenVLA-OFT o Cosmos3-Edge, usando el script de evaluación en bucle abierto incluido.
- Recogida de datos y formato LeRobot: el conversor `so101_task3_to_longwam.py` y los YAML de configuración sirven de plantilla para adaptar nuevos datasets de SO-101 al pipeline Long-WAM.
- Prototipado de tareas pick-and-place: las tres tareas (sacar un cubo de un recipiente, abrir un cajón y apilar cubos) son escenarios típicos para validar pipelines de imitación antes de desplegar en hardware.
- Estudio de recetas de entrenamiento: los registros de pérdida y la comparación entre el paso 3.000 y el final permiten analizar el efecto del número de épocas y del currículo de desruido vídeo-acción.
- Evaluación offline de políticas: el script de evaluación en bucle abierto con MAE/MSE sobre trayectorias grabadas es útil para iterar sin acceso al robot físico.

## Benchmarks y rendimiento

Evaluación en bucle abierto, in-sample, sobre 6 trayectorias de entrenamiento (2 por tarea), primeros 400 fotogramas, política invocada cada 16 pasos, primeros 16 de los 32 acciones predichas comparadas con las grabadas, 20 pasos de desruido. MAE en unidades del dataset; % = MAE / 29,97.

| Trayectoria | Tarea | MAE | MSE | MAE en paso 3.000 |
|---|---|---|---|---|
| 0 | 0 | 1,128 | 3,12 | 1,508 |
| 25 | 0 | 1,294 | 3,34 | 1,660 |
| 51 | 1 | 1,204 | 2,69 | 1,866 |
| 80 | 1 | 1,298 | 4,10 | 1,677 |
| 108 | 2 | 1,041 | 2,48 | 1,535 |
| 133 | 2 | 1,133 | 3,34 | 1,464 |
| **Media** | | **1,183 (3,95%)** | **3,18** | 1,618 (5,40%), MSE 5,69 |

Comparación con otros checkpoints para las mismas tareas, trayectorias y horizonte (cada uno puntuado con el script de su framework; Long-WAM ve además 1,6 s de historial de fotogramas):

| Modelo | MAE | Checkpoint |
|---|---|---|
| TurboVLA | 0,909 | twanghcmut/turbovla-so101-left-arm-task3 |
| **Long-WAM (este)** | **1,183** | este repositorio |
| GR00T N1.6 | 1,345 | twanghcmut/gr00t-n1d6-so101-left-arm-task3 |
| π0.7-style π0.5 (RTC) | 1,366 | twanghcmut/openpi-pi07-so101-left-arm-task3 |
| OpenVLA-OFT | 1,396 | twanghcmut/openvla-oft-so101-left-arm-task3 |
| GR00T N1.7 | 1,440 | twanghcmut/gr00t-n1d7-so101-left-arm-task3 |
| π0.5 | 1,459 | twanghcmut/pi05-so101-left-arm-task3 |
| Cosmos3-Edge (6.000 pasos) | 1,911 | twanghcmut/cosmos3-edge-so101-left-arm-task3 |

Todas las 159 episodios se usaron para entrenamiento, sin partición de validación: estas cifras miden ajuste sobre datos de entrenamiento, no generalización, y no son una tasa de éxito. La inferencia tarda aproximadamente 1,1 s por chunk de 32 pasos en una H100.

## Requisitos de hardware
- Entrenamiento: 1 x H100 de 80 GB con pico de 75,6 GB, 37,8 h a 25,9 s/paso para 5.230 pasos. No se documenta entrenamiento en GPU de consumo.
- Inferencia: no se especifica VRAM mínima; el repo ocupa 12,0 GB. Con ~6B parámetros en bf16, la estimación orientativa ronda los 12-14 GB de pesos más memoria de activaciones para el DiT de vídeo y el ActionDiT.
- GPU recomendadas: H100 para entrenamiento y para la latencia reportada (1,1 s por chunk). No se documenta comportamiento en A100, RTX 4090 ni otras GPU.
- GPU de consumo: no confirmado; el tamaño (~6B) sugiere que podría caber en GPUs de 24 GB con cuantización, pero no hay datos publicados.
- Despliegue: el flujo previsto es el repositorio Long-WAM (commit 7c662b8), con los scripts `tools/eval_so101_task3_open_loop.py` y `queue_longwam_task3.sh`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~1,1 s por chunk de 32 acciones en H100; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada / horizonte | MAE (mismas tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Long-WAM (este) | ~6B | 48 fotogramas de historial + estado, chunk de 32 | 1,183 | other (longlive-robot-s-upstream-terms) | Hugging Face |
| TurboVLA | no disponible | no disponible | 0,909 | no disponible | Hugging Face |
| GR00T N1.6 | no disponible | no disponible | 1,345 | no disponible | Hugging Face |
| π0.5 | no disponible | no disponible | 1,459 | no disponible | Hugging Face |
| OpenVLA-OFT | no disponible | no disponible | 1,396 | no disponible | Hugging Face |

No se dispone de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada; la comparación se limita al MAE reportado por el autor en las mismas trayectorias.

## Limitaciones y advertencias
- Evaluación in-sample: las 159 episodios se usaron en entrenamiento, sin conjunto de validación; el MAE mide ajuste, no generalización, y no es una tasa de éxito.
- No se ha ejecutado en el robot real; no hay evidencia de comportamiento físico ni de robustez ante variaciones de iluminación, posición o fricción.
- Solo cubre tres tareas concretas de un brazo SO-101 izquierdo; no es un modelo de propósito general ni admite instrucciones arbitrarias fuera de su distribución.
- El entrenamiento se detuvo a 5 épocas frente a las 10 de la receta oficial; la pérdida seguía bajando entre el paso 3.000 y el final, por lo que un entrenamiento más largo podría mejorar los resultados.
- La pérdida de vídeo es ruidosa (0,04-0,25), lo que puede afectar a la calidad de los latentes futuros y, en cascada, a las acciones.
- Licencia `other` con términos upstream de LongLive2.0-Robot-S: es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es la predicción de acciones incorrectas fuera de las trayectorias vistas.
- Idiomas soportados no disponibles; las instrucciones documentadas están en inglés.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/twanghcmut/longwam-so101-left-arm-task3
- Modelo base: https://huggingface.co/Efficient-Large-Model/LongLive2.0-Robot-S
- Repositorio Long-WAM (NVlabs LongLive): https://github.com/NVlabs/LongLive/tree/main/Long-WAM
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint TurboVLA comparable: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
- Checkpoint GR00T N1.6 comparable: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Checkpoint π0.7-style π0.5 (RTC) comparable: https://huggingface.co/twanghcmut/openpi-pi07-so101-left-arm-task3
- Checkpoint OpenVLA-OFT comparable: https://huggingface.co/twanghcmut/openvla-oft-so101-left-arm-task3
- Checkpoint GR00T N1.7 comparable: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint π0.5 comparable: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint Cosmos3-Edge comparable: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
