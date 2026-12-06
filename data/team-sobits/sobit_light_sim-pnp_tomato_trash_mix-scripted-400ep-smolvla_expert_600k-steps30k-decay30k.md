# team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Esta ficha concreta es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el equipo team-sobits para una tarea robótica específica: lanzar una lata de tomate a una papelera. El modelo combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para controlar un manipulador móvil a partir de observaciones visuales y del estado del robot.

La arquitectura subyacente, descrita en el paper SmolVLA (arXiv:2506.01844), está diseñada para ser eficiente y desplegable en hardware de consumo, a diferencia de modelos VLA de gran escala como RT-2 o OpenVLA. Este fine-tuning concreto tiene 450 millones de parámetros y ha sido entrenado sobre un dataset sintético de 400 episodios (147.834 frames a 10 FPS) generado en simulación con política scripted.

Es relevante como ejemplo de flujo de trabajo de imitación robótica de extremo a extremo con LeRobot: recogida de datos, fine-tuning de un VLA preentrenado y despliegue en robot real mediante `lerobot-rollout`. No obstante, se trata de un modelo de nicho, con muy pocas descargas y sin evaluación publicada, por lo que debe tratarse como un artefacto experimental más que como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA, transformer con codificador visual y de lenguaje y decodificador de acciones |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; el modelo base es multilingüe pero no se especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | mobile_manipulator |
| Cámaras de entrada | head_camera (3, 480, 640), hand_camera (3, 480, 848) |
| Estado de observación | (11,) |
| Acción de salida | (11,) |
| Librería | lerobot 0.6.1 |
| Tamaño del repo | 4,8 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que procesa observaciones multimodales (imágenes de dos cámaras y vector de estado del robot de 11 dimensiones) y produce un vector de acción de 11 dimensiones. La arquitectura sigue el diseño del paper SmolVLA, orientado a reducir el coste computacional frente a VLA de mayor tamaño manteniendo un rendimiento competitivo en tareas de manipulación. El modelo base `lerobot/smolvla_base` se fine-tunea con aprendizaje por imitación supervisado sobre el dataset de la tarea.

El fine-tuning se realizó sobre el dataset `team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep`, compuesto por 400 episodios y 147.834 frames a 10 FPS, generados en simulación con una política scripted para la tarea "Throw the tomato can into the trash bin". La configuración de entrenamiento fue de 30.000 pasos, batch size 20, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al entrenamiento por imitación.

## Capacidades

- Control robótico de manipulación móvil: genera acciones de 11 dimensiones para un robot tipo `mobile_manipulator` a partir de observaciones visuales y de estado.
- Percepción visual multimodal: consume simultáneamente imágenes de cámara de cabeza y de mano con resoluciones distintas (480x640 y 480x848).
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica como texto ("Throw the tomato can into the trash bin").
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Ejecución en bucle cerrado a 10 FPS (frecuencia del dataset de entrenamiento).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking.
- Capacidades multilingües: no disponibles; el condicionamiento textual depende del modelo base y no se especifica.

## Casos de uso

- Automatización de tareas de recogida y descarte en entornos simulados: el modelo está entrenado específicamente para lanzar una lata de tomate a una papelera, por lo que sirve como referencia para pipelines de recogida de residuos en simulación antes de transferir a robot real.
- Base para fine-tuning en nuevas tareas de manipulación: al derivar de `lerobot/smolvla_base`, puede reutilizarse como punto de partida para otras tareas de pick-and-place con el mismo tipo de robot y cámaras.
- Validación de flujos de imitación con LeRobot: útil para probar el ciclo completo de `lerobot-train` y `lerobot-rollout` con un dataset sintético scripted de 400 episodios.
- Investigación en sim-to-real: permite estudiar la brecha entre políticas entrenadas en simulación y su despliegue en un manipulador móvil real con dos cámaras.
- Benchmarking de VLA compactos: con 450M de parámetros, sirve para comparar coste y comportamiento frente a VLA de mayor tamaño en tareas de manipulación acotadas.
- Docencia y prototipado rápido: su tamaño reducido y licencia Apache 2.0 facilitan su uso en cursos y laboratorios de robótica con hardware de consumo.
- Evaluación de robustez ante variaciones de posición, iluminación y distractores: aunque no hay resultados publicados, el modelo puede usarse para medir sensibilidad a cambios de escena en la tarea entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M de parámetros en safetensors (fp32) el modelo ronda los 1,8 GB de pesos, y en fp16/bf16 aproximadamente 0,9 GB, más el coste de los codificadores visuales y del estado de inferencia.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en precisión reducida.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), integración con el stack de Hugging Face y PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un VLA de control robótico.
- Latencia y throughput: no disponibles. El dataset se grabó a 10 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep-smolvla_expert_600k-steps30k-decay30k | 450M | no disponible | Manipulación móvil (lanzar lata a papelera) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA general para robótica | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en la información | no disponible | VLA general para manipulación | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para una única tarea ("Throw the tomato can into the trash bin") y un único tipo de robot (`mobile_manipulator`) con dos cámaras concretas; no generaliza a otras tareas sin fine-tuning.
- Sin evaluación publicada: la model card indica que no hay resultados de éxito en robot real, por lo que se desconoce su fiabilidad.
- Entrenado solo en simulación con política scripted: alta probabilidad de brecha sim-to-real y de sobreajuste a las condiciones del simulador.
- Dataset pequeño y sintético: 400 episodios y 147.834 frames, sin diversidad documentada de posiciones, iluminación o distractores.
- Riesgo de alucinación de acciones: como política de imitación, puede generar acciones fuera de distribución ante observaciones no vistas.
- Dependencia de las claves de observación: las cámaras deben nombrarse y configurarse exactamente como en el entrenamiento (`head_camera`, `hand_camera`) y con las resoluciones esperadas.
- Idiomas y sesgos: no documentados; el condicionamiento textual depende del modelo base y no se especifica su cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluación y la especificidad de la tarea desaconsejan su uso en producción sin validación propia.
- Frecuencia de control limitada a 10 FPS según el dataset, lo que puede ser insuficiente para tareas que requieran reactividad alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep-smolvla_expert_600k-steps30k-decay30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-400ep
