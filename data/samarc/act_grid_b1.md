# SamarC/act_grid_b1

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. Este repositorio concreto, `SamarC/act_grid_b1`, es una política entrenada con LeRobot sobre el robot SO-101 (tipo `so_follower`) para una tarea específica: coger un bloque rojo y colocarlo en la posición B1 de una cuadrícula.

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras aptas para inferencia en tiempo real. Consume observaciones de estado (vector de 6 dimensiones) e imagen frontal (3x480x640) y produce acciones de 6 dimensiones. Fue entrenado durante 20.000 pasos con un batch size de 8 sobre un dataset de 50 episodios y 24.520 frames a 30 FPS.

Es relevante ahora porque forma parte del ecosistema LeRobot de Hugging Face, que está democratizando el entrenamiento y despliegue de políticas robóticas con herramientas estandarizadas. Sin embargo, se trata de una política de tarea única, sin resultados de evaluación publicados y con un dataset muy reducido, por lo que su utilidad práctica está limitada al escenario exacto para el que fue entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice secuencias de acciones (chunks) a partir de observaciones multimodales. La política combina un encoder visual (procesa la imagen frontal de 3x480x640) con un encoder de estado (vector de 6 dimensiones) y un decoder que genera chunks de acciones de 6 dimensiones. Esta formulación por chunks, descrita en el paper arXiv:2304.13705, mitiga el problema de compounding errors típico de las políticas que predicen paso a paso.

El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-5, con semilla 1000. El dataset `SamarC/so101_grid_b1` contiene 50 episodios y 24.520 frames a 30 FPS para una única tarea: "Pick up the red block and place it in B1". No se documenta uso de RLHF, DPO ni aumento de datos; es imitación supervisada pura sobre teleoperación.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el robot SO-101.
- Percepción visual: procesa una cámara frontal a 480x640 y 30 FPS.
- Aprendizaje por imitación: reproduce la tarea de coger un bloque rojo y colocarlo en B1.
- Predicción por chunks: emite secuencias cortas de acciones en lugar de pasos individuales.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades cognitivas.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de coger el bloque rojo y depositarlo en B1 sobre una cuadrícula, adecuada para experimentos de manipulación controlada con el SO-101.
- Base para fine-tuning en tareas similares: al estar entrenada con LeRobot, puede servir como punto de partida para reentrenar con `lerobot-train` sobre nuevos datasets de pick-and-place.
- Docencia y prototipado en robótica de imitación: su tamaño reducido (51,7 M de parámetros, 0,2 GB) permite iterar rápidamente en entornos académicos con hardware modesto.
- Validación de pipelines de teleoperación: útil para comprobar el flujo completo de grabación de datos, entrenamiento y despliegue con LeRobot 0.6.1.
- Benchmark interno de políticas ACT: sirve como referencia de línea base para comparar nuevas políticas sobre el mismo robot y tarea.
- Demostraciones de inferencia en tiempo real: al consumir una sola cámara y un estado de 6 dimensiones, la latencia es baja y puede ejecutarse en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original (51,7 M de parámetros, ~0,2 GB de pesos), más overhead del encoder visual; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo es tan pequeño que la GPU no es el cuello de botella.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path=SamarC/act_grid_b1`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del robot, la cámara y el hardware, pero el tamaño del modelo sugiere inferencia en tiempo real a 30 FPS en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamarC/act_grid_b1 | 51,7 M | Pick-and-place bloque rojo en B1 (SO-101) | no aplica | apache-2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | Manipulación con SO-100/SO-101 | no aplica | apache-2.0 (típico) | Hugging Face |
| Diffusion Policy (referencia) | variable | Manipulación por imitación | no aplica | variable | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: solo ha sido entrenada para "Pick up the red block and place it in B1"; no generaliza a otras tareas ni posiciones sin reentrenamiento.
- Dataset muy reducido: 50 episodios y 24.520 frames, lo que limita la robustez frente a variaciones de iluminación, posición de objetos o distracciones.
- Sin evaluación publicada: no hay tasas de éxito documentadas, por lo que se desconoce su fiabilidad real en el robot.
- Dependencia de hardware específico: requiere un robot SO-101 (`so_follower`) y una cámara frontal con la configuración exacta de observación.
- Sin capacidades lingüísticas: no es un modelo de texto; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de sobreajuste al entorno de grabación: cambios en la mesa, el bloque o la iluminación pueden degradar el rendimiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin datos de sesgos: no aplica en el sentido de LLM, pero puede heredar sesgos de la teleoperación humana (por ejemplo, trayectorias subóptimas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamarC/act_grid_b1
- Dataset de entrenamiento: https://huggingface.co/datasets/SamarC/so101_grid_b1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamarC/so101_grid_b1
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
