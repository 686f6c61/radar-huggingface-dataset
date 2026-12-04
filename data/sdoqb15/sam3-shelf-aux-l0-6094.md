# sdoqb15/sam3-shelf-aux-l0-6094

## Resumen

SAM3 Shelf L0 es un ajuste fino (fine-tuning) de facebook/sam3 orientado a la segmentación de productos en estanterías de supermercado y almacén. Lo publica el usuario sdoqb15 como un LoRA de estilo ligero fusionado en los módulos originales de Transformers, de modo que el resultado es un Sam3Model completo y cargable con la librería estándar. El problema que aborda es concreto: el SAM3 original tiende a fragmentar multipacks de productos idénticos envueltos en film transparente, o a devolver solo una parte del paquete completo, y su ordenación por score no prioriza de forma consistente el ítem exterior completo y actualmente expuesto.

El modelo se entrena desde los pesos originales de SAM3 con un conjunto de 8.310 imágenes de un solo producto y 162 imágenes de múltiples productos, y utiliza el prompt de texto "an object on the shelf". Está pensado como componente de un pipeline mayor: los recortes enmascarados se embeben y se comparan contra una base vectorial de SKU para seleccionar la máscara que guiará la estimación de la región de agarre de un robot de picking.

Con 840 millones de parámetros y un repositorio de 1,7 GB, es un modelo de tamaño medio especializado en segmentación de instancias y generación de máscaras, no un modelo generativo de propósito general. Su relevancia radica en que demuestra un ajuste de dominio sobre SAM3 para una tarea industrial muy específica, con métricas de recall declaradas y un punto de operación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sam3Model (Transformer de segmentación con prompt), LoRA fusionado en módulos originales |
| Parametros totales | 840.376.374 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | other (licencia SAM, enlace en el repositorio) |
| Formato de pesos | safetensors |
| Pipeline | mask-generation |
| Tarea | feature-extraction, instance-segmentation, shelf-segmentation |
| Modelo base | facebook/sam3 |
| Dataset de entrenamiento | sdoqb15/sam3-shelf-data (8.310 imágenes de producto único, 162 de múltiples productos) |
| SHA256 de pesos | 4150ffbe2d33e0cc7e8cd3e8972df0567af693a42462a46d7ba8d32506c5f0a8 |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de facebook/sam3, un transformer de segmentación que acepta prompts (en este caso, un prompt de texto: "an object on the shelf") y produce máscaras de instancia. El ajuste se realizó como un LoRA de estilo ligero que posteriormente se fusionó en los módulos originales de Transformers, por lo que el artefacto resultante es un Sam3Model completo y no un adaptador separado. Esto simplifica el despliegue: se carga como cualquier modelo de la familia SAM3 con la librería transformers.

El entrenamiento se inició desde los pesos originales de SAM3 y utilizó 8.310 imágenes de un solo producto más 162 imágenes de múltiples productos. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de segmentación). El punto de operación declarado emplea un umbral de score superior a 0,1, umbral de máscara de 0,5, NMS de máscaras casi duplicadas con IoU 0,98 y criterios de cobertura y pureza de coincidencia completa mayores o iguales a 0,95. La selección del checkpoint RAW incluyó escenas apiladas, mientras que el test de SKU independiente se evaluó después de fijar el checkpoint.

## Capacidades

- Segmentación de instancias en estanterías con prompt de texto "an object on the shelf".
- Generación de máscaras de productos individuales y de multipacks completos envueltos en film transparente.
- Ordenación de candidatos que prioriza ítems exteriores completos frente a fragmentos o fusiones.
- Segmentación de productos en distintas profundidades de la estantería (capacidad de recuperar ítems traseros cuando se retiran los frontales).
- Extracción de características (feature-extraction) sobre las regiones enmascaradas para su uso en bases vectoriales de SKU.
- Soporte de imágenes en inglés y chino en la metadata del modelo.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso; es un modelo de visión especializado.

## Casos de uso

