# shin11120827/my_policy

## Resumen

`my_policy` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers), publicada en Hugging Face por el usuario `shin11120827` mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que, a partir del estado de las articulaciones y de dos cámaras (vista superior y vista de muñeca), predice directamente comandos de acción de 6 dimensiones para un robot seguidor de tipo `so_follower` (SO-100/SO-101). El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors.

El modelo se entrenó para una única tarea concreta: "Grab the black cube" (agarrar el cubo negro). El dataset de entrenamiento contiene solo 5 episodios y 1994 fotogramas a 30 FPS, lo que lo convierte en una prueba de concepto más que en un sistema listo para producción. Se entrenó durante 2000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5, usando LeRobot 0.6.2.

Su relevancia es la de un ejemplo reproducible del flujo completo de LeRobot: grabación de datos con teleoperación, entrenamiento de una política ACT y despliegue en robot real mediante `lerobot-rollout`. No hay resultados de evaluación publicados ni métricas de éxito, por lo que debe tratarse como un artefacto de demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` (3x480x640 cada una) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Dataset de entrenamiento | `shin11120827/record-test_20261210_141451` |
| Episodios / fotogramas | 5 episodios / 1994 fotogramas a 30 FPS |
| Tarea entrenada | "Grab the black cube" |
| Pasos de entrenamiento | 2000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso de tiempo, el modelo predice un chunk corto de acciones futuras, lo que reduce el error de acumulación y estabiliza el control. La arquitectura combina un codificador visual (que procesa las dos imágenes de 3x480x640) con un transformer que fusiona la observación del estado de las articulaciones y genera el chunk de acciones de 6 dimensiones. El repositorio contiene 51.668.614 parámetros en safetensors.

El entrenamiento se realizó íntegramente con datos de teleoperación del dataset `record-test_20261210_141451`: 5 episodios, 1994 fotogramas a 30 FPS, una sola tarea ("Grab the black cube"). No se documenta composición del dataset, número de tokens (no aplica), ni uso de RLHF/DPO (no aplica a aprendizaje por imitación). La configuración reportada es de 2000 pasos, batch size 8, AdamW y learning rate 1e-5 con semilla 1000 sobre LeRobot 0.6.2. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico por imitación: predice chunks de acciones de 6 dimensiones a partir de estado de articulaciones e imágenes.
- Percepción visual multi-cámara: procesa simultáneamente vista superior (`top`) y vista de muñeca (`wrist`) a 480x640.
- Ejecución de una tarea específica de manipulación: agarrar un cubo negro.
- Despliegue en robot real mediante `lerobot-rollout` con estrategia `base` (sin grabación de episodios).
- Reentrenamiento reproducible con `lerobot-train` sobre el mismo dataset u otros.
- Integración con el ecosistema LeRobot (visualización de dataset, CLI, checkpoints).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, thinking mode, visión general, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Demostración de pipeline completo de LeRobot: sirve para validar la instalación, la calibración del robot `so_follower` y el flujo `lerobot-rollout` antes de entrenar políticas propias.
- Prueba de concepto de manipulación pick-and-place: el modelo ejecuta la tarea "Grab the black cube" en un entorno controlado, útil para verificar hardware y cámaras.
- Base para fine-tuning con datos propios: al ser ACT con 51,6 M de parámetros y licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre nuevos datasets de teleoperación.
- Docencia y formación en aprendizaje por imitación: ejemplo mínimo (5 episodios, 1994 fotogramas) para explicar ACT, chunking de acciones y el bucle observación-acción.
- Benchmark interno de hardware robótico: comparar latencia y estabilidad del control entre distintas GPUs o configuraciones de cámara usando esta política como carga fija.
- Validación de datasets de teleoperación: comprobar si un dataset nuevo (formato LeRobot) es suficiente para que una política ACT converja en una tarea sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la VRAM dominante la determinan las activaciones del codificador visual sobre dos imágenes de 3x480x640.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente en fp32, aunque no hay cifras publicadas.
- ¿Cabe en GPU de consumo? Sí, por el reducido número de parámetros, aunque no se documenta el consumo real ni la GPU mínima probada.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con estrategia `base`; el modelo se carga vía `--policy.path=shin11120827/my_policy`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles. El bucle de control opera a 30 FPS según el dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shin11120827/my_policy` (ACT) | 51.668.614 | no aplica (chunk de acciones) | "Grab the black cube" | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | variable | no aplica | tareas de manipulación | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (LeRobot) | variable | no aplica | manipulación visomotora | Apache 2.0 | Hugging Face / LeRobot |
| SmolVLA (LeRobot) | no disponible en esta ficha | no aplica | manipulación generalista | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado con solo 5 episodios y 1994 fotogramas: altísima probabilidad de sobreajuste y de fallo ante cambios mínimos de posición, iluminación o distractores.
- Una única tarea ("Grab the black cube"): no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito.
- Dependencia del hardware exacto: robot `so_follower` y cámaras `top`/`wrist` con nombres y calibración concretos; cambiar la configuración invalida la política.
- Sesgos conocidos: no documentados, pero al derivar de teleoperación humana hereda los sesgos del operador y de las posiciones demostradas.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí de acciones erráticas fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Para producción: no recomendable sin reentrenamiento con un dataset amplio y evaluación sistemática en robot real.

## Enlaces

- Hugging Face: https://huggingface.co/shin11120827/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/shin11120827/record-test_20261210_141451
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=shin11120827/record-test_20261210_141451
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
