# RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220

## Resumen

EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220 es un modelo de política robótica (*policy*) desarrollado por RobotisSW, resultado de un ajuste fino (*fine-tuning*) del modelo base NVIDIA GR00T-N1.7-3B. Su tarea es concreta: ejecutar la instrucción `Remove the empty paper towel core from the holder and keep holding it.` (retirar el cartón vacío del portarrollos y mantenerlo sujeto), es decir, una tarea de manipulación robótica de un solo brazo con agarre sostenido.

El modelo combina un codificador visual-lenguaje (VLM) congelado, previamente ajustado en una selección de 132 episodios, y un *action expert* entrenado desde cero a partir del N1.7 original durante un máximo de 30.000 pasos de optimización sobre 405 episodios de entrenamiento de las tareas 803/820/825/826, con 45 episodios reservados para validación. El resultado es una política que consume instrucción en lenguaje natural, imágenes de cámara de cabeza y de ambas muñecas, y estado propioceptivo, y produce una acción de dimensión 16 (brazo izquierdo/derecho y pinzas ordenados) con un horizonte de 16 pasos.

Es relevante ahora porque publica de forma abierta tanto el *snapshot* de mejores pesos como el *checkpoint* completo reanudable, junto con el contrato de entrenamiento y la partición de datos, algo poco habitual en políticas robóticas ajustadas. Conviene señalar que el repositorio ocupa 621,6 GB y que el autor declara explícitamente que no se ha realizado ninguna evaluación de *rollout* sobre robot real; la selección del mejor modelo se basa en una métrica de *loss* de *flow matching* enmascarada, no en éxito de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy robótica basada en VLM congelado + action expert de flow matching; derivada de NVIDIA GR00T-N1.7-3B |
| Parametros totales | no disponible (el modelo base se denomina GR00T-N1.7-3B, sin desglose publicado de parámetros del action expert) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (instrucción de entrenamiento en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferido de los tags del repositorio) |

## Arquitectura y entrenamiento

La política sigue el esquema de GR00T N1.7: un VLM que procesa la instrucción textual y las imágenes (cámara de cabeza más ambas cámaras de muñeca) y un *action expert* que genera las acciones mediante *flow matching*. En este ajuste el VLM se mantiene congelado (ya venía afinado en una selección previa de 132 episodios) y se entrena un *action expert* nuevo desde el paso 0 con el N1.7 original como inicialización. La salida es una acción de 16 dimensiones (brazos izquierdo y derecho más pinzas, en orden) con horizonte de 16 pasos.

Los hiperparámetros declarados son: lote de 64, tasa de aprendizaje 1e-4, *state dropout* de 0,2 y un máximo de 30.000 pasos de optimización. No se emplean *latent MI*, TTRTC, TensorRT ni entradas táctiles. El conjunto de entrenamiento consta de 405 episodios y 45 episodios de validación provenientes de las tareas 803/820/825/826; todos los episodios de validación quedan además excluidos de la selección anterior de 132 episodios para el ajuste del VLM, y las estadísticas de normalización se calculan solo con datos de entrenamiento. La evaluación cada 1.000 pasos usa diez muestras fijas seguras en horizonte por episodio (450 muestras), semilla fija de ruido/tiempo de *flow*, transformaciones de imagen de evaluación y sin *state dropout*. El modelo seleccionado minimiza el error cuadrático medio de velocidad de *flow matching* enmascarado (`eval_loss`).

El entrenamiento se originó de nuevo en el paso 0 y el 2026-12-21 reanudó su propio *checkpoint* completo del paso 24.000 tras agotarse la memoria RAM del *host*, hasta el paso 30.000. Se publican dos ranuras de *checkpoint*: `best` (solo pesos, sin estado de optimizador) y `latest` (completo y reanudable). Las cargas se verifican por nombre de fichero, tamaño y *hash* de contenido.

## Capacidades

- Control robótico de manipulación guiado por lenguaje natural: ejecutar la instrucción de retirar el cartón vacío del portarrollos y mantenerlo sujeto.
- Consumo multimodal visual: entrada de cámara de cabeza y de ambas cámaras de muñeca.
- Salida de acciones de 16 dimensiones (brazo izquierdo/derecho y pinzas) en un horizonte de 16 pasos, generadas por *flow matching*.
- Condicionamiento por estado propioceptivo con *state dropout* como regularización.
- No incluido en la configuración: entradas táctiles, *latent MI*, TTRTC o *tool calling*.
- Capacidades multilingües, de razonamiento general, código o visión general no están documentadas: es una policy de tarea única.
- Modo de pensamiento (*thinking*) y otras capacidades especiales: no disponibles.

## Casos de uso

