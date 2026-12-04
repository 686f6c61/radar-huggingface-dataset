# sdoqb15/sam3-shelf-p-9141

## Resumen

SAM3 Shelf P · step 9141 es un ajuste fino del modelo de segmentación Segment Anything Model 3 (SAM3) de Meta, publicado por el usuario sdoqb15. El modelo parte de `facebook/sam3` y se ha entrenado para una tarea muy concreta: la segmentación y el ranking de unidades de venta completas sobre estanterías de supermercado y almacén, incluyendo multipacks envueltos en film transparente. El prompt de texto asociado es `an object on the shelf`.

El problema que aborda es específico del dominio retail: SAM3 original tiende a fragmentar un multipack en sus unidades internas o a devolver solo una parte del paquete, y su ordenación por score no prioriza sistemáticamente el producto completo más externo de cada columna. Esto degrada los sistemas posteriores de recuperación por embeddings contra una base de datos vectorial de SKUs y la estimación de la región de agarre en robots de picking.

El modelo conserva la arquitectura completa de Sam3Model en formato Transformers, con 840,4 millones de parámetros en safetensors y un repositorio de 1,7 GB. Se distribuye bajo licencia SAM (no estándar) y declara soporte para inglés y chino. El checkpoint corresponde al paso 9141 de entrenamiento y reporta una macro recall RAW del 95,36 % en tres grupos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo SAM3 (DETR, decodificador de máscaras y módulos de scoring), ajustado desde facebook/sam3 |
| Parametros totales | 840.376.374 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación guiado por prompt, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | SAM (license: other, license_name: sam) |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura SAM3 completa: un backbone de extracción de características, un módulo DETR para la propuesta de objetos, un decodificador de máscaras y módulos de scoring. Según la model card, el ajuste actualiza directamente DETR, el decodificador de máscaras y los módulos de scoring, manteniendo la compatibilidad de carga con un `Sam3Model` estándar de Transformers.

El entrenamiento parte de los pesos originales de SAM3 y utiliza un dataset propio (`sdoqb15/sam3-shelf-data`) compuesto por 8.310 imágenes de un solo producto y 162 imágenes con múltiples productos. El objetivo declarado no es solo aumentar el recall de máscaras, sino ordenar mejor los candidatos completos por delante de fragmentos y fusiones incorrectas, preservando además la capacidad de segmentar productos en la parte trasera de la estantería cuando quedan expuestos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de segmentación de este tipo).

## Capacidades

- Segmentación de instancias sobre estanterías guiada por el prompt de texto `an object on the shelf`.
- Generación de máscaras (`mask-generation`) con puntuaciones asociadas para su ordenación.
- Recuperación de unidades de venta completas, incluidos multipacks envueltos en film transparente.
- Ranking de candidatos que prioriza el producto completo más externo de cada columna.
- Segmentación de productos en la parte trasera de la estantería cuando quedan expuestos tras retirar los frontales.
- Salida de máscaras independientes por producto, aptas para extracción de crops y cálculo de embeddings.
- Soporte de carga como modelo Transformers estándar (`Sam3Model`).
- Capacidades multilingües limitadas a inglés y chino en la metadata declarada.

## Casos de uso

- Gestión de inventario en supermercados: el modelo segmenta cada unidad de venta completa en la estantería, lo que permite contar productos y detectar huecos con mayor fiabilidad que SAM3 original, que fragmenta multipacks.
- Picking robótico: las máscaras completas y bien ordenadas alimentan la estimación de la región de agarre; el modelo evita devolver como candidato principal un fragmento o una fusión de productos que confundiría al planificador de agarre.
- Recuperación por SKU: los crops enmascarados se embeben y se comparan contra una base de datos vectorial de SKUs; al reducirse las máscaras incompletas o mixtas, la representación de apariencia es más limpia y la coincidencia mejora.
- Auditoría de planogramas: comparar la disposición segmentada con el planograma esperado para detectar productos mal colocados o fuera de su columna asignada.
- Detección de productos agotados: al segmentar unidades completas por columna, el sistema puede inferir la ausencia de producto en una posición concreta sin confundirla con una segmentación parcial.
- Preprocesado para modelos de clasificación de producto: generar crops limpios y bien delimitados que sirvan como entrada a un clasificador de SKU posterior, reduciendo el ruido de fondo y de productos adyacentes.
- Análisis de exposición tras retirada de frontales: el modelo mantiene la capacidad de segmentar productos de la parte trasera que quedan expuestos, útil en flujos de reposición y en robótica de almacén.

