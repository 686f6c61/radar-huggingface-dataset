# QomSSLab/etghan_tagging_v1_3-v4

## Resumen

Etaghan_tagging_v1_3-v4 es un modelo de clasificación de tokens (token-classification) especializado en la extracción de entidades nombradas de documentos judiciales en lengua persa (farsi). Lo desarrolla QomSSLab y se publica bajo el pipeline `token-classification` de Hugging Face. El modelo resuelve un problema muy concreto: estructurar automáticamente información de sentencias y escritos judiciales persas, identificando 25 tipos de entidades legales como nombres de demandantes y demandados, cargos de jueces, fechas de sentencia, plazos de apelación, imputaciones legales o lugares del delito.

La model card declara que se trata de una cabeza de clasificación de tokens basada en XLM-RoBERTa, aunque los tags del repositorio indican `modernbert`. Esta discrepancia entre la model card y los metadatos del repositorio conviene tenerla en cuenta al reproducir el modelo. El checkpoint contiene 307.550.234 parámetros en formato safetensors, con un tamaño de repositorio de 1,3 GB, lo que es coherente con un encoder de tamaño base (~278M) más una cabeza de clasificación y embeddings multilingües.

El modelo es relevante para el nicho de legaltech en persa, un idioma con pocos recursos NLP especializados en dominio jurídico. Su ventana de contexto, cuantizaciones y licencia no están documentadas en la información disponible, lo que limita su uso en producción sin una evaluación adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (model card indica XLM-RoBERTa; tags indican modernbert) con cabeza de clasificación de tokens |
| Parametros totales | 307.550.234 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fa (persa) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | transformers |
| Etiquetas de entidad | 25 tipos + clase O |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como una cabeza de clasificación de tokens entrenada sobre XLM-RoBERTa. Los metadatos del repositorio, sin embargo, incluyen el tag `modernbert`, lo que sugiere que el backbone podría ser ModernBERT en lugar de XLM-RoBERTa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en tareas de etiquetado). Tampoco se documenta ninguna innovación técnica específica más allá del propio ajuste supervisado para etiquetado de entidades.

El conjunto de etiquetas revela un diseño orientado a la estructura de resoluciones judiciales persas: distingue entre personas físicas y jurídicas (`DEFENDANT_NAME_NATURAL` frente a `DEFENDANT_NAME_LEGAL`), separa el nombre del padre de cada parte, y modela atributos procesales como `APPEALABILITY`, `FINALITY`, `PRESENCE` o `ABSENCE`. Esta granularidad indica un esquema de anotación construido específicamente para el dominio legal iraní.

## Capacidades

- Extracción de entidades nombradas en textos judiciales persas con 25 tipos de etiqueta.
- Identificación de partes procesales: demandante y demandado, tanto personas naturales como jurídicas.
- Extracción de datos de filiación (`PLAINTIFF_FATHER`, `DEFENDANT_FATHER`).
- Detección de autoridades judiciales: nombre del juez, cargo y firma.
- Extracción de metadatos procesales: fecha de sentencia, plazo de apelación, autoridad de apelación, finalidad.
- Identificación de la imputación legal (`LEGAL_CHARGE`), el objeto de la reclamación (`SUBJECT_OF_CLAIM`) y la reclamación del demandante (`PLAINTIFF_CLAIM`).
- Detección de lugar y fecha del delito.
- Reconocimiento de representante legal y direcciones de las partes.
- Salida agregable mediante `pipeline("token-classification", aggregation_strategy="simple")`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multimodalidad: es un modelo exclusivamente extractivo.

## Casos de uso

- Digitalización de archivos judiciales: procesar lotes de sentencias en PDF o texto y extraer automáticamente las partes, el juez y la fecha para poblar un sistema de gestión documental, aprovechando el esquema de 25 etiquetas diseñado para resoluciones persas.
- Indexación y búsqueda semántica de jurisprudencia: enriquecer cada sentencia con metadatos estructurados (imputación, objeto de la reclamación, autoridad de apelación) que permitan búsquedas filtradas por tipo de delito o tribunal.
- Automatización de expedientes de apelación: detectar `APPEALABILITY`, `APPEAL_AUTHORITY` y `APPEAL_DEADLINE` para generar avisos y plazos procesales en herramientas de gestión de despachos.
- Anonimización y seudonimización de documentos: localizar nombres de personas físicas, filiaciones y direcciones para sustituirlos antes de compartir sentencias con terceros o publicarlas.
- Extracción de partes para generación de escritos: alimentar plantillas de documentos legales con los nombres, representantes y direcciones detectados, reduciendo la introducción manual de datos.
- Analítica legal agregada: calcular estadísticas sobre tipos de imputación, tribunales o resultados procesales a partir de grandes volúmenes de resoluciones, usando la etiqueta `LEGAL_CHARGE` y `COURT_NAME` como dimensiones.
- Control de calidad de bases de datos legales: validar que los campos estructurados de un expediente coinciden con lo que el modelo extrae del texto original.

