# twanghcmut/pi05-so101-left-arm-task3

## Resumen

π₀.₅ SO101 Left Arm (3 tareas) es un checkpoint de política visomotora (VLA, vision-language-action) obtenido al afinar el modelo base `physical-intelligence/pi05_base` sobre tres conjuntos de datos de manipulación robótica con el brazo izquierdo SO101. Lo publica el usuario `twanghcmut` y se distribuye en formato abierto bajo licencia Apache 2.0. El modelo recibe dos imágenes de cámara (vista cenital y vista de muñeca), el estado articular de 6 dimensiones y un prompt textual, y devuelve un horizonte de 50 acciones articulares absolutas.

El interés práctico reside en que un único checkpoint cubre tres tareas distintas —sacar un cubo rojo de una olla y meterlo en un cubo hueco naranja, abrir un cajón y colocar un bloque cuadrado rojo, y abrir un cajón y apilar un cubo rojo sobre uno azul— seleccionables mediante el prompt de lenguaje. Se entrenó con el recetario por defecto del entrenador PyTorch de openpi durante 6.000 pasos sobre 159 episodios y 133.763 fotogramas, con una pérdida final de 0,0021.

El modelo pesa 3.616.757.520 parámetros (7,0 GB en `model.safetensors`, 7,5 GB de repositorio) y no es un modelo de lenguaje general: no genera texto ni código, sino comandos motores para un robot concreto. Su relevancia radica en servir como ejemplo reproducible de ajuste fino multitarea de π₀.₅ sobre hardware de bajo coste (SO101) y de cómo empaquetar un checkpoint openpi con sus transformaciones de entrada y salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) π₀.₅ de Physical Intelligence; detalles internos de capas no disponibles |
| Parámetros totales | 3.616.757.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos; ventana de observación no especificada) |
| Tipos de cuantización | no disponible (pesos entrenados en bfloat16; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (los prompts de tarea están en inglés y no se ha entrenado con paráfrasis) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 7,0 GB) + `metadata.pt` de openpi |
| Modelo base | physical-intelligence/pi05_base |
| Dimensión de estado/acción | 6 (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper) |
| Cámaras de entrada | `top` 360×640 → `base_0_rgb`; `wrist` 480×640 → `left_wrist_0_rgb`; `right_wrist_0_rgb` con relleno y máscara |
| Frecuencia de control | 30 fps |
| Biblioteca | lerobot / openpi |

## Arquitectura y entrenamiento

El checkpoint parte de `gs://openpi-assets/checkpoints/pi05_base` convertido a PyTorch y se ajusta con el entrenador PyTorch de openpi usando su receta por defecto para π₀.₅. La arquitectura subyacente es la de un modelo visomotora π₀.₅, que combina codificación visual de dos cámaras, estado propioceptivo y condicionamiento por lenguaje para predecir secuencias de acciones; la model card no detalla el número de capas, la disposición de atención ni el mecanismo exacto de fusión multimodal.

El entrenamiento se realizó durante 6.000 pasos con tamaño de lote 128 (768.000 muestras, equivalentes a 5,7 épocas sobre los 133.763 fotogramas), programación de tasa de aprendizaje coseno con calentamiento de 1.000 pasos hasta un pico de 2,5e-5 y decaimiento hasta 2,5e-6 en el paso 6.000, optimizador AdamW por defecto de openpi (β1 0,9, β2 0,95, weight decay 1e-10, recorte de gradiente 1,0) y precisión bfloat16. No se aplicó EMA porque el entrenador PyTorch de openpi no lo soporta. Se empleó una única H100 de 80 GB con un pico de 70,7 GB asignados, 13,7 horas a 8,2 s por paso, y la pérdida final promediada entre los pasos 5.600 y 5.999 fue de 0,0021.

