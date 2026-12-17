# nishcreed/smolvla_grasp_sim_run3

## Resumen

`nishcreed/smolvla_grasp_sim_run3` es un modelo de vision-language-action (VLA) compacto basado en SmolVLA y entrenado con la librería LeRobot para control robótico. El modelo está especializado en una única tarea de manipulación simulada: coger un cubo y depositarlo en una caja ("Pick up the cube and put it in the box."), sobre un robot `so101_follower` con cámara de muñeca.

Se trata de un fine-tuning de `nishcreed/smolvla_grasp_sim_run2` sobre el dataset `nishcreed/grasp_sim_pick_place` (500 episodios, 185.173 frames a 30 FPS). El modelo cuenta con 450.046.176 parámetros y consume observaciones de estado articular (vector de 6 dimensiones) junto con tres imágenes de 256x256 píxeles, produciendo un vector de acción de 6 dimensiones.

Su relevancia radica en que SmolVLA está diseñado para ejecutarse en hardware de consumo, lo que permite desplegar políticas VLA de manipulación sin infraestructura de GPU de datacenter. No obstante, este checkpoint concreto es un experimento de simulación sin resultados de evaluación publicados y con cero descargas, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action compacta que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para producir comandos motores a partir de observaciones multimodales. El modelo consume tres cámaras (`observation.images.camera1`, `camera2`, `camera3`) de 3x256x256 píxeles y el estado articular (`observation.state`, vector de 6 dimensiones), y emite una acción de 6 dimensiones. La arquitectura exacta (backbone del VLM, mecanismo de fusión, cabezal de acción) no está detallada en la información disponible.

El entrenamiento se realizó mediante imitación supervisada con LeRobot 0.7.0: 10.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. El dataset `nishcreed/grasp_sim_pick_place` contiene 500 episodios y 185.173 frames a 30 FPS de una única tarea de pick-and-place en simulación. No se indica si hubo aumento de datos, RLHF, DPO ni ninguna otra técnica de refinamiento. El modelo parte de `nishcreed/smolvla_grasp_sim_run2`, lo que sugiere una cadena de fine-tunings sucesivos.

## Capacidades

- Generación de acciones robóticas de 6 grados de libertad a partir de observaciones visuales y de estado articular.
- Control de manipulación para una tarea concreta: coger un cubo y colocarlo en una caja.
- Procesamiento multimodal: tres vistas de cámara (256x256) más estado propioceptivo de 6 dimensiones.
- Ejecución de políticas de imitación en bucle cerrado mediante `lerobot-rollout`.
- Compatible con el robot `so101_follower` y cámara de muñeca.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas ni tool calling: es un modelo puramente de acción.

## Casos de uso

- Investigación en imitación robótica simulada: reproducir el pipeline completo de LeRobot (grabación de datos, entrenamiento y rollout) sobre la tarea de pick-and-place para estudiar el efecto de fine-tunings sucesivos (run2 a run3) en el rendimiento.
- Punto de partida para fine-tuning en tareas de manipulación: usar `smolvla_grasp_sim_run2` o este run3 como inicialización y reentrenar con un dataset propio de pick-and-place en simulación.
- Validación de infraestructura de despliegue en hardware de consumo: ejecutar la política en una GPU de gama media para comprobar latencias y throughput del stack LeRobot antes de escalar a modelos mayores.
- Benchmark interno de políticas VLA: comparar la política run3 frente a run2 en la misma tarea y dataset para medir si el fine-tuning adicional mejora la tasa de éxito (requiere definir una evaluación propia, ya que el autor no la aporta).
- Educación y demostraciones de robótica: ilustrar el ciclo completo observación-acción de un VLA con un modelo pequeño y una tarea acotada, sin necesidad de clústeres de GPU.
- Generación de datos sintéticos de entrenamiento: usar la política para rodar episodios en simulación y ampliar el dataset `grasp_sim_pick_place` con trayectorias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, ni comparativas con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros en safetensors (repo de 6,6 GB), la inferencia en fp32 requeriría del orden de 1,8 GB de pesos más activaciones y buffers de las tres cámaras; en fp16/bf16 aproximadamente la mitad. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponible. SmolVLA se describe en el paper como desplegable en hardware de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 450 M de parámetros, aunque no hay confirmación del autor ni requisitos mínimos documentados.
- Opciones de despliegue: `lerobot-rollout` (stack LeRobot 0.7.0) con `--strategy.type=base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de acción robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nishcreed/smolvla_grasp_sim_run3 | 450 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, 0 descargas |
| nishcreed/smolvla_grasp_sim_run2 | no disponible | no disponible | sin evaluación publicada | no disponible | Hugging Face (modelo base) |
| SmolVLA (modelo original, paper 2506.01844) | no disponible | no disponible | competitivo según el paper | no disponible | Hugging Face / paper |

La comparativa se limita a los modelos de la misma familia presentes en la información. No hay datos de rendimiento de ninguno de ellos en la información proporcionada, por lo que no es posible establecer una jerarquía cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("Pick up the cube and put it in the box.") y un único robot (`so101_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación: no hay evidencia publicada de tasa de éxito, ni en simulación ni en robot real.
- Cero descargas y cero likes: no hay validación comunitaria del checkpoint.
- Entrenado sobre datos de simulación; el gap sim-to-real no está caracterizado.
- El modelo base es otro fine-tuning del mismo autor (`run2`), lo que puede acumular sesgos o sobreajuste de la cadena de entrenamientos.
- Licencia apache-2.0: permite uso comercial, pero el modelo no incluye garantías ni soporte.
- No apto para tareas de lenguaje, razonamiento o generación de texto: la salida es exclusivamente un vector de acción.
- No se documentan sesgos, límites de contexto (no aplica en el sentido habitual de LLM) ni requisitos de seguridad para operar el robot.

## Enlaces

- Hugging Face: https://huggingface.co/nishcreed/smolvla_grasp_sim_run3
- Modelo base: https://huggingface.co/nishcreed/smolvla_grasp_sim_run2
- Dataset: https://huggingface.co/datasets/nishcreed/grasp_sim_pick_place
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nishcreed/grasp_sim_pick_place
