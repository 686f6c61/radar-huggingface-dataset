# utmRobotics/ROBO_ARM_v8

## Resumen

ROBO_ARM_v8 es una política robótica de imitación entrenada con LeRobot mediante el método ACT (Action Chunking with Transformers), desarrollada por utmRobotics. El modelo consume el estado articular de un brazo seguidor SO-101 (`observation.state`, vector de 9 componentes) junto con una imagen de muñeca de 240x320 píxeles, y produce comandos de acción de 6 dimensiones. Su objetivo es ejecutar la tarea de clasificación de cubos por color: ordenar cubos de color rojo coral, verde azulado y azul real en sus zonas correspondientes.

La relevancia de esta ficha es acotada pero representativa: se trata de un checkpoint pequeño (51,7 millones de parámetros, repo de 0,2 GB) entrenado sobre 360 episodios y 26.315 fotogramas a 30 FPS, con 25.000 pasos de entrenamiento. No es un modelo de lenguaje ni multimodal general, sino un controlador específico de una tarea y un robot concretos.

La documentación publicada no incluye licencia, idiomas ni resultados de evaluación, por lo que su madurez para producción no puede verificarse con los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con chunking de acciones |
| Parámetros totales | 51.671.686 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantización | no disponible (safetensors; cuantización no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Entrada | `observation.state` (9,) y `observation.images.wrist` (3, 240, 320) |
| Salida | `action` (6,) |
| Tipo de robot | `so101_follower` |
| Cámaras | `wrist` |

## Arquitectura y entrenamiento

ACT predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación típico de las políticas de imitación paso a paso y permite tasas de éxito altas con datos de teleoperación. En esta instancia, la política se entrenó con el pipeline de LeRobot 0.7.1 sobre el dataset `utmRobotics/so101_color_sort_v8`, compuesto por 360 episodios y 26.315 fotogramas a 30 FPS, con la instrucción de tarea "Sort the coral red, teal, and royal blue cubes into their matching colored zones."

La configuración de entrenamiento registrada es: 25.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. Actúa como entrada el vector de estado articular de 9 dimensiones y la imagen de muñeca se pasa en formato 240x320; la salida es un vector de acción de 6 dimensiones. No se documenta composición adicional del dataset, uso de RLHF/DPO ni innovaciones por encima del método ACT original; ninguno de esos datos está disponible.

## Capacidades

- Generación de comandos de acción robóticos: predice chunks de acciones de 6 dimensiones a partir de estado articular e imagen de muñeca.
- Control de brazo SO-101 en configuración `so101_follower`.
- Ejecución de la tarea concreta de clasificación de cubos por color (rojo coral, verde azulado, azul real).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multietapa o capacidades de agente: no disponible.
- Multilingüismo: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, visión general ni audio; la única modalidad visual es la cámara de muñeca de la entrada.

## Casos de uso

- Ordenación de cubos en célula de laboratorio: ejecutar la tarea entrenada sobre un brazo SO-101 con cámara de muñeca, reproduciendo la política con `lerobot-rollout` y la instrucción de tarea del dataset.
- Banco de pruebas de imitación con LeRobot: usar el checkpoint como referencia de un entrenamiento ACT completo (25.000 pasos, batch 32) para comparar curvas de entrenamiento con políticas propias.
- Base para ajuste fino en una tarea de clasificación similar: reentrenar el pipeline ACT con nuevos datos de teleoperación y comparar frente a este punto de partida.
- Validación de infraestructura de robótica: probar el flujo completo de hardware, cámaras, puertos y `lerobot-rollout` antes de desplegar políticas más exigentes.
- Docencia de aprendizaje por imitación: demostrar el efecto del chunking de acciones frente a políticas por paso individual en un entorno de laboratorio controlado.
- Generación de datos y evaluación de robustez: medir la tasa de éxito del checkpoint ante cambios de iluminación, posiciones de objeto o distracciones, tal como sugiere la sección de evaluación de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 51,7 millones de parámetros y 0,2 GB de repo, la inferencia en fp32 "in situ" es del orden de pocas centenas de MB, pero no hay medición publicada.
- GPU recomendadas: no disponible. Los comandos documentados usan `--policy.device=cuda` para entrenamiento, lo que implica una GPU CUDA.
- ¿Cabe en GPU de consumo? Previsiblemente sí en cualquier GPU CUDA de gama media o superior por el tamaño del checkpoint, aunque la documentación no lo confirma ni recomienda modelos concretos.
- Opciones de despliegue: `lerobot-rollout --strategy.type=base --policy.path=utmRobotics/ROBO_ARM_v8` para ejecución sobre el robot; `lerobot-train --policy.type=act` para reentrenamiento. Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no son aplicables a esta política.
- Latencia y throughput: no disponibles. La captura del dataset se hizo a 30 FPS, pero no se publica latencia de inferencia ni throughput del checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| utmRobotics/ROBO_ARM_v8 | 51.671.686 | ACT, tarea de clasificación de color, SO-101 | no disponible | Hugging Face |
| Políticas ACT de LeRobot | no disponible | ACT genérico en librería LeRobot | no disponible | documentación de LeRobot |
| Alternativas comparables de imitación robótica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables de benchmarks ni de modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no documentada: no se puede asumir uso comercial ni redistribución sin contacto con el autor.
- Tarea muy específica: la política está entrenada para una única instrucción (ordenar tres colores de cubos); no es generalizable a otras tareas sin reentrenamiento.
- Hardware dependiente: las entradas `observation.state` (9,) e imágenes de muñeca (3, 240, 320) y la salida de 6 acciones obligan a una configuración de robot SO-101 y cámara compatibles; los nombres de cámara deben coincidir con los del entrenamiento.
- Sin resultados de evaluación: no hay tasa de éxito medida sobre el robot real; tampoco hay pruebas de robustez ante nuevas posiciones, iluminación o distractores.
- Riesgo de alucinación: no aplica en términos de texto, pero sí existe el riesgo de deriva de la política fuera de la distribución de entrenamiento; no hay métricas publicadas al respecto.
- Repo recién creado (27 de diciembre de 2026), sin descargas ni likes: ausencia de validación externa.
- No se especifican sesgos, idiomas ni impacto de reentrenamientos; el modelo no es lingüístico y esas dimensiones no están cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v8
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v8
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v8
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
