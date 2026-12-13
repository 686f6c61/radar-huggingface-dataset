# Shiki42/PutCab-CTRHole-Large-Train50-V4-PI05-LoRA10K-E1201

## Resumen

PutCab-CTRHole-Large-Train50-V4-PI05-LoRA10K-E1201 es un checkpoint de inferencia para robótica publicado por el usuario Shiki42 en Hugging Face. No es un modelo de lenguaje: se trata de un ajuste fino mediante LoRA sobre la base PI0.5 (pi05), un modelo de política visomotora orientado a control robótico, implementado en JAX con el framework OpenPI. El checkpoint corresponde al paso 10.000 del experimento E1201 y se distribuye en bf16 con un tamaño de repositorio de 6,3 GB.

El modelo está entrenado sobre el conjunto de datos PutCab-CTRHole-Large-Train50-V4, compuesto por episodios de una tarea concreta de manipulación (PutCab, inserción de un objeto en un armario) con un desplazamiento de inicio por episodio que evita que ningún fotograma entre en las regiones bimanuales de progreso reservadas para evaluación (B-L y B-R). Se trata, por tanto, de un artefacto de investigación para un estudio de estados retenidos (E1202), con una única semilla de entrenamiento.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para experimentos de políticas robóticas con LoRA sobre PI0.5, no como modelo de propósito general. No incluye estados de optimizador ni de dataloader, y requiere cargarse con la versión exacta del código fuente de OpenPI (commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead) y la configuración correspondiente; no es un checkpoint compatible con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PI0.5 (política visomotora) con adaptadores LoRA, implementada en JAX/OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único formato indicado en la model card) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Orbax (params de Orbax, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint se basa en PI0.5, un modelo de política para robótica que en OpenPI se implementa sobre JAX. El ajuste se realizó con LoRA (adaptadores de bajo rango) sobre la base PI0.5, en precisión bf16, con batch de 16 y semilla de entrenamiento 87431. La receta de entrenamiento corresponde a la denominada E609, con IdleMask desactivado. El paso de entrenamiento es el 10.000 del experimento E1201.

El conjunto de datos es PutCab-CTRHole-Large-Train50-V4 (revisión 1d0689afef719a5b311d2536487577d3571a172d), formado por episodios de la tarea PutCab CTR Train50 V4. La particularidad del dataset es que el offset de inicio por episodio se modificó para que ningún fotograma entre en las regiones bimanuales de progreso retenidas B-L (qL 0,75-0,85; qR 0,15-0,25) y B-R (con los cuartiles intercambiados), lo que permite evaluar la generalización a estados no vistos. El repositorio incluye los params de Orbax, los activos de normalización por cuantiles globales exactos específicos del dataset, la configuración resuelta y la procedencia. No se incluyen estados de optimizador ni de dataloader. No se dispone de información sobre el número de tokens, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico visomotor: genera acciones para la tarea PutCab (inserción en armario) a partir de observaciones, siguiendo el paradigma de políticas PI0.5.
- Ejecución de una tarea específica de manipulación bimanual, condicionada por el dataset de entrenamiento.
- Ajuste fino eficiente mediante LoRA sobre la base PI0.5, lo que reduce el coste de adaptación frente a un ajuste completo.
- Carga reproducible con OpenPI en JAX, incluyendo normalización por cuantiles globales exactos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo; el alcance es exclusivamente robótico.

## Casos de uso

- Investigación en políticas robóticas: servir como checkpoint de referencia para reproducir el experimento E1201 y comparar con variantes del estudio E1202 sobre estados retenidos.
- Evaluación de generalización a estados no vistos: el diseño del dataset, que excluye las regiones B-L y B-R, permite medir el comportamiento del modelo en estados de progreso bimanual no presentes en entrenamiento.
- Estudio de ajuste fino con LoRA en robótica: permite analizar el impacto de adaptadores de bajo rango sobre PI0.5 con un presupuesto de entrenamiento de 10.000 pasos y batch 16.
- Reproducción de experimentos con OpenPI: al fijarse el commit del código fuente y la configuración resuelta, el checkpoint sirve para validar pipelines de entrenamiento e inferencia en JAX.
- Base para adaptaciones posteriores: puede utilizarse como punto de partida para nuevos ajustes LoRA sobre la misma tarea o tareas relacionadas de manipulación.
- Docencia y divulgación: ejemplo concreto de artefacto de investigación en robótica con procedencia documentada (dataset, semilla, configuración y commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 6,3 GB en bf16, por lo que se requiere al menos esa cantidad de memoria para cargar los params, más el overhead de la base PI0.5 y del runtime JAX.
- GPU recomendadas: no disponible. Al ser un modelo JAX/OpenPI, se recomienda hardware compatible con JAX (por ejemplo, GPUs NVIDIA con CUDA y versiones de JAX compatibles con el commit de OpenPI indicado).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 6,3 GB sugiere que podría caber en GPUs con 8-12 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: carga con el código fuente de OpenPI (commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead) y la configuración resuelta; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PutCab-CTRHole-Large-Train50-V4-PI05-LoRA10K-E1201 | no disponible | no disponible | no disponible | no disponible | Hugging Face (Shiki42) |
| PI0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | Repositorio OpenPI |
| Otras variantes LoRA de PI0.5 del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (Shiki42) |

No se dispone de datos comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: entrenado con una única semilla y orientado a un estudio concreto (E1202); no está pensado para uso en producción.
- Especialización extrema: solo cubre la tarea PutCab CTR Train50 V4; no generaliza a otras tareas sin reentrenamiento.
- Dependencia estricta del código: requiere el commit exacto de OpenPI (e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead) y la configuración resuelta; no funciona con Transformers ni con runtimes estándar de LLM.
- Sin estados de optimizador ni dataloader: no permite reanudar el entrenamiento tal cual.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no aplicables: al ser un modelo robótico, no tiene capacidades lingüísticas.
- Riesgo de sobreajuste al dataset y a la receta E609; el desplazamiento de offsets del dataset puede introducir sesgos en la distribución de estados observados.
- Sin datos de benchmarks ni de latencia: no se puede evaluar su rendimiento objetivo sin ejecutar la inferencia con el código correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Shiki42/PutCab-CTRHole-Large-Train50-V4-PI05-LoRA10K-E1201
- Dataset: https://huggingface.co/datasets/Shiki42/PutCab-CTRHole-Large-Train50-V4
- OpenPI (código fuente, commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead): no disponible como enlace directo en la información proporcionada.
