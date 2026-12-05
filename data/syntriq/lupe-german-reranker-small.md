# syntriq/lupe-german-reranker-small

## Resumen

Lupe German Reranker small es un cross-encoder de reordenación (reranking) desarrollado por Syntriq Labs, especializado en consultas en alemán sobre pasajes de documentos. Se utiliza como segunda etapa en pipelines de búsqueda y RAG: un sistema de recuperación (embeddings o BM25) obtiene entre 50 y 200 candidatos y este modelo los reordena por relevancia. El modelo parte de Horizon-Labs/multilingual-reranker-small y se ha afinado mediante destilación de un reranker profesor de mayor tamaño sobre datos alemanes.

Arquitectura ModernBERT con 140.641.921 parámetros (aproximadamente 141M), formato safetensors y librería sentence-transformers. Soporta entradas de hasta 8.192 tokens, aunque está entrenado con pasajes de hasta unas 260 palabras. La licencia es Apache-2.0 tanto para el modelo como para el modelo base y el profesor.

Es relevante por su relación calidad/tamaño en recuperación alemana: con 141M de parámetros alcanza un nDCG@10 medio de 0,860 en tres conjuntos públicos alemanes, por encima de alternativas de tamaño similar y cercano a modelos de 308M y 568M. No obstante, el propio autor lo marca como **deprecated**: ha sido superado por syntriq/lupe-multilingual-reranker-small, que obtiene resultados iguales o mejores en todos los conjuntos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (modelo base Horizon-Labs/multilingual-reranker-small) |
| Parametros totales | 140.641.921 (~141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens de entrada; entrenado con pasajes de ~260 palabras |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: recibe pares consulta-pasaje y produce una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Está construido sobre ModernBERT y se ha afinado desde Horizon-Labs/multilingual-reranker-small. El entrenamiento consistió en una época sobre una NVIDIA H200, con learning rate 3e-05, bf16, y pasos de 8 consultas con 16 pasajes cada uno (un positivo y 15 negativos minados).

El conjunto de entrenamiento usó 40.000 consultas muestreadas de un pool de 247.967: 50.121 preguntas reales de WebFAQ y 197.846 consultas sintéticas, consultas por palabra clave y preguntas en inglés generadas por un LLM open-weight sobre pasajes de Wikipedia alemana, FineWeb-2, FinePDFs y documentos de negocio sintéticos. Los negativos duros se minaron con Snowflake/snowflake-arctic-embed-l-v2.0 (ocho de los rangos superiores, seis de los rangos 9 a 100 y uno aleatorio). Cada par consulta-pasaje fue puntuado por el profesor y el estudiante aprendió su ranking con una pérdida listwise (ListNet). Tras el entrenamiento se aplicó una calibración lineal para mapear las puntuaciones a la escala de logits del profesor. Se eliminaron artículos de Wikipedia cuyos títulos aparecen en GermanQuAD o GermanDPR, así como pasajes que comparten dos secuencias de 8 palabras con pasajes de evaluación, para evitar contaminación.

## Capacidades

- Reordenación de pasajes para consultas en aleman: preguntas naturales, busquedas por palabra clave y preguntas en ingles sobre documentos alemanes.
- Puntuacion de relevancia consulta-pasaje mediante cross-encoder (no genera embeddings reutilizables).
- Segunda etapa en pipelines de recuperacion (retrieval + rerank).
- Manejo de entradas largas de hasta 8.192 tokens, aunque rinde mejor con pasajes de hasta ~260 palabras.
- Consultas en ingles sobre documentos en aleman (incluidas en entrenamiento, aunque no evaluadas publicamente).
- Integracion con sentence-transformers (CrossEncoder) y text-embeddings-inference; endpoints compatibles.
- No soporta tool calling, agentes, vision ni audio: es un modelo exclusivamente de ranking de texto.

## Casos de uso

- RAG sobre documentacion corporativa alemana: recuperar con un embedding multilingue o BM25 los 50-200 fragmentos mas probables y reordenarlos con este modelo antes de pasarlos al LLM generador, reduciendo contexto irrelevante y coste de tokens.
- Busqueda interna en empresas alemanas: reordenar resultados de un buscador de intranet o wiki para consultas en lenguaje natural y por palabras clave, aprovechando el entrenamiento sobre FAQ reales y documentos de negocio sinteticos.
- Atencion al cliente automatizada: seleccionar los fragmentos de base de conocimiento mas relevantes para una consulta de usuario antes de que el modelo generativo componga la respuesta.
- Busqueda en corpus cientificos o tecnicos en aleman: reordenar pasajes de PDFs (FinePDFs forma parte del entrenamiento) para preguntas tecnicas o de soporte.
- Filtrado de candidatos en motores de busqueda juridica o administrativa: priorizar parrafos relevantes de expedientes y normativa alemana antes de la revision humana.
- Soporte a usuarios que preguntan en ingles sobre documentacion en aleman: el modelo fue entrenado con preguntas en ingles sobre pasajes alemanes, lo que permite atender consultas bilingues en una unica etapa de reordenacion.
- Evaluacion y monitorizacion de pipelines de retrieval: usar las puntuaciones calibradas para medir calidad de recuperacion y detectar consultas problematicas.

## Benchmarks y rendimiento

nDCG@10 en conjuntos publicos de recuperacion alemana. MIRACL-de usa los candidatos de la tarea de reranking de MTEB; GermanQuAD y GermanDPR reordenan el top 100 de multilingual-e5-base. Ninguno de estos conjuntos se uso para entrenamiento ni seleccion de checkpoint.

| Modelo | Parametros | MIRACL-de | GermanQuAD | GermanDPR | Media |
|---|---|---|---|---|---|
| syntriq/lupe-german-reranker-small | 141M | 0,723 | 0,989 | 0,870 | 0,860 |
| BAAI/bge-reranker-v2-m3 | 568M | 0,780 | 0,989 | 0,877 | 0,882 |
| Horizon-Labs/multilingual-reranker-base | 308M | 0,763 | 0,989 | 0,872 | 0,875 |
| Horizon-Labs/multilingual-reranker-small | 141M | 0,717 | 0,986 | 0,856 | 0,853 |
| hindsight-ai/hs-rerank-1 | 114M | 0,674 | 0,984 | 0,810 | 0,823 |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | 0,709 | 0,938 | 0,818 | 0,822 |
| cross-encoder/msmarco-MiniLM-L12-en-de-v1 | 118M | 0,678 | 0,919 | 0,799 | 0,798 |

Comparativa con el modelo que lo sustituye (nDCG@10, todas las consultas):

| Conjunto | Consultas | Este modelo | lupe-multilingual-reranker-small |
|---|---|---|---|
| MIRACL-de | 221 | 0,723 | 0,747 |
| MIRACL-en | 705 | 0,709 | 0,726 |
| GermanQuAD | 2.204 | 0,989 | 0,989 |
| GermanDPR | 1.025 | 0,870 | 0,870 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 141M de parametros, en fp16 ocupa aproximadamente 0,3 GB de pesos; en fp32 unos 0,6 GB. El consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para lotes pequenos; A100, H100 o L40S para alto throughput. El entrenamiento se realizo en una NVIDIA H200.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), dado su reducido tamano.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference (el modelo esta marcado como compatible con endpoints), y despliegues estandar de transformers. No se indica soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (MIRACL-de / GermanQuAD / GermanDPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syntriq/lupe-german-reranker-small | 141M | 8.192 tokens | 0,860 | Apache-2.0 | Hugging Face (deprecated) |
| syntriq/lupe-multilingual-reranker-small | mismo tamano y arquitectura | no disponible | igual o mejor en todos los conjuntos medidos | no disponible | Hugging Face (sucesor recomendado) |
| Horizon-Labs/multilingual-reranker-small | 141M | no disponible | 0,853 | no disponible | Hugging Face (modelo base) |
| BAAI/bge-reranker-v2-m3 | 568M | no disponible | 0,882 | no disponible | Hugging Face |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | no disponible | 0,822 | no disponible | Hugging Face |

Frente a bge-reranker-v2-m3, este modelo es cuatro veces menor y pierde 0,022 puntos de media, con un coste de inferencia muy inferior. Frente a su modelo base multilingual-reranker-small, mejora 0,007 puntos de media. La alternativa recomendada es su sucesor multilingual, que lo supera en MIRACL-de y MIRACL-en sin cambios de tamano.

## Limitaciones y advertencias

- **Modelo obsoleto (deprecated):** el autor lo declara superado por syntriq/lupe-multilingual-reranker-small y no recibira mas actualizaciones; se mantiene online solo por compatibilidad con pipelines existentes.
- Entrenado para aleman; las consultas en ingles sobre documentos alemanes formaron parte del entrenamiento pero no estan cubiertas por la evaluacion publica. Otros idiomas no se han probado.
- Entrenado con pasajes de hasta ~260 palabras; aunque acepta entradas de hasta 8.192 tokens, se recomienda dividir documentos largos para obtener los mejores resultados.
- Riesgo de alucinacion no aplica en el sentido generativo (no produce texto), pero las puntuaciones de relevancia pueden ser erroneas en dominios muy alejados de los datos de entrenamiento (Wikipedia, web, PDFs, FAQ y documentos de negocio sinteticos).
- Sesgos potenciales derivados de la composicion del corpus (Wikipedia alemana, FineWeb-2, FinePDFs y documentos sinteticos); no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache-2.0, permisiva para uso comercial, tanto del modelo como del modelo base y del profesor.
- Al ser un cross-encoder, no genera embeddings reutilizables: requiere un modelo de recuperacion previo y evaluar cada par consulta-pasaje, lo que limita su uso a la etapa de reordenacion.
- Los resultados de benchmarks se han medido con un script y candidatos concretos (top 100 de multilingual-e5-base para GermanQuAD y GermanDPR); el rendimiento en produccion puede diferir segun el retriever y el dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntriq/lupe-german-reranker-small
- Modelo sucesor: https://huggingface.co/syntriq/lupe-multilingual-reranker-small
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-reranker-small
- Modelo de minado de negativos: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Imagen de resultados: https://huggingface.co/syntriq/lupe-german-reranker-small/resolve/main/assets/results.png
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Paper de ModernBERT (referencia de arquitectura): https://arxiv.org/abs/2412.13663