- Picking robótico en almacén: el modelo genera máscaras de cada unidad de venta completa; esas máscaras se recortan, se embeben y se comparan contra una base vectorial de SKU para seleccionar el objetivo de agarre. Es adecuado porque su punto de operación prioriza paquetes completos y evita fragmentos que arruinarían la representación de apariencia.
- Inventario automático de estanterías: a partir de una foto de lineal, el modelo propone máscaras de cada producto expuesto, que un sistema posterior cuenta y clasifica. Su recall declarado del 96,30% en macro recall de tres grupos lo hace útil para no perder unidades.
- Verificación de planogramas: comparar la disposición real de productos frente a la planificada detectando huecos y sustituciones mediante las máscaras generadas por columna.
- Control de calidad de multipacks: detectar si un pack de productos idénticos se ha segmentado como unidad completa o se ha dividido en sus componentes internos, señalando posibles defectos de empaquetado.
- Automatización de reposición: tras retirar la primera fila, el modelo puede recuperar los productos interiores que quedan expuestos, lo que permite guiar la reposición sin reescenificar la estantería.
- Generación de datasets de segmentación: usar el modelo para preetiquetar imágenes de estantería y acelerar el etiquetado humano en proyectos de visión industrial.
- Integración en pipelines de robótica con ROS: las máscaras se publican como regiones de interés para la estimación de pose y la planificación de agarre, aprovechando que el modelo devuelve máscaras independientes por instancia.

## Benchmarks y rendimiento

La model card reporta métricas de recall de coincidencia completa sobre distintos splits, no benchmarks estándar de la literatura (MMLU, HumanEval, etc.).

| Split | RAW complete | Actual complete |
|---|---:|---:|
| supervised_pool | 928 | 926/939 |
| unseen_validation | 177 | 176/180 |
| stack | 89 | 88/97 |
| unseen_test | — | 181/185 |

El RAW three-group macro recall declarado es del 96,30%. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 840 millones de parámetros en safetensors (aproximadamente 3,4 GB en fp32 o 1,7 GB en fp16), se estima un consumo de VRAM de entre 3 y 6 GB en fp16 incluyendo activaciones, aunque el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen sobrado. Para lotes grandes o procesamiento por lotes de imágenes de alta resolución se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, siempre que se use fp16 o cuantización.
- Opciones de despliegue: transformers (carga directa como Sam3Model), y potencialmente vLLM o TGI si soportan la arquitectura SAM3; llama.cpp y Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM3 Shelf L0 (este) | 840 M | no disponible | Segmentación de estanterías | SAM (other) | Hugging Face |
| facebook/sam3 | no disponible | no disponible | Segmentación con prompt | SAM | Hugging Face |
| SAM 2 (Meta) | no disponible | no disponible | Segmentación de vídeo e imagen | Apache 2.0 / SAM | Hugging Face |
| Grounding DINO | no disponible | no disponible | Detección con prompt de texto | Apache 2.0 | Hugging Face |

La comparación con alternativas genéricas es limitada porque este modelo está especializado en un dominio concreto (estanterías de supermercado) y las alternativas no ofrecen métricas equivalentes. No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para un dominio muy específico (estanterías de supermercado y almacén); su rendimiento fuera de ese contexto no está garantizado.
- La licencia es "other" con nombre "sam", sujeta a los términos de la licencia SAM; es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- El autor advierte explícitamente de que las métricas de segmentación no predicen la alcanzabilidad física ni el éxito de agarre del robot; no se reclama mejora en la tasa de éxito de agarre a partir de estas métricas.
- Riesgo de alucinación de máscaras: el modelo puede proponer candidatos que cubren parcialmente un producto frontal o que mezclan regiones no relacionadas; el pipeline debe filtrar según el punto de operación.
- El test de SKU independiente se evalúa después de seleccionar el checkpoint, lo que puede introducir un sesgo de selección favorable en las métricas reportadas.
- Idiomas declarados: inglés y chino; no hay evidencia de soporte para otros idiomas en los prompts.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El dataset de referencia apunta a un snapshot privado (P/AUX), lo que limita la reproducibilidad completa por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdoqb15/sam3-shelf-aux-l0-6094
- Repositorio de código e instrucciones de release: https://github.com/sdoqb15/sam3_shelf
- Definición completa del problema: https://github.com/sdoqb15/sam3_shelf/blob/main/docs/problem_statement.md
- Dataset: https://huggingface.co/datasets/sdoqb15/sam3-shelf-data
- Snapshot P/AUX del dataset: https://huggingface.co/datasets/sdoqb15/sam3-shelf-data/tree/main/snapshots/p-aux-v1
- Licencia: https://huggingface.co/sdoqb15/sam3-shelf-aux-l0-6094/blob/main/LICENSE
- Modelo base: https://huggingface.co/facebook/sam3
