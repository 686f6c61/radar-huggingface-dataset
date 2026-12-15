# Premvkmishraa/doctrail-embeddings

## Resumen

DocTrail (`Premvkmishraa/doctrail-embeddings`) es un modelo de embeddings de frases derivado de `BAAI/bge-small-en-v1.5`, ajustado por el autor Premvkmishraa para recuperacion semantica sobre tickets de Jira, discusiones de ingenieria y documentacion de Confluence. No se entrena desde cero: hereda la arquitectura BERT-small del modelo base y aplica un fine-tuning contrastivo sobre pares de consultas y documentos de dominio.

El modelo aborda tres problemas tipicos de las bases de conocimiento internas: desajuste de vocabulario entre informes informales y documentacion estructurada, enlazado entre documentos de Jira y Confluence, y distractores con terminologia superficialmente parecida pero causa raiz distinta. Genera embeddings CLS de 384 dimensiones normalizados L2 con una ventana de 512 tokens, lo que lo mantiene muy ligero (unos 133 MB en safetensors) y apto para despliegue en CPU o GPU de gama baja.

Es relevante porque propone un flujo completo de recuperacion hibrida (BM25 + DocTrail + Reciprocal Rank Fusion + refuerzo de claves Jira) publicado en GitHub, aunque el conjunto de entrenamiento es sintetico y pequeno, por lo que las mejoras deben validarse en datos reales antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-small (derivado de `BAAI/bge-small-en-v1.5`) |
| Parametros totales | 33.360.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors FP32/FP16 segun el repo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (modelo base bajo MIT) |
| Formato de pesos | safetensors (`model.safetensors`, ~127,3 MiB / 133,5 MB) |
| Dimension de embedding | 384 |
| Pooling | CLS + normalizacion L2 |
| Metrica de similitud | Similitud coseno |
| Prefijo de consulta | `"Represent this sentence for searching relevant passages: "` |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

DocTrail parte de `BAAI/bge-small-en-v1.5` (familia FlagEmbedding, BERT-small con 33,36 M de parametros) y aplica fine-tuning contrastivo con perdida de negativos in-batch equivalente a `MultipleNegativesRankingLoss`, escala de temperatura 20,0 y similitud coseno. El entrenamiento usa construccion de lotes core-diverse (como maximo una fila por escenario subyacente por lote, `batch_size=32`) y enmascaramiento de falsos negativos (`alt_positive_ids`) en el denominador contrastivo.

Los hiperparametros son: 1 epoca (96 pasos de optimizacion), warmup lineal de 9 pasos y decaimiento lineal, optimizador AdamW con `lr=2e-5` y `weight_decay=0.01`, precision mixta FP16 sobre Tesla T4, longitud maxima 512 y semilla 42. La seleccion de checkpoint se hizo sobre `validation_pairs.jsonl` (260 consultas, 675 documentos) maximizando `(nDCG@10, MRR@10, Recall@5)`, alcanzando en validacion `Recall@1 = 0,665`, `Recall@5 = 0,873`, `MRR@10 = 0,750` y `nDCG@10 = 0,680`.

El dataset es sintetico y ensamblado con plantillas: 675 documentos (395 tickets de Jira y 280 secciones de Confluence) sobre 56 nucleos de escenario de ingenieria expandidos en 5 familias de servicio/entorno. Los splits estan separados por nucleo de escenario: entrenamiento con 3.000 pares de 39 nucleos, validacion con 260 consultas de 8 nucleos y test retenido con 348 consultas y juicios de relevancia graduados (escala 0-3) de 9 nucleos.

## Capacidades

