# syun88/dual_scorpion_act_pick_place_cube_100k

## Resumen
`syun88/dual_scorpion_act_pick_place_cube_100k` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario syun88. El modelo está especializado en una única tarea de manipulación: coger y colocar un cubo con un robot de doble brazo de tipo `dual_scorpion_follower`, usando tres cámaras (cabeza, muñeca izquierda y muñeca derecha) y un vector de estado de 16 dimensiones.

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador visuomotor que consume observaciones (imágenes de 480x640 y estado propioceptivo de 16 valores) y produce comandos de acción de 16 dimensiones a 30 FPS. Su relevancia es limitada fuera de su configuración experimental concreta, ya que la tarea, el robot y el dataset están fijados y no hay resultados de evaluación publicados.

El repositorio ocupa 0,2 GB y contiene 51.689.104 parámetros en formato safetensors, entrenados durante 100.000 pasos sobre un dataset de 100 episodios y 29.559 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora de horizonte de acción fijo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 imágenes VISUAL de forma (3, 480, 640) y `observation.state` de forma (16,) |
| Salidas | `action` de forma (16,) |
| Tipo de robot | `dual_scorpion_follower` |
| Cámaras | `head`, `wrist_left`, `wrist_right` |
| Frecuencia de datos | 30 FPS |
| Librería | lerobot 0.7.0 |

## Arquitectura y entrenamiento
ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar la tasa de éxito en tareas de manipulación. El modelo combina un backbone visual que procesa las tres cámaras con un transformer que fusiona las representaciones visuales con el estado propioceptivo de 16 dimensiones y genera una secuencia de acciones de 16 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 42. El dataset de entrenamiento es `syun88/hg-dual-scorpion-pick_and_place-final-research-follower`, con 100 episodios, 29.559 fotogramas a 30 FPS y la tarea única "Pick and place the cube". No se documenta el uso de RLHF, DPO ni datos adicionales fuera de ese dataset.

## Capacidades
- Control visuomotor para manipulación robótica: genera comandos de acción de 16 dimensiones a partir de tres vistas de cámara y del estado del robot.
- Ejecución de una tarea concreta: coger y colocar un cubo ("Pick and place the cube") con el robot `dual_scorpion_follower`.
- Predicción de bloques de acción (action chunking) para reducir el error compuesto en horizontes largos.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Reproducción de la tarea de pick-and-place en un robot `dual_scorpion_follower` real: el modelo se ejecuta con `lerobot-rollout` pasando las tres cámaras y el puerto del robot, y genera acciones a 30 FPS para coger y colocar el cubo.
- Punto de partida para reentrenamiento con nuevos datos: sirve como referencia de configuración de ACT en LeRobot (100.000 pasos, batch 8, lr 1e-05) para adaptar la política a otras posiciones de objeto o variantes del robot.
- Evaluación comparativa de métodos de imitación en robótica: permite comparar ACT frente a otras políticas de LeRobot sobre el mismo dataset de 100 episodios y 29.559 fotogramas.
- Docencia y formación en aprendizaje por imitación: ejemplo completo de pipeline de datos, entrenamiento y despliegue con LeRobot, incluyendo la visualización del dataset en el Space oficial.
- Investigación en manipulación bimanual: el vector de estado y acción de 16 dimensiones y las dos cámaras de muñeca permiten estudiar coordinación entre brazos en una tarea acotada.
- Validación de infraestructura de robótica: útil para verificar la calibración de cámaras, la correspondencia de claves de observación (`head`, `wrist_left`, `wrist_right`) y el bucle de control antes de entrenar políticas propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors y tres entradas visuales de 480x640, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,7 M de parámetros), aunque no se especifica el modelo mínimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integrado con el robot `dual_scorpion_follower` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible; la inferencia debe sostener el bucle de control a 30 FPS para coincidir con la frecuencia de los datos de entrenamiento.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, ACT es el método descrito en el paper arXiv:2304.13705, y LeRobot incluye otras políticas (por ejemplo, difusión o TDMPC) que no se detallan aquí por falta de datos en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `syun88/dual_scorpion_act_pick_place_cube_100k` | 51.689.104 | no aplica | Pick and place cube (dual_scorpion_follower) | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al entrenarse con 100 episodios de una única tarea, el modelo probablemente no generaliza a posiciones de objeto, iluminación o distractores distintos de los vistos en el dataset.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje ni tiene ventana de contexto textual.
- Restricciones de licencia: la licencia figura como "no disponible" y la model card marca "More Information Needed", por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: no hay resultados de evaluación publicados, el repositorio tiene 0 descargas y 0 likes, y la política está ligada a un robot y una configuración de cámaras concretos (`dual_scorpion_follower`, cámaras `head`, `wrist_left`, `wrist_right`). Las claves de observación deben coincidir exactamente con las usadas en el entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/syun88/dual_scorpion_act_pick_place_cube_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/syun88/hg-dual-scorpion-pick_and_place-final-research-follower
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=syun88/hg-dual-scorpion-pick_and_place-final-research-follower
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
