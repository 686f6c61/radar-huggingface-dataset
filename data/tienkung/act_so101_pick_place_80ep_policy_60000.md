# Tienkung/act_so101_pick_place_80ep_policy_60000

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, `Tienkung/act_so101_pick_place_80ep_policy_60000`, es una política entrenada con LeRobot sobre el robot `so_follower` (SO-101) para la tarea de coger una caja pequeña y moverla a una posición objetivo.

El modelo ha sido entrenado con 80 episodios de teleoperación (53.176 fotogramas a 30 FPS) durante 60.000 pasos con un batch size de 8, optimizador AdamW y learning rate de 1e-05. Los pesos ocupan aproximadamente 0,2 GB y suman 51.668.614 parámetros, lo que lo hace ligero y desplegable en hardware modesto.

Es relevante porque ejemplifica el flujo completo de LeRobot para robótica de bajo coste: un brazo SO-101, una única cámara lateral y un dataset pequeño permiten obtener una política de imitación funcional. No obstante, el autor no ha publicado resultados de evaluación en robot real, por lo que su tasa de éxito es desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica como cadena fija) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (encoder de imágenes de la cámara `side` con entrada 3x1080x1920) con un transformer que fusiona la observación del estado del robot (vector de 6 dimensiones) y genera un chunk de acciones de 6 dimensiones. La predicción por chunks, en lugar de paso a paso, es la innovación central del método: el modelo emite varias acciones futuras de golpe, lo que reduce el error compounding típico de las políticas de imitación y suaviza la ejecución.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Tienkung/so101_pick_place_80ep` (80 episodios, 53.176 fotogramas, 30 FPS, tarea "Pick up a small box and move it to the target position"). Se usaron 60.000 pasos, batch size 8, AdamW, learning rate 1e-05 y semilla 1000. No se documenta uso de RLHF, DPO ni aumento de datos; es aprendizaje por imitación supervisado puro a partir de teleoperación.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el brazo SO-101 (`so_follower`).
- Percepción visual monocámara: consume imágenes de una cámara lateral (`observation.images.side`).
- Predicción de chunks de acción: emite secuencias cortas de acciones para ejecución suave.
- Ejecución de una tarea concreta: coger una caja pequeña y depositarla en una posición objetivo.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la tarea de recogida y depósito de una caja pequeña sobre el SO-101 con una sola cámara, usando `lerobot-rollout` con `--strategy.type=base` para pruebas de 60 segundos.
- Prototipado de políticas de imitación: servir como punto de partida para reentrenar con `lerobot-train` sobre datasets propios y comparar curvas de aprendizaje con la configuración documentada (60k pasos, lr 1e-05).
- Benchmark de referencia para SO-101: usar esta política como baseline en experimentos de manipulación con el mismo robot y cámara lateral.
- Educación y formación en robótica: demostrar el ciclo completo teleoperación-dataset-entrenamiento-despliegue con hardware de bajo coste.
- Investigación en action chunking: evaluar el efecto del tamaño de chunk y del número de episodios en la estabilidad de la política.
- Pruebas de robustez visual: analizar cómo afectan cambios de iluminación, posición de la caja o distracciones a una política entrenada con 80 episodios y una única vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito en robot real ni métricas de pérdida reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 dado el tamaño del repo (0,2 GB) y los 51,7 M de parámetros; en la práctica, el cuello de botella es el procesamiento de imágenes 1080x1920.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para inferencia a baja frecuencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660 en adelante).
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se publican pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, la cámara y el hardware de inferencia. El control se ejecuta a 30 FPS según la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tienkung/act_so101_pick_place_80ep_policy_60000 | 51,7 M | Estado 6D + imagen 3x1080x1920 | Pick-and-place SO-101 | no disponible | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | variable | Estado + imágenes | Manipulación diversa | según repo | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable | Estado + imágenes | Manipulación | según repo | Repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, entradas y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que no se puede garantizar su funcionamiento fuera del entorno de entrenamiento.
- Dataset pequeño: 80 episodios y una sola cámara limitan la generalización a nuevas posiciones, iluminación u objetos.
- Tarea única: la política está especializada en "Pick up a small box and move it to the target position"; no es reutilizable para otras tareas sin reentrenar.
- Dependencia de calibración: requiere que el robot y la cámara estén calibrados y que los nombres de cámara coincidan con `observation.images.side`.
- Licencia no especificada: la model card indica "More Information Needed", lo que impide confirmar el uso comercial.
- Riesgo de sobreajuste al entorno: al entrenarse con teleoperación, puede fallar ante distribuciones visuales distintas (fondo, luz, oclusiones).
- Sin soporte de lenguaje: la tarea se pasa como cadena fija; no interpreta instrucciones variables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tienkung/act_so101_pick_place_80ep_policy_60000
- Dataset: https://huggingface.co/datasets/Tienkung/so101_pick_place_80ep
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Tienkung/so101_pick_place_80ep
