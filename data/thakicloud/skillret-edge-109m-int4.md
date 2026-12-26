# ThakiCloud/SKILLRET-Edge-109M-int4

## Resumen

SKILLRET-Edge-109M-int4 es un bi-encoder de 109,5 millones de parámetros desarrollado por ThakiCloud para recuperación de habilidades de agente (skill retrieval): seleccionar la herramienta o skill adecuada de un catálogo a partir de una petición en lenguaje natural. Se obtuvo mediante destilación desde el modelo profesor ThakiCloud/SKILLRET-Embedding-0.6B (0,6B parámetros) y está diseñado para ejecutarse en CPU junto al agente, lo que lo hace apto para entornos de inferencia en dispositivo (on-device).

El modelo es cuantizado en int4 con granularidad de grupo 16 (int4/g16) y se distribuye en un fichero empaquetado de 82,0 MB junto a un cargador personalizado (`skillret_lowbit.py`), con un total de 83,0 MB por descarga y 82,1 MB de pesos en memoria. Sobre el split de test público de SkillRet (4.392 consultas y 6.006 skills) obtiene un NDCG@10 de 79,21, por encima del profesor (78,48) y al nivel de la variante fp16 (79,18). Es relevante ahora porque permite recuperación de skills con calidad comparable al profesor en una huella de disco 14,5 veces menor (1191,6 MB frente a 82,0 MB), y porque la revisión de diciembre de 2026 elimina la copia fp16 de la raíz para que la carga por defecto use realmente los pesos de bajo bit.

