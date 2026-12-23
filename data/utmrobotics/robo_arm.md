# utmRobotics/ROBO_ARM

## Resumen

ROBO_ARM es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario utmRobotics en el Hub de Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: clasificar cubos de colores (coral red, teal y royal blue) en sus zonas correspondientes mediante un robot SO-101.

La política consume el estado articular del robot (vector de 6 dimensiones) y una imagen de cámara de muñeca de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Cuenta con 51,7 millones de parámetros y se entrenó durante 50.000 pasos sobre 200 episodios (24.277 fotogramas a 30 FPS) del dataset `so101_color_sort_v4`.

Es relevante porque ilustra el flujo de trabajo actual de robótica de código abierto: entrenamiento de imitación con LeRobot, publicación en el Hub y despliegue reproducible con un único comando `lerobot-rollout`. No es un modelo de lenguaje ni multimodal general, sino una política de control específica de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso de control) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación descrito en el paper arXiv:2304.13705. La política combina un codificador visual que procesa la imagen de la cámara de muñeca con un codificador del estado articular, y un decodificador tipo transformer que predice un fragmento (chunk) de acciones futuras en lugar de un único paso. Esta predicción por chunks reduce el error de acumulación y la varianza en tareas de manipulación de precisión.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `utmRobotics/so101_color_sort_v4`: 200 episodios, 24.277 fotogramas a 30 FPS, con la tarea "Sort the coral red, teal, and royal blue cubes into their matching colored zones". La configuración fue de 50.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se indica en la información disponible si hubo aumento de datos, RLHF/DPO ni otras técnicas de refinamiento.

## Capacidades

- Control robótico por imitación para el robot `so101_follower` con cámara de muñeca.
- Predicción de chunks de acciones (6 dimensiones) a partir de estado articular (6 dimensiones) e imagen RGB de 480x640.
- Ejecución de una tarea específica de clasificación de cubos por color.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión general ni audio.

## Casos de uso

- Clasificación automatizada de piezas por color en una célula de laboratorio: la política ejecuta la tarea de ordenar cubos coral red, teal y royal blue en sus zonas correspondientes sobre el robot SO-101, con la ventana de observación de 30 FPS y el chunk de acciones que proporciona ACT.
- Banco de pruebas para investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, cambios en el dataset o configuraciones de entrenamiento usando `lerobot-train`.
- Prototipado rápido de flujos de manipulación: al publicarse en el Hub con licencia MIT y formato safetensors, se puede desplegar con `lerobot-rollout` en minutos sobre un SO-101 calibrado.
- Docencia y formación en robótica: el par política + dataset (`so101_color_sort_v4`) permite mostrar el ciclo completo de teleoperación, grabación, entrenamiento y despliegue con LeRobot.
- Validación de hardware SO-101: la política sirve para verificar la calibración de articulaciones y cámara de muñeca, ya que cualquier desviación en el estado o la imagen degrada la predicción de acciones.
- Base para fine-tuning en tareas de sorting más amplias: al ser una política pequeña (51,7 M de parámetros) y con licencia MIT, se puede reentrenar con nuevos datasets de clasificación de objetos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros en safetensors (repo de 1,0 GB), la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente; el cuello de botella real es la latencia de la cámara y del robot, no el cómputo.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (51,7 M) y el formato safetensors.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=utmRobotics/ROBO_ARM`), y entrenamiento con `lerobot-train --policy.type=act`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de inferencia ni frecuencia de control efectiva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de políticas comparables publicadas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROBO_ARM (utmRobotics) | 51,7 M | no aplica | sin evaluación publicada | MIT | Hub de Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hub de Hugging Face |
| Políticas de imitación alternativas (por ejemplo, Diffusion Policy) | no disponible | no aplica | no disponible | variable | no disponible en la información |

## Limitaciones y advertencias

- La model card no reporta resultados de evaluación en robot real, por lo que la tasa de éxito de la tarea es desconocida.
- La política está entrenada para una tarea y un robot concretos (`so101_follower` con cámara de muñeca); no generaliza a otros robots, cámaras ni tareas sin reentrenamiento.
- El prompt de la tarea debe coincidir con la cadena exacta usada en el entrenamiento: "Sort the coral red, teal, and royal blue cubes into their matching colored zones."
- Los nombres de cámara deben coincidir con las claves de observación del entrenamiento (`observation.images.wrist`).
- Posible sensibilidad a cambios de iluminación, posiciones de objetos o distractores; la model card sugiere documentar estos factores en la evaluación, pero no aporta datos.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, razonamiento ni multilingüismo.
- Licencia MIT: permite uso comercial, pero conviene citar el método ACT (arXiv:2304.13705) y LeRobot según la model card.
- La fecha de creación del repositorio (2026-12-04) y la de actualización (2026-12-22) figuran en los metadatos del Hub; verificar su vigencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v4
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
