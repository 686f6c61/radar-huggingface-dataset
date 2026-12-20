# RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220

## Resumen

EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220 es un checkpoint de política robótica publicado por RobotisSW, derivado del modelo base NVIDIA GR00T-N1.7-3B mediante fine-tuning de un experto de acciones sobre una tarea concreta: extraer el cartón vacío del portarrollos y mantenerlo sujeto. El repositorio contiene únicamente pesos en formato safetensors (190 GB en total) y está etiquetado en el pipeline de robotics, con el modelo base declarado como `nvidia/GR00T-N1.7-3B`.

La relevancia de esta publicación es metodológica más que de rendimiento: documenta de forma explícita el contrato de entrenamiento (30.000 pasos máximos de optimizador, batch 64, horizonte 16, 16 dimensiones de acción para brazos y pinzas, dropout de estado 0,2), la partición de datos (405 episodios de entrenamiento y 45 reservados de las tareas 803/820/825/826) y el criterio de selección del mejor checkpoint (MSE de velocidad de flow matching enmascarado). El autor advierte que esa métrica no mide el éxito real del despliegue en robot y que no se ha ejecutado ninguna evaluación de rollout.

No se dispone de licencia, idiomas soportados ni resultados de benchmarks en la información proporcionada. El modelo está orientado a investigadores que necesiten reproducir o comparar pipelines de fine-tuning de políticas robóticas con GR00T N1.7.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política robótica basada en GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), con VLM congelado y experto de acciones entrenado mediante flow matching |
| Parámetros totales | 3B (según el identificador del modelo base); no se detalla el desglose exacto de parámetros del repo |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamaño del repositorio | 190,0 GB |
| Modelo base | `nvidia/GR00T-N1.7-3B` (finetune) |
| Entrada | Cabeza + dos cámaras de muñeca |
| Salida | Vector de acción de 16 dimensiones (brazos izquierdo/derecho y pinzas, ordenado) |
| Horizonte de acción | 16 |
| Batch size de entrenamiento | 64 |
| Learning rate | 1e-4 |
| State dropout | 0,2 |
| Pasos máximos de optimizador | 30.000 |
| Episodios de entrenamiento | 405 |
| Episodios reservados (held-out) | 45 (tareas 803/820/825/826) |
| Evaluación | Cada 1.000 pasos, 10 muestras fijas por episodio (450 muestras), semilla fija de ruido/tiempo de flow |
| Métrica de selección | MSE de velocidad de flow matching enmascarado (`eval_loss`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de GR00T N1.7: un VLM congelado que procesa las observaciones visuales (cámara de cabeza y dos cámaras de muñeca) y un experto de acciones entrenado específicamente para la tarea. En esta ejecución concreta, el experto de acciones parte de cero desde el N1.7 original (sin reanudar pesos de acciones de una ejecución anterior interrumpida a los 4.000 pasos) y se entrena hasta un máximo de 30.000 pasos de optimizador con batch 64, learning rate 1e-4, horizonte de predicción 16 y state dropout 0,2. El VLM previamente ajustado (en una selección de 132 episodios) queda embebido en los checkpoints completos de política.

El entrenamiento utiliza 405 episodios de las tareas 803, 820, 825 y 826, con 45 episodios reservados que además se excluyeron de la selección previa del VLM. Las estadísticas de normalización se calculan solo con entradas de entrenamiento. La evaluación se realiza cada 1.000 pasos sobre 450 muestras fijas (10 por episodio, con transformaciones de imagen de evaluación, sin state dropout y con semilla fija de ruido/tiempo de flow), y el mejor modelo se selecciona por el MSE de velocidad de flow matching enmascarado. No se emplean MI latente, TTRTC, TensorRT ni entradas táctiles. El autor indica explícitamente que no se ha realizado evaluación de rollout en robot.

## Capacidades

- Generación de acciones robóticas de 16 dimensiones (brazos izquierdo y derecho más pinzas) condicionada por instrucción en lenguaje natural y observaciones de tres cámaras.
- Ejecución de la tarea específica "Remove the empty paper towel core from the holder and keep holding it.".
- Procesamiento multimodal de entrada: cámara de cabeza y dos cámaras de muñeca.
- Predicción de trayectorias de acción con horizonte 16 mediante flow matching.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo en la información disponible.
- No se documenta modo de pensamiento ni entradas táctiles.

## Casos de uso

- Investigación en manipulación robótica: el checkpoint sirve como referencia reproducible para estudiar el efecto de entrenar un experto de acciones desde cero sobre un VLM congelado en una tarea de extracción de objetos cilíndricos.
- Comparación de pipelines de fine-tuning: al documentar el contrato exacto (batch, LR, horizonte, dropout, partición de episodios), permite comparar variantes de entrenamiento con métricas idénticas de flow matching.
- Desarrollo de políticas para tareas de "pick and hold": la instrucción y el formato de acción (16D, brazos y pinzas) son reutilizables como plantilla para tareas similares de sujeción sostenida.
- Evaluación offline de modelos robóticos: el conjunto de 45 episodios reservados y la métrica de `eval_loss` permiten construir benchmarks internos de selección de checkpoints sin necesidad de robot físico.
- Integración en entornos de simulación: los pesos safetensors pueden cargarse en frameworks compatibles con GR00T N1.7 para validar el comportamiento en sim antes de desplegar.
- Estudio de la brecha entre métricas offline y éxito real: el propio autor señala que el MSE de flow matching no mide éxito de rollout, lo que convierte este checkpoint en un caso de estudio para analizar esa discrepancia.
- Base para fine-tuning posterior en tareas de manipulación con portarrollos u objetos cilíndricos similares, reutilizando el VLM congelado ya ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el `eval_loss` (MSE de velocidad de flow matching enmascarado) usado para seleccionar el mejor checkpoint, sin valores numéricos concretos en la información proporcionada. El autor indica que no se ha realizado evaluación de rollout en robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 190 GB en safetensors, lo que incluye múltiples checkpoints (best y latest) y no representa el tamaño de un único conjunto de pesos en memoria.
- GPU recomendadas: no disponible. El modelo base tiene 3B parámetros, por lo que en fp16 requeriría del orden de 6-8 GB solo para pesos, más el coste de las tres cámaras y del experto de acciones; no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama, TGI ni TensorRT; de hecho, el autor indica explícitamente que no se usa TensorRT).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220 | 3B (base) | no disponible | Extracción de cartón de portarrollos | no disponible | Hugging Face (repo público) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política robótica generalista | no disponible | Modelo base referenciado |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | Tareas robóticas específicas | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte que la métrica de selección (`eval_loss`, MSE de flow matching enmascarado) no mide el éxito real del rollout en robot, y que no se ha ejecutado ninguna evaluación de rollout.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- El modelo está especializado en una única instrucción y tarea; no es un modelo generalista.
- El repositorio ocupa 190 GB y contiene dos slots de checkpoint (best y latest), lo que implica un coste de almacenamiento elevado.
- El entrenamiento parte de un experto de acciones reiniciado desde cero, sin reanudar los pesos de una ejecución previa interrumpida; el rendimiento puede diferir de ejecuciones anteriores.
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto.
- El VLM ajustado no se publica como checkpoint independiente, solo embebido en los checkpoints completos de política.
- No se emplean entradas táctiles ni TensorRT, lo que puede limitar su aplicabilidad en despliegues que requieran esas capacidades.
- Los checkpoints se guardan localmente cada 1.000 pasos y solo se retienen los dos slots más recientes; las subidas fallidas quedan como recibos pendientes, lo que puede afectar a la reproducibilidad si se depende del repo remoto.

## Enlaces

- Hugging Face: https://huggingface.co/RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- W&B (run de entrenamiento): https://wandb.ai/youngwoong95-hanyang-university/empty-papertowel-core-groot-n17/runs/papertowel-action-eval30k-public-fresh-20261220
- Checkpoint best (ruta relativa en el repo): `papertowel_core_action_eval30k_20261220_public/best`
- Checkpoint latest (ruta relativa en el repo): `papertowel_core_action_eval30k_20261220_public/latest`
- Metadatos del contrato de entrenamiento y split (ruta relativa en el repo): `papertowel_core_action_eval30k_20261220_public/metadata`
