# YoyoWu/diffusion_cup_v3

## Resumen

YoyoWu/diffusion_cup_v3 es una política de control visuomotor entrenada con el marco LeRobot de Hugging Face para una tarea concreta de manipulación robótica: el apilado de vasos (cup stacking). No es un modelo de lenguaje ni un modelo fundacional generalista, sino una política de imitación basada en Diffusion Policy, un enfoque que trata el control motor como un proceso generativo de difusión y produce trayectorias de acción suaves y multimodales, especialmente adecuadas para tareas con contacto físico rico.

El modelo se distribuye en formato safetensors con 266.802.560 parámetros y un tamaño de repositorio de 1,1 GB. Está etiquetado con el pipeline `robotics`, la librería `lerobot` y el dataset de entrenamiento YoyoWu/cup_stacking_v3, bajo licencia Apache 2.0. Fue creado y actualizado el 14 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia es acotada y práctica: sirve como referencia reproducible de un pipeline completo de entrenamiento y evaluación en LeRobot para una tarea de manipulación concreta, y como punto de partida para quien quiera replicar el flujo con su propio robot SO-100 o datasets propios. No debe confundirse con un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión, integrada en LeRobot) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue el enfoque Diffusion Policy descrito en el paper arXiv:2303.04137: en lugar de predecir una acción única de forma determinista, modela la distribución de secuencias de acciones mediante un proceso de difusión condicionado por observaciones visuales y el estado del robot. Esto permite generar trayectorias multimodales y suaves, lo que resulta ventajoso en tareas de manipulación con contacto, como apilar objetos.

El entrenamiento se realizó con LeRobot sobre el dataset YoyoWu/cup_stacking_v3, un conjunto de demostraciones de la tarea de apilado de vasos. La model card no detalla el número de episodios, la composición exacta del dataset, la resolución de las cámaras ni si se aplicaron técnicas de aumento de datos o ajuste fino adicional. Tampoco se especifica si hubo entrenamiento con refuerzo o preferencias; se trata de aprendizaje por imitación supervisado a partir de demostraciones.

## Capacidades

- Generación de trayectorias de acción visuomotoras para control robótico de manipulación.
- Ejecución de la tarea específica de apilado de vasos (cup stacking) para la que fue entrenada.
- Producción de acciones suaves y multimodales gracias al muestreo por difusión.
- Integración con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- Compatibilidad con robots tipo SO-100 (el ejemplo de la model card usa `so100_follower`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Replicación de experimentos de Diffusion Policy: sirve como checkpoint de referencia para comparar resultados de apilado de vasos con otras políticas entrenadas en LeRobot.
- Evaluación en robot real SO-100: mediante `lerobot-record` con `--policy.path` apuntando a este checkpoint, se pueden grabar episodios de evaluación y medir la tasa de éxito en la tarea.
- Base para ajuste fino con datos propios: partiendo de estos pesos, un equipo puede adaptar la política a variaciones de la tarea (distintos vasos, posiciones o iluminación) con un dataset propio.
- Docencia y formación en robótica de imitación: el flujo completo de entrenamiento y evaluación documentado en la model card es un ejemplo didáctico de un pipeline de aprendizaje por imitación.
- Prototipado de manipulación con contacto: la naturaleza generativa de la política la hace útil para estudiar el comportamiento en tareas donde el contacto físico es crítico.
- Referencia para benchmarking interno: permite comparar el rendimiento de políticas propias frente a una implementación estándar de Diffusion Policy en LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 266,8 millones de parámetros, el peso en precisión completa ronda 1,1 GB, por lo que debería caber en GPUs de consumo con memoria moderada, aunque no se confirma.
- GPU recomendadas: no disponibles; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de pesos, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) con backend CUDA; no se documentan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v3 | 266.802.560 | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Es una política específica para una única tarea (apilado de vasos) y un entorno concreto; no generaliza a otras tareas sin reentrenamiento o ajuste fino.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades multilingües.
- No se documentan sesgos, pero al entrenarse con un dataset pequeño y específico puede heredar las condiciones de captura (iluminación, posición de cámara, tipo de vasos) y fallar fuera de ellas.
- Riesgo de sobreajuste al dataset de demostraciones; la variabilidad del entorno real puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No hay información sobre cuantización, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en tiempo real.
- El repositorio no registra descargas ni validación comunitaria; conviene evaluar el checkpoint antes de usarlo en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/YoyoWu/cup_stacking_v3
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
