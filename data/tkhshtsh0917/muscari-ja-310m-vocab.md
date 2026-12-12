# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen

muscari-ja-310m-vocab es un modelo de recuperación dispersa (sparse retrieval) para japonés, desarrollado por tkhshtsh0917 y construido sobre el encoder denso cl-nagoya/ruri-v3-pt-310m. Su particularidad es que sus dimensiones de salida son las 102.400 entradas del vocabulario del tokenizador, al estilo de SPLADE: cada peso del vector corresponde a un token legible del vocabulario, lo que permite indexar los vectores en un índice invertido clásico (por ejemplo, Lucene) en lugar de requerir búsqueda vectorial aproximada.

El modelo se entrena con la herramienta muscari del mismo autor y se distribuye como un SparseEncoder compatible con Sentence Transformers. Su objetivo es ofrecer una alternativa dispersa a los retrievers densos japoneses, con la ventaja de que la búsqueda se puede hacer con motores de búsqueda tradicionales y con tiempos de consulta muy bajos.

Según la model card, rinde a la par que el modelo denso cl-nagoya/ruri-v3-310m en las tareas de retrieval y reranking de JMTEB-lite (nDCG@10 medio de 0,782 frente a 0,776 a 8.192 tokens), y mejora notablemente en documentos largos (MLDR: 0,538 frente a 0,440). Está pensado para casos en los que se necesita recuperación léxica eficiente en japonés con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) con cabeza de recuperación dispersa tipo SPLADE |
| Parametros totales | 315.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; hasta 8.192 configurable con `model.max_seq_length`; entrenado con 256 tokens por texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder cl-nagoya/ruri-v3-pt-310m (315M parámetros), un ModernBERT japonés. Como ese checkpoint no incluye cabeza de modelo de lenguaje, se le acopló la cabeza de sbintuitions/modernbert-ja-310m, que comparte tokenizador, antes del entrenamiento. La cabeza produce un vector disperso de 102.400 dimensiones (el tamaño del vocabulario), con los logits desplazados y 16 pesos conservados por posición tras aplicar SPARSEUP. La similitud es producto escalar y los prompts registrados son `検索クエリ: ` (query) y `検索文書: ` (document), los mismos que usan los modelos ruri-v3.

El entrenamiento se realizó con la herramienta muscari (commit 5e960b8, entre las versiones 0.1.2 y 0.1.3) sobre 330.078 filas de datos japoneses de question answering, FAQ web y páginas web con consultas sintéticas, tras filtrar falsos negativos. Cada fila contiene una consulta, un positivo y cuatro negativos. La composición es de 4 partes de Wikipedia QA, 3 de FAQ web y 3 de páginas web, con 11.000 pasos de 32 muestras. Existe un modelo hermano, muscari-ja-310m-sae, entrenado con las mismas filas, pérdida, pasos y tasa de aprendizaje, pero con otro tipo de dimensiones, para poder comparar ambos tipos de cabeza.

## Capacidades

- Generación de embeddings dispersos para consultas y documentos en japonés, orientados a recuperación de información.
- Dimensiones interpretables: cada peso corresponde a un token del vocabulario del encoder, lo que permite inspeccionar qué términos activa cada vector.
- Indexación en índices invertidos clásicos (impact index de Lucene) sin necesidad de búsqueda vectorial aproximada.
- Recorte de vectores en tiempo de búsqueda (`max_active_dims`) para reducir coste de almacenamiento e índice.
- Soporte de entradas largas: lectura hasta 8.192 tokens, útil para documentos extensos.
- Carga sin `trust_remote_code` mediante `load_model` de muscari; también compatible con `SparseEncoder` de Sentence Transformers.
- Compatibilidad con text-embeddings-inference y endpoints según los tags del repositorio.
- No soporta tool calling, agentes, visión ni audio: es un modelo de extracción de características.

## Casos de uso