- Automatización de tareas domésticas de manipulación: una policy entrenada para retirar el cartón del portarrollos puede ejecutarse en brazos manipuladores con cámara de cabeza y muñecas para completar la tarea de sustitución de rollos en entornos de prueba de laboratorio. Es adecuado porque incorpora las cámaras de muñeca, que dan información de contacto y de agarre relevante en esta tarea.
- Investigación en aprendizaje por imitación: los *checkpoints* `best` y `latest` permiten reproducir el ajuste a partir del paso 0 y continuar desde el paso 30.000, útil como referencia de un *action expert* recién inicializado sobre GR00T N1.7 con 405 episodios.
- Comparativa de políticas en tareas de agarre sostenido: la instrucción incluye "keep holding it", lo que permite estudiar la estabilidad del agarre con horizonte de 16 pasos y métrica de *flow matching*.
- Evaluación de métricas de selección de *checkpoint*: el autor advierte que `eval_loss` no mide éxito de *rollout*, por lo que el modelo sirve como caso de estudio para diseñar evaluaciones de política que correlacionen *loss* con éxito real.
- Reutilización como base para *fine-tuning* en tareas similares: los 405 episodios de cuatro tareas (803/820/825/826) y la configuración de datos están documentados en el directorio `metadata`, lo que facilita adaptar el *action expert* a otras tareas de manipulación con las mismas cámaras.
- Validación de pipelines de entrenamiento distribuido y tolerancia a fallos: el reanudado tras agotar RAM con verificación de *hash* de subida documenta un flujo de recuperación útil como plantilla de infraestructura.
- Integración en simulación o *rollout* offline: dado que no hay evaluación en robot real, el *snapshot* completo con procesador, estadísticas y configuración puede cargarse para evaluar en simulador antes de cualquier despliegue físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es `eval_loss` (error cuadrático medio de velocidad de *flow matching* enmascarado), usada para seleccionar el *checkpoint*, y el autor indica explícitamente que no mide éxito de *rollout* ni se ha realizado evaluación en robot real. No hay valores numéricos de esa métrica en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 621,6 GB entre los dos *checkpoint* completos, pero no se publica el tamaño del *snapshot* `best` ni la VRAM de inferencia del *action expert*.
- GPU recomendadas: no disponibles; no se indica un perfil de hardware concreto para la inferencia de la policy.
- Encaje en GPU de consumo: no disponible; el ajuste se ejecutó en un *host* con RAM suficiente para 30.000 pasos y llegó a agotarla en el paso 24.000, lo que indica requisitos de memoria elevados durante el entrenamiento, no necesariamente en inferencia.
- Opciones de despliegue: no disponibles; se mencionan TensorRT y TTRTC como no usados en este ajuste, pero no se documenta un *runtime* de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220 (RobotisSW) | Policy sobre GR00T-N1.7-3B con action expert de flow matching | no disponible | no disponible | Sin benchmarks; `eval_loss` no mide éxito de rollout | no disponible | Hugging Face, 2 checkpoints (621,6 GB) |
| nvidia/GR00T-N1.7-3B | Modelo base robótico multimodal | ~3B (por el nombre) | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (referenciado como base_model) |
| Otras políticas robóticas de manipulación | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directamente utilizable es con el propio modelo base NVIDIA GR00T-N1.7-3B, del que este ajuste hereda el VLM y la inicialización del *action expert* (con el VLM congelado tras un ajuste previo de 132 episodios). No hay datos de rendimiento que permitan comparar políticas alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que no se ha realizado evaluación en robot real (*no robot rollout evaluation has been performed*); la métrica de selección (`eval_loss`) no mide éxito de ejecución.
- Tarea única: el modelo está afinado para una instrucción concreta ("retirar el cartón vacío del portarrollos y mantenerlo sujeto"); no se ha documentado capacidad de generalización a otras instrucciones o tareas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos de lenguaje; el riesgo relevante es la ejecución de acciones incorrectas en robot real, agravado porque las cámaras de muñeca son la única información de contacto y no hay entradas táctiles ni *state dropout* en evaluación.
- Restricciones de idioma: la instrucción está en inglés y los idiomas soportados no están documentados.
- Licencia: no disponible en la información proporcionada; no se puede confirmar si se permite uso comercial. El uso comercial vuelve a ser dudoso por la dependencia del modelo base NVIDIA, cuya licencia no se ha indicado aquí.
- Tamaño del repositorio: 621,6 GB por los dos *checkpoint* completos; la subida puede fallar por cuota o red y el autor indica que deja recibos de subida pendientes, por lo que puede haber contenido incompleto en el repositorio.
- Robustez del entrenamiento: el proceso se reanudó a partir del paso 24.000 tras agotar la RAM del *host*; conviene verificar la integridad de `latest` (el autor afirma verificación por nombre, tamaño y *hash* de contenido) antes de su uso.
- Herramientas no presentes en este ajuste: *latent MI*, TTRTC, TensorRT y entradas táctiles, lo que limita comparar su rendimiento con políticas que sí las usan.

## Enlaces

- Hugging Face: https://huggingface.co/RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint best: https://huggingface.co/RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220/tree/main/papertowel_core_action_eval30k_20261220_public/best
- Checkpoint latest: https://huggingface.co/RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220/tree/main/papertowel_core_action_eval30k_20261220_public/latest
- Metadatos y partición de datos: https://huggingface.co/RobotisSW/EmptyPaperTowelCore-GR00T-N1.7-Eval30k-Public-20261220/tree/main/papertowel_core_action_eval30k_20261220_public/metadata
- Registro de W&B: https://wandb.ai/youngwoong95-hanyang-university/empty-papertowel-core-groot-n17/runs/papertowel-action-eval30k-public-fresh-20261220
- Repositorio de código, paper o demo: no disponible
