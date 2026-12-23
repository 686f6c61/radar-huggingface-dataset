# nuba/minilm-l6-rerank-gguf

## Resumen

`nuba/minilm-l6-rerank-gguf` es una conversion a formato GGUF del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo de reordenacion (reranking) de pasajes entrenado sobre MS MARCO. Lo publica el usuario `nuba` con el objetivo de ejecutar re-ranking en local mediante `llama.cpp`, sin necesidad de un framework de Python como sentence-transformers o Transformers.

El modelo original es un transformer BERT de tipo MiniLM-L6 con unos 34,4 millones de parametros, pensado para puntuar pares (consulta, documento) y ordenar resultados de recuperacion. Esta version aplica dos modificaciones tecnicas para que `llama.cpp` reproduzca la puntuacion original: anade el pooler BERT como cabeza `cls` y duplica el vocabulario con una clave `rerank.doc_offset` que permite aplicar el embedding de token-type 1, ya que `llama.cpp` asigna a todos los tokens el tipo 0.

Es relevante para desarrolladores que quieren montar pipelines RAG con re-ranking en entornos sin GPU o con recursos limitados, aprovechando la infraestructura de `llama.cpp` y sin depender de Python. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L6), cross-encoder |
| Parametros totales | 34.434.049 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `cross-encoder/ms-marco-MiniLM-L6-v2`, un BERT de 6 capas destilado con la tecnica MiniLM y entrenado como cross-encoder sobre el corpus MS MARCO para la tarea de re-ranking de pasajes. Al ser un cross-encoder, procesa conjuntamente consulta y documento en una sola secuencia `[CLS] query [SEP] document [SEP]` y produce una puntuacion de relevancia, a diferencia de un bi-encoder que genera embeddings independientes.

La conversion a GGUF se realizo con el conversor de `llama.cpp`. El autor anade el pooler BERT como cabeza `cls` para que el pooling de tipo `rank` de `llama.cpp` devuelva la puntuacion original. Ademas, ante la limitacion de que `llama.cpp` asigna token-type 0 a todos los tokens, se anade una segunda copia del vocabulario con el embedding de token-type 1 plegado, accesible mediante la clave de metadatos `rerank.doc_offset`; es necesario desplazar los tokens del documento y el `[SEP]` final por ese offset, ya que sin el desplazamiento las puntuaciones empeoran. Las matrices se cuantizan a Q8_0, con puntuaciones dentro de 0,08 respecto al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original en la informacion proporcionada.

## Capacidades

- Re-ranking de pasajes: puntua pares (consulta, documento) para ordenar resultados de recuperacion.
- Integracion con `llama.cpp` mediante pooling de tipo `rank`.
- Ejecucion en local sin dependencias de Python (solo el binario o libreria de `llama.cpp`).
- Soporte de despliegue en CPU y GPU segun las capacidades de `llama.cpp`.
- No dispone de generacion de texto, razonamiento libre, codigo ni matematicas: es un modelo de puntuacion, no un modelo generativo.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues en la informacion disponible.
- Capacidad especial: manejo del embedding de token-type 1 mediante `rerank.doc_offset` para reproducir la puntuacion del modelo original.

## Casos de uso

- Re-ranking en pipelines RAG: tras recuperar N candidatos con un retriever vectorial o BM25, el modelo puntua cada par (consulta, fragmento) y reordena los resultados antes de pasarlos al LLM generador, mejorando la precision del contexto entregado.
- Busqueda documental en local: despliegue en un servidor sin GPU usando `llama.cpp` para ordenar resultados de un indice interno, con la ventaja de no requerir Python ni servicios externos.
- Filtrado de resultados en motores de busqueda: integracion como etapa final de reordenacion sobre los top-k devueltos por un motor como Elasticsearch o Meilisearch.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: seleccion de los pasajes mas relevantes de un manual o base de conocimiento antes de construir la respuesta.
- Clasificacion de relevancia en moderacion o curacion de contenido: puntuar la afinidad entre una consulta o tema y una lista de documentos candidatos para priorizar revision.
- Evaluacion offline de recuperadores: uso del modelo como juez de relevancia para comparar la calidad de distintos retrievers sobre un conjunto de consultas.
- Re-ranking en dispositivos edge: su tamano reducido (34,4 millones de parametros en Q8_0) permite ejecutarlo en portatiles o equipos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 34,4 millones de parametros en Q8_0, el peso ronda los 34-40 MB; la memoria necesaria en inferencia es minima (del orden de cientos de MB incluyendo el contexto y el vocabulario duplicado), aunque no se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con unos pocos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF, con pooling de tipo `rank`). No se documenta soporte para vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nuba/minilm-l6-rerank-gguf | 34,4 M | no disponible | GGUF (Q8_0) | Apache-2.0 | Conversion para llama.cpp con `rerank.doc_offset` |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 34,4 M | no disponible | safetensors (original) | Apache-2.0 | Modelo base original, requiere Transformers |
| cross-encoder/ms-marco-MiniLM-L12-v2 | no disponible en la informacion | no disponible | safetensors | Apache-2.0 | Variante de 12 capas del mismo linaje MiniLM |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplicable en el sentido generativo, pero si riesgo de puntuaciones erroneas si no se aplica correctamente el desplazamiento `rerank.doc_offset` sobre los tokens del documento y el `[SEP]` final; el propio autor advierte que sin el desplazamiento las puntuaciones empeoran.
- La cuantizacion Q8_0 introduce una desviacion de hasta 0,08 en las puntuaciones respecto al modelo original, lo que puede alterar ordenaciones muy ajustadas.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de MS MARCO, hereda las caracteristicas y sesgos del corpus original.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; el modelo base esta orientado principalmente a ingles.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y avisos correspondientes.
- Caveat para produccion: el modelo es un reranker, no un generador; debe integrarse en un pipeline de recuperacion y no sustituye a un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.
- El pipeline no esta disponible en los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/nuba/minilm-l6-rerank-gguf
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
