# thurstonpowers/xll-bills-qwen3.5-9b

## Resumen

XLL Bills Qwen3.5-9B es un ajuste fino completo del modelo base Qwen/Qwen3.5-9B, publicado por el usuario thurstonpowers, especializado en una tarea muy concreta: predecir la jerarquía estructural de proyectos de ley federales y estatales de Estados Unidos a partir de texto fuente indexado sin pérdidas. El modelo no genera el texto legal, sino un árbol anidado de etiquetas y spans sobre la transcripción original, de modo que el renderizador copia el texto legal directamente de la fuente. Esto reduce el riesgo de alteración del contenido normativo y convierte al modelo en una pieza de extracción estructurada, no de generación libre.

El checkpoint corresponde a la release `bills-standard-tree-20261223`, un nuevo entrenamiento de una época con contrato `xll-indexed-structure-v1` que sustituye al anterior `bill-indexed-text-structure-v1`. El modelo tiene 9.409.813.744 parámetros según los metadatos del Hub, se distribuye en formato safetensors bajo licencia Apache 2.0 y está orientado exclusivamente al inglés. Su relevancia actual radica en que ofrece una evaluación reproducible sobre 200 proyectos de ley completos (100 federales y 100 estatales) con métricas de árbol exacto, coincidencia de bloques, F1 de nodos y F1 de aristas, algo poco habitual en modelos de estructuración legal.

