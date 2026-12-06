# ROA157/readorstop_hj_model

## Resumen

El modelo `ROA157/readorstop_hj_model` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo desarrolla el usuario ROA157 y se distribuye a través de Hugging Face Hub usando la librería LeRobot. El modelo resuelve el problema de control robótico de manipulación a partir de demostraciones teleoperadas, mapeando observaciones multimodales (estado articular y tres cámaras) a comandos de acción de 6 dimensiones.

La política está especializada en el robot `omx_follower` y consume tres flujos visuales de 480x640 píxeles (muñeca, lateral y superior) junto con un vector de estado de 6 dimensiones. Con 51.668.614 parámetros, es un modelo compacto que cabe holgadamente en GPUs de consumo y está pensado para inferencia en tiempo real a 30 FPS. Su relevancia radica en ser un ejemplo reproducible de entrenamiento ACT con LeRobot 0.5.2, útil para quienes quieren replicar o adaptar flujos de aprendizaje por imitación en robótica de bajo coste.

El entrenamiento se realizó sobre el dataset `ROA157/readorstop_hj`, compuesto por 90 episodios y 126.127 fotogramas a 30 FPS, durante 50.000 pasos con batch de 8 y learning rate de 1e-5. No se han publicado resultados de evaluación en banco real ni tasas de éxito, por lo que su rendimiento efectivo en el robot no está validado públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje; ventana de observación definida por la configuración ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | omx_follower |
| Entradas | observation.state (6,), 3 cámaras 3x480x640 (wrist_cam, side_cam, top_cam) |
| Salidas | action (6,) |
| Libreria | lerobot 0.5.2 |
| Tamano del repo | 0.6 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformer que predice secuencias cortas de acciones (chunks) en lugar de una acción por paso, lo que reduce el error de acumulación y mejora la estabilidad del control. La arquitectura combina un codificador visual (procesa las tres cámaras de 480x640) con un codificador de estado y un decodificador transformer que emite los chunks de acción de 6 dimensiones. El modelo se entrenó con 50.000 pasos, batch size de 8, optimizador AdamW y learning rate de 1e-5, semilla 1000, sobre 90 episodios teleoperados (126.127 fotogramas a 30 FPS) del dataset `ROA157/readorstop_hj`.

No se documenta en la model card el número de tokens de entrenamiento (no aplica en el sentido de LLM), la composición detallada del dataset ni si hubo aumentos de datos o regularización específica. Tampoco se indica la configuración exacta del transformer (número de capas, dimensión de embeddings, número de cabezas) más allá del recuento total de parámetros. La innovación principal es el propio mecanismo de action chunking de ACT, que agrupa predicciones para suavizar el control y tolerar latencias de inferencia.

## Capacidades

- Control robótico de manipulación por imitación: genera comandos de acción de 6 dimensiones para el robot `omx_follower`.
- Percepción visual multimodal: integra tres cámaras simultáneas (muñeca, lateral y superior) a 480x640.
- Fusión estado-visión: combina el estado articular de 6 dimensiones con las imágenes para producir acciones.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que mejora la estabilidad frente a predicciones paso a paso.
- Ejecución en tiempo real: diseñado para inferencia a 30 FPS en el bucle de control del robot.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política puede ejecutar tareas de recogida y colocación de objetos sobre el robot `omx_follower` usando las tres cámaras para localizar y agarrar piezas, aprovechando el chunking para suavizar el movimiento.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar el efecto del número de episodios, la configuración de cámaras y el número de pasos de entrenamiento en el éxito de ACT.
- Prototipado rápido de políticas con LeRobot: al estar integrado en LeRobot 0.5.2, permite lanzar `lerobot-rollout` y validar el pipeline completo de despliegue en un robot real en minutos.
- Automatización de tareas de recogida en cinta o línea de montaje: con 90 episodios y 126.127 fotogramas, el modelo puede adaptarse a tareas repetitivas de recogida y traslado en entornos controlados.
- Base para fine-tuning en tareas específicas: al ser un checkpoint ACT entrenado, puede servir de inicialización para reentrenar con nuevos datasets y robots de la misma familia.
- Docencia y formación en robótica: útil como ejemplo práctico de entrenamiento y despliegue de políticas de imitación con hardware de bajo coste y GPUs de consumo.
- Evaluación comparativa de métodos de imitación: permite comparar ACT frente a otros métodos (Diffusion Policy, VQ-BeT) sobre el mismo dataset y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 207 MB de pesos, y en fp16 unos 103 MB. Con activaciones y tres flujos de imagen de 480x640, el consumo total estimado se sitúa en torno a 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 4 GB en adelante), siempre que se mantenga la latencia por debajo del periodo de control de 33 ms (30 FPS).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; la model card no reporta tiempos de inferencia. El diseño apunta a 30 FPS, pero no se confirma empíricamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROA157/readorstop_hj_model (ACT) | 51,7 M | Estado 6D + 3 cámaras 480x640 | Manipulación `omx_follower` | apache-2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | Estado + cámaras (configurable) | Manipulación ALOHA | no disponible | Paper + código |
| Diffusion Policy (Chi et al., 2023) | no disponible | Estado + cámaras | Manipulación | no disponible | Paper + código |
| VQ-BeT (Lee et al., 2024) | no disponible | Estado + cámaras | Manipulación | no disponible | Paper + código |

No se dispone de datos de rendimiento comparativo entre estos métodos sobre el mismo dataset y robot, por lo que la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en el robot `omx_follower` y en condiciones variables.
- Especialización estrecha: entrenado únicamente para el robot `omx_follower` y el dataset `ROA157/readorstop_hj`; no generaliza a otros robots sin reentrenamiento.
- Dataset pequeño: 90 episodios y 126.127 fotogramas son limitados para cubrir variaciones de iluminación, posiciones de objetos y distractores.
- Tarea vacía: el campo `task` está vacío en la model card, lo que puede afectar a la reproducibilidad y a la evaluación.
- Sesgos y alucinaciones: en el contexto de políticas de imitación, el riesgo se traduce en acciones erráticas o inseguras ante observaciones fuera de distribución.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no apto para tareas que requieran comprensión de instrucciones en lenguaje natural.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento antes de desplegarlo en producción.
- Dependencia de LeRobot 0.5.2: cambios de versión pueden romper la compatibilidad de carga y ejecución.
- Sin información sobre cuantización: no se documentan formatos alternativos a safetensors para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROA157/readorstop_hj_model
- Dataset de entrenamiento: https://huggingface.co/datasets/ROA157/readorstop_hj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ROA157/readorstop_hj
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
