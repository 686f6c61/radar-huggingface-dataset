# wwqcleverghost/v6-progcheck_mix35

## Resumen

v6-progcheck_mix35 es una política de control visuomotor entrenada con el framework LeRobot y publicada en Hugging Face por el usuario wwqcleverghost. Se trata de una implementación de Diffusion Policy, un enfoque que modela el control motor como un proceso generativo de difusión: en lugar de predecir una única acción, el modelo genera trayectorias de acción multimodales y suaves, lo que resulta especialmente útil en tareas de manipulación con contacto físico intenso. El repositorio tiene 271.332.028 parámetros en formato safetensors y ocupa 1,1 GB.

El modelo está etiquetado con el pipeline de robótica y entrenado sobre el dataset local wwqcleverghost/v6-handover-curated-cumprog, orientado a tareas de entrega de objetos (handover). Fue entrenado durante 40.000 pasos el 8 de noviembre de 2026 y publicado el 12 de noviembre de 2026. Su relevancia es acotada: se trata de un checkpoint experimental con 9 descargas y 0 likes, no de un modelo de propósito general.

A diferencia de los LLM, este modelo no procesa lenguaje ni genera texto: es una política de robótica que mapea observaciones visuales y propioceptivas a comandos de acción para un robot físico, en este caso el brazo SO-100 de LeRobot. La ficha siguiente documenta sus especificaciones, capacidades y limitaciones a partir de la información disponible en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 271.332.028 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 1,1 GB |
| Pipeline | robotics |
| Dataset de entrenamiento | wwqcleverghost/v6-handover-curated-cumprog (local, no publicado en HF) |
| Pasos de entrenamiento | 40.000 |
| Fecha de entrenamiento | 2026-11-08 |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, descrita en el paper arXiv:2303.04137. Este enfoque trata el control visuomotor como un proceso generativo: la política aprende a denoizar trayectorias de acción completas condicionadas en las observaciones, en lugar de predecir una acción puntual de forma regresiva. Esto permite representar distribuciones multimodales de acciones y producir movimientos suaves y coherentes en el tiempo, lo que mejora el rendimiento en tareas con contacto rico. La arquitectura concreta de la red (backbone visual, número de pasos de difusión, horizonte de predicción) no está detallada en la model card.

El entrenamiento se realizó con LeRobot durante 40.000 pasos sobre un dataset local de demostraciones de handover, no publicado en el Hub. No se especifica el número de episodios, la composición del dataset ni si se aplicaron técnicas de aumento de datos. La model card menciona el commit git 5c82a505 con "stage progress feedback", lo que sugiere un entrenamiento por fases con retroalimentación de progreso. No hay información sobre RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Control visuomotor de robots manipuladores: genera secuencias de acciones a partir de observaciones visuales y del estado del robot.
- Generación de trayectorias multimodales y suaves mediante difusión, adecuada para tareas de contacto.
- Ejecución de tareas de handover (entrega de objetos) según el dataset de entrenamiento.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- Compatible con el robot SO-100 (so100_follower) en los scripts de evaluación de la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los LLM.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.

## Casos de uso

- Manipulación robótica de entrega de objetos: el modelo se entrenó específicamente en un dataset de handover, por lo que puede ejecutar la secuencia de aproximación, agarre y entrega de un objeto a un humano o a otro brazo en un entorno controlado.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de Diffusion Policy en tareas de contacto, dado que el código de entrenamiento y evaluación es reproducible con LeRobot.
- Prototipado de políticas visuomotoras en laboratorio: con 271 millones de parámetros y 1,1 GB, se puede cargar en una GPU de gama media para experimentar con inferencia y ajuste fino sobre nuevos datasets.
- Evaluación comparativa de algoritmos de difusión: al estar publicado con licencia Apache 2.0, se puede usar como baseline en estudios sobre denoising y horizontes de predicción en robótica.
- Automatización de tareas repetitivas de pick-and-place en entornos de investigación: el modelo puede desplegarse en un SO-100 para tareas de recogida y colocación similares a las del dataset de entrenamiento.
- Docencia y formación en robótica con LeRobot: el repositorio incluye comandos de entrenamiento y evaluación que permiten reproducir el flujo completo en un curso práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 271 millones de parámetros en fp32 el peso ronda 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de 8 GB o menos, aunque el consumo real depende del backbone visual y del número de pasos de difusión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060, RTX 4060 o superior debería ser suficiente para inferencia; para entrenamiento se recomienda una GPU con al menos 16-24 GB (RTX 4090, A100, H100) según el tamaño del lote y la resolución de las imágenes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: LeRobot (lerobot-train, lerobot-record), con soporte de CUDA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput: no disponibles. La latencia vendrá determinada por el número de pasos de denoising y la frecuencia de control del robot, no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-progcheck_mix35 | 271.332.028 | no aplica | no disponible | Apache 2.0 | Hugging Face (9 descargas) |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas publicadas para este checkpoint concreto. La comparación con alternativas de la misma categoría (otras políticas de LeRobot) no es posible con la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 9 descargas y 0 likes: no hay evidencia de validación externa ni de uso en producción.
- Entrenado sobre un dataset local no publicado, lo que impide reproducir el entrenamiento y auditar la composición de los datos.
- Especializado en tareas de handover: su generalización a otras tareas de manipulación es limitada y no está documentada.
- No procesa lenguaje ni imágenes de propósito general; no es un LLM y no debe evaluarse con benchmarks de texto.
- Riesgo de sobreajuste al entorno de entrenamiento (posición de cámara, iluminación, tipo de objeto) no cuantificado.
- No se documentan sesgos, pero al ser un modelo robótico los sesgos se manifiestan como fallos de generalización física, no como sesgos sociales.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías y de documentación técnica desaconseja su uso en producción sin validación previa.
- No hay información sobre latencia, frecuencia de control ni seguridad física; cualquier despliegue en un robot real requiere protocolos de parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-progcheck_mix35
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento (referenciado, no publicado): wwqcleverghost/v6-handover-curated-cumprog
