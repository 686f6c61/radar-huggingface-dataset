# RockTheBoat/DataDecide-300M-OPRD-D49-control-200

## Resumen

DataDecide-300M-OPRD-D49-control-200 es un punto de control experimental de un modelo de lenguaje de tipo Llama derivado de allenai/DataDecide-dolma1_7-300M, publicado por el usuario RockTheBoat en Hugging Face. Se enmarca en una línea de trabajo de destilación de conocimiento con el método OPRD (etiquetado como oprd y knowledge-distillation) sobre el banco de modelos DataDecide de AllenAI, orientado a estudiar el efecto de distintas recetas de datos y destilación en modelos pequeños.

El artefacto corresponde a la ejecución d49_control, iniciada desde el checkpoint step42500-seed-default y usando como profesor el checkpoint step45787-seed-default. Los pesos se convirtieron a la arquitectura Llama para facilitar su uso con el ecosistema estándar. El entrenamiento empleó un tamaño de lote de 64 y una tasa de aprendizaje máxima de 5e-06, y el autor reporta una pérdida NLL en el conjunto de validación Dolma de 2,3579119 frente a 2,3606719 del modelo de partida, es decir, una mejora marginal.

Su relevancia es metodológica más que de producto: sirve como referencia de control en experimentos de destilación sobre modelos de ~371 millones de parámetros, con pesos en safetensors y un tamaño de repositorio de 0,7 GB. No hay información pública sobre licencia, idiomas soportados ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin ficheros GGUF en la información disponible) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, según las etiquetas del Hub y la nota de que los pesos se convirtieron a dicha arquitectura. Con 371.491.840 parámetros, se trata de un transformer pequeño de tipo base (no instruct), pensado para experimentación en investigación sobre datos y destilación, no para despliegue en producto. El modelo de partida es allenai/DataDecide-dolma1_7-300M, perteneciente a la familia DataDecide de AllenAI, orientada a caracterizar cómo influye la composición del corpus de entrenamiento en el rendimiento de modelos de distintos tamaños.

El entrenamiento descrito en la model card corresponde a la ejecución d49_control, que parte del checkpoint step42500-seed-default y utiliza como profesor el checkpoint step45787-seed-default. Los hiperparámetros reportados son lote de 64 y tasa de aprendizaje máxima de 5e-06. La métrica indicada por el autor es la NLL en el conjunto de validación Dolma: 2,3579119 para este modelo frente a 2,3606719 para el modelo inicial. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El código de entrenamiento está enlazado en el repositorio OPRD-Link de GitHub.

## Capacidades

- Generación de texto autoregresiva en el formato de un modelo base Llama; no consta ajuste de instrucciones ni formato de chat.
- Continuación de texto y modelado de lenguaje: es la tarea para la que se reporta la métrica NLL de validación.
- Destilación de conocimiento desde un modelo profesor (en este caso, step45787-seed-default), según la etiqueta knowledge-distillation del Hub.
- Cualquier capacidad de razonamiento, código, matemáticas, tool calling, uso de agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- No se mencionan modos especiales como thinking, visión o audio.

## Casos de uso

- Experimentación en investigación sobre destilación: el checkpoint sirve como brazo de control (d49_control) para comparar recetas de destilación OPRD frente a otras variantes sobre el mismo modelo de partida, midiendo la NLL en Dolma.
- Estudio de recetas de datos de preentrenamiento: al derivar de DataDecide-dolma1_7-300M, permite analizar cómo influyen los cambios de datos y el profesor en un modelo de 371 millones de parámetros.
- Reproducción de experimentos: el autor enlaza el código de entrenamiento, de modo que el checkpoint se puede usar para verificar los hiperparámetros reportados (lote 64, LR máxima 5e-06) y la conversión a arquitectura Llama.
- Línea base de modelado de lenguaje en castellano u otros idiomas: no recomendable sin evaluación previa, ya que los idiomas soportados no están disponibles; solo sería viable tras medir la perplejidad en el corpus objetivo.
- Prototipado de inferencia con la librería transformers: al publicarse en safetensors con arquitectura Llama, puede cargarse con las clases estándar de Llama para pruebas de continuation y perplejidad, sin expectativas de calidad de producto.
- Evaluación de la conversión de pesos a arquitectura Llama: útil para comprobar la equivalencia entre pesos originales y convertidos comparando la NLL con el modelo de partida (2,3606719).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado por el autor es la pérdida NLL en validación Dolma:

| Metrica | DataDecide-300M-OPRD-D49-control-200 | Modelo de partida (step42500-seed-default) |
|---|---|---|
| NLL en validación Dolma | 2,3579119 | 2,3606719 |

No se dispone de resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 371.491.840 parámetros en float16 se requiere aproximadamente 0,75 GB solo para pesos, más activaciones y caché de clave-valor; el tamaño del repositorio es de 0,7 GB en safetensors, lo que sugiere pesos en float32 o bfloat16; en fp32 serían unos 1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder cargar el modelo en float16; para fp32 se recomienda al menos 6-8 GB (por ejemplo RTX 3060 12 GB o RTX 4090). GPU de datacenter como A100, H100 o L40S no son necesarias salvo para entrenamiento.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 371 millones de parámetros.
- Opciones de despliegue: al estar en safetensors con arquitectura Llama, puede cargarse con transformers; para cuantización y servidores ligeros sería necesario convertir previamente a GGUF (llama.cpp, Ollama) o usar backends como vLLM y TGI, aunque no hay ficheros de cuantización publicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D49-control-200 | 371.491.840 | no disponible | NLL Dolma 2,3579119 | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M | ~300M según el nombre | no disponible | NLL Dolma 2,3606719 en step42500-seed-default (según el autor) | no disponible en la información proporcionada | Hugging Face (AllenAI) |
| Otras variantes DataDecide 300M | ~300M | no disponible | no disponible | no disponible | Hugging Face (AllenAI) |

No se dispone de datos en la información proporcionada para comparar con modelos de la misma categoría fuera de la familia DataDecide.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación, no un modelo alineado ni ajustado para instrucciones; no hay formato de chat documentado.
- La mejora reportada frente al modelo de partida es muy pequeña (2,3579119 frente a 2,3606719 en NLL), por lo que no debe esperarse una calidad de producto.
- No se dispone de licencia declarada: antes de cualquier uso comercial o redistribución debería consultarse al autor y la licencia del modelo base allenai/DataDecide-dolma1_7-300M.
- No se conocen los idiomas soportados ni el corpus de entrenamiento con detalle, lo que limita la evaluación de sesgos y de rendimiento en idiomas distintos del inglés.
- La longitud de contexto no está documentada, por lo que no se recomienda usarlo en tareas de contexto largo sin medir previamente la degradación.
- Riesgo de alucinación: inherente a un modelo base de 371 millones de parámetros sin ajuste de instrucciones; no se han publicado evaluaciones de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D49-control-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
