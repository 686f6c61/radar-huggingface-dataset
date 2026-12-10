# WY1007/act_so101_blue_cube

## Resumen

`WY1007/act_so101_blue_cube` es una política de imitación (imitation learning) entrenada con el método ACT (Action Chunking with Transformers) sobre el robot `so_follower` de la familia SO-101, dentro del ecosistema LeRobot de Hugging Face. El modelo resuelve una tarea de manipulación concreta: coger y colocar un cubo azul ("Pick up and place the blue cube"). No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones e imágenes de dos cámaras) a acciones de 6 dimensiones.

ACT predice fragmentos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza la ejecución en robots reales. El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors a través de la librería `lerobot`. Fue entrenado con 60 episodios y 24.527 fotogramas a 30 FPS capturados por teleoperación.

Su relevancia es acotada: es una política específica de tarea, con cero descargas y sin resultados de evaluación publicados, útil como referencia de entrenamiento ACT en SO-101 o como punto de partida para reproducir el pipeline de LeRobot. No debe confundirse con un modelo fundacional de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | top, wrist |
| Entrada `observation.state` | STATE, forma (6,) |
| Entrada `observation.images.top` | VISUAL, forma (3, 480, 640) |
| Entrada `observation.images.wrist` | VISUAL, forma (3, 480, 640) |
| Salida `action` | ACTION, forma (6,) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer para predecir secuencias cortas de acciones (chunks) a partir de observaciones multimodales. La política combina un codificador de imágenes (las dos cámaras, `top` y `wrist`, a resolución 480x640) con el estado articular del robot de 6 dimensiones, y produce un vector de acción de 6 dimensiones. El chunking de acciones mitiga el problema de la varianza temporal en datos teleoperados y permite ejecutar movimientos más suaves y consistentes que un controlador paso a paso.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `WY1007/so101_cube_blue_v1_20261210_090909`, compuesto por 60 episodios y 24.527 fotogramas a 30 FPS. La configuración reportada es: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta composición adicional del dataset, aumentos de datos ni fases de RLHF/DPO (no aplicables a este tipo de política).

## Capacidades

- Control visomotor para una tarea de manipulación concreta: coger y colocar un cubo azul.
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular e imágenes de dos cámaras.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin recompensas explícitas.
- Ejecución en robot real `so_follower` mediante el comando `lerobot-rollout`.
- Integración nativa con el ecosistema LeRobot (entrenamiento, rollout, visualización de dataset).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción del pipeline ACT en SO-101: sirve como ejemplo end-to-end de entrenamiento y despliegue con LeRobot, útil para validar la instalación, la calibración del robot y el flujo `lerobot-train` / `lerobot-rollout`.
- Tarea de pick-and-place de laboratorio: ejecutar la recogida y colocación de un cubo azul en un entorno controlado con las dos cámaras configuradas, como banco de pruebas de control visomotor.
- Base para fine-tuning en tareas similares: el checkpoint puede reutilizarse como inicialización para nuevas tareas de manipulación con el mismo robot y esquema de observaciones.
- Docencia y divulgación de imitation learning: ilustra de forma concreta cómo se estructura un dataset teleoperado (60 episodios, 24.527 fotogramas) y cómo se entrena una política ACT con hiperparámetros documentados.
- Evaluación comparativa de métodos de IL: sirve como referencia de línea base ACT frente a otros métodos (por ejemplo, diffusion policy) en el mismo robot y tarea.
- Automatización de tareas repetitivas de pick-and-place en entornos estructurados, siempre que el objeto y las condiciones de iluminación y posicionamiento se mantengan dentro de la distribución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y dos imágenes de 480x640, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-6 GB de VRAM para inferencia; para entrenamiento con batch size 8 se recomienda una GPU de 8 GB o superior.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) sobre el robot `so_follower`; el entrenamiento se realiza con `lerobot-train`.
- Latencia y throughput: no disponibles. La política opera a 30 FPS según la tasa de captura del dataset, pero no se documentan métricas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WY1007/act_so101_blue_cube` | 51,7 M | ACT | Pick-and-place cubo azul en SO-101 | no disponible | Hugging Face (0 descargas) |
| Políticas ACT de referencia en LeRobot | no disponible | ACT | Tareas diversas en SO-100/SO-101 | normalmente Apache-2.0 (segun repositorio) | Hugging Face |
| Diffusion Policy | no disponible | Política de difusión | Manipulación visomotora | no disponible | Repositorios académicos |
| VQ-BeT | no disponible | Transformer discreto | Manipulación visomotora | no disponible | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política específica de tarea: solo se ha entrenado para "Pick up and place the blue cube"; no generaliza a otros objetos ni tareas sin reentrenamiento.
- Sin resultados de evaluación: no hay tasas de éxito medidas, por lo que no se puede afirmar su fiabilidad en producción.
- Sensible a condiciones de captura: cambios de iluminación, posición del cubo, fondo o calibración de cámaras pueden degradar el comportamiento.
- Dependencia del hardware: requiere un robot `so_follower` y dos cámaras con los nombres `top` y `wrist` exactamente como en el entrenamiento.
- Dataset pequeño: 60 episodios y 24.527 fotogramas limitan la robustez frente a variaciones.
- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Sin soporte multilingüe, tool calling ni razonamiento simbólico; no es un modelo de propósito general.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/act_so101_blue_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_blue_v1_20261210_090909
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_blue_v1_20261210_090909
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
