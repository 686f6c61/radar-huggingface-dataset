# zijunxiang/smolvla_nexarm_stack

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por el equipo de Hugging Face dentro del proyecto LeRobot. A diferencia de los grandes modelos de lenguaje, su propósito es traducir observaciones visuales y de estado de un robot en comandos de acción motora de bajo nivel, es decir, actúa como política de control para robótica de manipulación. El modelo base, `lerobot/smolvla_base`, se ha ajustado en este repositorio concreto para una tarea específica de apilado de cubos sobre un brazo robótico `nexarm_follower`.

Esta ficha corresponde a un fine-tuning concreto publicado por el usuario `zijunxiang`, no al modelo base original. El checkpoint contiene 450.046.176 parámetros (unos 450 millones) y se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 0,9 GB.

Su relevancia radica en que demuestra que es posible ejecutar políticas VLA en hardware de consumo, sin necesidad de clústeres de GPU, y que el flujo de trabajo de LeRobot permite a un usuario particular entrenar y publicar su propia política en pocas horas. No obstante, es un modelo de nicho: resuelve una única tarea de manipulación y no ofrece capacidades de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, según el método SmolVLA (paper arXiv:2506.01844) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el modelo no está orientado a texto libre; recibe una instrucción de tarea en inglés en el ejemplo de uso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que combina un codificador visual, un componente de lenguaje y un cabezal de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844. El modelo consume observaciones multimodales (estado articular de 6 dimensiones y varias cámaras RGB) y produce un vector de acción de 6 dimensiones. En este fine-tuning concreto, las entradas declaradas son `observation.state` con forma `(6,)`, tres cámaras visuales de `(3, 256, 256)` y una cámara adicional `empty_camera_0` de `(3, 480, 640)`; la salida es `action` con forma `(6,)`.

El entrenamiento se realizó por imitación supervisada sobre el dataset `zijunxiang/nexarm_stack_cubes_trimmed`, compuesto por 50 episodios, 37.724 fotogramas a 30 FPS, con la única tarea "Stack the cubes on top of each other". La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.7.0. No se documenta el uso de RLHF ni de DPO, algo esperable en políticas de imitación robótica. Tampoco se detalla la composición exacta del dataset más allá del número de episodios y la tarea.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 grados de libertad a partir de observaciones visuales y de estado articular.
- Percepción visual multivista: procesa simultáneamente varias cámaras (superior, de muñeca y una cámara adicional), lo que permite estimar la posición de objetos y del efector final.
- Ejecución de una tarea de apilado de cubos sobre un robot `nexarm_follower`.
- Inferencia en hardware de consumo, según la model card del modelo base.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general ni procesamiento de audio.
- Capacidades multilingües: no disponibles; la instrucción de tarea se proporciona en inglés en los ejemplos.

## Casos de uso

- Apilado de cubos en entornos de laboratorio: el modelo ejecuta directamente la tarea para la que fue entrenado sobre un brazo `nexarm_follower`, útil como referencia reproducible en experimentos de imitación.
- Prototipado rápido de políticas robóticas: un investigador puede partir de este checkpoint y reentrenarlo con `lerobot-train` sobre su propio dataset para una tarea distinta, aprovechando los 450 millones de parámetros como inicialización.
- Docencia y formación en robótica: sirve para ilustrar el ciclo completo de captura de datos, entrenamiento y despliegue con LeRobot en hardware asequible.
- Validación de pipelines de inferencia: al caber en GPU de consumo, permite probar integraciones de `lerobot-rollout`, calibración de cámaras y latencias antes de escalar a modelos mayores.
- Benchmark interno de manipulación: puede usarse como línea base de éxito en la tarea de apilado para comparar con políticas propias.
- Demostraciones de VLA compactos: útil para comunicar que existen políticas de 450 millones de parámetros ejecutables en estaciones de trabajo, frente a alternativas de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en precisión completa (FP32) se requieren aproximadamente 1,8 GB solo para pesos; en FP16/BF16 unos 0,9 GB, más el coste de activaciones y procesamiento de imágenes de hasta 480x640.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la práctica; una RTX 3060, RTX 4060 o superior debería bastar. Para entrenamiento, se recomienda una GPU con 12 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas modernas de gama media.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La model card no reporta tiempos de inferencia ni frecuencia de control alcanzada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zijunxiang/smolvla_nexarm_stack | 450 M | no disponible | Apilado de cubos (nexarm) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | Política VLA base, ajustable | Apache 2.0 (según repo base) | Hugging Face |
| Otros VLA de gran tamaño (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | Manipulación general | no disponible | no disponible |

La comparación con alternativas de gran tamaño no puede completarse con los datos proporcionados; se indica "no disponible" para evitar cifras no verificadas.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para apilar cubos; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real en el robot objetivo.
- Dataset pequeño: 50 episodios y 37.724 fotogramas son una base limitada, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y objetos concretos.
- Dependencia de calibración: el rendimiento depende de que las cámaras y el puerto del robot estén correctamente configurados y de que los nombres de cámara coincidan con las claves de observación del entrenamiento.
- Entrada `empty_camera_0`: la presencia de una cámara vacía en las observaciones puede indicar un artefacto de configuración; conviene revisarlo antes de desplegar.
- Sin capacidades de lenguaje general: no debe emplearse como modelo conversacional ni de razonamiento textual.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede producir movimientos inseguros fuera de la distribución de entrenamiento; se recomienda supervisión humana y límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zijunxiang/smolvla_nexarm_stack
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zijunxiang/nexarm_stack_cubes_trimmed
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=zijunxiang/nexarm_stack_cubes_trimmed
