# SteveNguyen/simgen-pilot-v16-500-act

## Resumen

simgen-pilot-v16-500-act es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), desarrollada por el usuario SteveNguyen y publicada en Hugging Face Hub mediante la librería LeRobot. No es un modelo de lenguaje: es un controlador visuomotor que consume imágenes de cámara y el estado del robot para producir comandos de acción de 8 dimensiones. Su propósito concreto es ejecutar la tarea "put the red cube in the green box" (introducir el cubo rojo en la caja verde) sobre un robot de tipo `grabette` con una única cámara (`cam0`).

El modelo tiene 51.615.368 parámetros (unos 51,6 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 5,0 GB. Emplea la arquitectura ACT descrita en el paper arXiv 2304.13705, que predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad en tareas de manipulación. La entrada visual tiene resolución 3×486×648 y el estado del robot es un vector de 2 dimensiones.

Es relevante ahora porque ejemplifica el flujo de trabajo de imitación end-to-end con LeRobot 0.6.1: un dataset de 500 episodios y 145.143 fotogramas a 30 FPS genera una política lista para desplegar con `lerobot-rollout`. La licencia Apache 2.0 permite uso comercial y modificación, aunque el rendimiento real no está validado (no se han publicado resultados de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.615.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada visual | `observation.images.cam0`, tensor (3, 486, 648) |
| Entrada de estado | `observation.state`, vector (2,) |
| Salida de acción | `action`, vector (8,) |
| Tipo de robot | `grabette` |
| Cámaras | `cam0` |
| Librería | lerobot 0.6.1 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente ResNet) con un transformer que predice secuencias de acciones (chunks) en lugar de una acción por paso. Esta formulación mitiga el problema de la acumulación de errores en políticas de imitación y permite un control más suave en tareas de manipulación. La política consume una imagen RGB de 3×486×648 y un vector de estado de 2 dimensiones, y emite un vector de acción de 8 dimensiones.

El entrenamiento se realizó sobre el dataset `SteveNguyen/simgen-pilot-v16-500-act`, compuesto por 500 episodios y 145.143 fotogramas a 30 FPS, todos correspondientes a la tarea "put the red cube in the green box". La configuración reportada es: 80.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000, ejecutado con LeRobot 0.6.1. No se especifica si hubo aumento de datos, RLHF/DPO (no aplicable a imitación) ni detalles sobre la composición de escenas o variaciones de iluminación.

## Capacidades

- Control visuomotor de manipulación robótica: genera comandos de acción de 8 dimensiones a partir de imagen y estado.
- Predicción de action chunks: emite secuencias cortas de acciones en lugar de pasos individuales, lo que estabiliza la ejecución.
- Aprendizaje por imitación a partir de teleoperación: reproduce la tarea "put the red cube in the green box".
- Operación con una única cámara RGB (`cam0`) y un vector de estado de 2 dimensiones.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, audio ni visión de propósito general.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de introducir un cubo rojo en una caja verde sobre el robot `grabette`, útil para validar pipelines de imitación antes de escalar a tareas más complejas.
- Prototipado rápido de políticas con LeRobot: sirve como referencia para comprobar el flujo `lerobot-train` → `lerobot-rollout` con un dataset de 500 episodios y 145.143 fotogramas.
- Benchmark interno de imitación: al ser una política ACT entrenada con configuración conocida (80.000 pasos, batch 16, lr 1e-05), permite comparar variaciones de hiperparámetros o de dataset manteniendo la arquitectura.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento por imitación con una sola cámara y un estado de baja dimensionalidad, adecuado para cursos prácticos.
- Investigación en action chunking: base para estudiar el efecto del tamaño de chunk y de la resolución de entrada (486×648) en la tasa de éxito.
- Despliegue en robots de bajo coste: al requerir solo una cámara RGB y un estado de 2 dimensiones, es viable en plataformas con recursos limitados, siempre que se respete la interfaz de observación.
- Reentrenamiento con datos propios: la licencia Apache 2.0 y el formato safetensors permiten ajustar la política a nuevas tareas o variaciones del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 millones de parámetros, el peso en precisión completa ronda los 200 MB, aunque el repositorio ocupa 5,0 GB (probablemente por checkpoints y artefactos adicionales).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=SteveNguyen/simgen-pilot-v16-500-act`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simgen-pilot-v16-500-act | 51,6 M | no aplica | Pick-and-place "red cube in green box" | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Tareas de manipulación diversas | variable | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación visuomotora | variable | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en robot físico.
- Entrenada para una única tarea ("put the red cube in the green box") y un único tipo de robot (`grabette`); no generaliza a otras tareas sin reentrenamiento.
- Depende de una cámara concreta (`cam0`) y de un estado de 2 dimensiones; cambios en la configuración de sensores invalidan la política.
- Riesgo de sobreajuste al dataset de 500 episodios y a las condiciones de iluminación, posiciones de objetos y distractores presentes en la grabación.
- No es un modelo de lenguaje: no procesa texto, no razona simbólicamente y no soporta tool calling.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio ocupa 5,0 GB, lo que puede ser excesivo para despliegues con almacenamiento limitado.
- La fecha de creación (2026-12-02) y actualización (2026-12-03) figuran en el Hub; verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-v16-500-act
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-v16-500-act
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Guía LeRobot ACT: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-v16-500-act