Los datos provienen de tres conjuntos LeRobot v3.0 convertidos a v2.1 y fusionados con `convert_merge_task3.py`: 51 episodios para la tarea 0, 57 para la tarea 1 y 51 para la tarea 2. Los vídeos se recortaron con `ffmpeg -c copy` sin recodificar, y la observación `observation.images.top_depth` no se utiliza. La representación de acción usa los 5 joints del brazo como deltas respecto al primer estado del fragmento y el gripper en valor absoluto; la transformación de salida de la política reconvierte los deltas, de modo que `infer()` devuelve objetivos articulares absolutos. Este es el mismo presupuesto de muestras y receta que el checkpoint multitarea de 11 tareas `twanghcmut/pi05-so101-left-arm-multitask`.

## Capacidades

- Generación de acciones motoras para un brazo SO101 izquierdo de 5 articulaciones más gripper, a 30 fps.
- Política multitarea: un solo checkpoint resuelve tres tareas, seleccionadas por el prompt de lenguaje.
- Condicionamiento multimodal: dos imágenes RGB (cenital y de muñeca) más el estado articular de 6 dimensiones.
- Predicción de horizonte de acción de 50 pasos por inferencia, con salida de objetivos articulares absolutos.
- Ejecución de secuencias de manipulación de varios pasos: abrir cajón, coger objeto, colocarlo y cerrar cajón.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni generación de texto.
- Capacidades multilingües: no disponibles; solo se ha entrenado con las tres instrucciones exactas en inglés.
- No incluye visión de profundidad activa (`top_depth` se descarta) ni otras modalidades como audio.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo permite que un brazo SO101 recoja un cubo rojo de una olla y lo deposite en un cubo hueco naranja usando las dos cámaras como única entrada perceptiva, lo que simplifica la integración al no requerir estimación de pose externa.
- Manipulación de cajones en entornos domésticos de investigación: la tarea 1 combina abrir el cajón superior, coger un bloque cuadrado rojo, introducirlo y cerrar el cajón, un flujo de varios pasos que el modelo ejecuta con un único prompt y un horizonte de 50 acciones.
- Apilado de objetos para evaluación de precisión: la tarea 2 abre el cajón, coge el cubo rojo y lo apila sobre el azul, útil como banco de pruebas de control fino con el gripper en modo absoluto.
- Base para ajuste fino con nuevos datos propios: al estar bajo Apache 2.0 y seguir el formato openpi, se puede partir de este checkpoint para entrenar tareas adicionales del mismo brazo reutilizando la configuración `LeRobotSO101DataConfig` y las estadísticas de normalización incluidas.
- Servicio de política en red: `scripts/serve_policy.py` permite exponer el checkpoint como servidor y conectar un bucle de control remoto que envíe observaciones y reciba las 50 acciones, adecuado para prototipos de teleoperación asistida.
- Evaluación reproducible de recetas VLA: el repositorio incluye el script de conversión de datasets, el fragmento de configuración de entrenamiento y el archivo de transformaciones `so101_policy.py`, lo que permite replicar el ajuste fino y comparar recetas sobre el mismo conjunto de 159 episodios.
- Docencia e investigación en robótica de bajo coste: un solo H100 durante menos de 14 horas basta para reproducir el ajuste, lo que lo hace viable en grupos con recursos limitados que quieran estudiar políticas visomotoras multitarea.

## Benchmarks y rendimiento

La model card solo publica una evaluación en bucle abierto con dos trayectorias por tarea, recorridas en pasos de 16 fotogramas hasta 400 fotogramas, comparando los 16 primeros pasos predichos de cada fragmento con las acciones de referencia. Los errores están en las unidades de acción del propio conjunto de datos.

| Trayectoria | Tarea | MAE (h=16) |
|---|---|---|
| 0 | 0: cubo rojo, olla → cubo hueco | 1,286 |
| 25 | 0: cubo rojo, olla → cubo hueco | 1,690 |
| 51 | 1: cajón + bloque rojo | 1,239 |
| 80 | 1: cajón + bloque rojo | 1,704 |
| 108 | 2: cajón, apilar rojo sobre azul | 1,345 |
| 133 | 2: cajón, apilar rojo sobre azul | 1,488 |
| | **Promedio** | **1,459** (MSE 5,08) |

