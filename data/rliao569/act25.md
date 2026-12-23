# rliao569/act25

## Resumen

`rliao569/act25` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face por el usuario `rliao569` y entrenada con LeRobot. No es un modelo de lenguaje: es un modelo de visión-acción que consume el estado articular del robot (6 dimensiones) y dos cámaras RGB de 480x640 (vistas `top` y `wrist`) para emitir comandos de acción de 6 dimensiones a 30 FPS. Predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación.

El modelo está especializado en una única tarea: "Pick up the bird and put it in the bowl", sobre un robot `so_follower` (SO-101) y un dataset de 100 episodios y 51.262 fotogramas. Cuenta con 51,7 millones de parámetros y un repositorio de 0,2 GB en formato safetensors. Su relevancia radica en que ejemplifica el flujo de trabajo actual de imitación de bajo coste con LeRobot: grabar demostraciones con teleoperación, entrenar una política ACT y desplegarla en hardware accesible.

Al estar orientado a robótica y no a texto, las secciones de idiomas, contexto y benchmarks de NLP no aplican; se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers); transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso de control a 30 FPS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so_follower (SO-101) |
| Camaras | top, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de una acción por paso. La arquitectura combina un tronco visual para procesar las dos cámaras (`top` y `wrist`) con un transformer que fusiona las representaciones visuales con el estado articular de 6 dimensiones y genera el chunk de acciones. Este diseño, descrito en el paper arXiv:2304.13705, mitiga el problema de la predicción de acciones únicas, que es sensible al ruido y a la acumulación de errores.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `rliao569/so101_bird`: 100 episodios, 51.262 fotogramas a 30 FPS, tarea "Pick up the bird and put it in the bowl". La configuración registrada es de 90.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el número de tokens (no aplica) ni detalles de aumento de datos o regularización más allá de lo indicado.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones a partir de estado articular y dos vistas de cámara.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que aporta estabilidad frente a la predicción paso a paso.
- Percepción visual multimodal: procesa simultáneamente las vistas `top` y `wrist` a 480x640.
- Ejecución en tiempo real a 30 FPS sobre el robot `so_follower`.
- Especialización en una tarea concreta: recoger un objeto ("bird") y depositarlo en un cuenco.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea "Pick up the bird and put it in the bowl" sobre un SO-101 con dos cámaras, adecuado para validar pipelines de imitación con hardware de bajo coste.
- Replicación de experimentos de imitación: sirve como referencia reproducible para comparar configuraciones de ACT (pasos, batch, learning rate) con el dataset `so101_bird`.
- Base para fine-tuning en tareas similares: al estar entrenado con LeRobot, se puede reentrenar con `lerobot-train` sobre nuevos datasets de manipulación con el mismo esquema de observaciones.
- Evaluación de infraestructura de despliegue: útil para probar `lerobot-rollout`, calibración de cámaras y puertos del robot antes de escalar a políticas más complejas.
- Docencia y formación en robótica de imitación: ejemplo completo de grabación de datos con teleoperación, entrenamiento y despliegue en un flujo LeRobot.
- Benchmark interno de éxito en tareas de recogida: permite medir tasas de éxito en condiciones controladas (posiciones de objeto, iluminación) como línea base frente a otras políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es pequeña y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060/4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=rliao569/act25`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponible; el control se ejecuta a 30 FPS según la tasa de fotogramas del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rliao569/act25 | 51,7 M | no aplica | sin evaluacion publicada | no disponible | Hugging Face (LeRobot) |
| Otras politicas ACT en LeRobot Hub | variable | no aplica | variable, no disponible | variable | Hugging Face |
| Politicas Diffusion Policy (LeRobot) | variable | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("Pick up the bird and put it in the bowl"); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede garantizar su fiabilidad en producción.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido.
- Dependencia de hardware y calibración: requiere un robot `so_follower`, dos cámaras con nombres e índices concretos y una calibración correcta; los resultados pueden degradarse con cambios de iluminación, posiciones de objeto o distracciones.
- Dataset pequeño: 100 episodios y 51.262 fotogramas; la cobertura de condiciones es limitada.
- Sin soporte de lenguaje ni de razonamiento simbólico: no apto para tareas de texto, tool calling o agentes.
- Riesgo de sobreajuste al entorno de grabación: cambios en la escena o en el robot pueden reducir la tasa de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rliao569/act25
- Dataset de entrenamiento: https://huggingface.co/datasets/rliao569/so101_bird
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rliao569/so101_bird