La tarea es de nicho: no es un asistente generalista, sino un modelo de estructuración documental legal que requiere un protocolo de prompt y un vocabulario de 93 etiquetas. Su utilidad depende de integrarlo en un pipeline que ya disponga del texto fuente indexado y de un renderizador compatible con el contrato `xll-indexed-structure-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); tipo exacto no disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la evaluacion publicada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, mediante un ajuste fino completo (*full fine-tune*) de una sola época. La arquitectura subyacente es la del modelo base Qwen3.5-9B; la model card no detalla si se trata de un transformer denso puro o de una variante híbrida con mecanismos de atención lineal, por lo que ese detalle queda como no disponible. El pipeline declarado en el Hub es `text-generation`, aunque los tags incluyen `image-text-to-text` y `qwen3_5`, lo que sugiere que hereda la familia multimodal del base sin que se documente uso de visión en esta tarea.

El entrenamiento utiliza el dataset `thurstonpowers/xll-bills-structure-indexed`, en su rama `bills-standard-tree-20261223`. El objetivo es predecir un árbol jerárquico sobre texto indexado sin pérdidas, con un vocabulario de 93 etiquetas y validación mediante JSON, orden, contención y lectura XML de retorno. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; todo ello debe considerarse no disponible. La evaluación se realizó con decodificación greedy en BF16, SDPA, padding a la izquierda y lotes elegidos por presupuesto de tokens (hasta 16 documentos o 65.536 tokens con padding), con un máximo de 8.192 tokens generados, un límite de 1.200 segundos por lote y un guardián de repetición de ocho ciclos idénticos con periodo 1..512, ejecutado en Spark 1 (NVIDIA GB10).

## Capacidades

- Predicción de la jerarquía estructural de proyectos de ley federales y estatales de EE. UU. devolviendo spans anidados sobre el texto fuente.
- Generación de árboles estructurados en JSON con un vocabulario de 93 etiquetas, validables mediante comprobaciones de orden, contención y lectura XML.
- Contrato de prompt `xll-indexed-structure-v1`, incompatible con el anterior `bill-indexed-text-structure-v1`.
- Extracción de rutas numeradas y spans directos de `enum`/`legis-num`.
- Salida conversacional y de generación de texto según el pipeline del Hub, aunque orientada a la tarea de estructuración.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles en la información proporcionada, pese al tag `image-text-to-text`.

## Casos de uso

- Estructuración de proyectos de ley federales: el modelo recibe el texto indexado de un proyecto federal y devuelve un árbol jerárquico que un renderizador puede recomponer copiando el texto original, evitando alteraciones del contenido normativo. Es adecuado porque su F1 de nodos en el cohorte federal es 0.8458 y el F1 de aristas 0.8376.
- Estructuración de legislación estatal: con F1 de nodos 0.8701 y F1 de aristas 0.8547 en el cohorte estatal, el modelo es útil para estados con formatos bien representados como Minnesota (F1 de nodos 0.9172) y Texas (F1 de nodos 0.9386).
- Indexación y búsqueda jurídica: al producir rutas numeradas y spans etiquetados, el modelo permite construir índices jerárquicos que enlazan secciones, artículos y enumeraciones con su ubicación exacta en el documento fuente.
- Pipeline de revisión documental en despachos y asesorías legislativas: el árbol generado sirve como borrador de estructura que un revisor humano valida, reduciendo el trabajo manual de segmentación de proyectos extensos.
- Integración en sistemas de gestión documental: el contrato JSON y la validación XML facilitan el consumo por parte de herramientas downstream que necesiten navegar la jerarquía legal.
- Análisis comparado de legislación entre estados: al normalizar la estructura de proyectos de distintos estados a un mismo vocabulario de 93 etiquetas, el modelo facilita comparaciones estructurales entre jurisdicciones.
- Evaluación reproducible de extracción estructural: el dataset incluye `benchmark200.jsonl`, `scores.json` y `replay.py`, lo que permite reproducir la evaluación en un entorno propio y comparar cambios de prompt o de checkpoint.

## Benchmarks y rendimiento

Evaluación sobre 200 proyectos de ley completos (100 federales y 100 estatales), con decodificación greedy BF16 y contexto de 32.768 tokens. Todos los registros permanecen en el denominador; los 16 cortes por límite, 1 repetición, 1 timeout y 4 salidas inválidas cuentan como fallos.

| Cohorte | Casos | Resultados | Exact | Block match | Rutas numeradas | Node F1 | Edge F1 |
|---|---:|---|---:|---:|---:|---:|---:|
| Todos (200) | 200 | 178 validos, 4 invalidos, 16 cap, 1 repeticion, 1 timeout | 70/200 | 70/200 | 156/200 | 0.8579 | 0.8462 |
| Federal (US) | 100 | 85 validos, 1 invalido, 12 cap, 1 repeticion, 1 timeout | 62/100 | 62/100 | 82/100 | 0.8458 | 0.8376 |
| Estatal | 100 | 93 validos, 3 invalidos, 4 cap | 8/100 | 8/100 | 74/100 | 0.8701 | 0.8547 |
| HI | 9 | 6 validos, 2 invalidos, 1 cap | 2/9 | 2/9 | 3/9 | 0.6249 | 0.5981 |
| MN | 59 | 58 validos, 1 invalido | 3/59 | 3/59 | 48/59 | 0.9172 | 0.9062 |
| TX | 24 | 24 validos | 3/24 | 3/24 | 22/24 | 0.9386 | 0.9221 |
| WA | 5 | 3 validos, 2 cap | 0/5 | 0/5 | 1/5 | 0.5672 | 0.5173 |
| WI | 3 | 2 validos, 1 cap | 0/3 | 0/3 | 0/3 | 0.6350 | 0.6348 |

Comparación emparejada sobre las mismas 200 peticiones congeladas contra el checkpoint anterior `20261118`:

| Medida | Checkpoint `20261118` | Release actual |
|---|---:|---:|
| Árboles exactos de referencia | 61/200 | 70/200 |
| Salidas válidas según contrato | 86/200 | 178/200 |
| Árboles exactos federales | 61/100 | 62/100 |
| Node / Edge F1 federal | 0.8559 / 0.8472 | 0.8458 / 0.8376 |
| Árboles exactos estatales | 0/100 | 8/100 |
| Node / Edge F1 estatal | 0.0000 / 0.0000 | 0.8701 / 0.8547 |
| Node / Edge F1 global | 0.4279 / 0.4236 | 0.8579 / 0.8462 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. Las referencias de evaluación son proyecciones del texto fuente con atributos vacíos, no anotaciones humanas independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más overhead de activaciones y KV cache para contexto de hasta 32.768 tokens.
- GPU recomendadas: NVIDIA GB10 (entorno utilizado en la evaluación), A100 40GB/80GB, H100, L40S o similares con al menos 24 GB para BF16 con contexto largo reducido.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090 o RTX 3090 si se limita la longitud de contexto o se recurre a cuantización; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según los tags del Hub. vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles de forma agregada; la evaluación usó un límite de 1.200 segundos por lote y como máximo 16 documentos o 65.536 tokens con padding por lote.
- Almacenamiento: el repositorio ocupa 74,5 GB, por lo que conviene prever espacio en disco para pesos y checkpoints.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estructuración legal con el mismo contrato. La única comparación documentada es con el checkpoint anterior del mismo repositorio:

| Modelo | Parametros | Contexto | Exact (200) | Salidas validas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xll-bills-qwen3.5-9b (release actual) | 9.409.813.744 | 32.768 | 70/200 | 178/200 | Apache 2.0 | Hub, version `bills-standard-tree-20261223` |
| xll-bills-qwen3.5-9b `20261118` | 9.409.813.744 (no confirmado) | No disponible | 61/200 | 86/200 | Apache 2.0 | Hub, versiones `federal-state-20261118` y `federal-state-20261118-eval200` |

Otros modelos comparables de la misma categoría: no disponible.

## Limitaciones y advertencias

- Cambio incompatible de contrato: `xll-indexed-structure-v1` sustituye a `bill-indexed-text-structure-v1`; las entradas y salidas difieren y no se puede comparar precisión emparejada entre protocolos.
- El rendimiento en árboles exactos es bajo en el cohorte estatal (8/100) y especialmente en Hawái (2/9), Washington (0/5) y Wisconsin (0/3), con F1 de nodos por debajo de 0.64 en esos estados.
- En el cohorte federal se produjeron 12 cortes por límite, 1 repetición, 1 timeout y 1 salida inválida; en el global, 16 cortes, 1 repetición, 1 timeout y 4 salidas inválidas.
- Las referencias de evaluación son proyecciones del texto fuente con atributos vacíos, no oro elaborado por expertos; las estatales son proyecciones plateadas que eliminan atributos de origen.
- El modelo está orientado al inglés y a legislación de EE. UU.; no hay evidencia de generalización a otros idiomas o jurisdicciones.
- Riesgo de alucinación estructural: aunque el renderizador copia el texto fuente, el árbol de etiquetas y spans puede ser incorrecto o incompleto.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero conviene revisar las obligaciones del modelo base Qwen3.5-9B.
- El repositorio ocupa 74,5 GB y no se documentan cuantizaciones oficiales, lo que complica el despliegue en entornos con VRAM limitada.
- No se documentan datos sobre sesgos, eval generalistas ni comportamiento fuera del dominio legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/tree/bills-standard-tree-20261223
- Benchmark 200 casos: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/resolve/bills-standard-tree-20261223/benchmark200.jsonl
- Puntuaciones: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/blob/bills-standard-tree-20261223/scores.json
- Script de reproducción: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/blob/bills-standard-tree-20261223/replay.py
- Puntuaciones emparejadas con el checkpoint anterior: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/blob/bills-standard-tree-20261223/matched-20261118-scores.json
- Checkpoint anterior `federal-state-20261118-eval200`: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b/tree/federal-state-20261118-eval200
- Checkpoint anterior `federal-state-20261118`: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b/tree/federal-state-20261118
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
