# yobinin/act_lekiwi07_lekiwi_pick_and_place

## Resumen

`act_lekiwi07_lekiwi_pick_and_place` es una política de imitación basada en Action Chunking with Transformers (ACT), entrenada con LeRobot sobre el robot `lekiwi_client` para la tarea "pick a red cube and place it in the box". No es un modelo de lenguaje: es un modelo de robótica que consume el estado articular (9 dimensiones) y dos cámaras RGB de 480x640 (`front` y `wrist`) y produce un vector de acción de 9 dimensiones.

El modelo tiene 51.674.761 parámetros, ocupa 0,2 GB en el repositorio y se distribuye en safetensors bajo licencia Apache 2.0. Fue entrenado durante 70.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre un dataset de 34 episodios y 7.278 frames a 30 FPS.

Su relevancia es acotada: es una política específica de una tarea y un robot concretos, publicada por un usuario individual (`yobinin`) sin métricas de evaluación. Sirve como ejemplo reproducible del flujo de entrenamiento e inferencia de ACT en LeRobot y como punto de partida para quien quiera replicar la tarea o reentrenar con sus propios datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | lekiwi_client |
| Camaras | front, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (9,) |
| Salida de accion | action, shape (9,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un codificador de imágenes para las dos cámaras (`front` y `wrist`) con el estado articular de 9 dimensiones, y un decodificador transformer que genera el vector de acción de 9 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `yobinin/lekiwi_pick_and_place`: 34 episodios, 7.278 frames a 30 FPS, tarea "pick a red cube and place it in the box". Configuración: 70.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta composición del dataset, aumentos de datos ni si hubo fases adicionales de ajuste.

## Capacidades

- Generación de acciones de manipulación para el robot `lekiwi_client` a partir de observaciones visuales y de estado.
- Predicción de action chunks (varias acciones por inferencia) para reducir el error acumulado.
- Procesamiento de dos vistas simultáneas (`front` y `wrist`) a 480x640.
- Ejecución de una única tarea: coger un cubo rojo y colocarlo en una caja.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión más allá de las dos cámaras de entrada.

## Casos de uso

- Replicación de la tarea de pick and place en un LeRobot `lekiwi_client`: ejecutar la política con `lerobot-rollout` para reproducir la tarea entrenada en un robot físico con las mismas cámaras y calibración.
- Punto de partida para reentrenamiento: usar la configuración de entrenamiento documentada (70.000 pasos, batch 8, AdamW, lr 1e-5) como referencia para entrenar una política ACT propia sobre un dataset nuevo.
- Docencia y formación en aprendizaje por imitación: ejemplo completo y reproducible del flujo de grabación de datos, entrenamiento y despliegue con LeRobot.
- Validación de pipelines de robótica: probar la integración de `lerobot-rollout`, la configuración de cámaras OpenCV y el formateo de observaciones antes de escalar a tareas más complejas.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia de una política ACT de ~51,7 M de parámetros en el hardware disponible.
- Base para experimentos de generalización: evaluar el comportamiento de la política ante cambios de posición del cubo, iluminación o distractores, ya que el autor no ha publicado métricas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros en safetensors y 0,2 GB de repositorio, la huella de pesos es pequeña y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se documenta con `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,2 GB de pesos), aunque no se publican requisitos mínimos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con el robot `lekiwi_client` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas ACT comparables publicadas para el mismo robot o la misma tarea.

## Limitaciones y advertencias

- Política específica de una tarea ("pick a red cube and place it in the box") y de un robot concreto (`lekiwi_client`); no generaliza a otras tareas sin reentrenamiento.
- Sin métricas de evaluación publicadas: no hay tasa de éxito documentada en robot real.
- Entrenada con solo 34 episodios y 7.278 frames, lo que limita la diversidad de posiciones, iluminación y condiciones cubiertas.
- Requiere que los nombres de cámara (`front`, `wrist`) y las dimensiones (480x640) coincidan exactamente con los usados en el entrenamiento.
- Riesgo de sobreajuste al entorno de grabación; el autor no documenta pruebas con objetos, posiciones o robots distintos.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/yobinin/act_lekiwi07_lekiwi_pick_and_place
- Dataset: https://huggingface.co/datasets/yobinin/lekiwi_pick_and_place
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=yobinin/lekiwi_pick_and_place
