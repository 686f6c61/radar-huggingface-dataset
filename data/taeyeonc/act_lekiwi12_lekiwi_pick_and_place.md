# taeyeonc/act_lekiwi12_lekiwi_pick_and_place

## Resumen

`taeyeonc/act_lekiwi12_lekiwi_pick_and_place` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. En lugar de predecir una acción por paso, el modelo predice fragmentos cortos de acciones (action chunks), lo que reduce el error de acumulación y suele mejorar la tasa de éxito en tareas de manipulación aprendidas de datos de teleoperación. El autor es el usuario de Hugging Face `taeyeonc` y el modelo se ha entrenado y publicado con la librería LeRobot de Hugging Face.

La política está especializada en una única tarea: "pick a red cube and place it in the box", ejecutada sobre un robot de tipo `lekiwi_client` con dos cámaras (`front` y `wrist`) a resolución 640x480 y 30 FPS. Consume el estado del robot (vector de 9 dimensiones) y las dos imágenes, y produce un vector de acción de 9 dimensiones. Los pesos suman 51.674.761 parámetros y el repositorio ocupa 0,2 GB.

Su relevancia es acotada pero clara: es un ejemplo reproducible y ligero de un pipeline completo de aprendizaje por imitación en robótica real (grabación de datos, entrenamiento con LeRobot y despliegue con `lerobot-rollout`), con licencia Apache 2.0 y pesos en safetensors, lo que facilita su inspección y reutilización como punto de partida para tareas similares de pick-and-place.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y transformer |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica basada en observaciones, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | lekiwi_client |
| Camaras | front, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (9,) |
| Salida de accion | action, shape (9,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las imágenes de las cámaras `front` y `wrist`) con un transformer que predice un chunk de acciones futuras en lugar de una sola acción. Esta predicción por bloques suaviza la política y mitiga el problema de la acumulación de errores típico de los métodos paso a paso. El modelo consume el estado del robot (9 dimensiones) junto con las dos imágenes de 640x480 y emite un vector de acción de 9 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `taeyeonc/lekiwi_pick_and_place`, compuesto por 35 episodios y 8752 fotogramas a 30 FPS de la tarea "pick a red cube and place it in the box". La configuración registrada es de 70.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, ni el número total de tokens o muestras procesadas más allá de los fotogramas indicados.

## Capacidades

- Generación de acciones de control robótico en forma de chunks a partir de observaciones multimodales (estado + dos cámaras).
- Percepción visual mediante dos cámaras: `front` (vista frontal) y `wrist` (vista de muñeca), ambas a 480x640.
- Ejecución de la tarea específica de recoger un cubo rojo y colocarlo en una caja.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Recogida y colocación de objetos en entornos controlados: el modelo ejecuta directamente la tarea "pick a red cube and place it in the box" sobre un robot LeKiwi, usando las cámaras `front` y `wrist` para localizar el cubo y la caja.
- Prototipado de pipelines de aprendizaje por imitación: sirve como referencia reproducible para validar la instalación de LeRobot, la calibración de hardware y el flujo completo de grabación, entrenamiento y despliegue.
- Base para fine-tuning en tareas de pick-and-place similares: al estar entrenado sobre 35 episodios y 8752 fotogramas, puede reentrenarse con `lerobot-train` sobre nuevos datasets del mismo tipo de robot y tarea.
- Automatización de laboratorio o demostraciones educativas: su tamaño reducido (0,2 GB, 51,7 M de parámetros) permite ejecutarlo en equipos modestos con GPU de consumo para demostraciones de robótica.
- Evaluación comparativa de métodos de imitación: ACT puede compararse frente a otras políticas de LeRobot (por ejemplo, diffusion policy) sobre el mismo dataset para medir tasas de éxito y latencia.
- Integración en flujos de investigación sobre action chunking: el modelo permite estudiar el efecto del tamaño del chunk y de la configuración de entrenamiento (70.000 pasos, batch 8, lr 1e-05) en el rendimiento de la política.
- Despliegue en robots LeKiwi con cámara dual: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en tiempo real durante una duración configurable (por ejemplo, 60 segundos) sin grabar episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, el modelo es muy ligero y probablemente se ejecuta con pocos GB de VRAM, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU utilizado.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (0,2 GB de repositorio y 51,7 M de parámetros), aunque no se indica un modelo concreto verificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible. La política opera a 30 FPS según la tasa de fotogramas del dataset, pero no se publican mediciones de latencia ni throughput en inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del ecosistema, LeRobot incluye otras políticas de imitación (por ejemplo, diffusion policy), pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("pick a red cube and place it in the box") y un único tipo de robot (`lekiwi_client`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación: la model card no reporta tasas de éxito en robot real, por lo que no hay evidencia publicada de su rendimiento en producción.
- Dependencia de la configuración de cámaras: las claves de observación (`front`, `wrist`) y la resolución 640x480 a 30 FPS deben coincidir exactamente con las usadas en el entrenamiento; cualquier cambio invalida la política.
- Dataset pequeño: 35 episodios y 8752 fotogramas pueden ser insuficientes para robustez ante variaciones de iluminación, posiciones de objetos o distractores.
- Sesgos conocidos: no disponibles en la información proporcionada; en políticas de imitación, los sesgos provienen de la distribución de los datos de teleoperación.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del dataset asociado.
- Caveat para producción: no se documentan medidas de seguridad, parada de emergencia ni límites de fuerza; el despliegue en robot real requiere supervisión y mecanismos de seguridad externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taeyeonc/act_lekiwi12_lekiwi_pick_and_place
- Dataset de entrenamiento: https://huggingface.co/datasets/taeyeonc/lekiwi_pick_and_place
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=taeyeonc/lekiwi_pick_and_place
