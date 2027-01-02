# utmRobotics/ROBO_ARM_v11

## Resumen

ROBO_ARM_v11 es una política robótica de imitación basada en ACT (Action Chunking with Transformers), publicada por utmRobotics dentro del ecosistema LeRobot de Hugging Face. No es un modelo de lenguaje: es un pequeño modelo de visión-acción que consume el estado articular y una imagen de muñeca de un brazo SO-101 y predice comandos de acción de 6 dimensiones. Con 34.244.678 parámetros (pesos completos según los metadatos del Hub) y un tamaño de repositorio de 0,1 GB, está diseñado para ejecutarse en tiempo real a 30 FPS sobre hardware modesto, incluido un PC con GPU de consumo.

El modelo resuelve una tarea concreta de manipulación: clasificar cubos de color coral rojo, verde azulado y azul real en sus zonas correspondientes. Se entrenó mediante aprendizaje por imitación a partir de 480 episodios teleoperados (35.244 fotogramas a 30 FPS) del conjunto de datos utmRobotics/so101_color_sort_v10. Su relevancia actual radica en que ejemplifica el flujo de trabajo completo de LeRobot 0.7.1: grabar demostraciones con un brazo de bajo coste, entrenar una política ACT y desplegarla con un único comando `lerobot-rollout`.

La ficha se centra en los datos disponibles públicamente en el Hub. Faltan la licencia explícita, los idiomas (no aplica a un modelo de robótica) y cualquier resultado de evaluación en robot real, que el propio autor marca como no proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual y decodificador de trozos de acción |
| Parametros totales | 34.244.678 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (política de imitación por fotograma, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería lerobot) |
| Entrada `observation.state` | STATE, forma `(9,)` |
| Entrada `observation.images.wrist` | VISUAL, forma `(3, 240, 320)` |
| Salida `action` | ACTION, forma `(6,)` |
| Tipo de robot | `so101_follower` |
| Cámaras | `wrist` |
| Tarea entrenada | "Sort the coral red, teal, and royal blue cubes into their matching colored zones." |
| Librería / versión | lerobot 0.7.1 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una sola acción por paso, predice un trozo (chunk) de acciones futuras a partir de la observación actual. La política combina un codificador visual (procesa la imagen de muñeca de 3x240x320) con un codificador del estado articular (vector de 9 dimensiones) y un decodificador transformer que genera el vector de acción de 6 dimensiones. El chunking reduce el error de acumulación típico de las políticas paso a paso y permite frecuencias de control estables a 30 FPS. El artículo de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset utmRobotics/so101_color_sort_v10: 480 episodios, 35.244 fotogramas a 30 FPS, grabados por teleoperación. La configuración documentada es de 35.000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni refuerzo; es aprendizaje supervisado puro por imitación. Tampoco se detallan aumentos de datos, composición exacta de escenas ni innovaciones adicionales más allá del propio mecanismo de chunking de ACT.

## Capacidades

- Predicción de acciones robóticas de 6 grados de libertad a partir de estado articular (9) e imagen de muñeca (3x240x320).
- Ejecución de una tarea de clasificación de objetos por color: cubos coral rojo, verde azulado y azul real hacia zonas coincidentes.
- Control en bucle cerrado a 30 FPS con políticas de imitación entrenadas por teleoperación.
- Despliegue mediante `lerobot-rollout` con la estrategia `base` para ejecución continua durante una duración configurable (por ejemplo, 60 s).
- Reentrenamiento reproducible con `lerobot-train` y `--policy.type=act`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No es multilingüe ni procesa lenguaje natural; la instrucción de tarea es una cadena fija que debe coincidir con la usada en el entrenamiento.
- No incluye visión general, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el caso exacto para el que se entrenó. Se ejecuta con `lerobot-rollout --policy.path=utmRobotics/ROBO_ARM_v11 --task="Sort the coral red, teal, and royal blue cubes into their matching colored zones."` sobre un brazo SO-101 con cámara de muñeca.
- Banco de pruebas de aprendizaje por imitación: sirve para validar el pipeline completo de LeRobot (grabación, entrenamiento, despliegue) antes de escalar a tareas más complejas, gracias a su bajo requisito de cómputo y a que el dataset y la configuración están publicados.
- Demostraciones educativas de robótica: con 34 millones de parámetros y 0,1 GB de pesos, puede ejecutarse en un portátil con GPU de consumo, lo que facilita talleres y prácticas sin infraestructura dedicada.
- Punto de partida para ajuste fino (fine-tuning): el comando `lerobot-train --policy.type=act` permite reentrenar la arquitectura ACT sobre nuevos datasets de la misma familia SO-101.
- Evaluación comparativa de políticas: como referencia base para comparar ACT frente a otros métodos de imitación en la misma tarea, siempre que se reporten tasas de éxito (que este modelo aún no documenta).
- Integración en celdas de manipulación de bajo coste: para tareas repetitivas de ordenación de piezas pequeñas en entornos controlados con iluminación y posiciones estables, donde el dominio de entrenamiento coincide con el de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación (ni tasa de éxito ni número de ensayos) para esta política en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34.244.678 parámetros en safetensors, los pesos ocupan aproximadamente 137 MB en precisión completa (0,1 GB de repositorio). La inferencia a 30 FPS añade el coste del codificador visual de imágenes de 3x240x320.
- GPU recomendadas: no se documentan. Por tamaño del modelo, cualquier GPU moderna con al menos unos pocos GB de VRAM es suficiente; se suele entrenar y ejecutar con GPU NVIDIA (CUDA) y `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX (incluso modelos de 8 GB o menos), dado el tamaño reducido de los pesos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles. La tasa de control objetivo del entrenamiento y del despliegue es 30 FPS, pero no se publican mediciones reales de latencia ni de rendimiento sostenido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de rendimiento ni referencias a políticas comparables en la misma tarea, por lo que no es posible construir una comparativa fiable con datos contrastados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial libre; conviene contactar con el autor antes de utilizarlo en un producto.
- Sin resultados de evaluación: no hay tasa de éxito ni número de ensayos en robot real, por lo que se desconoce su fiabilidad fuera del entorno de entrenamiento.
- Especialización estrecha: está entrenado solo para la tarea de clasificación de tres cubos de color; no generaliza a otras tareas, objetos o número de categorías.
- Dependencia del dominio: el rendimiento dependerá de la posición de los objetos, la iluminación, la presencia de distractores y de usar un robot del mismo tipo (`so101_follower`) con cámara de muñeca.
- Entrada visual fija: espera una imagen `observation.images.wrist` de 3x240x320; cambiar resolución o discretización de cámara puede degradar la política.
- Sin capacidades de lenguaje: no entiende instrucciones libres; la tarea debe coincidir con la cadena de entrenamiento.
- Sesgos y alucinaciones: no aplican como en modelos de lenguaje, pero sí existe el riesgo de generalización incorrecta de colores bajo cambios de iluminación (coral rojo, verde azulado y azul real son tonos próximos).
- Restricciones de seguridad en robótica: la política genera comandos de acción de 6 dimensiones sin verificación de seguridad intrínseca; en producción deben añadirse límites de fuerza y paros de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v11
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v10
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v10
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Guía rápida de la CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
