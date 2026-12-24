# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un modelo de recuperación dispersa aprendida (learned sparse retrieval) para japonés, desarrollado por tkhshtsh0917 y publicado bajo el paraguas del toolkit muscari. Se construye sobre el encoder cl-nagoya/ruri-v3-pt-310m (314,6 millones de parámetros) y transforma consultas y documentos en vectores dispersos cuyas dimensiones corresponden a los 65.536 latentes de un autoencoder disperso (SAE), lo que permite indexarlos en un índice invertido clásico. El modelo está orientado a la extracción de características y a la búsqueda y reordenación (reranking) de texto en japonés.

La propuesta resulta relevante porque demuestra que una arquitectura de recuperación dispersa puede igualar a un modelo denso del mismo tamaño (media de 0,760 en 16 tareas de JMTEB-lite a 512 tokens y 0,785 a 8.192 tokens, frente a 0,757 y 0,776 de cl-nagoya/ruri-v3-310m) manteniendo latencias de búsqueda de 2,4 ms por consulta en un índice Lucene sobre un hilo de CPU. Además, el modelo se entrenó exclusivamente con datos cuyo uso comercial no está prohibido y sin filas derivadas de MS MARCO, lo que simplifica su adopción en entornos de producción bajo licencia Apache 2.0.

Se trata de un modelo de 314,6 millones de parámetros de pesos, entrenado a 256 tokens por texto aunque admite lecturas de hasta 8.192 tokens mediante `max_seq_length`. Requiere el toolkit muscari para cargarse y no necesita `trust_remote_code` cuando se usa su función `load_model`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (cl-nagoya/ruri-v3-pt-310m) + cabeza de autoencoder disperso (SAE) de 65.536 latentes |
| Parametros totales | 314.611.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; hasta 8.192 configurable con `model.max_seq_length`; entrenado a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder cl-nagoya/ruri-v3-pt-310m (un encoder ModernBERT de 315 millones de parámetros) y le añade una cabeza de autoencoder disperso (SAE) con 65.536 latentes, que constituyen las dimensiones del vector de salida. Se excluyen 27 de esos latentes, aquellos activos en más de la mitad de los documentos de entrenamiento. La similitud se calcula por producto escalar. El vector de consulta y el de documento pueden recortarse a sus pesos mayores en tiempo de búsqueda (por ejemplo, 64 y 256 dimensiones respectivamente) con una pérdida de nDCG@10 inferior a 0,005.

El entrenamiento se realizó con el toolkit muscari (commit 5e960b8, entre las versiones 0.1.2 y 0.1.3) a 256 tokens por texto, empleando los conjuntos cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR, sin filas derivadas de MS MARCO. El prompt de consulta es "検索クエリ: " y el de documento "検索文書: ", registrados como `query` y `document` y añadidos automáticamente por `encode_query` y `encode_document`. Existe un modelo hermano, muscari-ja-310m-vocab, cuyas dimensiones son los tokens del vocabulario, entrenado con las mismas filas, pérdida, pasos y tasa de aprendizaje para permitir comparaciones entre tipos de cabeza.

## Capacidades

- Recuperación de información en japonés mediante vectores dispersos indexables en un índice invertido (Lucene impact).
- Reordenación (reranking) de resultados de búsqueda.
- Extracción de características con Sentence Transformers (`feature-extraction`).
- Búsqueda en documentos largos, con soporte demostrado hasta 8.192 tokens (MultiLongDoc: 0,562 frente a 0,440 de ruri-v3-310m).
- Compatibilidad con indexado disperso y recorte de dimensiones activas (`max_active_dims`) para reducir coste de almacenamiento y búsqueda.
- Integración con Text Embeddings Inference (endpoints compatibles).
- Suma de puntuaciones con un modelo multi-vector (astilbe-ja-310m) para combinar señales de recuperación.
- No dispone de: generación de texto libre, razonamiento conversacional, capacidades multimodales (visión o audio), soporte multilingüe fuera del japonés.

## Casos de uso

- Motor de búsqueda web o corporativo en japonés: el modelo codifica documentos y consultas como vectores dispersos sobre 65.536 latentes e indexa en Lucene impact. Con latencias de 2,4 ms por consulta sobre 105.064 documentos en un hilo de CPU, es viable para búsqueda de baja latencia.
- Atención al cliente basada en FAQ: para búsquedas en JaGovFaqs y JaCWIR el modelo es competitivo y permite recuperar entradas relevantes de una base de conocimiento antes de pasar el contexto a un modelo generativo.
- Reordenación de resultados en pipelines de búsqueda existentes: utiliza las 5 tareas de reranking de JMTEB-lite (ESCI, JQaRA, JaCWIR, MIRACL, MultiLongDoc) y compite de cerca con modelos densos.
- Búsqueda en documentación técnica y artículos: sobre los conjuntos de NLP Journal (título-abstract, etc.) y MultiLongDoc, con capacidad de leer hasta 8.192 tokens por documento sin perder precisión.
- Recuperación sobre conjuntos con requisitos comerciales estrictos: al no usar MS MARCO ni datos con restricciones comerciales, encaja en organizaciones que exigen trazabilidad de licencias de entrenamiento.
- Recuperación híbrida combinada con búsqueda densa: la puntuación del modelo puede sumarse a la de astilbe-ja-310m, permitiendo mezclar un índice disperso con uno multi-vector.
- Sistemas de búsqueda con presupuesto de memoria acotado: el recorte de dimensiones activas (64 para consultas, 256 para documentos) reduce el coste de almacenamiento con una pérdida mínima de calidad.

