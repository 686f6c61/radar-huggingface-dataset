# SFAgen/openarm_zipper_lerobot_real_v01_smolvla_b16

## Resumen

`SFAgen/openarm_zipper_lerobot_real_v01_smolvla_b16` es una política de vision-language-action (VLA) compacta obtenida por fine-tuning de `lerobot/smolvla_base`, entrenada con LeRobot 0.6.2 sobre el dataset `ethanCSL/openarm_zipper_lerobot_real_v01`. Su tarea es una manipulación robótica concreta: sujetar una bolsa con cremallera con la mano izquierda y cerrarla con la derecha, usando el robot `openarm_umeow` y tres cámaras (`body_cam`, `wrist_cam`, `right_wrist_cam`).

SmolVLA es una arquitectura VLA de bajo coste computacional, pensada para desplegarse en hardware de consumo. El modelo consume estado articular de 6 dimensiones y tres imágenes RGB de 256x256, y emite un vector de acción de 16 dimensiones a 30 FPS. Con 450.046.176 parámetros en pesos y un repositorio de 0,9 GB, es un checkpoint de imitación muy ligero frente a los VLA de gran escala.

La relevancia práctica es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de imitación (30 episodios, 15.421 frames, 20.000 pasos de entrenamiento) y como política lista para ejecutar con `lerobot-rollout` en un robot del mismo tipo. No es un modelo de propósito general: está especializado en una única tarea y no incluye evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), fine-tuning de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de imitación por paso; ventana de observación no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de generación de texto libre; recibe instrucción textual de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del Hub: tamaño del repositorio 0,9 GB, pipeline `robotics`, creado el 2026-12-28, 1 descarga y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El checkpoint parte de `lerobot/smolvla_base`, un modelo VLA compacto descrito en el paper arXiv:2506.01844, que combina percepción visual, comprensión de la instrucción en lenguaje natural y predicción de acciones. La entrada está definida de forma explícita: `observation.state` con forma `(6,)` y tres observaciones visuales `(3, 256, 256)` correspondientes a `body_cam`, `wrist_cam` y `right_wrist_cam`. La salida es `action` con forma `(16,)`.

El fine-tuning se realizó con LeRobot 0.6.2 sobre el dataset `ethanCSL/openarm_zipper_lerobot_real_v01`: 30 episodios, 15.421 frames a 30 FPS, con la instrucción "Hold the zipper bag with the left hand and zip it closed with the right hand." La configuración de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta en la información disponible si hubo entrenamiento con RLHF, DPO u otras fases de alineamiento, ni detalles sobre composición del dataset más allá del número de episodios y frames.

## Capacidades

- Política de imitación robótica para una tarea única de manipulación: sujetar una bolsa con cremallera y cerrarla.
- Fusión de tres vistas de cámara (`body_cam`, `wrist_cam`, `right_wrist_cam`) con estado propioceptivo de 6 dimensiones.
- Condicionamiento por instrucción textual de tarea (el prompt de la tarea se pasa en tiempo de ejecución).
- Predicción de acciones continuas de 16 dimensiones a 30 FPS.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con `--strategy.type=base`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, generación de texto libre, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de una celda de manipulación con el robot `openarm_umeow`: la política se ejecuta con `lerobot-rollout` sobre el puerto del robot y las tres cámaras configuradas, reproduciendo la tarea de cierre de cremallera a 30 FPS.
- Validación de un pipeline de imitación completo: sirve como referencia reproducible de un entrenamiento de 20.000 pasos con batch 16 y AdamW sobre 30 episodios, útil para comparar hiperparámetros y tiempos de convergencia.
- Base para fine-tuning en tareas análogas de dos manos: al estar construida sobre `lerobot/smolvla_base`, puede reentrenarse con nuevos datasets de manipulación bimanual siguiendo el mismo comando `lerobot-train`.
- Prototipado en hardware de consumo: con 450 millones de parámetros y 0,9 GB de pesos, permite iterar en estaciones con GPU de gama media antes de escalar a un entorno de producción.
- Generación de datos y evaluación de políticas: puede ejecutarse en modo rollout con duración fija (`--duration=60`) para inspeccionar el comportamiento y registrar fallos antes de definir métricas de éxito.
- Integración en flujos de investigación de VLA compactos: como checkpoint especializado, permite comparar el efecto del fine-tuning por tarea frente al modelo base `lerobot/smolvla_base` en el mismo robot y conjunto de cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política. No hay tasas de éxito, número de ensayos ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450.046.176 parámetros, la inferencia en fp32 requeriría del orden de 1,8 GB solo en pesos, y en fp16/bf16 alrededor de 0,9 GB, sin contar activaciones ni los tres flujos de imagen de 256x256.
- GPU recomendadas: no disponibles en la documentación. El paper de SmolVLA describe el modelo como desplegable en hardware de consumo, pero no se especifican modelos concretos para este checkpoint.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no hay confirmación ni lista de GPUs soportadas en la información disponible.
- Opciones de despliegue: `lerobot-rollout` (inferencia sobre robot) y `lerobot-train` (reentrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política de acción.
- Latencia y throughput: no disponibles. La única referencia temporal es la frecuencia de captura del dataset, 30 FPS, y la duración de episodio configurable con `--duration`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SFAgen/openarm_zipper_lerobot_real_v01_smolvla_b16` | 450.046.176 | 3 imagenes 256x256 + estado (6,) | sin evaluacion publicada | apache-2.0 | Hugging Face, libreria `lerobot` |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, modelo base del anterior |
| Otras politicas LeRobot para `openarm_umeow` | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es frente al modelo base `lerobot/smolvla_base`, del que este checkpoint es un fine-tuning. No se dispone de datos de parámetros, contexto ni rendimiento del base en la información proporcionada, ni de alternativas comparables verificables.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot (`openarm_umeow`); no se espera generalización a otras tareas, objetos o morfologías.
- Sin evaluación publicada: no hay tasas de éxito ni número de ensayos, por lo que no puede afirmarse su fiabilidad en producción.
- Dataset pequeño: 30 episodios y 15.421 frames son una base reducida, con riesgo de sobreajuste a posiciones, iluminación y condiciones concretas de captura.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir exactamente con las claves de observación del entrenamiento (`body_cam`, `wrist_cam`, `right_wrist_cam`); un desajuste invalida la inferencia.
- Sin datos de sesgo, alucinación o multilingüismo: al no ser un modelo generativo de texto, estas categorías no están documentadas y no deben asumirse capacidades de lenguaje general.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales del autor.
- Repositorio con 1 descarga y 0 likes: no hay evidencia comunitaria de uso ni de validación independiente.
- Fecha de creación indicada en el Hub: 2026-12-28, dato que conviene verificar antes de citar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/openarm_zipper_lerobot_real_v01_smolvla_b16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_zipper_lerobot_real_v01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_zipper_lerobot_real_v01
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
