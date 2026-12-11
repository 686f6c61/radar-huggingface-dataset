# Noir218/act_so101_task1_gpu

## Resumen
El modelo `Noir218/act_so101_task1_gpu` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. Lo desarrolla el usuario Noir218 y se distribuye a través de Hugging Face Hub dentro del ecosistema LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face. No es un modelo de lenguaje: es un controlador visuomotor que mapea observaciones (estado articular de 6 dimensiones e imagen frontal de 480x640) a acciones de 6 dimensiones para un robot SO-101 (tipo `so_follower`).

El modelo resuelve una tarea concreta de manipulación: "Pick up the block and place it in the box" (coger el bloque y colocarlo en la caja). Se entrenó con 50 episodios de teleoperación (29.912 fotogramas a 30 FPS) durante 20.000 pasos con batch de 8, optimizador AdamW y tasa de aprendizaje 1e-5. Su relevancia es práctica: demuestra el flujo completo de LeRobot para grabar datos, entrenar una política ACT y desplegarla en hardware real mediante el comando `lerobot-rollout`.

La arquitectura es un transformer que predice "chunks" de acciones (secuencias cortas de comandos) en lugar de pasos individuales, lo que reduce el error de acumulación típico de las políticas reactivas. El checkpoint tiene 51.668.614 parámetros y ocupa 0,2 GB en formato safetensors, por lo que es muy ligero y cabe en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer visuomotor con predicción de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (safetensors en precisión de entrenamiento; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica como cadena fija) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa la imagen frontal de 3x480x640), un codificador del estado articular (vector de 6 dimensiones) y un transformer que genera un chunk de acciones de dimensión 6. La predicción por chunks, en lugar de paso a paso, mitiga el problema de compounding error de las políticas reactivas y permite movimientos más suaves y coherentes. El modelo sigue el diseño del paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (arXiv 2304.13705).

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Noir218/so101_task1` (50 episodios, 29.912 fotogramas, 30 FPS, una única tarea). Configuración: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000, dispositivo CUDA (el nombre del repo incluye `_gpu`). No se documenta uso de RLHF, DPO ni aumento de datos; es imitación supervisada pura sobre teleoperación. No hay innovaciones adicionales declaradas más allá del chunking propio de ACT.

## Capacidades
- Control visuomotor de un robot SO-101 (`so_follower`) con una cámara frontal.
- Predicción de chunks de acciones de 6 dimensiones a partir de estado de 6 dimensiones e imagen RGB 480x640.
- Ejecución de una tarea única de pick-and-place: "Pick up the block and place it in the box".
- Integración nativa con LeRobot: carga directa mediante `--policy.path=Noir218/act_so101_task1_gpu` en `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso
- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia coger bloque y depositarlo en caja sobre un SO-101 real, útil como baseline reproducible para comparar variantes de ACT o de datasets.
- Docencia y formación en robótica de imitación: sirve como ejemplo completo del pipeline LeRobot (grabación, entrenamiento, rollout) con un checkpoint ligero de 0,2 GB que se entrena y despliega en una sola GPU.
- Pruebas de integración de hardware SO-101: validar calibración de brazos, cámaras y puertos antes de entrenar políticas propias, usando esta política como referencia funcional.
- Benchmark interno de infraestructura de inferencia robótica: medir latencia de `lerobot-rollout` y throughput de control a 30 FPS en distintas GPUs con un modelo de 51,7 M de parámetros.
- Generación de datos sintéticos o aumentados: ejecutar la política en simulación o en bucle para recolectar trayectorias adicionales que amplíen el dataset original de 50 episodios.
- Prototipado rápido de nuevas tareas por transferencia: reentrenar el mismo esqueleto ACT con un dataset distinto (otra tarea de manipulación) partiendo de esta configuración validada.
- Demostraciones en ferias o vídeos técnicos: política ligera y de bajo coste computacional para mostrar manipulación robótica en vivo sin infraestructura pesada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la inferencia cabe holgadamente en 2-4 GB de VRAM incluyendo buffers de imagen 480x640.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella será la captura de cámara y el bucle de control, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--strategy.type=base`; también es posible cargar la política desde Python con la API de LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles de forma oficial; el control opera a 30 FPS (33 ms por paso), y el modelo es lo bastante pequeño como para que la latencia dominante sea la lectura de cámara y la comunicación con el robot.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de este checkpoint, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noir218/act_so101_task1_gpu | 51,7 M | estado (6,) + imagen 3x480x640 | Pick-and-place SO-101 | no disponible | Hugging Face Hub |
| Políticas ACT de referencia en LeRobot | del orden de decenas de millones | similares | Manipulación con SO-100/SO-101 | según repo | Hugging Face Hub / docs LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable, mayor coste | observaciones similares | Manipulación | según repo | Hugging Face Hub / docs LeRobot |
| Políticas VQ-BeT / SmolVLA (LeRobot) | variable | observaciones similares | Manipulación | según repo | Hugging Face Hub / docs LeRobot |

No se conocen métricas comparativas publicadas para este checkpoint frente a esas alternativas; la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: al entrenarse con 50 episodios de un único operador, posición de objeto, iluminación y entorno, la política probablemente sobreajusta a esas condiciones y fallará ante cambios de posición, distractores o iluminación distinta.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras fuera de distribución; no hay evaluación de robustez publicada.
- Limitaciones de contexto o idioma: no procesa lenguaje; la tarea está fijada como cadena y las cámaras deben coincidir con las claves de observación del entrenamiento (`observation.images.front`).
- Restricciones de licencia: la licencia no está declarada ("[More Information Needed]"), por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: sin tasa de éxito medida, no es apto como controlador de producción sin una evaluación propia en el robot y entorno objetivo; además depende de LeRobot 0.7.1 y de la API `lerobot-rollout`, sujeta a cambios entre versiones.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Noir218/act_so101_task1_gpu
- Dataset de entrenamiento: https://huggingface.co/datasets/Noir218/so101_task1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Noir218/so101_task1
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
