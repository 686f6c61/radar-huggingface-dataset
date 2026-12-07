# RadiOtter/Radmatch-M3-V1

## Resumen

Radmatch-M3-V1 es un modelo de embeddings de texto especializado en radiología en inglés, desarrollado por RadiOtter. Su función concreta es ordenar candidatos de **impressions** (conclusiones) para una sección de **findings** (hallazgos) de un informe radiológico, mediante búsqueda semántica densa. No genera informes ni impresiones: produce representaciones vectoriales para recuperación.

Técnicamente es un ajuste fino completo del encoder BGE-M3 (basado en XLM-RoBERTa) de BAAI, con 567.754.752 parámetros y una dimensión de embedding denso de 1.024. El checkpoint publicado corresponde al paso 5.954, final de la segunda época de un entrenamiento planificado a tres épocas, por lo que se trata de una versión intermedia y no definitiva.

Su relevancia radica en que ofrece, según la comparación interna preliminar del autor, una mejora muy sustancial frente a alternativas generalistas en una tarea muy verticalizada: recuperar la impresión emparejada de un hallazgo radiológico. No obstante, esa evaluación es interna, no validada clínicamente y realizada con metadatos de filtrado, lo que limita las conclusiones que pueden extraerse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder BGE-M3 basado en XLM-RoBERTa |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana única; en el ejemplo de uso se truncan a 512 tokens las queries y a 256 los passages |
| Tipos de cuantización | no disponible (el repo contiene safetensors; la model card menciona uso de GGUF solo para los modelos comparados) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible para el checkpoint ajustado; el modelo base BGE-M3 es MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder transformer de tipo XLM-RoBERTa que produce representaciones densas, dispersas (sparse) y ColBERT. El ajuste fino se realizó sobre el encoder completo (full fine-tuning) con la configuración de entrenamiento unificado y auto-destilación de BGE-M3 habilitada, de modo que el modelo conserva las tres cabeceras de representación. La dimensión del embedding denso es 1.024.

El checkpoint publicado (paso 5.954) corresponde al final de la segunda época de un plan de tres épocas. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO (en un modelo de embeddings no serían el mecanismo habitual). La evaluación reportada cubre hallazgos e impresiones de radiología abdominal, mamaria, torácica, musculoesquelética, neurológica, medicina nuclear, obstetricia-ginecología, columna y vascular.

## Capacidades

- Generación de embeddings densos para búsqueda semántica y recuperación de texto radiológico.
- Ranking de impresiones candidatas dada una sección de hallazgos.
- Representaciones densas, dispersas y ColBERT disponibles por herencia de BGE-M3 (aunque solo la densa ha sido evaluada).
- Normalización L2 y cálculo de similitud coseno para recuperación top-k.
- Soporte de filtrado por metadatos en el pipeline de recuperación (subespecialidad, modalidad, procedimiento).
- Capacidad monolingüe: solo inglés.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Recuperación de impresiones de referencia: dado un hallazgo, recuperar impresiones históricas emparejadas para ayudar a redactar o validar conclusiones en un sistema de soporte a la documentación.
- Búsqueda semántica sobre corpus de informes: indexar un archivo de impresiones y consultar por similitud semántica de hallazgos, aprovechando la dimensión densa de 1.024.
- Deduplicación y agrupación de impresiones: usar los embeddings para agrupar conclusiones equivalentes o casi equivalentes en grandes volúmenes de informes.
- Sistemas de plantillas y sugerencias: integrar el ranking top-k en una interfaz de dictado radiológico que proponga impresiones frecuentes según el hallazgo detectado.
- Filtrado por subespecialidad y modalidad: combinar el ranking denso con metadatos (subespecialidad, modalidad, procedimiento) para reducir el conjunto de candidatos, escenario en el que el autor reporta el mejor Hit@1 (91,7 %).
- Investigación en recuperación biomédica: banco de pruebas para estudiar el ajuste de encoders multilingües generalistas a dominios clínicos muy específicos.
- Construcción de pipelines RAG sobre literatura o informes radiológicos: usar el modelo como recuperador en un sistema que luego consulte un LLM generador.

## Benchmarks y rendimiento

