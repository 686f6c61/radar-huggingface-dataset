# roswolf/act_so101_cube_laptop

## Resumen
`roswolf/act_so101_cube_laptop` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario `roswolf` en el Hub de Hugging Face y se ha entrenado y exportado con LeRobot, la librería de robótica de Hugging Face. Está pensado para controlar un robot seguidor `so_follower` con una sola cámara de muñeca y una tarea concreta: coger un cubo y dejarlo en una caja.

La política consume el estado articular (6 dimensiones) y una imagen RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Los pesos ocupan unos 51,7 millones de parámetros y el repositorio pesa 0,2 GB en formato safetensors. Es relevante porque ejemplifica el flujo actual de imitación robótica reproducible con LeRobot: dataset abierto, configuración de entrenamiento documentada y un comando de despliegue directo sobre hardware real.

No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual de los LLM. Su "contexto" es la observación visual y propioceptiva en cada paso de control, a 30 FPS según el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; observación por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería LeRobot) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Cámaras | `wrist` |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.wrist` | VISUAL, forma `(3, 480, 640)` |
| Salida `action` | ACTION, forma `(6,)` |
| Dataset de entrenamiento | `roswolf/so101_cube_20261216_205058` |
| Episodios | 50 |
| Frames | 33.820 |
| Frame rate | 30 FPS |
| Tarea | "Pick up the cube and place it in the box" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento
ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (para la imagen de la cámara de muñeca) con un transformer que atiende conjuntamente a la observación visual y al estado propioceptivo, y un decodificador que emite el chunk de acciones.

El entrenamiento se ha realizado con LeRobot 0.7.2 sobre el dataset `roswolf/so101_cube_20261216_205058`, compuesto por 50 episodios teleoperados y 33.820 frames a 30 FPS de la tarea "Pick up the cube and place it in the box". La configuración documentada es de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan detalles adicionales sobre aumento de datos, composición del dataset ni técnicas de regularización.

## Capacidades
- Control robótico por imitación para manipulación de objetos: coger un cubo y colocarlo en una caja.
- Predicción de chunks de acciones (no pasos individuales), lo que aporta estabilidad en la ejecución.
- Fusión de observación visual (cámara de muñeca, 480x640) y estado propioceptivo de 6 dimensiones.
- Salida de acciones de 6 dimensiones compatible con el robot `so_follower`.
- Integración nativa con el ecosistema LeRobot: entrenamiento, rollout e inferencia mediante CLI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso
- Automatización de una tarea de pick-and-place en laboratorio: el modelo ejecuta la secuencia "coger el cubo y dejarlo en la caja" sobre un robot `so_follower` con cámara de muñeca, usando `lerobot-rollout` con `--policy.path=roswolf/act_so101_cube_laptop`.
- Reproducción de experimentos de imitación robótica: al estar el dataset y la configuración de entrenamiento documentados, sirve como referencia para comparar métodos ACT frente a otras políticas en la misma tarea.
- Punto de partida para fine-tuning en tareas similares: se puede reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio y comparar curvas de éxito.
- Validación de hardware y calibración: ejecutar la política durante 60 segundos con `--duration=60` permite comprobar que la cámara, el puerto del robot y la calibración están correctos antes de entrenar.
- Docencia y formación en robótica de imitación: el flujo completo (grabar dataset, entrenar, desplegar) es reproducible con los comandos documentados en la model card.
- Benchmark interno de políticas de manipulación: sirve como línea base para medir tasas de éxito en la tarea del cubo frente a políticas nuevas entrenadas con los mismos 50 episodios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de tasas de éxito en robot real ni métricas de validación.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es pequeña y cabe holgadamente en GPUs de consumo, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponibles en la información proporcionada. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica que se espera una GPU NVIDIA para entrenar.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no se especifica un modelo concreto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El dataset de entrenamiento se grabó a 30 FPS, pero no se documenta la latencia de inferencia de la política.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye políticas comparables de la misma categoría (ACT sobre `so_follower` u otras tareas de pick-and-place) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias
- Licencia no especificada: la model card marca la licencia como "More Information Needed", por lo que no se puede confirmar el uso comercial sin contactar con el autor.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, así que el rendimiento real es desconocido.
- Tarea única y muy acotada: entrenada solo para "Pick up the cube and place it in the box" con 50 episodios; no se espera generalización a otras tareas u objetos.
- Dependencia de la cámara de muñeca: la política asume una observación visual concreta `(3, 480, 640)` y un estado de 6 dimensiones; cambiar la configuración de cámaras o el robot invalida la política.
- Posible sobreajuste al entorno de grabación: con 50 episodios, cambios de iluminación, posiciones de objetos o distractores pueden degradar el rendimiento (la propia plantilla de la model card sugiere anotar estos factores).
- Sin soporte lingüístico ni de razonamiento: no es adecuada para tareas de texto, código o agentes.
- Dataset y modelo creados en diciembre de 2026 según los metadatos; conviene verificar la vigencia de la versión de LeRobot (0.7.2) para reproducir el entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/roswolf/act_so101_cube_laptop
- Dataset de entrenamiento: https://huggingface.co/datasets/roswolf/so101_cube_20261216_205058
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=roswolf/so101_cube_20261216_205058
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
