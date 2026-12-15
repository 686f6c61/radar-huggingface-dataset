# SteveNguyen/simgen-pilot-p0nocam-500-act

## Resumen

`SteveNguyen/simgen-pilot-p0nocam-500-act` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. En lugar de predecir una acción por paso, ACT predice fragmentos cortos de acciones (chunks), lo que reduce el error de acumulación en tareas de manipulación y suele mejorar las tasas de éxito en robótica real. El modelo ha sido entrenado y publicado en el Hub mediante la librería LeRobot de Hugging Face.

La política está asociada al robot `grabette` y aprende la tarea "put the red cube in the green box" a partir de 500 episodios y 146.125 fotogramas a 30 FPS. Consume una imagen de cámara (`observation.images.cam0`, 3×486×648) y un vector de estado de 2 dimensiones, y produce un vector de acción de 8 dimensiones. Es una política específica de tarea y de robot, no un modelo de propósito general.

Su relevancia es acotada: se trata de un artefacto de experimentación con 0 descargas y 0 likes en el momento de la consulta, útil como referencia para reproducir un pipeline de imitación con LeRobot o como punto de partida para entrenar políticas ACT propias. El repositorio ocupa 5,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación basada en transformer |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación definida por el chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Robot | `grabette` |
| Camaras | `cam0` |
| Entrada visual | `observation.images.cam0`, forma (3, 486, 648) |
| Entrada de estado | `observation.state`, forma (2,) |
| Salida | `action`, forma (8,) |
| Tamano del repositorio | 5,0 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de acciones individuales. La política combina un codificador visual con un transformer que modela la secuencia de observaciones y acciones, y se entrena con datos de teleoperación. Al predecir chunks de acciones se mitiga el problema de la acumulación de errores típico de las políticas paso a paso, lo que en la literatura del método se traduce en tasas de éxito elevadas en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `SteveNguyen/simgen-pilot-p0nocam-500-act`: 500 episodios, 146.125 fotogramas a 30 FPS, tarea "put the red cube in the green box". La configuración registrada es de 80.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan detalles sobre aumentos de datos, composición del dataset ni si hubo fases adicionales de ajuste.

## Capacidades

- Control robótico por imitación para la tarea "put the red cube in the green box" sobre el robot `grabette`.
- Predicción de chunks de acciones de 8 dimensiones a partir de una imagen de cámara y un estado de 2 dimensiones.
- Consumo de observaciones visuales de resolución 486×648 mediante `observation.images.cam0`.
- Ejecución en bucle cerrado con LeRobot (`lerobot-rollout`) a 30 FPS.
- Entrenamiento y reentrenamiento con `lerobot-train` usando `--policy.type=act`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento, visión general, audio ni otras modalidades fuera de la observación visual de la cámara.

## Casos de uso

- Reproducción de la tarea de referencia: ejecutar la política con `lerobot-rollout` sobre un robot `grabette` para recoger un cubo rojo y depositarlo en una caja verde, verificando el pipeline completo de LeRobot.
- Punto de partida para entrenar políticas ACT propias: reutilizar la configuración de entrenamiento (80.000 pasos, batch 16, AdamW, lr 1e-05) como línea base al grabar un dataset nuevo con `lerobot-train`.
- Validación de infraestructura de imitación: comprobar la integración de cámaras OpenCV, calibración del robot y claves de observación antes de escalar a tareas más complejas.
- Benchmark interno de manipulación: usar la tarea "put the red cube in the green box" como prueba reproducible para comparar políticas ACT frente a otras alternativas en el mismo robot.
- Docencia y formación en robótica: ilustrar el flujo completo de LeRobot (instalación, grabación de datos, entrenamiento, rollout) con un caso concreto y de un solo objeto.
- Experimentación con chunking de acciones: evaluar el efecto del tamaño de chunk y de la resolución de entrada en la estabilidad de la política sobre una tarea sencilla.
- Base para ajuste fino en escenarios simulados: emplear los pesos como inicialización al entrenar sobre datos sintéticos del mismo robot y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 5,0 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponible. El entrenamiento se registró con `--policy.device=cuda`, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: no disponible; no hay datos suficientes para confirmarlo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput estimados: no disponible. La frecuencia de los datos de entrenamiento es de 30 FPS, pero no se reporta latencia de inferencia en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SteveNguyen/simgen-pilot-p0nocam-500-act` | ACT (LeRobot) | no disponible | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de referencia en LeRobot | ACT (LeRobot) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | imitación robótica | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada; la comparativa se limita a señalar la categoría y la ausencia de métricas públicas.

## Limitaciones y advertencias

- Política específica de tarea: solo está entrenada para "put the red cube in the green box"; no generaliza a otras tareas sin reentrenamiento.
- Política específica de robot y cámara: asume el robot `grabette` y la clave de observación `observation.images.cam0` con forma (3, 486, 648); cambiar de robot o de cámara invalida la política.
- Sin resultados de evaluación publicados: no hay tasas de éxito en robot real que permitan estimar su fiabilidad.
- Riesgo de sobreajuste al dataset de 500 episodios y a las condiciones de iluminación, posiciones de objetos y fondo presentes en la grabación.
- Sin datos sobre sesgos, robustez ante distractores o variaciones de posición de los objetos.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni tool calling; la tarea se pasa como cadena fija en `--task`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las obligaciones de atribución y aviso de cambios.
- El repositorio ocupa 5,0 GB; conviene verificar el espacio en disco antes de descargarlo.
- El modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso ni informes de fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-p0nocam-500-act
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-p0nocam-500-act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-p0nocam-500-act
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