Dividido por la desviación estándar absoluta de las acciones (29,97, media entre dimensiones), el error medio representa el 4,87 % de la escala de acción en horizonte 16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de la misma categoría.

## Requisitos de hardware

- Inferencia: no se documenta VRAM específica para inferencia. Los pesos en bfloat16 ocupan 7,0 GB, por lo que se necesita al menos ese espacio más las activaciones y los búferes de las dos cámaras; una GPU con 16 GB o más es un punto de partida razonable, aunque no está confirmado en la model card.
- Entrenamiento: se realizó con 1× H100 80 GB y un pico de 70,7 GB asignados, 13,7 horas a 8,2 s por paso. No se reportan requisitos para otras GPU.
- GPU consumer: no hay datos publicados sobre ejecución en RTX 4090, 3090 u otras tarjetas consumer. Dado el tamaño de pesos, cabría en tarjetas de 24 GB en bfloat16, pero no está verificado.
- Despliegue: el checkpoint se carga mediante el sistema de configuración de openpi, no con `from_pretrained`. Se ofrece `scripts/serve_policy.py` para servirlo y `policy_config.create_trained_policy` para uso en proceso. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (8,2 s por paso con lote 128 en H100).
- Dependencias obligatorias: `assets/hungho77/so101-left-arm-task3/norm_stats.json` (estadísticas de normalización), `so101_policy.py` copiado en `src/openpi/policies/` y el fragmento `train_config_snippet.py` añadido a `src/openpi/training/config.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twanghcmut/pi05-so101-left-arm-task3 | 3.616.757.520 | Horizonte de acción 50; contexto no disponible | MAE medio 1,459 en bucle abierto (sin split de validación) | Apache 2.0 | Hugging Face, formato openpi |
| twanghcmut/pi05-so101-left-arm-multitask | no disponible | no disponible | no disponible | no disponible | Hugging Face (11 tareas, misma receta y presupuesto de muestras) |
| physical-intelligence/pi05_base | no disponible | no disponible | no disponible | no disponible | Checkpoint base de openpi en `gs://openpi-assets/checkpoints/pi05_base` |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible. La única relación documentada es que el checkpoint multitarea de 11 tareas usa la misma receta y el mismo presupuesto de muestras (6.000 pasos, lote 128) que este de 3 tareas.

## Limitaciones y advertencias

- Sin split de validación: los 159 episodios se usaron íntegramente para entrenamiento, por lo que las métricas de bucle abierto no miden generalización a trayectorias no vistas.
- Evaluación limitada: solo se reportan dos trayectorias por tarea en bucle abierto; no hay evaluación en bucle cerrado sobre el robot real ni tasas de éxito.
- Prompts frágiles: el modelo no se ha entrenado con paráfrasis y exige el texto exacto de cada instrucción, incluida la puntuación final. Cualquier variación puede degradar el comportamiento.
- Idioma: las instrucciones están en inglés y no se documenta soporte de otros idiomas.
- Uso restringido a un robot concreto: la salida son 6 dimensiones articulares para el brazo SO101 izquierdo a 30 fps; no es transferible sin reentrenamiento a otra cinemática o a otro brazo.
- Dependencia de ficheros auxiliares: sin `norm_stats.json`, `so101_policy.py` y el fragmento de configuración, el checkpoint no se carga correctamente; no funciona con `from_pretrained`.
- La observación de profundidad `top_depth` se descarta, de modo que el modelo no aprovecha información de profundidad aunque esté presente en los datos.
- No se ha publicado información sobre sesgos, tasas de alucinación en el sentido habitual (no genera texto) ni comportamiento ante condiciones de iluminación u oclusión distintas de las de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `physical-intelligence/pi05_base` puede tener condiciones propias que conviene revisar antes de desplegar en producción.
- No se documentan variantes cuantizadas ni requisitos de VRAM para inferencia, lo que dificulta planificar despliegues en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Checkpoint multitarea de 11 tareas: https://huggingface.co/twanghcmut/pi05-so101-left-arm-multitask
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
