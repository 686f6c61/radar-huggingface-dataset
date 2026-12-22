# rbtrprjkt/m12-nut-tool_act100

## Resumen

`m12-nut-tool_act100` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) y publicada en Hugging Face por el usuario `rbtrprjkt` mediante la librería LeRobot. El modelo aprende a partir de datos de teleoperación y predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y suele mejorar las tasas de éxito en tareas de manipulación.

La política está especializada en una única tarea: coger una llave inglesa personalizada y apretar una tuerca M12. Se entrenó sobre el dataset `rbtrprjkt/m12-nut-tool_fasten_100`, con 100 episodios y 114 567 fotogramas a 30 FPS, y se diseñó para el robot `widowxai_follower_robot` con cuatro cámaras RGB (alta, baja, muñeca izquierda y muñeca derecha), además de sus versiones de profundidad.

El modelo tiene 51 736 199 parámetros, se distribuye en formato safetensors con licencia Apache 2.0 y ocupa 0,2 GB en el repositorio. Es relevante como ejemplo reproducible de un pipeline completo de imitación con LeRobot: grabación de datos, entrenamiento con ACT y despliegue en robot real mediante `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51 736 199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | `widowxai_follower_robot` |
| Entrada de estado | `observation.state`, shape `(21,)` |
| Entradas visuales | 4 cámaras RGB `(3, 480, 640)`: `cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist` (más versiones de profundidad) |
| Salida | `action`, shape `(7,)` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador de imágenes (típicamente ResNet) y un decodificador que genera un chunk de acciones futuras de una sola pasada. La predicción por chunks mitiga el problema de la acumulación de errores que aparece cuando se predice acción a acción, y permite una inferencia más rápida al reducir la frecuencia de reevaluación de la política. El modelo consume el estado del robot (21 dimensiones) y cuatro vistas RGB de 480x640, y produce un vector de acción de 7 dimensiones por paso.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `rbtrprjkt/m12-nut-tool_fasten_100`, compuesto por 100 episodios y 114 567 fotogramas a 30 FPS de la tarea "Pick the custom wrench tool and fasten the M12 nut". La configuración registrada es de 100 000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Control robótico por imitación para una tarea concreta de manipulación: coger una llave personalizada y apretar una tuerca M12.
- Predicción de chunks de acciones de 7 dimensiones a partir de estado del robot y cuatro cámaras RGB.
- Fusión de información visual multi-cámara (vista alta, baja y dos muñecas), con soporte para canales de profundidad en las cámaras registradas.
- Ejecución autónoma en bucle mediante `lerobot-rollout` sobre el robot `widowxai_follower_robot`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Automatización de una celda de montaje con tuerca M12: la política ejecuta la secuencia completa de coger la llave y apretar la tuerca sobre el robot `widowxai_follower_robot`, siempre que el entorno coincida con el del dataset de entrenamiento.
- Banco de pruebas para reproducir el pipeline de LeRobot: sirve para validar la instalación, la calibración de cámaras y el flujo `lerobot-rollout` antes de entrenar políticas propias.
- Punto de partida para fine-tuning con datos propios: al ser una política ACT con licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre un dataset nuevo para adaptarla a otra tarea de atornillado o a otra pieza.
- Investigación en aprendizaje por imitación: útil para comparar el rendimiento de ACT frente a otras políticas (diffusion policy, VLA) en una tarea de manipulación de contacto.
- Evaluación de robustez visual: al disponer de cuatro cámaras RGB y sus versiones de profundidad, permite estudiar el efecto de oclusiones, cambios de iluminación o posiciones de objeto en la tasa de éxito.
- Integración en demostraciones de laboratorio: el modelo se puede desplegar en un robot de escritorio para mostrar manipulación aprendida de datos teleoperados con una única instrucción textual de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros, el peso en fp32 ronda los 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer; el consumo real dependerá del tamaño de las imágenes de entrada (cuatro vistas de 480x640) y del batch.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; se recomienda una GPU con soporte CUDA para el entrenamiento (`--policy.device=cuda`).
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot real) y `lerobot-train` (reentrenamiento). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rbtrprjkt/m12-nut-tool_act100` (ACT) | 51,7 M | no aplica | sin resultados publicados | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | implementaciones en LeRobot y otros repos |
| Políticas VLA (p. ej. OpenVLA) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Pick the custom wrench tool and fasten the M12 nut") y un único tipo de robot (`widowxai_follower_robot`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede estimar su fiabilidad en producción.
- Dependencia del entorno: el rendimiento puede degradarse con cambios de iluminación, posiciones de objeto, distractores o cámaras distintas a las del dataset.
- Dependencia de la configuración de cámaras: los nombres de cámara deben coincidir exactamente con las claves de observación del entrenamiento (`cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist`).
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo de imitación hereda los sesgos y la distribución de los datos teleoperados.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo equivalente es la ejecución de acciones incorrectas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se conserven los avisos de copyright y la atribución correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/m12-nut-tool_act100
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/m12-nut-tool_fasten_100
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/m12-nut-tool_fasten_100
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