## Benchmarks y rendimiento

Los datos proporcionados corresponden a JMTEB-lite: media de nDCG@10 sobre 11 tareas de recuperación, 5 de reranking y 16 totales, evaluado a 512 y 8.192 tokens.

| Modelo | Media 16 tareas @ 512 | Media 16 tareas @ 8.192 |
|---|---|---|
| muscari-ja-310m-sae | 0,760 | 0,785 |
| cl-nagoya/ruri-v3-310m (denso) | 0,757 | 0,776 |

En MultiLongDoc a 8.192 tokens, muscari-ja-310m-sae obtiene 0,562 frente a 0,440 de ruri-v3-310m. En JaGovFaqs y Mintaka, ruri-v3-310m supera al modelo disperso; en Mr. TyDi y MIRACL, japanese-splade-v2 está por delante.

El recorte de vectores a los 64 pesos mayores en consulta y 256 en documento reduce el nDCG@10 como máximo en 0,005 sobre los conjuntos seleccionados. El tiempo de búsqueda es de 2,4 ms por consulta de media para los 100 mejores resultados de MIRACL Lite (105.064 documentos) en un hilo de CPU, 2,0 ms con vectores recortados (japanese-splade-v2: 1,9 ms). La codificación de consulta tarda unos 18 ms en RTX 4090 y entre 118 y 302 ms en CPU.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; con 314,6 millones de parámetros en precisión de 16 bits, la estimación razonable es de 0,7–1 GB de pesos, más los latentes del SAE.
- GPU recomendadas: RTX 4090 validada (codificación de consulta ~18 ms). GPU profesionales como A100 o H100 son compatibles técnicamente pero no se han publicado mediciones.
- Cabe en GPU de consumo: sí, el modelo es lo bastante pequeño para tarjetas consumer con 4 GB de VRAM o más.
- Despliegue: toolkit muscari (`load_model` o `SparseEncoder` con `trust_remote_code=True`), Text Embeddings Inference (endpoints compatibles), y Sentence Transformers. Para índice invertido, Lucene impact.
- Latencia y throughput: 2,4 ms por consulta en búsqueda (un hilo de CPU, índice de 105.064 documentos); codificación de consulta ~18 ms en RTX 4090; 118–302 ms en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento JMTEB-lite (16 tareas @512) | Licencia | Notas |
|---|---|---|---|---|---|---|
| tkhshtsh0917/muscari-ja-310m-sae | Disperso (SAE) | 314,6 M | 512–8.192 | 0,760 | Apache 2.0 | Sin datos derivados de MS MARCO |
| cl-nagoya/ruri-v3-310m | Denso | 315 M | 512–8.192 | 0,757 | no disponible en la información | Base del anterior en su versión PT |
| japanese-splade-v2 | Disperso (vocabulario) | no disponible | no disponible | no disponible | no disponible | Mejor en Mr. TyDi y MIRACL; 1,9 ms por consulta |
| tkhshtsh0917/muscari-ja-310m-vocab | Disperso (vocabulario) | 314,6 M | 512–8.192 | no disponible | Apache 2.0 | Modelo hermano, mismas filas de entrenamiento |

## Limitaciones y advertencias

- El modelo solo cubre japonés: no está entrenado ni evaluado para otros idiomas.
- Es un modelo de recuperación, no un generador: no produce texto libre ni mantiene conversaciones; debe integrarse en un sistema de búsqueda con índice invertido.
- La longitud efectiva de entrenamiento es de 256 tokens; el uso hasta 8.192 tokens es una extensión evaluada pero no es el régimen de entrenamiento.
- Es más débil que ruri-v3-310m en JaGovFaqs y Mintaka, y que japanese-splade-v2 en Mr. TyDi y MIRACL; conviene validar en el dominio concreto de uso.
- La carga requiere el paquete muscari (versión >= 1.0,<2 recomendada); sin él Sentence Transformers rechaza la carpeta. Con muscari 0.1.x hay que usar la revisión `muscari-0.1`.
- El encoder del SAE se almacena en `1_SAEPooling/model.safetensors`, por lo que no se descarga el repositorio separado tkhshtsh0917/ruri-v3-pt-310m-sae-65k.
- No se publica cuantización específica ni benchmarks en estándares como MMLU, HumanEval o GSM8K (no aplicables a un modelo de recuperación).
- Riesgo de alucinación: no aplica al no generar texto, pero el recuperador puede devolver documentos irrelevantes en consultas fuera de dominio; los prompts de consulta y documento deben añadirse solo mediante `encode_query` y `encode_document`.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de licencia. Los datos de entrenamiento no derivan de MS MARCO y sus tarjetas no prohíben uso comercial según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo hermano (cabeza de vocabulario): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo multi-vector complementario: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Autoencoder disperso 65k: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Documentación de muscari: https://tkhshtsh0917.github.io/muscari/
- Guía de búsqueda con motor: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Paquete PyPI muscari: https://pypi.org/project/muscari/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datos de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft, https://huggingface.co/datasets/hpprc/mqa-ja, https://huggingface.co/datasets/hotchpotch/JFWIR
