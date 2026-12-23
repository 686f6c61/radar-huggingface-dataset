# utmRobotics/ROBO_ARM_v6

## Resumen

ROBO_ARM_v6 es una política de robótica basada en ACT (Action Chunking with Transformers) publicada por utmRobotics en Hugging Face dentro del ecosistema LeRobot. No es un modelo de lenguaje: es un modelo de imitación que, a partir de observaciones del robot (estado articular de 6 dimensiones y una imagen de cámara de muñeca de 3x480x640 píxeles), predice fragmentos de acciones de 6 dimensiones para controlar un brazo robótico `so101_follower`.

El modelo se entrenó con el dataset `utmRobotics/so101_color_sort_v6`, compuesto por 300 episodios y 25.027 fotogramas a 30 FPS, para la tarea de clasificar cubos de colores (coral red, teal y royal blue) en sus zonas correspondientes. Con 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware de robótica de bajo coste.

Su relevancia radica en que ejemplifica el flujo actual de aprendizaje por imitación reproducible: datos teleoperados, entrenamiento con LeRobot y despliegue directo con `lerobot-rollout`. La licencia no está especificada en la información disponible, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de estado 6D + imagen 3x480x640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo consume `observation.state` (vector de 6 dimensiones) y `observation.images.wrist` (imagen RGB de 3x480x640) y produce `action` (vector de 6 dimensiones). La arquitectura combina un codificador visual con un transformer que modela la secuencia de acciones; el paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `utmRobotics/so101_color_sort_v6` (300 episodios, 25.027 fotogramas, 30 FPS). Configuración: 25.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. La tarea es "Sort the coral red, teal, and royal blue cubes into their matching colored zones". No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, lo cual es coherente con un pipeline de imitación supervisada.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones para un brazo `so101_follower`.
- Percepción visual: procesa una cámara de muñeca (`wrist`) a 480x640 y 30 FPS.
- Predicción de fragmentos de acción (action chunking), que mejora la estabilidad frente a la predicción paso a paso.
- Ejecución de una tarea concreta de clasificación de cubos por color en zonas coincidentes.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el modelo ejecuta la tarea "Sort the coral red, teal, and royal blue cubes into their matching colored zones" sobre un `so101_follower` con cámara de muñeca, usando `lerobot-rollout` con `--strategy.type=base` y una duración configurable.
- Prototipado de políticas de imitación: sirve como referencia reproducible para validar el pipeline completo de LeRobot (grabación de datos, entrenamiento con `lerobot-train` y despliegue) antes de escalar a tareas más complejas.
- Benchmark interno de manipulación: al tener una tarea y un dataset bien definidos (300 episodios, 25.027 fotogramas), permite comparar configuraciones de entrenamiento (pasos, batch size, learning rate) manteniendo constante el problema.
- Educación e investigación en robótica: modelo pequeño (51,7 M de parámetros, repo de 0,2 GB) adecuado para demostrar aprendizaje por imitación en cursos y talleres con hardware de bajo coste.
- Base para fine-tuning en tareas de sorting: el checkpoint puede reentrenarse con nuevos datasets de clasificación de objetos cambiando `--dataset.repo_id` y `--policy.repo_id` en `lerobot-train`.
- Integración en células de pick-and-place de laboratorio: combinado con un `so101_follower` calibrado y una cámara `wrist` a 30 FPS, el modelo puede operar en ciclos cortos de 60 segundos con `--duration=60`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparativas con otras políticas ACT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors (repo de 0,2 GB), la huella es reducida y cabe en GPUs de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en consumer GPU: previsiblemente sí por tamaño (51,7 M de parámetros), aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La cámara opera a 30 FPS y la inferencia debe sostener ese ritmo, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otras políticas ACT ni con alternativas de la misma categoría (por ejemplo, otras políticas de LeRobot o métodos de imitación como Diffusion Policy). Los únicos datos objetivos son el tamaño (51,7 M de parámetros), el dataset de entrenamiento (300 episodios, 25.027 fotogramas) y la tarea concreta.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor (utmRobotics).
- Sin resultados de evaluación: no hay tasas de éxito publicadas en robot real, por lo que el rendimiento en producción es desconocido.
- Tarea muy concreta: entrenado únicamente para clasificar cubos coral red, teal y royal blue en zonas coincidentes; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la configuración de hardware: requiere un `so101_follower` calibrado y una cámara `wrist` con las mismas claves de observación (`observation.state`, `observation.images.wrist`) y resolución 480x640 a 30 FPS.
- Riesgo de sobreajuste al dataset: 300 episodios y 25.000 pasos de entrenamiento; no se documenta evaluación en posiciones nuevas, iluminación distinta o robots diferentes.
- Sin cuantizaciones publicadas: no hay versiones cuantizadas ni formatos alternativos a safetensors.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Sin datos de sesgo: no se documentan sesgos, pero al ser un modelo visual de imitación hereda las condiciones del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v6
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v6
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v6
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
