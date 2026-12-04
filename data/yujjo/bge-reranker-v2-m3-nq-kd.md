# yujjo/bge-reranker-v2-m3-nq-kd

## Resumen

`yujjo/bge-reranker-v2-m3-nq-kd` es un cross-encoder de reordenamiento (reranking) para recuperacion aumentada por generacion (RAG), afinado a partir de `BAAI/bge-reranker-v2-m3`. Lo desarrolla el usuario yujjo en el contexto de una asignatura sobre RAG, y su proposito es mejorar la precision del reordenamiento de pasajes recuperados por BM25 en preguntas de tipo Natural Questions (NQ). El modelo recibe un par consulta-documento y produce una puntuacion de relevancia, que se usa para reordenar los candidatos de un recuperador de primera etapa.

Arquitecturalmente es un transformer encoder de tipo XLM-RoBERTa con 567.755.777 parametros, heredado del modelo base multilingue de BAAI. Se ha entrenado con una perdida combinada de entropia cruzada listwise y destilacion de conocimiento (KL entre profesor y alumno) sobre datos de entrenamiento de NQ con positivos gold y debiles frente a negativos duros de BM25.

Su relevancia es limitada y muy especifica: es un artefacto de asignatura, con cero descargas y cero likes en el momento de la consulta, sin model card completa ni licencia declarada. Resulta util como referencia de como se afina un reranker con destilacion, pero no como componente listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), cross-encoder de clasificacion de pares |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento); el modelo base soporta mas, pero este afinamiento se hizo a 256 |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible en la model card; al derivar de XLM-RoBERTa se espera cobertura multilingue, pero no esta verificado para este checkpoint |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa: procesa conjuntamente la consulta y el pasaje como una sola secuencia y emite una puntuacion de relevancia. El formato de entrada es `query, '{title}: {text}'`, con un maximo de 256 tokens. Se parte de `BAAI/bge-reranker-v2-m3` y se afina sobre `train_qrels` de NQ, con positivos gold y debiles frente a negativos duros de BM25, eliminando falsos negativos que contenian la respuesta.

La perdida es una combinacion `(1-kd_alpha)*CE_listwise + kd_alpha*KL(profesor||alumno)` con `kd_alpha=0.5` y `kd_temp=1.0`, donde el profesor es el propio `BAAI/bge-reranker-v2-m3`. Se usan 19 negativos por consulta, 32 consultas por lote, learning rate 3e-05, 2 epocas, warmup del 5 %, weight decay 0.01, gradient checkpointing y semilla 42. El conjunto de datos esta publicado en `yujjo/rag-assignment-reranker-data`.

## Capacidades

- Reordenamiento de pasajes para RAG: puntua pares consulta-documento y permite reordenar los top-k de un recuperador de primera etapa (BM25 en el entrenamiento).
- Clasificacion de relevancia binaria implicita mediante la puntuacion del cross-encoder.
- Entrada con titulo y texto del documento, lo que aprovecha metadatos del corpus.
- Entrenado con destilacion de conocimiento desde el modelo base, lo que en teoria preserva parte de la senal del profesor.
- Capacidades multilingues: no verificadas para este checkpoint; el modelo base es multilingue, pero no hay evaluacion publicada.
- No soporta tool calling, function calling, agentes ni modos de razonamiento: es exclusivamente un reranker.
- No tiene capacidades de generacion de texto, codigo, matematicas ni vision.

## Casos de uso

