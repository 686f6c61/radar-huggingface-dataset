# zeekay/zen-reranker-8B

## Resumen

Zen Reranker 8B es un modelo cross-encoder de reranking para puntuación de relevancia en pipelines de recuperación y RAG, publicado bajo el paraguas Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La ficha corresponde a la variante `zeekay/zen-reranker-8B` (Zach Kelling Research Edition), un fork de investigación personal derivado del checkpoint canónico `zenlm/zen-reranker-8B`.

El modelo cuenta con 8.188.548.096 parámetros almacenados en safetensors (16,4 GB de repositorio) y se expone con la etiqueta `text-classification` en transformers, aunque el Hub también lo etiqueta con `text-generation`. Está vinculado a la familia Qwen3 por los tags del repositorio y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones de atribución más allá de la licencia estándar.

Su relevancia radica en cubrir la segunda etapa de recuperación: dado un conjunto de documentos candidatos devueltos por un retriever (BM25, embeddings), el cross-encoder puntúa cada par consulta-documento conjuntamente, lo que habitualmente mejora la precisión del ranking frente a la búsqueda vectorial aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (familia Qwen3 segun tags del repositorio) |
| Parametros totales | 8.188.548.096 (8,19 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Metadatos adicionales: tamano del repositorio 16,4 GB; pipeline `text-classification`; libreria `transformers`; compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`; modelo base `zenlm/zen-reranker-8B` (relacion `finetune`); 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La model card describe el modelo como un **cross-encoder de reranking** para puntuacion de relevancia de alta precision en pipelines de recuperacion y RAG. En un cross-encoder, consulta y documento se concatenan y se procesan conjuntamente en una sola pasada del transformer, de modo que la atencion cruzada entre ambos condiciona la representacion de la secuencia completa; la cabeza de clasificacion emite una puntuacion de relevancia por par. Los tags del repositorio asocian la arquitectura a la familia **Qwen3**, lo que es coherente con un backbone decoder-only de ~8 B de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de ancho de banda especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta el procedimiento de finetune que separa este fork de investigacion de `zenlm/zen-reranker-8B`. La variante es un finetune del checkpoint canonico, segun los metadatos del Hub.

## Capacidades

- Scoring de relevancia consulta-documento en modo cross-encoder (una puntuacion por par).
- Reranking de listas de candidatos en pipelines de recuperacion y RAG.
- Clasificacion de texto (pipeline `text-classification` en transformers).
- Multilinguee limitado a ingles y chino segun el campo `language` del modelo.
- Integracion con `text-embeddings-inference` y endpoints compatibles del Hub.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentado (el objetivo declarado es reranking, no generacion libre).
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- **Reranking en pipelines RAG**: tras recuperar los 50-100 candidatos mas cercanos con un indice vectorial o BM25, el cross-encoder puntua cada par consulta-documento; los 3-5 documentos mejor puntuados se pasan al LLM generador, reduciendo ruido en el contexto.
- **Busqueda empresarial sobre documentacion interna**: puntuacion de parrafos de wikis, manuales o tickets de soporte frente a la consulta del usuario, reordenando los resultados de una primera etapa de recuperacion lexica o semantica.
- **Atencion al cliente automatizada**: seleccion de los articulos de base de conocimiento mas relevantes para una pregunta multi-turno antes de redactar la respuesta, con el reranker actuando como filtro de precision.
- **E-commerce y busqueda de productos**: ordenar candidatos recuperados por un motor de busqueda segun la probabilidad de satisfacer la intencion de la consulta; el cross-encoder captura matices (talla, color, compatibilidad) que la similitud vectorial no modela.
- **Evaluacion y depuracion de datasets de recuperacion**: generar etiquetas de relevancia continuas para pares (query, passage) y auditar la calidad de indices o embeddings comparando su top-k con el ranking del reranker.
- **Filtrado de resultados antes de un burst de generacion**: reducir el coste de inferencia del LLM al pasar de decenas de documentos recuperados a un conjunto pequeño y de alta precision, util en entornos con presupuesto de tokens limitado.
- **Conjuntos de datos de doble idioma ingles-chino**: el soporte declarado `en, zh` cubre escenarios bilingues como busqueda interna en organizaciones con documentacion en ambos idiomas o foros tecnicos chinos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia en fp16/bf16**: ~16,4 GB solo de pesos, con overhead adicional de activaciones y la secuencia de consulta+documento; en la practica, se recomienda reservar entre 20 y 24 GB por instancia para batching pequeno.
- **Cuantizacion a 8 bits**: ~8,2 GB de pesos, lo que permite encajar en GPUs de 16 GB con margen ajustado; a 4 bits (si se genera GGUF/AWQ) rondaria los 4-5 GB, aunque el repositorio no publica esas variantes.
- **GPUs recomendadas**: A100 40/80 GB, H100 80 GB o L40S para servicio multi-cliente y batching alto; RTX 4090 24 GB o L4 24 GB son adecuadas para inferencia en fp16 con lotes modestos.
- **Consumer GPU**: cabe en RTX 4090 24 GB en fp16; en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) solo en el limite si se generan pesos en 8 bits; en GPUs de 8-12 GB no es viable en fp16 sin cuantizacion agresiva.
- **Opciones de despliegue**: transformers (ruta oficial), `text-embeddings-inference` (compatibilidad declarada en los tags), Hugging Face Inference Endpoints (`endpoints_compatible`), y vLLM/TGI si se confirma el soporte para el modelo; los tags no citan GGUF y la model card solo menciona transformers, por lo que llama.cpp/Ollama no estan documentados.
- **Latencia y throughput**: no disponibles. Como referencia de categoria, un cross-encoder de 8 B en A100 80 GB procesa tipicamente cientos a miles de pares por segundo con batch; para N candidatos por consulta conviene reordenar por lotes en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-reranker-8B | 8,19 B | No disponible | Cross-encoder reranking (text-classification) | Apache-2.0 | Sparsetensors en HF; 0 descargas |
| zenlm/zen-reranker-8B (canonico) | 8,19 B | No disponible | Reranking | Apache-2.0 | Checkpoint base declarado en la ficha |
| bge-reranker-v2-m3 | No documentado en la informacion disponible | No disponible | Reranking multilingue | No documentado | No consultado |
| qwen3-reranker-8b | No documentado en la informacion disponible | No disponible | Reranking | No documentado | No consultado |

No hay datos de rendimiento publicados en la informacion disponible para establecer comparativas numericas. La unica comparativa fiable a partir del material aportado es frente al checkpoint base `zenlm/zen-reranker-8B`, del cual este repositorio es un finetune de investigacion.

## Limitaciones y advertencias

- **Modelo de investigacion personal**: la variante `zeekay/zen-reranker-8B` se declara como fork personal ("Research Edition"), sin garantia de soporte ni mantenimiento continuado; para produccion conviene evaluar el checkpoint canonico `zenlm/zen-reranker-8B`.
- **Cobertura idiomatica**: solo se declaran `en` y `zh`; no hay evidencia de calidad en castellano ni en otros idiomas. Para busquedas en espanol la precision no esta documentada.
- **Riesgo de alucinacion**: el reranker no genera texto libre, pero puede asignar puntuaciones altas a documentos engañosos o adversarios; conviene acotar via umbrales y filtros de material.
- **Contexto y longitud**: la longitud de contexto no esta documentada; los documentos muy largos pueden truncarse sin que se exponan mecanismos de segmentacion por pasajes.
- **Sesgos**: no se documenta ninguna auditoria de sesgos; al derivar de Qwen3 y entrenarse en ingles/chino puede heredar sesgos de los datos de pretraining en temas sensibles.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de consulta, coherente con una variante recien publicada; no ha habido validacion de la comunidad en este checkpoint.
- **Licencia**: Apache-2.0 permite uso comercial sin restriccion de campo de uso; se debe conservar el aviso de licencia y NOTICE.
- **Trazabilidad de arquitectura**: el tag Qwen3 y el pipeline `text-classification` conviven con el tag `text-generation`; conviene confirmar en el codigo del repositorio el modo de uso previsto (cabeza de clasificacion vs generacion condicionada) antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeekay/zen-reranker-8B
- Checkpoint canonico (base): https://huggingface.co/zenlm/zen-reranker-8B
- Archivos del repositorio base: https://huggingface.co/zenlm/zen-reranker-8B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io y https://blog.zeekay.io
