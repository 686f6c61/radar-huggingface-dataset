# team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-300ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado originalmente por Hugging Face y publicado en el paper arXiv:2506.01844. Este repositorio concreto, alojado por team-sobits, es un ajuste fino del modelo base `lerobot/smolvla_base` orientado a una tarea robótica específica: lanzar una lata de tomate a una papelera en un entorno simulado. El modelo consume observaciones multimodales (estado del robot y dos cámaras) y produce comandos de acción de 11 dimensiones para un manipulador móvil.

El modelo resuelve el problema del control robótico por imitación: en lugar de programar manualmente una política de control, se entrena una red neuronal que aprende a partir de demostraciones. Con 450 millones de parámetros, SmolVLA está diseñado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios con presupuesto limitado. La relevancia actual radica en la tendencia hacia modelos VLA pequeños y eficientes que puedan desplegarse en robots reales sin infraestructura de datacenter.

Este checkpoint concreto se entrenó durante 30.000 pasos sobre un dataset de 300 episodios y 111.027 frames a 10 FPS, partiendo del modelo base preentrenado. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en transformer, derivada de SmolVLA |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tipo de robot | mobile_manipulator |
| Entradas | observation.state (11,), head_camera (3, 480, 640), hand_camera (3, 480, 848) |
| Salidas | action (11,) |
| Modelo base | lerobot/smolvla_base |
| Tamaño del repositorio | 4,8 GB |
| Tarea | "Throw the tomato can into the trash bin" |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones. El modelo procesa observaciones multimodales (imágenes de dos cámaras y el estado propioceptivo del robot) y genera directamente un vector de acciones de 11 dimensiones. El diseño prioriza la eficiencia computacional para permitir inferencia en hardware de consumo, a diferencia de modelos VLA más grandes que requieren GPUs de datacenter.

El entrenamiento de este checkpoint se realizó mediante ajuste fino supervisado (behavior cloning) sobre el dataset `sobit_light_sim-pnp_tomato_trash_mix-scripted-300ep`, compuesto por 300 episodios y 111.027 frames capturados a 10 FPS. La configuración de entrenamiento incluye 30.000 pasos, batch size de 20, optimizador AdamW con learning rate de 1e-4 y semilla 1000, usando LeRobot 0.6.1. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras variantes de alineación, lo cual es esperable en modelos de imitación robótica donde el objetivo es reproducir demostraciones.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 11 dimensiones para un manipulador móvil a partir de observaciones visuales y propioceptivas.
- Percepción visual multimodal: procesa simultáneamente dos flujos de cámara (cabeza y mano) con resoluciones de 480x640 y 480x848 respectivamente.
- Ejecución de tareas de pick-and-place: entrenado específicamente para la tarea de lanzar una lata de tomate a una papelera.
- Integración con LeRobot: compatible con el ecosistema de entrenamiento e inferencia de LeRobot, incluyendo comandos CLI para rollout y entrenamiento.
- Despliegue en hardware de consumo: el tamaño de 450M parámetros permite inferencia en GPUs consumer.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es una política de control, no un modelo generativo de texto.
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje natural de forma general, solo la instrucción de tarea asociada al dataset.

## Casos de uso

- Automatización de tareas de recogida de residuos en simulación: el modelo puede controlar un manipulador móvil simulado para recoger objetos y depositarlos en contenedores, sirviendo como base para pipelines de reciclaje automatizado en entornos simulados antes del despliegue real.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de behavior cloning, permitiendo a investigadores comparar arquitecturas VLA y estrategias de aumento de datos sobre una tarea reproducible.
- Generación de datos sintéticos para entrenamiento: el modelo puede ejecutarse en bucle en simulación para generar trayectorias adicionales que alimenten el entrenamiento de políticas más robustas.
- Benchmarking de frameworks robóticos: al ser un checkpoint de LeRobot, permite evaluar el rendimiento de distintas versiones del framework, configuraciones de hardware y estrategias de despliegue sobre una tarea estandarizada.
- Prototipado rápido de políticas robóticas: equipos con robots `mobile_manipulator` pueden usar el modelo como línea base para validar su pipeline de percepción y control antes de invertir en entrenamiento desde cero.
- Educación y demostraciones: el modelo es adecuado para demostrar conceptos de VLA e imitación en cursos y talleres, dado su tamaño reducido y su integración con herramientas open source.
- Transferencia a tareas similares: aunque entrenado para una tarea concreta, el checkpoint puede servir como inicialización para fine-tuning en tareas relacionadas de manipulación móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política. No se dispone de tasas de éxito, métricas de precisión de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en fp32 se estiman aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y buffers de imagen.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo, es probable que funcione en GPUs consumer, pero no se confirma.
- ¿Cabe en GPU consumer?: el diseño de SmolVLA apunta a hardware de consumo según el paper, pero no se detalla qué modelos concretos son compatibles.
- Opciones de despliegue: LeRobot (comando `lerobot-rollout` con `--policy.path`), integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`).
- Latencia y throughput: no disponibles. No se han publicado mediciones de latencia de inferencia ni de frecuencia de control alcanzable.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (este checkpoint) | 450M | VLA para manipulación móvil | no disponible | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA base preentrenado | no disponible | Apache 2.0 | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | variable | Políticas de imitación | no aplica | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea y un entorno: la política solo ha visto demostraciones de "lanzar una lata de tomate a la papelera" en simulación; no se espera generalización a otras tareas u objetos sin fine-tuning.
- Sin resultados de evaluación: no hay evidencia publicada de tasa de éxito ni de robustez, lo que impide validar su rendimiento real.
- Dependencia de la configuración de cámaras: las cámaras de entrada deben coincidir con los nombres y resoluciones del entrenamiento (`head_camera` 480x640, `hand_camera` 480x848); desviaciones pueden degradar el rendimiento.
- Dependencia del tipo de robot: diseñado para `mobile_manipulator` con estado de 11 dimensiones; no es directamente transferible a otras morfologías.
- Riesgo de sobreajuste al entorno simulado: al entrenarse en simulación, puede sufrir la brecha sim-to-real si se despliega en un robot físico.
- Sin datos sobre sesgos: no se ha documentado ningún análisis de sesgos, aunque en robótica el concepto aplica de forma distinta a los LLM.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre cuantización: no se documentan formatos alternativos a safetensors para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-300ep-smolvla_expert_600k-steps30k-decay30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-300ep
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-300ep
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Documentación de entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
