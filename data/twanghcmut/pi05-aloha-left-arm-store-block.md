# twanghcmut/pi05-aloha-left-arm-store-block

## Resumen

π0.5 sobre ALOHA (solo brazo izquierdo) es una política de robot entrenada por el usuario twanghcmut a partir del modelo base `physical-intelligence/pi05_base`. Se trata de un ajuste fino (fine-tuning) sobre una única tarea del entorno ALOHA, `store_block`, cuyo objetivo es introducir un bloque en un cajón. El modelo parte de la arquitectura π0.5 de Physical Intelligence, una familia de modelos visión-lenguaje-acción (VLA) orientados al control robótico de extremo a extremo.

Con 3.616.757.520 parámetros y un repositorio de 7,5 GB en formato safetensors, el modelo se distribuye bajo licencia Apache 2.0 y la librería openpi. Está entrenado exclusivamente sobre 49 episodios (14.692 fotogramas a 15 fps) y controla únicamente el brazo izquierdo del robot, mientras que el cliente debe mantener el brazo derecho en su pose de reposo.

Su relevancia es acotada: funciona como control de una sola tarea frente al modelo de tres tareas del mismo autor (`twanghcmut/pi05-aloha-left-arm-3task`), con el mismo pipeline y solo cambiando los datos de entrenamiento. No es un modelo de propósito general ni un modelo de lenguaje, sino un checkpoint de investigación para manipulación robótica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) π0.5, configurada como `Pi0Config(pi05=True)`; implementación en PyTorch (openpi) |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el prompt de tarea es una cadena fija en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) junto con `metadata.pt` y `assets/.../norm_stats.json` |

## Arquitectura y entrenamiento

El modelo es una política π0.5 estándar (sin las opciones de estilo π0.7 como RTC, aislamiento de conocimiento o memoria, que el autor indica expresamente que no se usan). Se entrenó en una copia de trabajo denominada `openpi-pi07` del fork `hungho77/openpi`, sobre la configuración `pi05_aloha_left_hand_store_block_left`, que es la configuración de tres tareas con las otras dos excluidas. El ajuste fino se realizó desde `pi05_base` durante 2.000 pasos con batch 128 (32 x 4 de acumulación), lo que equivale a unas 17 pasadas sobre el conjunto de datos, con tasa de aprendizaje 2,5e-5 con decaimiento coseno, 300 pasos de warmup y precisión bf16. Se empleó una única GPU H100 de 80 GB durante 4,5 horas. La pérdida descendió de 0,088 en el paso 0 a 0,0078 en el 500, 0,0044 en el 1.000 y 0,0034 en el 1.500.

Los datos de entrenamiento son 49 episodios de la tarea `store_block` (14.692 fotogramas a 15 fps). El estado y la acción tienen 7 dimensiones en radianes según la convención Interbotix: `left_waist`, `left_shoulder`, `left_elbow`, `left_forearm_roll`, `left_wrist_angle`, `left_wrist_rotate` y `left_gripper` (de 0,63 cerrado a 1,65 abierto). El estado se toma de las posiciones medidas de las articulaciones seguidoras izquierdas, no del último comando. Las cámaras son `high` (imagen base) y `wrist_left` (imagen de muñeca izquierda, 480x640 RGB); la ranura de muñeca derecha está vacía y enmascarada. Las acciones son 6 articulaciones como deltas respecto al estado actual y el gripper en valor absoluto; la política devuelve objetivos absolutos con el valor del gripper sin escalar. El horizonte de acción es de 16 objetivos espaciados 1/15 s (1,07 s), que deben interpolarse a la frecuencia de control (`smooth_step = control_hz / 15`). La normalización es por cuantiles, con estadísticas calculadas solo sobre estos 49 episodios.

## Capacidades