## Benchmarks y rendimiento

La model card reporta métricas de validación a nivel global y por etiqueta. No se ofrecen comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| Precision | 0,7323 |
| Recall | 0,7640 |
| F1 | 0,7478 |
| Accuracy | 0,9634 |

Desglose por etiqueta (selección representativa):

| Etiqueta | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| O | 0,9815 | 0,9808 | 0,9811 | 84816 |
| APPEAL_AUTHORITY | 0,9117 | 0,9921 | 0,9502 | 885 |
| ABSENCE | 0,9286 | 0,9630 | 0,9455 | 108 |
| DEFENDANT_FATHER | 0,9806 | 0,9806 | 0,9806 | 360 |
| JUDGE_NAME | 0,9437 | 0,9389 | 0,9413 | 393 |
| LEGAL_CHARGE | 0,9220 | 0,9300 | 0,9260 | 1029 |
| PLAINTIFF_CLAIM | 0,7235 | 0,7529 | 0,7379 | 2683 |
| SUBJECT_OF_CLAIM | 0,7586 | 0,7249 | 0,7413 | 1890 |
| COURT_NAME | 0,7294 | 0,7126 | 0,7209 | 261 |
| TIME_OF_OFFENSE | 0,8017 | 0,6549 | 0,7209 | 142 |
| PLACE_OF_OFFENSE | 0,4000 | 0,1500 | 0,2182 | 40 |
| JUDGE_SIGNATURE | 1,0000 | 1,0000 | 1,0000 | 0 |

Las etiquetas con mayor soporte (`PLAINTIFF_CLAIM`, `SUBJECT_OF_CLAIM`, `LEGAL_CHARGE`) muestran F1 en torno a 0,73-0,93. Las clases con poco soporte (`PLACE_OF_OFFENSE` con 40 ejemplos, `JUDGE_SIGNATURE` con 0) presentan métricas poco fiables o directamente no evaluables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2-1,3 GB solo para pesos, más activaciones y overhead del runtime; en la práctica, entre 2 y 3 GB.
- En fp16/bf16: alrededor de 0,6-0,7 GB de pesos, con un consumo total típico inferior a 2 GB.
- Cabe holgadamente en cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) e incluso en GPUs de gama baja con 4-6 GB.
- También es viable en CPU para lotes pequeños, dado el tamaño moderado del encoder.
- Opciones de despliegue: `transformers` con `pipeline` (documentado en la model card), y por compatibilidad de arquitectura, servidores de inferencia como TGI o vLLM si el backbone final resulta ser compatible. No se documentan pesos GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Para un encoder de ~300M de parámetros se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría contrastarlo con otros modelos de token-classification multilingües o persas (por ejemplo, variantes de XLM-R ajustadas a NER legal), pero no se aportan datos de rendimiento de esos modelos en esta ficha, por lo que la comparación cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v1_3-v4 | 307.550.234 | no disponible | 0,7478 (validación propia) | no disponible | Hugging Face |
| Alternativas de NER legal en persa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en persa (`fa`); no se ha validado su comportamiento en otros idiomas.
- El F1 global de 0,7478 es moderado para producción: la extracción de `PLACE_OF_OFFENSE` (F1 0,2182) y `COURT_NAME` (F1 0,7209) es especialmente débil.
- `JUDGE_SIGNATURE` aparece con soporte 0 en la validación, por lo que sus métricas perfectas no son significativas y la etiqueta no está realmente evaluada.
- Riesgo de alucinación de entidades en textos con formato atípico, ya que el modelo se ha ajustado sobre un esquema de anotación concreto de resoluciones judiciales iraníes.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; es un bloqueo potencial para integraciones en producto.
- Discrepancia entre la model card (XLM-RoBERTa) y los tags del repositorio (modernbert): conviene verificar el `config.json` antes de asumir una arquitectura concreta para el despliegue.
- Sin información sobre sesgos, composición del dataset ni proceso de anotación; no se puede evaluar la representatividad del corpus.
- El modelo no genera texto ni soporta tool calling: cualquier flujo de agentes debe orquestarse con un LLM separado que consuma las entidades extraídas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v1_3-v4
- Perfil del autor: https://huggingface.co/QomSSLab
- Documentación de `pipeline` de token-classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TokenClassificationPipeline
- Documentación de XLM-RoBERTa: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
- Documentación de ModernBERT: https://huggingface.co/docs/transformers/model_doc/modernbert
