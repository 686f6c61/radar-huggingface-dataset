# SergeAlhalbi/black-stressball-policy

## Resumen

`black-stressball-policy` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y distribuida a través del ecosistema LeRobot de Hugging Face. El modelo ha sido entrenado por el usuario SergeAlhalbi sobre un conjunto de datos de teleoperación propio y resuelve una tarea concreta de manipulación: colocar un balón antiestrés (stressball) dentro de un cuenco. No es un modelo de lenguaje: es una política visuomotora que mapea observaciones (estado articular de 6 dimensiones e imagen de cámara de agarre) a acciones de 6 dimensiones.

Con 51.668.614 parámetros totales, el modelo se sitúa en el rango de las políticas ACT estándar de LeRobot, pensadas para ejecutarse en tiempo real sobre robots de bajo coste como el SO-100/SO-101 (tipo `so_follower`). La entrada visual es una única cámara (`gripper_camera`) a resolución 480x640 y la salida es un vector de acción de 6 componentes, lo que lo hace directamente desplegable con el comando `lerobot-rollout`.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación (grabación de datos, entrenamiento con ACT y despliegue), y como punto de partida para quien quiera replicar la tarea o adaptar la receta a otros objetos. No dispone de evaluación publicada en robot real ni de licencia declarada, lo que limita su uso en producción sin verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; no usa ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica en inglés: "place the stressball into the bowl.") |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (repo de 12,4 GB, librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varias acciones futuras de golpe) en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad del control. La política combina un encoder visual (procesa la imagen de la cámara de agarre de 3x480x640) con un transformer que, condicionado por el estado articular de 6 dimensiones y la instrucción de tarea, genera secuencias de acciones de 6 dimensiones. El modelo se entrenó con LeRobot 0.7.1 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000.

Los datos de entrenamiento provienen del dataset `SergeAlhalbi/black-stressball-tutorial_20261107_222510`: 50 episodios de teleoperación, 35.536 frames a 30 FPS, con una única tarea ("place the stressball into the bowl."). No se documenta composición adicional del dataset, aumento de datos, ni fases de RLHF/DPO (no aplicables a este tipo de política). La innovación técnica relevante es el propio mecanismo de action chunking del paper ACT, que permite alta tasa de éxito en tareas de manipulación con datos teleoperados relativamente escasos.

## Capacidades

- Control visuomotor de manipulación robótica: mapea imagen de cámara de agarre y estado articular a acciones de 6 dimensiones.
- Ejecución de una tarea específica de pick-and-place: colocar un balón antiestrés en un cuenco.
- Predicción de chunks de acciones, lo que aporta suavidad y robustez frente a errores acumulados.
- Funcionamiento en tiempo real a 30 FPS sobre robot tipo `so_follower` (SO-100/SO-101).
- Integración nativa con el CLI de LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Replicación de la tarea de referencia: ejecutar la política sobre un SO-100/SO-101 con cámara de agarre para colocar un balón antiestrés en un cuenco, usando `lerobot-rollout` con `--policy.path=SergeAlhalbi/black-stressball-policy` y la tarea indicada.
- Base para fine-tuning con nuevos objetos: reentrenar con `lerobot-train` sobre un dataset propio de pocos episodios para adaptar la política a otro objeto o recipiente, aprovechando la receta ACT y los hiperparámetros documentados.
- Docencia y formación en aprendizaje por imitación: usar el repo como ejemplo completo de pipeline (dataset, entrenamiento, despliegue) en cursos de robótica o talleres de LeRobot.
- Pruebas de integración de hardware de bajo coste: validar la cadena cámara-robot-CLI en un banco de pruebas antes de escalar a tareas más complejas.
- Generación de datos sintéticos de evaluación: emplear la política como baseline para comparar variantes de ACT, cambios de cámara o de frecuencia de control.
- Prototipado rápido de demos: montar una demostración en vivo de manipulación robótica con un único modelo de 51,7 M de parámetros que cabe en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni comparaciones con otras políticas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,2 GB de pesos, más el encoder visual y activaciones, por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para inferencia en tiempo real a 30 FPS basta una GPU de gama media; para entrenamiento se recomienda RTX 4090 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; la model card no reporta latencias. El control está pensado para 30 FPS (33 ms por paso), pero no se confirma que se alcance en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SergeAlhalbi/black-stressball-policy` (este) | 51,7 M | ACT | Pick-and-place de stressball | Control a 30 FPS, 1 cámara | no disponible | Hugging Face (LeRobot) |
| Políticas ACT estándar de LeRobot (p. ej. `lerobot/act_*`) | ~50 M (rango típico) | ACT | Tareas de manipulación de referencia | Control a 30 FPS | Apache-2.0 (según repo LeRobot) | Hugging Face (LeRobot) |
| Políticas Diffusion Policy de LeRobot | variable (decenas de M) | Diffusion Policy | Manipulación visuomotora | Control por difusión, mayor coste de inferencia | Apache-2.0 (según repo LeRobot) | Hugging Face (LeRobot) |
| Políticas SmolVLA de LeRobot | ~450 M (rango VLA) | VLA | Manipulación con instrucciones en lenguaje | Control multimodal | Apache-2.0 (según repo LeRobot) | Hugging Face (LeRobot) |

Nota: los datos de las alternativas son orientativos y provienen del ecosistema LeRobot; no se dispone de comparaciones directas de rendimiento sobre esta tarea concreta.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de un único operador y entorno, la política puede sobreajustarse a posiciones, iluminación y objetos concretos.
- Riesgo de alucinación: no aplica en sentido textual, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento (nuevos objetos, distracciones, cambios de iluminación).
- Limitaciones de contexto o idioma: la política está atada a la instrucción "place the stressball into the bowl." y a la configuración exacta de observaciones (estado de 6 dimensiones y cámara `gripper_camera`); no generaliza a otras tareas sin reentrenamiento.
- Restricciones de licencia: la licencia no está declarada ("More Information Needed"), por lo que no se puede asumir uso comercial sin contactar con el autor.
- Caveat para producción: no hay evaluación en robot real publicada; antes de desplegar conviene ejecutar pruebas controladas y medir tasa de éxito.
- Dependencia de hardware específico: robot `so_follower` y cámara de agarre; cambios de robot o de cámara requieren recalibración y probablemente reentrenamiento.
- Repo de 12,4 GB: incluye checkpoints y datos asociados; conviene revisar el contenido antes de descargarlo en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergeAlhalbi/black-stressball-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/SergeAlhalbi/black-stressball-tutorial_20261107_222510
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SergeAlhalbi/black-stressball-tutorial_20261107_222510
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