Se trata de un modelo especializado en inglés: no generaliza fuera del dominio de SkillRet. En corpora no vistos obtiene 7,31 en NFCorpus y 53,07 en SciFact, muy por debajo de embedders generales de tamaño similar (aproximadamente 31-39 y 64-78 respectivamente). Debe usarse exclusivamente para skill retrieval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bi-encoder BERT (biblioteca sentence-transformers, pipeline feature-extraction) |
| Parámetros totales | 109,5 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens efectivos en la evaluación; `tokenizer_config.json` anuncia 512 (usar `truncation=True` y `max_length=256`) |
| Tipos de cuantización | int4/g16 (por defecto en la raíz); int3/g16 e int3/g32 en la comparativa; fp16 disponible en la revisión `fp16-compat` |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model-int4-g16.bin` (82,0 MB) + `model-side-fp16.safetensors` (257 kB) con cargador `skillret_lowbit.py`; la revisión `fp16-compat` mantiene `model.safetensors` fp16 (219,0 MB) |
| Bits por peso (fichero completo) | 6,01 |
| Tamaño del repo | 0,3 GB |
| Modelo base | ThakiCloud/SKILLRET-Edge-109M |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT que codifica consultas y documentos en el mismo espacio vectorial (embeddings ya normalizados en L2). Se destiló desde ThakiCloud/SKILLRET-Embedding-0.6B sobre el conjunto de datos ThakiCloud/SKILLRET, orientado a emparejar peticiones en lenguaje natural con descripciones de skills y catálogos de herramientas. Las consultas se codifican sin prefijo de instrucción, según se indica en `query_prefix.json`. El fichero `tokenizer_config.json` anuncia una longitud máxima de 512, pero la evaluación se realizó con longitud 256, por lo que para reproducir los resultados hay que forzar `truncation=True` y `max_length=256`.

La cuantización int4 con grupo de 16 se aplica mediante un cargador personalizado (`skillret_lowbit.py`) que ejecuta los pesos empaquetados directamente, con opción `resident="packed"` (por defecto) o `resident="fp32"`. La revisión de noviembre de 2026 retiró dos experimentos de la sección "What did NOT work" (destilación con profesor de 8B y minería de negativos duros) que no se revalidaron bajo el contrato de evaluación actual, y eliminó afirmaciones de empate estadístico no respaldadas por pruebas pareadas. No hay datos disponibles en la información proporcionada sobre volumen total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de consultas y de descripciones de skills en inglés para recuperación por similitud vectorial.
- Emparejamiento consulta-skill en un catálogo ("I need to convert a spreadsheet into a chart" frente a "Chart Builder | turn tabular data into bar/line charts").
- Ejecución en CPU junto al agente, con cargador directo sin necesidad de sentence-transformers.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles.
- Carga en CUDA, Apple MPS o CPU (detección automática en sentence-transformers; el cargador directo admite "cpu", "cuda", "mps" y "auto").
- No es un modelo generativo: no tiene tool calling, razonamiento multi-paso ni capacidades de visión o audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Enrutado de skills en agentes locales: dado un catálogo de herramientas y una petición del usuario, codificar ambas partes y seleccionar las mejores candidatas con similitud coseno, ejecutándose en la misma CPU que el agente con 82,1 MB en memoria.
- Selección de herramientas en asistentes on-device: integrar el modelo en aplicaciones de escritorio o móviles donde no hay GPU ni conectividad, aprovechando la carga sin PyTorch de sentence-transformers.
- Filtrado previo (pre-retrieval) en pipelines RAG de agentes: usar el modelo para reducir un catálogo grande a un top-k de skills y pasar solo esas a un componente más costoso.
- Indexación de catálogos de skills: precomputar embeddings de descripciones de skills con el cargador en modo `packed` y almacenarlos para búsquedas posteriores de baja latencia.
- Despliegue en servidores de embeddings: servir el modelo con Text Embeddings Inference para exponer un endpoint de búsqueda de skills compartido por varios agentes.
- Evaluación de calidad de catálogos: comparar descripciones de skills alternativas midiendo qué formulación recupera mejor las consultas reales de los usuarios (el NDCG@10 sirve como métrica de referencia).
- Búsqueda de habilidades en documentación interna: aunque el modelo está especializado en skills, puede usarse para recuperar entradas de un catálogo interno de herramientas siempre que el dominio se parezca al de SkillRet; para documentación general debe emplearse un embedder generalista.

## Benchmarks y rendimiento

Los resultados publicados corresponden al split de test público de ThakiCloud/SKILLRET (4.392 consultas / 6.006 skills), con NDCG@10 y error estándar por consultas:

| Variante | Tamaño en disco | NDCG@10 | Frente al profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| int4 / g16 (este modelo) | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4% |
| int3 / g32 | 54,7 MB | 77,10 ± 0,44 | 98,2% |

Frente a la variante fp16 la diferencia es de +0,03 puntos porcentuales, sin prueba pareada que permita afirmar superioridad ni empate estadístico. El beneficio medido es de tamaño: 219,0 MB a 82,0 MB, 2,7 veces menor con la misma puntuación observada. Los embeddings de ambas variantes coinciden con similitud coseno ≥ 0,999999. Comparativa de tamaño de descarga y memoria:

| Métrica | Antes (revisión `fp16-compat`) | Ahora (`main`) |
|---|---|---|
| Pesos que descarga una carga por defecto | `model.safetensors` fp16, 219,0 MB | `model-int4-g16.bin` 82,0 MB + `model-side-fp16.safetensors` 257 kB |
| Bytes descargados en una carga por defecto | 219,7 MB | 83,0 MB |
| Pesos en memoria (cargador empaquetado) | 437,9 MB (fp32) | 82,1 MB |
| Bits por peso del fichero completo | 16,0 | 6,01 |

Rendimiento fuera de dominio (corpora no vistos), frente a embedders generales similares o menores (31-39 y 64-78):

| Corpus | SKILLRET-Edge-109M-int4 | Embedders generales |
|---|---|---|
| NFCorpus | 7,31 | ~31-39 |
| SciFact | 53,07 | ~64-78 |

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU el cargador empaquetado mantiene 82,1 MB de pesos en memoria; la ruta antigua fp16 en memoria consumía 437,9 MB en fp32. No se han publicado cifras de VRAM en GPU.
- GPU recomendadas: no aplica para este modelo; campos como A100, H100 o RTX 4090 no aportan ventaja significativa a un modelo de 109,5 M con 82 MB de pesos. Admite CUDA y Apple MPS si se indican explícitamente.
- Cabe en cualquier equipo: con 83,0 MB de descarga total y 82,1 MB residentes, funciona en CPU de consumo general, portátiles y dispositivos embebidos.
- Opciones de despliegue: SentenceTransformer con `trust_remote_code=True`; cargador directo `skillret_lowbit.py` con dependencias `torch`, `tokenizers`, `safetensors` y `huggingface_hub`; Text Embeddings Inference (etiqueta `text-embeddings-inference`); endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada (no se publican tiempos de inferencia para el estudiante; la latencia del profesor se reporta por separado con sus propias condiciones de medición).
- Advertencia de carga: `SentenceTransformer` sin `trust_remote_code=True` falla con `ModuleNotFoundError`; `transformers.AutoModel.from_pretrained` falla con `OSError` porque la raíz ya no contiene pesos en formato transformers. Para mantener el comportamiento anterior hay que fijar `revision="fp16-compat"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (SkillRet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M-int4 (este) | 109,5 M | 256 tokens en evaluación (anuncia 512) | 79,21 ± 0,42 | Apache 2.0 | 83,0 MB, inf4/g16 |
| SKILLRET-Edge-109M fp16 (`fp16-compat`) | 109,5 M | 256 tokens en evaluación | 79,18 ± 0,42 | Apache 2.0 | 219,0 MB, fp16 |
| SKILLRET-Edge-109M int3/g16 | 109,5 M | 256 tokens en evaluación | 78,04 ± 0,44 | Apache 2.0 | 68,4 MB, int3/g16 |
| SKILLRET-Edge-109M int3/g32 | 109,5 M | 256 tokens en evaluación | 77,10 ± 0,44 | Apache 2.0 | 54,7 MB, int3/g32 |
| SKILLRET-Embedding-0.6B (profesor) | 0,6 B | no disponible | 78,48 | no disponible | 1191,6 MB |

Frente a embedders generales de tamaño similar o menor: en NFCorpus este modelo obtiene 7,31 frente a 31-39, y en SciFact 53,07 frente a 64-78. No se dispone de datos de otros modelos específicos de skill retrieval para comparar en el mismo dominio.

## Limitaciones y advertencias

- Especialización estricta: el modelo no generaliza. Fuera del dominio de SkillRet se degrada drásticamente (7,31 en NFCorpus, 53,07 en SciFact). Usar un embedder generalista para cualquier tarea que no sea recuperación de skills.
- Solo inglés: no hay soporte multilingüe; consultas o catálogos en otros idiomas no son fiables.
- Longitud efectiva de 256 tokens: aunque `tokenizer_config.json` anuncia 512, el uso por defecto puede alterar los embeddings en entradas largas; hay que forzar `truncation=True` y `max_length=256`.
- Sin prefijo de instrucción: las consultas deben codificarse desnudas, tal como se indica en `query_prefix.json`; añadir prefijos puede empeorar la recuperación.
- Cambio incompatible en la raíz (diciembre de 2026): el código previo que cargaba el modelo sin `trust_remote_code=True` o con `AutoModel` falla. Fijar `revision="fp16-compat"` restaura el comportamiento anterior.
- Dependencia de código remoto: requiere `trust_remote_code=True` y el módulo `skillret_lowbit.py`, lo que implica confiar en código del autor en pipelines de producción.
- Evidencia estadística limitada: la comparación con fp16 no cuenta con prueba pareada; no puede afirmarse superioridad ni empate formal.
- Historia de correcciones: en noviembre de 2026 se retiraron afirmaciones no respaldadas por pruebas pareadas y dos experimentos marcados como no revalidados; conviene revisar los cambios de la model card antes de citar resultados.
- Sesgos: no disponibles en la información proporcionada. Riesgo de alucinación: no aplica como teoría, pero el modelo puede devolver rankings incorrectos en catálogos con descripciones muy ambiguas o fuera del dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución; conservar avisos de copyright y licencia. Verificar compatibilidad con la licencia del profesor no especificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M-int4
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Artículo arXiv 2605.05726: https://arxiv.org/abs/2605.05726
- Artículo arXiv 2609.16391: https://arxiv.org/abs/2609.16391
