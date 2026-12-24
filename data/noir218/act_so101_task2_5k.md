# Noir218/act_so101_task2_5k

## Resumen

`Noir218/act_so101_task2_5k` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada por el usuario Noir218 en el Hub de Hugging Face. El modelo resuelve una tarea concreta de manipulación: recoger un bloque y depositarlo en una caja ("Pick up the block and place it in the box"). A diferencia de los modelos de lenguaje, el modelo consume observaciones de estado del robot (6 componentes) y una imagen frontal de 480x640 píxeles, y produce comandos de acción de 6 dimensiones.

La política se ha entrenado con el framework LeRobot (versión 0.7.1) sobre un dataset propio de 50 episodios y 28.276 fotogramas a 30 FPS, durante 5000 pasos de entrenamiento con un batch size de 8. El peso del repositorio es de 0,2 GB, con 51.668.614 parámetros según los metadatos del Hub.

Su relevancia es acotada pero representativa: muestra el flujo actual de entrenamiento y despliegue de políticas robóticas de imitación en código abierto, con robots de bajo coste tipo SO-101 (`so_follower`). No es un modelo generalista ni multilingüe; es una política específica de tarea que debe evaluarse sobre el mismo hardware y configuración de cámara con la que se entrenó. No dispone de resultados de evaluación publicados ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modalidad robótica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), descrito en el artículo arXiv:2304.13705. En lugar de predecir un único paso de acción, ACT predice un fragmento (chunk) corto de acciones futuras, lo que reduce el error acumulado y el efecto de horizonte en tareas de imitación. La entrada combina el vector `observation.state` de forma `(6,)` con la imagen de la cámara frontal `observation.images.front` de forma `(3, 480, 640)`, y la salida es el vector `action` de forma `(6,)`. El robot objetivo es `so_follower` y la tarea es "Pick up the block and place it in the box".

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Noir218/so101_task2`: 50 episodios, 28.276 fotogramas a 30 FPS, 5000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo posteriores al entrenamiento supervisado de imitación; el modelo aprende exclusivamente de datos teleoperados. No se especifica el número de tokens, la composición del dataset más allá de la tarea indicada, ni detalles de aumento de datos, regularización o análisis de ablación.

## Capacidades

- Imitación de una tarea robótica concreta: recoger un bloque y colocarlo en una caja.
- Predicción de chunks de acción (horizonte corto) para control de manipulación.
- Control de un robot tipo `so_follower` (SO-101) con vector de estado y acción de 6 dimensiones.
- Consumo de una única cámara frontal a resolución 480x640 a 30 FPS.
- Integración con el pipeline de ejecución de LeRobot (`lerobot-rollout`).
- No dispone de generación de texto, razonamiento simbólico, visión general ni capacidades multilingües.
- No documenta soporte de tool calling, function calling ni agentes.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Selección y recogida de objetos en cinta o mesa de laboratorio: el modelo consume el estado articular y la imagen frontal para emitir comandos de 6 dimensiones que aproximan el brazo al bloque y cierran la pinza, adecuado porque la tarea y el robot coinciden con los del dataset de entrenamiento.
- Banco de pruebas para comparar métodos de imitación: ACT es una referencia habitual en LeRobot, y esta política de 5000 pasos sirve como línea base para comparar con políticas entrenadas con más pasos o con otros algoritmos.
- Validación de pipeline de entrenamiento y despliegue: sigue el flujo estándar `lerobot-train` y `lerobot-rollout`, útil para verificar instalaciones de LeRobot, calibración de robots SO-101 y configuración de cámaras.
- Docencia y prototipado en robótica de bajo coste: al tratarse de un robot `so_follower` con una sola cámara, permite reproducir un experimento de aprendizaje por imitación completo con hardware asequible.
- Automatización de kitting simple en talleres: el caso "pick and place" repetitivo de bloques encaja con la tarea entrenada; cualquier variación de objeto, posición o iluminación requiere reentrenar o evaluar la robustez.
- Generación de datos para políticas posteriores: la política puede usarse para ejecutar rollouts que informen sobre puntos de fallo y guíen la recogida de episodios adicionales en el dataset `Noir218/so101_task2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación sobre el robot real, por lo que la tasa de éxito de la tarea "Pick up the block and place it in the box" no es conocida.

## Requisitos de hardware

- Un tamaño de pesos de 0,2 GB (51,7 millones de parámetros) implica que la inferencia cabe holgadamente en memoria de GPU, incluso en tarjetas de gama media; no se dispone de cifras oficiales de VRAM.
- La ejecución en tiempo real a 30 FPS sobre un robot SO-101 sugiere un requisito dominado por la latencia de inferencia y del bucle de control, no por la capacidad de memoria. No hay datos medidos.
- GPU recomendadas: no disponibles; por tamaño de parámetros, cualquier GPU con varios GB de VRAM es suficiente en principio, pero no hay validación publicada sobre modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo dada la huella reducida del modelo, aunque la compatibilidad con el bucle de control en tiempo real no está documentada.
- Despliegue: el flujo oficial es `lerobot-rollout` con `--strategy.type=base`, `--robot.type=so_follower` y la cámara frontal a 640x480 y 30 FPS. No hay evidencias de soporte para vLLM, llama.cpp, Ollama o TGI, que no están orientados a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observaciones | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `Noir218/act_so101_task2_5k` | Política ACT de imitación | 51,7 M | Estado (6,) + imagen frontal 480x640; salida acción (6,) | Sin evaluación publicada | no disponible |
| Otras políticas ACT en LeRobot | Políticas de imitación ACT | no disponible | no disponible | no disponible | no disponible |
| Políticas de otros métodos de LeRobot (p. ej. diffusion policy) | Políticas de imitación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable con alternativas concretas; las categorías anteriores se incluyen solo como referencia de contexto.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: se desconoce la tasa de éxito, la robustez ante cambios de posición, iluminación o distracciones.
- Sobreadaptación a un dominio muy estrecho: una sola tarea, un solo objeto y un solo tipo de robot (`so_follower`). Cambiar el robot, la cámara o la disposición de los objetos requerirá reentrenar.
- Dependencia crítica de la configuración de cámara: la observación `observation.images.front` debe capturarse a 640x480 y 30 FPS con el nombre de cámara esperado por la política; cualquier desviación invalida la entrada.
- Licencia no disponible: el autor no ha declarado licencia en el repositorio, lo que impide asumir derechos de uso comercial en producción sin consultar con el autor.
- Sesgo desconocido: el dataset de 50 episodios procede de una única fuente (teleoperación del autor) y no se documenta diversidad de condiciones.
- Riesgo de fallo físico: al ser una política de control robótico, los errores pueden traducirse en movimientos no deseados; se recomienda supervisión y límites de seguridad en las articulaciones.
- Código de ejecución: el ejemplo de `lerobot-rollout` contiene marcadores `<...>` que deben sustituirse por valores específicos de la máquina; ejecutarlo sin adaptarlo no funcionará.
- No aplica multilingüismo ni gestión de contexto textual; la "longitud de contexto" no tiene sentido en esta modalidad.
- Sin garantías de reproducibilidad del entrenamiento: no se documentan detalles de datos aumentados, semillas de entorno ni versiones de cuDNN/PyTorch.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Noir218/act_so101_task2_5k
- Dataset de entrenamiento: https://huggingface.co/datasets/Noir218/so101_task2
- Artículo de ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de cálculo de políticas e imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Noir218/so101_task2