- Motor de búsqueda documental en japonés: los vectores dispersos se indexan en Lucene o Elasticsearch y las consultas se resuelven en milisegundos, lo que encaja en sistemas de búsqueda corporativa con grandes volúmenes de documentos.
- Recuperación en pipelines RAG: el modelo actúa como retriever inicial para alimentar un LLM con fragmentos relevantes de documentación japonesa, con la ventaja de que el índice invertido es más barato de operar que un índice vectorial denso.
- Búsqueda en documentación técnica larga: gracias a la lectura hasta 8.192 tokens y a su buen rendimiento en MLDR, es adecuado para manuales, normativas o informes extensos donde los fragmentos relevantes están dispersos.
- Atención al cliente con base de conocimiento: para responder consultas de usuarios japoneses recuperando artículos de FAQ, aprovechando el entrenamiento con datos de FAQ web.
- Búsqueda jurídica o administrativa: para localizar cláusulas o apartados en corpus normativos, aunque la model card advierte que en JaGovFaqs el modelo denso ruri-v3-310m es superior.
- Filtrado y deduplicación de grandes corpus: el recorte de vectores a 64 pesos por consulta y 256 por documento reduce el almacenamiento con una pérdida de hasta 0,054 nDCG@10, útil en procesos masivos por lotes.
- Sistemas con restricciones de CPU: la codificación de consultas tarda entre 132 y 340 ms en CPU, lo que permite desplegar el encoder sin GPU en entornos de bajo tráfico.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecución por configuración):

| Benchmark | muscari-ja-310m-vocab | cl-nagoya/ruri-v3-310m (denso) | japanese-splade-v2 |
|---|---|---|---|
| JMTEB-lite retrieval + reranking, nDCG@10 medio (16 tareas, 8.192 tokens) | 0,782 | 0,776 | no disponible |
| JMTEB-lite, nDCG@10 medio (512 tokens por defecto) | 0,760 | no disponible | no disponible |
| MLDR | 0,538 | 0,440 | no disponible |
| Latencia de búsqueda (100 mejores de MIRACL Lite, 105.064 documentos, 1 hilo CPU) | 4,4 ms/consulta | no disponible | 1,9 ms/consulta |
| Latencia de búsqueda con vectores recortados (64/256 pesos) | 2,8 ms/consulta (coste de hasta 0,054 nDCG@10) | no disponible | no disponible |
| Codificación de consulta | ~19 ms en RTX 4090; 132-340 ms en CPU | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 315M parámetros en fp16 se sitúa en torno a 0,6-0,7 GB de pesos, más overhead de activaciones.
- GPU recomendadas: la model card cita una RTX 4090 para la medición de latencia de codificación (~19 ms por consulta); cualquier GPU con al menos 4 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, por tamaño; la propia model card reporta tiempos en CPU, lo que indica que también funciona sin GPU.
- Opciones de despliegue: muscari (`load_model`), Sentence Transformers (`SparseEncoder`), text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 4,4 ms por consulta en búsqueda sobre 105.064 documentos con un hilo de CPU; 2,8 ms con vectores recortados; codificación de consulta de ~19 ms en RTX 4090 y 132-340 ms en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | JMTEB-lite nDCG@10 (8.192 tokens) | MLDR | Licencia |
|---|---|---|---|---|---|---|
| muscari-ja-310m-vocab | Disperso (SPLADE) | 315M | 8.192 (entrenado a 256) | 0,782 | 0,538 | Apache 2.0 |
| cl-nagoya/ruri-v3-310m | Denso | ~310M | no disponible en la informacion | 0,776 | 0,440 | no disponible en la informacion |
| japanese-splade-v2 | Disperso (SPLADE) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es más débil que el denso ruri-v3-310m en JaGovFaqs y Mintaka, y que japanese-splade-v2 en Mr. TyDi y MIRACL.
- El recorte de vectores a 64/256 pesos puede reducir el nDCG@10 hasta 0,054, por lo que hay que validar el umbral en cada dominio.
- Solo soporta japonés; no está entrenado ni evaluado para otros idiomas.
- El entrenamiento se hizo con 256 tokens por texto aunque el modelo lee hasta 8.192; el rendimiento en entradas muy largas puede degradarse fuera de los dominios evaluados.
- Los resultados de JMTEB-lite proceden de una sola ejecución por configuración, sin intervalos de confianza publicados.
- El repositorio actualizó `tokenizer.json` y ya no trunca a 256 tokens; las herramientas que lean ese fichero directamente deben fijar su propio límite.
- Con muscari 0.1.x hay que cargar la revisión `muscari-0.1`; con versiones sin muscari instalado, Sentence Transformers rechaza la carpeta salvo que se use `trust_remote_code=True`.
- Riesgo de alucinación y sesgos: no aplica generación de texto, pero los sesgos de los corpus de entrenamiento (Wikipedia, FAQ y web japonesa) pueden reflejarse en la recuperación.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo hermano (dimensiones SAE): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Release muscari v0.2.1: https://github.com/tkhshtsh0917/muscari/releases/tag/v0.2.1
- Documentación de muscari: https://tkhshtsh0917.github.io/muscari/
- Guía de motor de búsqueda: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Dataset cl-nagoya/ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset hpprc/mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset hotchpotch/JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
