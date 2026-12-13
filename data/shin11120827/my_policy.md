# shin11120827/my_policy

## Resumen

`my_policy` es una política de aprendizaje por imitación entrenada con LeRobot y basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. En lugar de predecir acciones paso a paso, el modelo genera fragmentos cortos de acción (action chunks), lo que reduce el error de acumulación y suele mejorar la tasa de éxito en tareas de manipulación robótica real. El autor del repositorio es `shin11120827` y la política se ha entrenado sobre un dataset propio de teleoperación.

El modelo resuelve una tarea concreta y muy acotada: "Grab the black cube" (agarrar el cubo negro) con un robot de tipo `so_follower` (SO-100/101 follower de LeRobot) equipado con dos cámaras, una superior (`top`) y otra en la muñeca (`wrist`). Consume el estado articular de 6 dimensiones y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones.

Es relevante como ejemplo práctico de pipeline completo de robótica open source: grabación de datos, entrenamiento con ACT y despliegue en hardware real mediante la CLI de LeRobot. No es un modelo de lenguaje ni un modelo generativo de propósito general; es una política visuomotora especializada con 51,7 millones de parámetros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer encoder-decoder que predice un chunk de acciones futuras en lugar de una sola acción. Esta formulación, descrita en el paper arXiv:2304.13705, mitiga el problema de la covariate shift típico de las políticas de imitación paso a paso y permite un control más suave y estable en robots de bajo coste. La política consume dos cámaras (top y wrist) más el estado articular de 6 dimensiones, y emite acciones de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `shin11120827/record-test_20261210_145828`, compuesto por 21 episodios, 8.672 frames a 30 FPS y una única tarea ("Grab the black cube"). La configuración fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en una política de imitación supervisada.

## Capacidades

- Control visuomotor de un robot `so_follower` para la tarea de agarre de un cubo negro.
- Fusión de dos vistas de cámara (top y wrist) con el estado articular para generar acciones.
- Predicción de chunks de acción, lo que aporta suavidad y reduce el error acumulado.
- Ejecución autónoma mediante `lerobot-rollout` con la estrategia base.
- Reentrenamiento sencillo con `lerobot-train` sobre nuevos datasets.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de las dos cámaras de entrada.

## Casos de uso

- Demostración educativa de imitación visual: sirve para mostrar el flujo completo de LeRobot (grabación, entrenamiento, despliegue) en talleres y cursos de robótica.
- Prototipado de agarre pick-and-place: el modelo aprende a coger un cubo negro y puede adaptarse a variantes del mismo objeto recolocando el dataset.
- Base para fine-tuning en tareas de manipulación: al ser Apache 2.0 y tener 51,7 M de parámetros, se puede reentrenar rápidamente con nuevos episodios de teleoperación.
- Investigación en políticas de imitación: útil como línea base para comparar ACT frente a otros métodos (Diffusion Policy, VQ-BeT) en el mismo robot y dataset.
- Validación de hardware SO-100/101: permite verificar la calibración de cámaras y brazos antes de invertir en datasets mayores.
- Automatización de laboratorio de bajo coste: con un SO-100/101 y dos cámaras USB se puede desplegar una rutina de agarre repetitiva en entornos controlados.
- Benchmark interno de latencia y throughput: al ser un modelo pequeño, sirve para medir el rendimiento de la inferencia en distintas GPUs antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, MMLU, HumanEval ni métricas equivalentes, que por otra parte no aplican a una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros) más el coste de procesar dos imágenes de 480x640; en la práctica, menos de 4 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para inferencia de baja frecuencia, aunque no se recomienda para control en tiempo real.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: CLI de LeRobot (`lerobot-rollout`), integración con el ecosistema LeRobot; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a 30 FPS según el dataset, pero no se publican mediciones de latencia real en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `my_policy` (ACT) | 51,7 M | Agarre de cubo negro con SO follower | Apache 2.0 | Hugging Face, LeRobot |
| Diffusion Policy | no disponible | Políticas de imitación con difusión | no disponible | Repositorios de investigación |
| VQ-BeT | no disponible | Políticas de imitación con cuantización vectorial | no disponible | Repositorios de investigación |
| Otras políticas ACT en LeRobot Hub | variable | Manipulación con SO-100/101 | habitualmente Apache 2.0 | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación anterior es cualitativa y se basa en la categoría de método, no en resultados medidos.

## Limitaciones y advertencias

- Entrenada para una única tarea ("Grab the black cube") y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Dataset muy pequeño (21 episodios, 8.672 frames), lo que limita la robustez frente a cambios de iluminación, posición del objeto o distracciones.
- No hay evaluación publicada: se desconoce la tasa de éxito real en el robot.
- Depende de la calibración exacta de cámaras y brazos; pequeñas variaciones en la posición de las cámaras pueden degradar el rendimiento.
- Riesgo de sobreajuste al entorno de grabación; no se documentan técnicas de aumento de datos ni regularización específica.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, pero sí puede heredar sesgos del operador humano que teleoperó los episodios.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de LeRobot y de las dependencias (por ejemplo, el paper ACT).
- Para producción se recomienda validar en el robot objetivo, monitorizar la tasa de éxito y prever un mecanismo de parada de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shin11120827/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/shin11120827/record-test_20261210_145828
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