- Generacion de embeddings de frases para recuperacion semantica y busqueda por similitud coseno.
- Extraccion de caracteristicas (`feature-extraction`) compatible con `sentence-transformers` y Text Embeddings Inference.
- Recuperacion en dominio de ingenieria: tickets de Jira, discusiones tecnicas y secciones de Confluence.
- Enlazado entre documentos de distintas fuentes (Jira y Confluence) mediante similitud densa.
- Soporte de recuperacion hibrida cuando se combina con BM25 y emparejamiento exacto de claves Jira (segun el repositorio del autor).
- Prefijo de consulta especifico para mejorar el ranking de pasajes relevantes.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica interna sobre Jira y Confluence: indexar tickets y secciones con DocTrail y recuperar los documentos mas cercanos a una consulta en lenguaje natural, usando el prefijo de consulta recomendado y similitud coseno sobre embeddings de 384 dimensiones.
- Enlazado de incidencias con documentacion: dada una descripcion informal de un fallo, recuperar runbooks, ADR o guias de troubleshooting relacionados gracias al ajuste contrastivo sobre pares consulta-documento.
- Asistente de soporte tecnico interno: combinar DocTrail con BM25 y Reciprocal Rank Fusion para responder consultas de empleados sobre incidencias historicas, usando emparejamiento exacto de claves para identificadores como `TST-5685`.
- Deduplicacion y agrupacion de tickets: calcular embeddings de tickets y agrupar por similitud para detectar incidencias duplicadas o relacionadas dentro de un mismo servicio.
- Construccion de un pipeline RAG sobre base de conocimiento de ingenieria: usar DocTrail como recuperador denso y pasar los pasajes recuperados a un LLM generador, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Clasificacion y enrutado de incidencias: comparar el embedding de un ticket nuevo con embeddings de categorias o equipos predefinidos para asignarlo al grupo adecuado.
- Evaluacion de calidad de documentacion: medir la similitud entre documentacion existente y las consultas reales de los usuarios para detectar secciones con baja cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de validacion interna sobre su propio dataset sintetico:

| Metrica (validacion) | Valor |
|---|---|
| Recall@1 | 0,665 |
| Recall@5 | 0,873 |
| MRR@10 | 0,750 |
| nDCG@10 | 0,680 |

No hay comparacion publicada contra `BAAI/bge-small-en-v1.5` ni contra otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (pesos de ~133 MB), alrededor de 0,3-0,5 GB en FP16; el consumo real depende del tamano de lote y de la longitud de secuencia (maximo 512 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4); tambien funciona en CPU con latencias de milisegundos por frase.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), ONNX Runtime, y exportacion a GGUF para llama.cpp si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| DocTrail (`Premvkmishraa/doctrail-embeddings`) | 33,36 M | 512 | 384 | Apache 2.0 | Fine-tune de bge-small-en-v1.5 sobre dataset sintetico Jira/Confluence |
| `BAAI/bge-small-en-v1.5` | 33,36 M | 512 | 384 | MIT | Modelo base, proposito general en ingles |
| `BAAI/bge-base-en-v1.5` | ~109 M | 512 | 768 | MIT | Version mayor del mismo proyecto FlagEmbedding |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | 256 | 384 | Apache 2.0 | Alternativa ligera de proposito general |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es completamente sintetico y ensamblado con plantillas, con servicios, entornos y claves ficticias; no proviene de un espacio de trabajo empresarial real.
- Solo existen 39 nucleos de escenario en entrenamiento y 9 en test retenido, por lo que las consultas dentro de un mismo nucleo estan correlacionadas y la varianza por categoria puede ser alta.
- Las mejoras observadas en el dataset sintetico no garantizan rendimiento en datos reales de Jira/Confluence sin una evaluacion separada con consultas etiquetadas por humanos.
- Los embeddings densos no son suficientes para claves alfanumericas exactas como `TST-5685`; el propio autor recomienda combinarlos con BM25 y emparejamiento exacto.
- Solo soporta ingles; no hay informacion sobre otros idiomas.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos sin troceado previo.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de recuperacion incorrecta cuando los documentos comparten terminologia superficial.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es MIT y conviene conservar las atribuciones correspondientes.
- El repositorio tiene muy poca traccion (44 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Premvkmishraa/doctrail-embeddings
- Repositorio GitHub del autor: https://github.com/Premvkmishra/doctrail-embeddings
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Paper C-Pack (arXiv:2309.07597): https://arxiv.org/abs/2309.07597
