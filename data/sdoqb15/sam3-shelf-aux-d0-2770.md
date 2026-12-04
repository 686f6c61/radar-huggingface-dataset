# sdoqb15/sam3-shelf-aux-d0-2770

## Resumen

SAM3 Shelf D0 · step 2770 es un ajuste fino (fine-tuning) del modelo de segmentación universal facebook/sam3, publicado por el usuario sdoqb15. El modelo parte de los pesos originales de SAM3 y se entrena específicamente para la segmentación de productos en estanterías de supermercado y almacén, con un foco explícito en un problema que SAM3 original no resuelve bien: los multipacks de productos idénticos envueltos en film transparente, que el modelo base tiende a descomponer en sus unidades internas o a segmentar de forma parcial.

El modelo se distribuye como un Sam3Model completo (arquitectura DETR más decodificador de máscaras más módulos de puntuación, según indica la model card) con 840 millones de parámetros en formato safetensors, y se activa mediante el prompt textual "an object on the shelf". El entrenamiento se realizó sobre 8.310 imágenes de producto único y 162 imágenes de múltiples productos, con datos alojados en el dataset sdoqb15/sam3-shelf-data.

Su relevancia es acotada pero concreta: no es un modelo de propósito general, sino un artefacto de producción para un pipeline de robótica de picking en el que las máscaras segmentadas se embeben y se comparan contra una base vectorial de SKU. El autor reporta un recall macro RAW del 95,37% en el punto de operación definido, con métricas desglosadas por partición que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sam3Model (transformer con DETR, decodificador de máscaras y módulos de scoring) |
| Parametros totales | 840.376.374 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | sam (license_name: sam, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors |
| Tarea | mask-generation / instance-segmentation / shelf-segmentation |
| Modelo base | facebook/sam3 (fine-tune) |
| Tamano del repositorio | 1,7 GB |
| Prompt de inferencia | "an object on the shelf" |
| SHA256 de pesos | 6d6ddc7d5b60d5c835c181185d3607a6d430afffe27545f97bddbf7f307558d5 |

## Arquitectura y entrenamiento

El modelo es un Sam3Model completo de Transformers, es decir, mantiene la arquitectura de SAM3 con sus tres componentes principales: el backbone tipo DETR para la detección de objetos, el decodificador de máscaras y los módulos de puntuación (scoring). El ajuste fino actualiza directamente estos tres bloques sobre los pesos originales de facebook/sam3, de modo que los pesos resultantes se cargan con la clase estándar Sam3Model sin modificaciones en el código de inferencia.

El entrenamiento parte de SAM3 y utiliza 8.310 imágenes de un solo producto y 162 imágenes con múltiples productos, alojadas en el dataset sdoqb15/sam3-shelf-data. La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO; tampoco documenta innovaciones como decodificación especulativa o atención lineal. El objetivo de entrenamiento declarado es doble: mejorar el recall de unidades de venta completas (incluidos multipacks enteros) y reordenar los candidatos para que las máscaras completas y útiles queden por delante de fragmentos o fusiones de productos. El punto de operación reportado aplica un umbral de score superior a 0,1, un umbral de máscara de 0,5, NMS de máscaras casi duplicadas con IoU 0,98 y criterios de cobertura y pureza de coincidencia completa de al menos 0,95.

## Capacidades

- Segmentación de instancias en estanterías mediante prompt textual fijo ("an object on the shelf").
- Generación de máscaras de productos individuales y de multipacks completos envueltos en film transparente.
- Recuperación de productos en distintas profundidades de la estantería: cuando se retira la fila frontal, el modelo puede segmentar el producto que queda expuesto detrás.
- Ranking de candidatos orientado a utilidad downstream: prioriza máscaras completas frente a fragmentos o fusiones de productos.
- Capacidad de segmentación de productos traseros de forma independiente, preservada del modelo base.
- Soporte multilingüe limitado a inglés y chino en la metadata del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-step, visión general, audio ni modo thinking.

## Casos de uso

- Picking robótico en almacén: el modelo genera máscaras de los productos expuestos en la estantería y el sistema downstream embebe cada recorte y lo compara contra una base vectorial de SKU para seleccionar la máscara de agarre. El ajuste específico en multipacks reduce las máscaras parciales que degradan la representación de apariencia.
- Inventario automatizado de estanterías: las máscaras completas por unidad de venta permiten contar y localizar productos de forma consistente, incluidos los packs agrupados, sin fragmentarlos en unidades internas.
- Verificación de planogramas: comparar la segmentación obtenida con la disposición esperada de SKU en cada columna, usando las máscaras completas como unidad de comparación.
- Estimación de región de agarre: al disponer de máscaras de la unidad de venta completa, el módulo de agarre puede calcular el centro y la extensión del objeto, en lugar de trabajar sobre fragmentos que desplazan el punto de agarre.
- Reentrenamiento y evaluación de selectores downstream: el modelo sirve como generador de candidatos de alta pureza para entrenar o validar el selector de máscaras que decide qué candidato se usa en producción.
- Detección de huecos y reposición: cuando se retira la fila frontal, el modelo puede segmentar el producto que queda detrás, lo que permite detectar posiciones vacías o productos en profundidad para tareas de reposición.
- Procesamiento por lotes de imágenes de tienda: con 840 millones de parámetros y pesos safetensors, se puede desplegar en un servicio de inferencia que procese lotes de imágenes de estantería y devuelva máscaras y scores por candidato.

## Benchmarks y rendimiento

La model card reporta métricas de recall macro de tres grupos (RAW) del 95,37% y resultados por partición en el punto de operación definido. No se aportan comparaciones con otros modelos en la información disponible.

| Split | RAW complete | Actual complete |
|---|---:|---:|
| supervised_pool | 912 | 912/939 |
| unseen_validation | 175 | 175/180 |
| stack | 89 | 88/97 |
| unseen_test | — | 180/185 |

El autor indica que las escenas apiladas (stack) forman parte del desarrollo y de la selección del checkpoint RAW, y que el test de SKU independiente se evalúa después de seleccionar el checkpoint. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de propósito general, que no aplican a esta tarea de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 840 millones de parámetros en precisión completa (fp32), el peso de los parámetros ronda los 3,4 GB, a los que hay que sumar activaciones y memoria del decodificador de máscaras; en fp16/bf16 el peso se reduce aproximadamente a la mitad.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPUs de consumo con suficiente VRAM, pero la model card no especifica requisitos ni GPUs probadas.
- Cabe en GPU de consumo: probable por el tamaño del checkpoint (1,7 GB en el repo), pero no confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es transformers, con carga mediante Sam3Model; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el runtime habitual para modelos de segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sdoqb15/sam3-shelf-aux-d0-2770 | 840.376.374 | no disponible | Segmentación de estanterías (fine-tune) | sam | Hugging Face, 0 descargas |
| facebook/sam3 | no disponible en la información | no disponible | Segmentación universal | no disponible en la información | Hugging Face (modelo base) |
| SAM 2 (Meta) | no disponible en la información | no disponible | Segmentación de vídeo e imágenes | no disponible en la información | no disponible en la información |

La comparación cuantitativa con alternativas no está disponible: la model card solo describe cualitativamente las diferencias frente a SAM3 original (mejor recall de multipacks completos y mejor ranking de candidatos), sin cifras comparativas de otros modelos.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (estanterías de supermercado y almacén) y no debe esperarse un rendimiento de propósito general.
- El prompt de inferencia está fijado a "an object on the shelf"; usar otros prompts puede degradar los resultados.
- Las métricas reportadas son objetivos de segmentación y ranking, no una garantía de éxito de agarre físico: la model card indica explícitamente que los scores de segmentación no predicen la alcanzabilidad física ni el éxito de agarre, y no se reclama mejora de éxito de agarre a partir de estas métricas.
- El test de SKU independiente se evalúa después de la selección del checkpoint, y las escenas apiladas forman parte del desarrollo y de la selección del checkpoint RAW, lo que puede introducir optimismo en las cifras de validación.
- La licencia es "sam" (license_name: sam), con enlace a un archivo LICENSE en el repositorio; las condiciones exactas de uso comercial no se detallan en la información disponible y deben verificarse antes de producción.
- Idiomas soportados limitados a inglés y chino en la metadata; el prompt está en inglés.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto más allá de lo indicado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en diciembre de 2026; no hay evidencia de uso en producción por terceros.
- El dataset de entrenamiento se distribuye como snapshot privado (P/AUX), lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdoqb15/sam3-shelf-aux-d0-2770
- Modelo base: https://huggingface.co/facebook/sam3
- Repositorio de código e instrucciones de release: https://github.com/sdoqb15/sam3_shelf
- Dataset de entrenamiento: https://huggingface.co/datasets/sdoqb15/sam3-shelf-data/tree/main/snapshots/p-aux-v1
- Definición completa del problema: https://github.com/sdoqb15/sam3_shelf/blob/main/docs/problem_statement.md
- Licencia: https://huggingface.co/sdoqb15/sam3-shelf-aux-d0-2770/blob/main/LICENSE