- Control robótico de manipulación de una sola tarea: colocar un bloque en el cajón (`store_block`) con el brazo izquierdo de ALOHA.
- Generación de trayectorias de acción de 16 pasos (horizonte de 1,07 s) a partir de imágenes y estado articular.
- Condicionamiento por prompt de texto fijo: `Place the block in the drawer.` (cadena exacta).
- Entrada multimodal: imagen base (`high`) e imagen de muñeca izquierda (`wrist_left`), más estado de 7 dimensiones.
- Salida de acciones absolutas con deltas articulares y gripper en valor absoluto.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento de texto general: es una política VLA, no un modelo conversacional.
- Capacidades multilingües: no disponible; el prompt de tarea está fijado en inglés.
- No se documenta modo de pensamiento (thinking mode), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en imitación robótica: servir como control de una sola tarea para comparar contra el modelo de tres tareas del mismo autor, aislando el efecto de los datos de entrenamiento.
- Reproducción de experimentos: el repositorio incluye `code/` y `eval/` con métricas y gráficas, lo que permite replicar el ajuste fino y la evaluación en bucle abierto.
- Evaluación de políticas VLA en bucle abierto: medir el error absoluto medio (MAE) de las acciones predichas frente a las demostraciones grabadas, con el modelo llamado cada 16 pasos.
- Despliegue en un banco de pruebas ALOHA con brazo izquierdo: ejecutar la tarea `store_block` manteniendo el brazo derecho en su pose de reposo.
- Estudio de la sensibilidad al estado del gripper: el pipeline conocido hace que el comando del gripper siga de cerca la entrada del estado del gripper, por lo que sirve para analizar ese acoplamiento en producción.
- Base para ajustes finos posteriores: al partir de `pi05_base` con licencia Apache 2.0, puede reutilizarse como punto de partida para otras tareas de un solo brazo con el mismo formato de datos.
- Docencia y divulgación: ejemplo compacto (49 episodios, 4,5 h en una H100) de un pipeline VLA completo, desde la normalización hasta la evaluación.

## Benchmarks y rendimiento

Evaluación en bucle abierto, en muestra (in-sample), sobre cuatro episodios de entrenamiento de esta tarea (índices fusionados 200, 212, 225, 237), episodios completos, con la política llamada cada 16 pasos desde los fotogramas y el estado grabados. MAE en radianes; "hold" repite la acción al inicio del chunk.

| Modelo | Las 7 dims | Brazo (6) | Gripper |
|---|---|---|---|
| Este modelo de una tarea | 0,0171 | 0,0146 | 0,0318 |
| Modelo de 3 tareas, mismos episodios | 0,0186 | 0,0162 | 0,0333 |
| Línea base "hold" | 0,0729 | 0,0712 | 0,0831 |

El autor advierte que la diferencia frente al modelo de tres tareas es pequeña y se midió sobre cuatro episodios de entrenamiento: estos números reflejan ajuste a las demostraciones, no generalización, y no son una tasa de éxito. No existe resultado en robot real para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,62 mil millones de parámetros en bf16 los pesos ocupan aproximadamente 7,2 GB, por lo que se necesita margen adicional para activaciones y procesamiento de imágenes.
- GPU de entrenamiento documentada: 1 x H100 de 80 GB durante 4,5 horas.
- GPU recomendadas: no se documentan; por tamaño de pesos, una GPU con 16 GB o más podría alojar el modelo en bf16, aunque no hay validación publicada.
- ¿Cabe en GPU de consumo? No confirmado; no se documentan pruebas en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: librería openpi (PyTorch); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA de este tipo.
- Latencia y throughput: no disponibles; el horizonte de acción es de 16 objetivos a 15 Hz (1,07 s) y el cliente debe interpolar a la frecuencia de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`pi05-aloha-left-arm-store-block`) | 3.616.757.520 | no disponible | 1 tarea ALOHA, brazo izquierdo | Apache 2.0 | Hugging Face, 0 descargas |
| `twanghcmut/pi05-aloha-left-arm-3task` | no disponible | no disponible | 3 tareas ALOHA, brazo izquierdo | Apache 2.0 (según el autor) | Hugging Face |
| `physical-intelligence/pi05_base` | no disponible | no disponible | modelo base VLA π0.5 | no disponible en la información | Hugging Face |

La comparación de rendimiento entre este modelo y el de tres tareas figura en la sección de benchmarks (MAE de 0,0171 frente a 0,0186 en las 7 dimensiones). No se dispone de datos de benchmarks del modelo base ni de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con 49 episodios de un único entorno y una única tarea, el modelo está fuertemente sesgado hacia esa distribución.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero la política puede generar acciones no válidas fuera de la distribución de demostraciones.
- Limitaciones de contexto e idioma: no disponible la longitud de contexto; el prompt es una cadena fija en inglés y no hay soporte multilingüe documentado.
- Solo controla el brazo izquierdo: el cliente debe mantener el brazo derecho en su pose de reposo.
- El comando del gripper sigue de cerca la entrada del estado del gripper; hay que alimentar el estado en la unidad grabada y arrancar con el gripper como en las demostraciones.
- La normalización se calculó solo sobre estos 49 episodios y difiere de la del modelo de tres tareas; no deben mezclarse estadísticas.
- Los resultados de evaluación son en bucle abierto y en muestra, sobre cuatro episodios de entrenamiento; no son una tasa de éxito ni evidencia de generalización.
- No existe resultado en robot real para este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/pi05-aloha-left-arm-store-block
- Modelo de tres tareas del mismo autor: https://huggingface.co/twanghcmut/pi05-aloha-left-arm-3task
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Fork utilizado: https://github.com/hungho77/openpi
- Librería openpi: no disponible enlace directo en la información proporcionada