Comparación interna preliminar del autor (no validación clínica independiente). 3.004 queries de hallazgos contra 3.004 impresiones emparejadas; un acierto es coincidencia exacta normalizada.

| Modelo | Hit@1 sin filtro | Hit@1 filtro subespecialidad | Hit@1 subesp. + modalidad + procedimiento |
|---|---:|---:|---:|
| Radmatch-M3-V1 | 77,3 % | 78,5 % | 91,7 % |
| Qwen3-Embedding-0.6B | 38,1 % | 40,3 % | 70,1 % |
| EmbeddingGemma 2 | 33,4 % | 35,0 % | 64,2 % |
| BGE-M3 original | 30,5 % | 32,6 % | 63,8 % |
| all-MiniLM-L6-v2 | 29,1 % | 31,0 % | 61,6 % |

Con filtro de subespecialidad (conjunto medio de unos 409 candidatos):

| Modelo | Hit@5 | Hit@10 | MRR@10 |
|---|---:|---:|---:|
| Radmatch-M3-V1 | 90,7 % | 94,9 % | 0,838 |
| Qwen3-Embedding-0.6B | 58,1 % | 66,4 % | 0,480 |
| EmbeddingGemma 2 | 51,7 % | 59,6 % | 0,422 |
| BGE-M3 original | 46,5 % | 54,1 % | 0,388 |
| all-MiniLM-L6-v2 | 46,9 % | 55,2 % | 0,380 |

Advertencia del autor: Radmatch-M3-V1 se evaluó con FlagEmbedding y el resto con ficheros GGUF vía LM Studio, por lo que entornos de ejecución, precisión y manejo de entrada pueden afectar a la comparación. Los filtros asumen metadatos correctos en tiempo de recuperación.

## Requisitos de hardware

- Con 567,7 M de parámetros, el modelo en fp32 ocupa aproximadamente 2,3 GB de pesos; en fp16, alrededor de 1,1 GB.
- Inferencia en GPU: cabe con holgura en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; también en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- En CPU es viable para lotes pequeños, aunque la model card desactiva fp16 por defecto (`use_fp16=False`) y recomienda activarlo solo con GPU compatible.
- Despliegue: FlagEmbedding 1.3.5 con Transformers >=4.41,<5. También puede servirse como modelo de feature-extraction con TGI o mediante infraestructura de embeddings propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Hit@1 (subesp.) |
|---|---|---|---|---|---|
| Radmatch-M3-V1 | 567,7 M | no disponible | Embeddings radiológicos | no disponible | 78,5 % |
| BGE-M3 | ~568 M | hasta 8.192 tokens (según documentación del base) | Embeddings multilingües generalistas | MIT | 32,6 % |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | Embeddings generalistas | no disponible | 40,3 % |
| EmbeddingGemma 2 | no disponible | no disponible | Embeddings generalistas | no disponible | 35,0 % |

La comparación de rendimiento procede exclusivamente de la evaluación interna del autor y no es directamente trasladable a otros corpus.

## Limitaciones y advertencias

- Modelo no validado clínicamente; no es una herramienta de diagnóstico y requiere revisión por un profesional cualificado.
- Checkpoint intermedio (época 2 de 3): puede no representar el rendimiento final del entrenamiento.
- Solo inglés; sin soporte multilingüe declarado.
- Las impresiones recuperadas pueden ser incorrectas o incompletas.
- Los resultados de la comparación interna no deben interpretarse como precisión clínica ni como evidencia de rendimiento en un corpus de producción mayor.
- El rendimiento con filtros depende de que los metadatos (subespecialidad, modalidad, procedimiento) estén disponibles y sean correctos.
- Solo se ha evaluado la recuperación densa; las representaciones sparse y ColBERT requieren evaluación separada.
- Licencia del checkpoint ajustado no especificada: riesgo para uso comercial hasta que el autor la defina.
- Sesgos por institución, estilo de informe, modalidad y población de pacientes no caracterizados.

## Enlaces

- Hugging Face: https://huggingface.co/RadiOtter/Radmatch-M3-V1
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Paper BGE-M3: https://arxiv.org/abs/2402.03216
