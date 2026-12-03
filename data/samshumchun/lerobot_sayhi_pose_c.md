# SamShumChun/lerobot_sayhi_pose_c

## Resumen

`lerobot_sayhi_pose_c` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. La desarrolla el usuario SamShumChun y se distribuye a través de Hugging Face Hub con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones e imagen frontal de 1280x720) a acciones articulares de 6 dimensiones para un robot seguidor de tipo `so_follower`.

El modelo resuelve una tarea concreta de imitación: ejecutar el gesto de saludo "SaiHi" aprendido a partir de 30 episodios de teleoperación (13.017 fotogramas a 30 FPS). ACT predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y estabiliza la ejecución en robots reales. Su relevancia es práctica: sirve como ejemplo reproducible de extremo a extremo del flujo de LeRobot (grabación de datos, entrenamiento y despliegue) para un robot de bajo coste.

Con 51.668.614 parámetros y un repositorio de 0,4 GB, es un modelo pequeño que cabe en cualquier GPU consumer. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No se han publicado resultados de evaluación en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `front` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | `observation.images.front`, forma `(3, 720, 1280)` |
| Salida de acción | `action`, forma `(6,)` |
| Tarea entrenada | "SaiHi" |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de imágenes (ResNet preentrenada, según el artículo original) con un transformer que procesa la secuencia de observaciones y un decodificador que genera trozos de acción de longitud fija. La predicción por chunks, junto con el uso de una CVAE en el entrenamiento, permite modelar la multimodalidad de las demostraciones humanas y suavizar la ejecución. El modelo consume el estado articular de 6 dimensiones y una imagen frontal de 1280x720, y produce un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `SamShumChun/lerobot_sayhi_dataset_a_20261114_124837`: 30 episodios, 13.017 fotogramas a 30 FPS, tarea "SaiHi". La configuración fue de 60.000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta el número de tokens ni la composición del dataset más allá de los episodios de teleoperación, ni si hubo etapas de RLHF o DPO (no aplicables en este paradigma).

## Capacidades

- Control visomotor de un robot seguidor de 6 grados de libertad a partir de imagen frontal y estado articular.
- Ejecución de la tarea de saludo "SaiHi" aprendida por imitación.
- Predicción de trozos de acción que reducen el error acumulado frente a políticas paso a paso.
- Despliegue mediante `lerobot-rollout` con la estrategia `base` para ejecución en robot real.
- Reentrenamiento reproducible con `lerobot-train` usando el mismo dataset y configuración.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Demostración educativa de imitación robótica: sirve para mostrar el ciclo completo de LeRobot (grabación, entrenamiento, despliegue) en talleres y cursos, ya que el dataset y la configuración están publicados y el modelo es pequeño.
- Prototipado de gestos sociales en robots de bajo coste: el gesto "SaiHi" puede integrarse en un robot de recepción o demostración para saludar a visitantes, con la política ejecutándose en bucle mediante `lerobot-rollout`.
- Base para fine-tuning de nuevas tareas: al ser un checkpoint ACT entrenado, puede servir como inicialización para otras tareas de manipulación o gestos con el mismo robot `so_follower`.
- Validación de pipelines de datos de teleoperación: permite comprobar que un dataset grabado a 30 FPS con una cámara frontal produce políticas ejecutables, antes de escalar a tareas más complejas.
- Benchmark interno de infraestructura de inferencia robótica: con 51,7 M de parámetros y 0,4 GB, es útil para medir latencia de control en distintas GPUs y configuraciones de cámara.
- Investigación en aprendizaje por imitación: reproducible con semilla fija (1000) y configuración documentada, facilita experimentos de ablación sobre número de episodios, resolución de imagen o pasos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 51,7 M de parámetros; en la práctica, el consumo lo domina el procesamiento de imagen a 1280x720 y el runtime de LeRobot.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para robot real; `lerobot-train` para reentrenamiento con `--policy.device=cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La ejecución está limitada por la frecuencia de control del robot (30 FPS en los datos de entrenamiento) y por el coste de la inferencia visual.

## Comparativa con modelos similares

| Modelo | Paradigma | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lerobot_sayhi_pose_c` (este) | ACT, imitación | 51,7 M | Estado (6) + imagen 1280x720 | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot (checkpoints de ejemplo) | ACT, imitación | del orden de decenas de millones | Estado + imagen | Apache 2.0 | Hugging Face Hub |
| Diffusion Policy (Chi et al.) | Difusión para acciones | variable según configuración | Estado + imagen | MIT (implementación de referencia) | Repositorios académicos y LeRobot |
| VQ-BeT (Lee et al.) | Cuantización vectorial + transformer | variable | Estado + imagen | MIT (implementación de referencia) | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a paradigma, tamaño y licencia.

## Limitaciones y advertencias

- Entrenado para una única tarea ("SaiHi") y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real en robot.
- Depende de la cámara frontal con resolución 1280x720 y de las claves de observación exactas (`observation.images.front`, `observation.state`); cambios de calibración, iluminación o posición de cámara pueden degradar el comportamiento.
- Dataset pequeño (30 episodios, 13.017 fotogramas): riesgo de sobreajuste a las condiciones de grabación.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, código, matemáticas ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- El modelo se creó y actualizó en fechas futuras respecto a la información habitual (2026), lo que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
