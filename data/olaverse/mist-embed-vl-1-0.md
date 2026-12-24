# olaverse/MIST-Embed-VL-1.0

## Resumen

MIST-Embed-VL-1.0 es un modelo de embeddings multimodales desarrollado por el usuario olaverse, afinado a partir de Qwen/Qwen3-VL-Embedding-2B. Su funcion principal es transformar imagenes de documentos y texto en representaciones vectoriales densas para tareas de recuperacion (retrieval), tanto de documentos visuales como de texto en multiples idiomas, con enfasis declarado en lenguas africanas. Se distribuye bajo la libreria sentence-transformers con pesos en safetensors y licencia Apache 2.0.

El modelo cuenta con 2.127.532.032 parametros (aproximadamente 2,1 mil millones) y un repositorio de 4,3 GB. La model card declara soporte para Matryoshka (embeddings de dimension reducible), busqueda multimodal y recuperacion de documentos visuales (visual-document-retrieval), lo que lo situa en la categoria de modelos de embedding de proposito general con capacidad de procesar tanto texto como imagenes de pagina.

Su relevancia reciente radica en que ofrece resultados autoinformados en la familia de benchmarks ViDoRe (parte del ecosistema MTEB) para recuperacion de documentos visuales, con una licencia permisiva y un tamano que permite su despliegue en hardware de consumo. No obstante, el modelo acaba de publicarse (0 descargas y 0 likes en el momento de la consulta) y la mayoria de sus especificaciones (contexto, cuantizaciones, idiomas exactos) no estan documentadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal, segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 2.127.532.032 (~2,1 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors, es compatible con cuantizacion posterior (GGUF, bitsandbytes, etc.), aunque no se documenta |
| Idiomas soportados | no disponible (la model card menciona "multilingual" y "african-languages" sin listar idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3-VL-Embedding-2B |
| Tamano del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen/Qwen3-VL-Embedding-2B y se ha afinado (finetune) para tareas de embeddings multimodales. El tag qwen3_vl remite a la familia de modelos Qwen3 con capacidades de vision y lenguaje, por lo que cabe esperar una arquitectura de tipo transformer multimodal que codifica texto e imagenes (paginas de documentos) en un espacio vectorial comun. La model card no detalla el numero de capas, dimensiones de embedding, mecanismo de pooling ni el proceso de entrenamiento empleado en el afinado.

Respecto a los datos de entrenamiento, no se especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o aprendizaje contrastivo. El unico indicio sobre el enfoque de entrenamiento es el tag matryoshka, que sugiere el uso de representaciones truncables para reducir la dimension del embedding sin reentrenar. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia arquitectura base heredada de Qwen3-VL.

## Capacidades

- Generacion de embeddings densos para recuperacion (pipeline feature-extraction) a partir de texto e imagenes de documentos.
- Recuperacion de documentos visuales (visual-document-retrieval): codifica paginas e imagenes de documentos para busqueda semantica.
- Soporte multimodal: segun los tags, procesa tanto texto como imagenes.
- Capacidad multilingue, con enfasis declarado en lenguas africanas.
- Embeddings Matryoshka: representaciones cuyo tamano puede truncarse a dimensiones menores (segun tag matryoshka; no se indican dimensiones concretas).
- Compatible con sentence-transformers, lo que facilita su uso en pipelines de embeddings estandar.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Evaluado en la familia ViDoRe de MTEB (benchmarks de recuperacion de documentos visuales).
- Generacion de texto, razonamiento verbal, tool calling o agentes: no disponible; es un modelo de embedding, no un modelo generativo documentado como tal.
- Modo thinking: no disponible.

## Casos de uso

- Busqueda semantica sobre archivos escaneados: el modelo permite indexar imagenes de paginas (facturas, informes, actas) y recuperarlas mediante consultas textuales, usando la misma representacion vectorial.
- Recuperacion de documentos financieros: con resultados ViDoRe2 de finanzas (por ejemplo, Vidore2ESGReportsRetrieval con nDCG@5 de 57,79), puede emplearse para localizar informes ESG o economicos en repositorios documentales.
- Clasificacion y deduplicacion de documentos visuales: comparando embeddings de paginas se pueden agrupar documentos similares o detectar duplicados en entornos de gestion documental.
- RAG sobre documentacion tecnica con figuras y tablas: al codificar paginas con tablas e imagenes, puede alimentar pipelines de RAG que necesitan recuperar fragmentos visuales de papers o manuales (por ejemplo, VidoreArxivQARetrieval alcanza nDCG@5 de 81,78).
- Recuperacion en contextos multilingues y lenguas africanas: el soporte multilingue declarado, con enfasis en lenguas africanas, permite construir buscadores semanticos para corpus en idiomas de escasa representacion.
- Motor de busqueda de conocimiento interno: integrado via sentence-transformers, puede indexar un corpus interno mixto (texto + capturas de pantalla) y servir consultas de empleados con re-ranking posterior.
- Filtrado previo en sistemas de revision documental: generar embeddings de imagenes de documentos para prefiltrar candidatos antes de pasarlos a un modelo generativo de QA, reduciendo el coste de inferencia del segundo modelo.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en la model card (no verificados, `verified: false`). Metrica: nDCG@5.

| Benchmark (MTEB/ViDoRe) | nDCG@5 |
|---|---|
| VidoreArxivQARetrieval | 81,78 |
| VidoreDocVQARetrieval | 47,15 |
| VidoreInfoVQARetrieval | 88,44 |
| VidoreTabfquadRetrieval | 95,96 |
| VidoreTatdqaRetrieval | 62,47 |
| VidoreShiftProjectRetrieval | 83,31 |
| VidoreSyntheticDocQAAIRetrieval | 98,02 |
| VidoreSyntheticDocQAEnergyRetrieval | 91,59 |
| VidoreSyntheticDocQAGovernmentReportsRetrieval | 94,36 |
| VidoreSyntheticDocQAHealthcareIndustryRetrieval | 96,72 |
| Vidore2ESGReportsRetrieval | 57,79 |
| Vidore2EconomicsReportsRetrieval | 60,28 |
| Vidore2BioMedicalLecturesRetrieval | 62,21 |
| Vidore2ESGReportsHLRetrieval | 58,74 |
| Vidore3FinanceEnRetrieval | no disponible en la informacion proporcionada (el model-index lo referencia, pero no incluye el valor) |

No se han publicado en la informacion disponible resultados de benchmarks fuera de la familia ViDoRe (como MMLU, HumanEval o GSM8K, que ademas no son directamente aplicables a un modelo de embeddings).

## Requisitos de hardware

- VRAM para inferencia: no se documenta. Con 2,1 mil millones de parametros, en precision completa (fp32, ~8,5 GB de pesos) la inferencia requeriria del orden de 9-10 GB de VRAM; en fp16/bf16 (~4,3 GB de pesos) cabria en GPU de ~8 GB; con cuantizacion a 8 bits o 4 bits cabe en GPUs de consumo con 4-8 GB (estimaciones derivadas del tamano de parametros; no confirmadas por el autor).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, GPUs de consumo como RTX 3060/4060 (8-12 GB) o superiores serian suficientes en bf16; GPU profesionales (A10, L4, A100, H100) solo serian necesarias para lotes grandes o alta concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8 GB o mas en bf16 y en GPU de 4-6 GB con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: sentence-transformers (libreria declarada), servidor de inferencia de Hugging Face (endpoints_compatible). No disponibilidad confirmada para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de embedding de 2 B en safetensors, vLLM y TGI podrian soportarlo segun su compatibilidad con Qwen3-VL, pero no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MIST-Embed-VL-1.0 | 2,13 B | no disponible | Apache 2.0 | Finetune de Qwen/Qwen3-VL-Embedding-2B; enfasis en recuperacion visual y lenguas africanas; 0 descargas |
| Qwen/Qwen3-VL-Embedding-2B | no disponible (modelo base) | no disponible | no disponible en esta ficha | Modelo base del que deriva el finetune |
| Otros modelos ViDoRe | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion suministrada |

Nota: no se dispone de benchmarks comparativos de modelos de embedding visual de tamano similar en la informacion proporcionada, por lo que la comparativa se limita al modelo base y queda marcada como no disponible en el resto.

## Limitaciones y advertencias

- Los resultados de benchmark son autoinformados y no estan verificados (`verified: false`); deben tomarse como indicativos hasta que terceros los reproduzcan.
- El modelo es de reciente publicacion (0 descargas y 0 likes en el momento de la consulta) y no cuenta con documentacion de entrenamiento, datos, longitud de contexto ni lista de idiomas exacta.
- Riesgo de alucinacion: al ser un modelo de embedding no genera texto, pero el ranking producido puede fallar silenciosamente en dominios no representados en el ajuste (los resultados mas bajos aparecen en VidoreDocVQARetrieval con 47,15 y en los conjuntos ViDoRe2, con valores entre 57,79 y 62,21, muy por debajo de los sinteticos superiores a 90).
- Limitaciones de idioma: aunque se declara soporte multilingue con enfasis en lenguas africanas, no se especifica que idiomas ni que cobertura real tienen; no hay benchmarks multilingues reportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con atribucion; sin embargo, el modelo base (Qwen3-VL-Embedding-2B) puede tener condiciones adicionales (no verificadas aqui), por lo que conviene revisar la licencia del modelo base antes de un uso comercial a gran escala.
- No se documenta la dimension del embedding ni los rangos Matryoshka soportados, lo que complica dimensionar indices vectoriales en produccion.
- No se documentan umbrales de similitud ni instrucciones de normalizacion; sera necesario calibrar el pipeline de recuperacion antes de usarlo en produccion.
- El rendimiento en documentos con tablas complejas o texto manuscrito no esta evaluado de forma explicita en los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-Embed-VL-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- MTEB (fuente de evaluacion citada): https://github.com/embeddings-benchmark/mteb
- Paper, blog, repositorio o demo adicionales: no disponible.
