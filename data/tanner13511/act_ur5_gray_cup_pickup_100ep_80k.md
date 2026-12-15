# tanner13511/act_ur5_gray_cup_pickup_100ep_80k

## Resumen

`act_ur5_gray_cup_pickup_100ep_80k` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario tanner13511 en Hugging Face y entrenada con la librería LeRobot. El modelo está especializado en una tarea robótica concreta: la recogida de una taza gris con un brazo robótico UR5 en simulación. No es un modelo de lenguaje, sino un checkpoint de robótica (pipeline `robotics`) que predice fragmentos de acciones a partir de observaciones, en lugar de acciones individuales.

El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.629.703 parámetros de pesos completos. Se entrenó sobre el dataset `tanner13511/ur5_sim_gray_cup_pickup_1209`, con 100 episodios y 80.000 pasos de entrenamiento según el nombre del repositorio. La licencia es Apache 2.0, lo que permite uso comercial y modificación.

Su relevancia es limitada fuera de su tarea: se trata de un experimento de simulación con 0 descargas y 0 likes en el momento de la consulta, útil como referencia para reproducir pipelines de ACT con LeRobot sobre un UR5, no como política generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), política de imitación con encoder de visión y decoder transformer |
| Parametros totales | 51.629.703 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un encoder visual (procesa las observaciones de cámara) con un transformer que genera la secuencia de acciones; el checkpoint se entrenó con LeRobot sobre el dataset `ur5_sim_gray_cup_pickup_1209`.

Según el nombre del repositorio, el entrenamiento cubre 100 episodios y 80.000 pasos. No se dispone de información sobre composición del dataset, aumentos de datos, uso de RLHF/DPO (no aplica en imitación supervisada) ni detalles de la configuración de entrenamiento (learning rate, batch size, número de cámaras). El autor no publica métricas de éxito ni curvas de entrenamiento en la model card.

## Capacidades

- Predicción de chunks de acciones para control robótico de un brazo UR5 en simulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales mediante encoder de visión.
- Ejecución de una tarea concreta: recogida de una taza gris.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos ACT: sirve como checkpoint de referencia para validar un pipeline de LeRobot con un UR5 simulado antes de entrenar políticas propias.
- Evaluación de políticas de imitación: permite comparar la tasa de éxito de ACT frente a otras políticas (Diffusion Policy, SmolVLA) en la misma tarea de recogida de taza.
- Base para fine-tuning: el checkpoint puede reutilizarse como inicialización para tareas de pick-and-place similares con el mismo robot y configuración de cámara.
- Docencia e investigación en robótica: ejemplo práctico de entrenamiento por imitación con datos teleoperados y chunking de acciones.
- Validación de infraestructura de simulación: comprobar que el entorno UR5 y el pipeline de datos producen políticas que convergen.
- Benchmark interno de latencia: medir el coste de inferencia de ACT en el hardware disponible antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y pesos safetensors de 0,2 GB, la inferencia en fp32 requeriría aproximadamente 0,2-0,3 GB de VRAM, pero es una estimación, no un dato del autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,2 GB), aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con el ecosistema Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_ur5_gray_cup_pickup_100ep_80k | 51,6 M | no aplica | Pick de taza gris con UR5 (sim) | Apache 2.0 | Hugging Face, 0 descargas |
| Diffusion Policy (LeRobot) | no disponible | no aplica | Políticas de imitación robótica | no disponible | Integrado en LeRobot |
| SmolVLA (Hugging Face) | no disponible | no aplica | Política VLA generalista | no disponible | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | Pick-and-place ALOHA | no disponible | Paper + código de referencia |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para recoger una taza gris con un UR5 en simulación; no generaliza a otras tareas, objetos ni robots.
- Entrenado en simulación: el rendimiento en un robot real no está validado y probablemente degrade por la brecha sim-a-real.
- Dataset pequeño: 100 episodios es una muestra reducida; el riesgo de sobreajuste y de baja robustez ante variaciones de iluminación o posición es alto.
- Sin métricas publicadas: no hay tasa de éxito, curvas de pérdida ni evaluación en el Hub, por lo que no se puede verificar su calidad.
- Sin información de sesgos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones de acción erróneas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanner13511/act_ur5_gray_cup_pickup_100ep_80k
- Dataset de entrenamiento: https://huggingface.co/datasets/tanner13511/ur5_sim_gray_cup_pickup_1209
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
