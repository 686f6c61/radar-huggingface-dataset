# nicolauduran45/affilgood-ror-gte-full

## Resumen

AffilGood ROR GTE Full es un modelo de reranking especializado en la desambiguación de afiliaciones institucionales contra el registro ROR (Research Organization Registry). Dado un texto de afiliación (por ejemplo, el pie de un artículo científico) y un conjunto de candidatos ROR recuperados previamente, el modelo selecciona el `ror_id` correcto o devuelve `NONE` cuando ningún candidato es adecuado. Lo desarrolla el usuario nicolauduran45 en el contexto del proyecto AffilGood (SIRIS-Lab) y se publica como un fine-tuning completo del reranker multilingüe `Alibaba-NLP/gte-multilingual-reranker-base`.

El modelo resuelve un problema concreto y muy presente en pipelines de ciencia abierta y bibliometría: la normalización de afiliaciones a identificadores persistentes. Se trata de una tarea de clasificación cross-encoder con 305.959.681 parámetros, formulada como selección entre candidatos con rechazo explícito mediante un logit escalar `NONE` aprendido por separado. No es un modelo generativo: puntúa cada par (afiliación, candidato) y decide.

Su relevancia práctica radica en que combina reranking con rechazo calibrado, algo poco habitual en modelos de entity linking, y en que reporta métricas concretas sobre un conjunto de test de 2.819 ejemplos (Accuracy@1 del 90,95% incluyendo NONE, MRR@10 positivo de 0,968). El repositorio incluye el código de inferencia de referencia y los artefactos necesarios para reproducir el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder cross-encoder (base GTE multilingual reranker) |
| Parametros totales | 305.959.681 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (heredados del base multilingüe, no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (+ `none.pt` con el logit NONE) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `Alibaba-NLP/gte-multilingual-reranker-base`, un transformer encoder multilingüe orientado a reranking. La entrada se construye como par (query de afiliación, documento candidato) con un formato textual estructurado: campos `ORGANISATION`, `CITY`, `COUNTRY` y `AFFILIATION` para la query, y `ORGANISATION`, `CITY`, `COUNTRY` para el candidato. Los identificadores ROR no se incluyen en el texto del candidato; se devuelven desde metadatos. La puntuación se obtiene como logit de clasificación (single logit o diferencia entre última y primera clase según el modelo).

El entrenamiento se realizó mediante fine-tuning completo sobre el dataset `SIRIS-Lab/affilgood-reranking-preferences`, con objetivo de cross-entropy groupwise sobre candidatos muestreados más un escalar `NONE` entrenable. El muestreo de negativos combina hard negatives de mayor rango y negativos aleatorios adicionales. La mejor época fue la 3, con una accuracy de desarrollo de 0,9197. El rechazo NONE se implementa comparando la puntuación máxima de candidato con el logit NONE aprendido: si el máximo es mayor o igual, se selecciona el candidato; en caso contrario, se devuelve `NONE`. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su identificador.

## Capacidades

- Reranking de candidatos ROR para una afiliación dada, devolviendo el `ror_id` seleccionado.
- Rechazo explícito (`NONE`) cuando ningún candidato es adecuado, mediante umbral escalar aprendido.
- Puntuación individual de cada candidato (`candidate_scores`), útil para inspección y depuración.
- Extracción de `CITY` y `COUNTRY` a partir de campos explícitos `[CITY]` / `[COUNTRY]` en la query de recuperación; valores ausentes se representan como `Unknown`.
- Multilingüismo heredado del modelo base (no declarado explícitamente en la model card).
- No soporta tool calling, agentes, generación de texto libre ni razonamiento multi-paso; es un clasificador de pares.

## Casos de uso

- Normalización de afiliaciones en pipelines bibliométricos: dado un conjunto de afiliaciones extraídas de artículos, el modelo rerankea candidatos ROR recuperados por un retriever previo y asigna el identificador correcto, reduciendo la fragmentación de instituciones en bases de datos.
- Desambiguación de instituciones homónimas: cuando dos organizaciones comparten nombre (por ejemplo, campus de una misma universidad en países distintos), el modelo usa `CITY` y `COUNTRY` para discriminar y elegir el candidato correcto.
- Enriquecimiento de repositorios institucionales: integrado tras un paso de búsqueda léxica o vectorial sobre ROR, el reranker mejora la precisión de la asignación y evita falsos positivos mediante el rechazo NONE.
- Control de calidad en ciencia abierta: el logit NONE y las puntuaciones por candidato permiten marcar afiliaciones ambiguas para revisión humana en lugar de forzar una asignación incorrecta.
- Deduplicación de registros de investigación: al normalizar afiliaciones a ROR, se facilita la agregación de publicaciones, financiación y colaboraciones por institución.
- Integración en APIs de resolución de entidades: el modelo expone una interfaz `predict(target, candidates)` que devuelve `ror_id`, `none_logit` y `candidate_scores`, adecuada para servir como microservicio de reranking en un sistema mayor.
- Auditoría de datasets de afiliaciones: permite recalibrar el umbral NONE sobre nuevas distribuciones y medir precisión y recall de rechazo antes de desplegar.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido (2.819 ejemplos), leídos del fichero de evaluación cacheado del experimento original:

| Metrica | Valor |
|---|---:|
| Test examples | 2819 |
| Accuracy@1 incluyendo NONE | 0.909542 |
| Positive Accuracy@1 | 0.923888 |
| NONE precision | 0.853810 |
| NONE recall | 0.860502 |
| NONE F1 | 0.857143 |
| Positive MRR@10 | 0.968370 |
| Latencia medida (ms/query) | 47.664175 |

La latencia es dependiente del hardware y del tamaño de batch. El autor advierte que las métricas no han sido re-benchmarkeadas de forma independiente por el script de subida. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 305,9 M de parámetros, en fp32 serían aproximadamente 1,2 GB de pesos, y en bf16/fp16 alrededor de 0,6 GB, más overhead de activaciones y batch.
- GPU recomendadas: no declaradas por el autor. Por tamaño, cabe en GPUs consumer (RTX 3060 12 GB, RTX 4090, etc.) y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, por el tamaño del modelo; no se documenta el mínimo exacto.
- Opciones de despliegue: transformers con `trust_remote_code` cuando el base lo requiera; el repo es compatible con text-embeddings-inference y endpoints según los tags. No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: 47,66 ms/query medidos en el setup del autor (hardware y batch no especificados).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. Como referencia estructural, el modelo se apoya en `Alibaba-NLP/gte-multilingual-reranker-base` (mismo tamaño y arquitectura, sin fine-tuning específico para afiliaciones ni rechazo NONE) y en aproximaciones genéricas de entity linking contra ROR, pero no se aportan métricas comparables.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AffilGood ROR GTE Full | 305.959.681 | no disponible | Reranking afiliación-ROR con rechazo | no disponible | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | no disponible | no disponible | Reranking multilingüe genérico | no disponible | Hugging Face |
| Alternativas de entity linking ROR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El sistema solo elige entre los candidatos suministrados o rechaza todos; la cobertura del retriever previo condiciona la precisión alcanzable.
- El rechazo NONE usa un único umbral escalar y puede requerir recalibración tras cambios de dominio o distribución de afiliaciones.
- Las métricas y la latencia deben reevaluarse sobre nuevas distribuciones antes de desplegar en producción.
- Las licencias del modelo y del modelo base deben revisarse por separado; la licencia del modelo no está declarada.
- No se documentan sesgos conocidos, riesgos de alucinación (no es generativo) ni limitaciones idiomáticas específicas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación externa.
- La fecha de creación del repositorio (2026-12-10) es posterior a la fecha habitual de consulta; conviene verificar la integridad de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicolauduran45/affilgood-ror-gte-full
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Dataset de entrenamiento: https://huggingface.co/datasets/SIRIS-Lab/affilgood-reranking-preferences
- ROR (Research Organization Registry): https://ror.org
