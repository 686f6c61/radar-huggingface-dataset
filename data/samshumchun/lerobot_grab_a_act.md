# SamShumChun/lerobot_grab_a_act

## Resumen

`lerobot_grab_a_act` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicada en el Hub de Hugging Face por el usuario SamShumChun mediante la librería LeRobot. No es un modelo de lenguaje: es un modelo de control visuomotor que, a partir de observaciones del estado del robot y de tres cámaras, predice directamente comandos de acción de 6 dimensiones para un brazo `so_follower` (SO-101 de LeRobot).

El modelo resuelve una tarea concreta: "Grab the drink and put it on the shelf" (coger una bebida y colocarla en una estantería). Se entrenó con 20 episodios teleoperados (10.499 fotogramas a 30 FPS) y una configuración muy corta de 20 pasos de entrenamiento con batch size 2, lo que sugiere que se trata de una prueba de concepto o de un ejemplo educativo más que de un modelo listo para producción.

Su relevancia es acotada pero útil para quien quiera entender el flujo completo de LeRobot: grabación de datos, entrenamiento de una política ACT y despliegue en un robot real con `lerobot-rollout`. No hay evaluación publicada ni licencia declarada, y el número de descargas y likes es cero, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Cámaras de entrada | `front`, `side`, `top` (3×480×640 RGB) |
| Entrada de estado | `observation.state`, vector de 6 dimensiones |
| Salida | `action`, vector de 6 dimensiones |
| Tamaño del repo | 0,4 GB |
| Librería | lerobot |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un backbone visual (codificador de imágenes) con un transformer que fusiona las observaciones de las tres cámaras (`front`, `side`, `top`) y el estado propioceptivo de 6 dimensiones para emitir comandos de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `SamShumChun/lerobot_grab_a_20261221_171650`: 20 episodios, 10.499 fotogramas a 30 FPS, tarea "Grab the drink and put it on the shelf". La configuración es mínima: 20 pasos de entrenamiento, batch size 2, optimizador AdamW, learning rate 5e-5 y semilla 1000. Con tan pocos pasos y tan pocos episodios, el modelo debe considerarse un ejemplo de pipeline más que una política robusta. No se documenta uso de RLHF, DPO ni aumentos de datos.

## Capacidades

- Control visuomotor de un brazo `so_follower` a partir de tres cámaras RGB y el estado articular.
- Predicción de chunks de acción de 6 dimensiones (típicamente posición y orientación del efector o articulaciones, según la convención de LeRobot para `so_follower`).
- Ejecución de una única tarea de manipulación: coger una bebida y colocarla en una estantería.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento ni etiquetas think.
- No procesa audio ni texto como entrada; la tarea se pasa como cadena de texto en la CLI pero no condiciona la política más allá de la tarea entrenada.

## Casos de uso

- Reproducción de la tarea de recogida y colocación en un SO-101: ejecutar `lerobot-rollout` con `--policy.path=SamShumChun/lerobot_grab_a_act` y `--task="Grab the drink and put it on the shelf"` para validar el pipeline completo de inferencia en robot real.
- Plantilla educativa para aprender ACT: sirve como referencia de configuración mínima (20 pasos, batch 2) para comparar con entrenamientos más largos y entender el efecto del número de episodios y pasos.
- Base para fine-tuning con datos propios: reentrenar con `lerobot-train --policy.type=act` sobre un dataset mayor y comparar curvas de éxito frente a esta política base.
- Prueba de integración de cámaras y calibración: al requerir tres cámaras con nombres concretos (`front`, `side`, `top`) y resolución 640×480 a 30 FPS, es útil para verificar que el hardware y la calibración del robot están correctamente configurados antes de entrenar políticas más serias.
- Benchmark interno de latencia y throughput en el robot: permite medir el coste de inferencia de ACT con 51,7 M de parámetros en la máquina de despliegue antes de escalar a modelos mayores.
- Demostración en talleres o documentación: al ser un repo pequeño (0,4 GB) y con instrucciones claras, encaja como ejemplo reproducible en tutoriales de imitación robótica con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros en safetensors (0,4 GB de repo), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, y probablemente también en CPU para evaluación offline.
- GPU recomendadas: no se especifican; por tamaño, cualquier RTX 3060 o superior es suficiente. El cuello de botella real será la latencia de captura de las tres cámaras y el bucle de control del robot, no la GPU.
- Cabe en GPU consumer: sí, con gran margen.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de inferencia ni frecuencia de control efectiva.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SamShumChun/lerobot_grab_a_act` | ACT (LeRobot) | 51,7 M | no aplica | no disponible | Hugging Face Hub |
| Políticas ACT de referencia en LeRobot | ACT | no disponible | no aplica | según repo | Hugging Face / GitHub LeRobot |
| Políticas Diffusion Policy en LeRobot | Diffusion Policy | no disponible | no aplica | según repo | Hugging Face / GitHub LeRobot |
| Políticas SmolVLA en LeRobot | VLA | no disponible | no aplica | según repo | Hugging Face / GitHub LeRobot |

No se dispone de datos de rendimiento comparativos publicados para esta política concreta. La comparación relevante es metodológica: ACT frente a Diffusion Policy o SmolVLA dentro del mismo ecosistema LeRobot, pero sin métricas de éxito disponibles para este modelo.

## Limitaciones y advertencias

- Entrenamiento extremadamente corto: 20 pasos con batch size 2 y solo 20 episodios; es muy probable que la política no generalice ni siquiera a variaciones menores de la tarea.
- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que no debe asumirse que funcione fuera del entorno de grabación.
- Licencia no declarada ("More Information Needed"): no se puede garantizar el uso comercial ni la redistribución; hay que contactar con el autor antes de usarla en producción.
- Dependencia fuerte del hardware: requiere un robot `so_follower` y tres cámaras con nombres y resolución exactos (`front`, `side`, `top`, 640×480, 30 FPS); cualquier cambio de montaje o calibración invalida la política.
- Tarea única: no es un modelo generalista; solo se ha entrenado para "Grab the drink and put it on the shelf".
- Sin soporte de lenguaje ni de instrucciones variables: el parámetro `--task` no condiciona el comportamiento más allá de la tarea aprendida.
- Riesgo de sobreajuste a posiciones, iluminación y objetos concretos del dataset de 20 episodios.
- Sesgos conocidos: no documentados; al ser un modelo de robótica, los sesgos relevantes son de entorno y de datos de teleoperación, no de lenguaje.
- No apta para producción sin reentrenamiento y validación exhaustiva en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_a_act
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261221_171650
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261221_171650
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
