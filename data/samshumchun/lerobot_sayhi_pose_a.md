# SamShumChun/lerobot_sayhi_pose_a

## Resumen

`lerobot_sayhi_pose_a` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario SamShumChun en Hugging Face mediante la librería LeRobot, el framework de robótica open source de Hugging Face, y está diseñado para controlar un robot de tipo `so_follower` (brazo tipo SO-100/SO-101) equipado con una única cámara frontal.

El modelo resuelve una tarea muy concreta: ejecutar el gesto de saludo ("SaiHi") aprendido a partir de 30 episodios de teleoperación (13.017 fotogramas a 30 FPS). No es un modelo de lenguaje ni un modelo fundacional generalista: es un checkpoint de política visuomotora de 51,7 millones de parámetros que consume el estado articular de 6 dimensiones y una imagen RGB de 720x1280, y produce un vector de acción de 6 dimensiones.

Su relevancia es práctica para quien trabaja con robótica de bajo coste y quiere un ejemplo reproducible de entrenamiento ACT con LeRobot, incluyendo un flujo documentado de entrenamiento en Apple Silicon (MPS) con reanudación desde checkpoint. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observación definida por la configuración ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo implementa ACT, presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone visual (encoder de imágenes) con un transformer que, en lugar de predecir una única acción por paso, predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo recibe `observation.state` con forma `(6,)` y `observation.images.front` con forma `(3, 720, 1280)`, y emite `action` con forma `(6,)`. El entrenamiento es de imitación supervisada sobre datos teleoperados, sin RLHF ni DPO.

La configuración de entrenamiento documentada es: 40.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.2. El autor incluye además el comando exacto usado en Apple Silicon con `--policy.device=mps`, `--policy.kl_weight=10.0`, guardado cada 2.000 pasos y reanudación desde el último checkpoint. El dataset de entrenamiento contiene 30 episodios, 13.017 fotogramas a 30 FPS, una única cámara (`front`) y la tarea etiquetada como "SaiHi".

## Capacidades

- Control visuomotor de un brazo robótico `so_follower` a partir de imagen frontal y estado articular de 6 dimensiones.
- Predicción de chunks de acción (no pasos aislados), lo que aporta suavidad y robustez en la ejecución.
- Ejecución de una tarea de saludo ("SaiHi") aprendida por imitación.
- Aprendizaje por imitación a partir de datos teleoperados, sin necesidad de recompensas explícitas.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Demostración educativa de imitación robótica: sirve como ejemplo completo y reproducible de un pipeline ACT con LeRobot, desde la grabación del dataset hasta el despliegue con `lerobot-rollout`.
- Prototipado de gestos sociales en robots de bajo coste: el checkpoint ejecuta el saludo "SaiHi" y puede emplearse como base para añadir otros gestos reentrenando con nuevos datasets.
- Validación de flujos de entrenamiento en Apple Silicon: el autor documenta el entrenamiento con `--policy.device=mps`, útil para equipos sin GPU NVIDIA que quieran verificar su pipeline antes de escalar.
- Punto de partida para fine-tuning: al estar en Apache 2.0 y con pesos safetensors, se puede reentrenar con `lerobot-train` sobre datos propios del mismo robot y cámara.
- Pruebas de integración de políticas en brazos SO-100/SO-101: permite verificar calibración, resolución de cámara y frecuencias antes de invertir en datasets mayores.
- Benchmark interno de referencia: con 51,7 M de parámetros y un repo de 0,2 GB, es ligero para comparar latencias de inferencia en distintos hardware dentro de un mismo laboratorio.
- Docencia y talleres de robótica: la tarea acotada y el comando de ejecución sencillo lo hacen adecuado para sesiones prácticas con estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación sin completar (sin tabla de trials, éxitos ni tasa de éxito).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 51,7 M de parámetros en safetensors, los pesos ocupan del orden de 0,1 GB en FP32 y menos en FP16, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor entrenó en Apple Silicon con MPS. Para inferencia, cualquier GPU con unos pocos GB de VRAM es suficiente, incluidas RTX 3060/4060 o superiores.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para pruebas, aunque la latencia será mayor.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) es el método documentado; el ecosistema LeRobot es el soporte principal. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Dependen del hardware, de la resolución de cámara (720x1280) y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lerobot_sayhi_pose_a (este) | 51,7 M | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face, 65 descargas |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | variable, a menudo sin benchmarks | habitualmente Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | variable | habitualmente Apache 2.0 | Hugging Face |

No se dispone de datos comparativos cuantitativos publicados para este checkpoint frente a alternativas concretas; la comparación anterior es cualitativa y se basa en la categoría de modelo (políticas de imitación en LeRobot).

## Limitaciones y advertencias

- Entrenado para una única tarea ("SaiHi") y un único robot (`so_follower`) con una sola cámara frontal; no generaliza a otros gestos, robots o configuraciones de cámara sin reentrenamiento.
- Dataset muy pequeño (30 episodios, 13.017 fotogramas), lo que aumenta el riesgo de sobreajuste y de comportamientos frágiles ante cambios de iluminación, posición inicial o calibración.
- No hay evaluación publicada: se desconoce la tasa de éxito real en el robot, por lo que no debe asumirse un rendimiento en producción.
- Depende de que los nombres y formas de las observaciones coincidan exactamente (`observation.state` (6,), `observation.images.front` (3, 720, 1280)); cualquier desviación rompe la inferencia.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico, y no admite tool calling.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento en su contexto y asumir los riesgos de seguridad física del despliegue robótico.
- Sin garantías del autor sobre seguridad: la ejecución en un robot real requiere límites de par, paradas de emergencia y supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_a
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