## Benchmarks y rendimiento

La model card reporta una macro recall RAW del 95,36 % en tres grupos de evaluación, con un punto de operación definido por score > 0,1, umbral de máscara 0,5, NMS de máscaras casi duplicadas con IoU 0,98 y cobertura y pureza de coincidencia completa ≥ 0,95.

| Split | RAW completo | Actual completo |
|---|---:|---:|
| supervised_pool | 917 | 917/939 |
| unseen_validation | 174 | 174/180 |
| stack | 89 | 89/97 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de segmentación y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 840,4 millones de parámetros en fp32 el peso ronda los 3,4 GB, y en fp16/bf16 aproximadamente 1,7 GB, a lo que hay que sumar memoria para activaciones y máscaras.
- GPU recomendadas: no disponibles en la información; por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia en precisión reducida.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060, 4060, 4070, 4080, 4090), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: Transformers con `Sam3Model` (formato safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sdoqb15/sam3-shelf-p-9141 | 840,4 M | no aplica | Segmentación de estanterías | SAM | Hugging Face |
| facebook/sam3 | no disponible en la información | no aplica | Segmentación general | SAM | Hugging Face |
| SAM 2 (Meta) | no disponible en la información | no aplica | Segmentación de vídeo e imagen | Apache 2.0 / SAM | Hugging Face, GitHub |
| SAM (original) | no disponible en la información | no aplica | Segmentación de imagen | Apache 2.0 | Hugging Face, GitHub |

La comparación con SAM2 y SAM original se ofrece como referencia de categoría; no se dispone de métricas comparables publicadas en la información proporcionada para establecer una comparación cuantitativa con este ajuste fino.

## Limitaciones y advertencias

- El modelo está especializado en estanterías de supermercado y almacén; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de SAM3 original.
- Los objetivos de segmentación y ranking declarados no garantizan que todos los candidatos sean correctos; las puntuaciones de segmentación no predicen directamente la alcanzabilidad física ni el éxito de agarre.
- No se reclama mejora en la tasa de éxito de agarre robótico a partir de las métricas de segmentación.
- El punto de operación reportado depende de configuración específica (`operating_point.json`, score > 0,1, umbral 0,5, NMS IoU 0,98); usarlo con otros parámetros puede degradar los resultados.
- Las escenas apiladas forman parte del desarrollo y de la selección del checkpoint, por lo que pueden existir sesgos de selección en las métricas reportadas.
- Licencia SAM (no estándar): es necesario revisar los términos concretos antes de un uso comercial.
- Idiomas declarados limitados a inglés y chino.
- Riesgo de alucinación de máscaras en escenas con oclusiones severas o productos muy similares entre sí; no se documenta un análisis específico de este riesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sdoqb15/sam3-shelf-p-9141
- Modelo base: https://huggingface.co/facebook/sam3
- Dataset: https://huggingface.co/datasets/sdoqb15/sam3-shelf-data
- Snapshot de datos: https://huggingface.co/datasets/sdoqb15/sam3-shelf-data/tree/main/snapshots/p-aux-v1
- Repositorio de código: https://github.com/sdoqb15/sam3_shelf
- Definición del problema: https://github.com/sdoqb15/sam3_shelf/blob/main/docs/problem_statement.md
- Licencia: https://huggingface.co/sdoqb15/sam3-shelf-p-9141/blob/main/LICENSE