- Reordenamiento en pipelines RAG sobre NQ: dado un conjunto de pasajes recuperados por BM25, el modelo los reordena por relevancia antes de pasarlos al generador; es su caso de uso directo y el unico evaluado.
- Segunda etapa de recuperacion en sistemas de busqueda documental: se usa como cross-encoder sobre los top-100 de un recuperador lexico para mejorar el recall en posiciones altas.
- Filtrado de contexto para LLM: reducir el numero de pasajes enviados al modelo generador, recortando coste y latencia a cambio de una pasada de reranking.
- Evaluacion comparativa de tecnicas de destilacion: sirve como ejemplo reproducible de afinamiento con perdida combinada CE + KL sobre un reranker publico.
- Prototipado academico de RAG: util en entornos docentes para ilustrar el impacto del reranking en metricas de recall.
- Base para experimentos de dominio: al estar afinado sobre NQ, puede servir de punto de partida para afinar sobre otros dominios con datos propios.
- No se recomienda su uso en produccion sin evaluacion propia, dado el estado del repositorio.

## Benchmarks y rendimiento

Resultados de validacion retenida publicados en la model card: 2.000 preguntas de entrenamiento, top-100 de BM25 reordenado, metrica de recall de respuesta.

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| R@1 | 0.644 | 0.673 |
| R@5 | 0.818 | 0.828 |
| R@10 | 0.856 | 0.868 |
| R@20 | 0.879 | 0.887 |

La mejora es modesta y se concentra en R@1 (+0.029) y R@10 (+0.012). No se han publicado resultados en MMLU, HumanEval, GSM8K ni en benchmarks estandar de reranking (BEIR, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,3 GB solo de pesos, mas activaciones; con lotes pequenos cabe en GPUs de 8 GB.
- En fp16/bf16: aproximadamente 1,2 GB de pesos, holgado en cualquier GPU consumer moderna.
- GPU recomendadas: T4, L4, RTX 3060/4060 en adelante para lotes pequenos; A10, L40S o A100 para alto throughput con lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas en fp16.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (el repo incluye la etiqueta `text-embeddings-inference`), y servidores de inferencia compatibles con endpoints. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles; el entrenamiento uso `eval_batch_size=512`, lo que sugiere que el modelo escala bien en lotes grandes, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujjo/bge-reranker-v2-m3-nq-kd | 567,8 M | 256 (entrenamiento) | Cross-encoder | no disponible | Hugging Face, 0 descargas |
| BAAI/bge-reranker-v2-m3 | 567,8 M | 8.192 (modelo base) | Cross-encoder | MIT (segun el modelo base) | Hugging Face, ampliamente usado |
| BAAI/bge-reranker-base | 278 M | 512 | Cross-encoder | MIT (segun el modelo base) | Hugging Face |
| BAAI/bge-reranker-large | 560 M | 512 | Cross-encoder | MIT (segun el modelo base) | Hugging Face |

La comparativa directa mas relevante es con su modelo base: este checkpoint anade un afinamiento especifico sobre NQ con destilacion, a costa de reducir la longitud efectiva a 256 tokens y de un estado de publicacion mucho menos maduro. Frente a `bge-reranker-base` y `bge-reranker-large`, el tamano es comparable al large, pero no hay datos que permitan comparar rendimiento fuera del conjunto de validacion propio.

## Limitaciones y advertencias

- Repositorio sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion externa.
- Model card incompleta: sin idiomas declarados, sin limitaciones documentadas y sin evaluacion en benchmarks estandar.
- Entrenado exclusivamente sobre NQ: el dominio es preguntas factuales de Wikipedia; el rendimiento en otros dominios no esta medido.
- Longitud de contexto efectiva de 256 tokens: pasajes mas largos se truncan, lo que puede perder informacion relevante.
- Riesgo de alucinacion: como clasificador no genera texto, pero sus puntuaciones pueden ser erroneas en pares ambiguos o fuera de distribucion.
- Sesgos: no documentados; al derivar de un modelo multilingue entrenado con datos web, puede heredar sesgos del corpus de origen.
- Uso en produccion: no recomendado sin una evaluacion propia en el dominio objetivo y sin aclarar la licencia.
- El nombre `nq-kd` sugiere Natural Questions con destilacion, pero no hay documentacion adicional que confirme el alcance del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujjo/bge-reranker-v2-m3-nq-kd
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/yujjo/rag-assignment-reranker-data
