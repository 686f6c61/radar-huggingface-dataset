# tkhshtsh0917/muscari-ja-310m-sae

## Resumen
muscari-ja-310m-sae es un modelo de recuperación dispersa (sparse retrieval) en japonés desarrollado por el usuario tkhshtsh0917 dentro del proyecto muscari. Parte del encoder denso cl-nagoya/ruri-v3-pt-310m y se entrena para producir representaciones dispersas compatibles con índices invertidos (Lucene, OpenSearch, Elasticsearch, Qdrant). Su particularidad es que las dimensiones del vector no son términos de vocabulario, sino los 65.536 latentes de un autoencoder disperso (SAE), de modo que la coincidencia se calcula como producto escalar sobre pesos activados.

La propuesta resuelve el compromiso clásico entre un retriever denso moderno y una búsqueda invertida escalable: según el autor, iguala al modelo denso ruri-v3-310m en las 16 tareas de JMTEB-lite (0,760 frente a 0,757 con 512 tokens; 0,785 frente a 0,776 con 8.192) y permite recortar vectores a 64 pesos por consulta y 256 por documento con una pérdida máxima de 0,005, con 2,0 ms por consulta sobre 105.064 documentos en Lucene con un hilo de CPU. Con 314.611.968 parámetros, licencia Apache 2.0 y soporte nativo en la librería muscari, es relevante para equipos que despliegan búsqueda y reranking en japonés sobre infraestructura de motores de búsqueda ya existentes sin renunciar al rendimiento de un encoder basado en ModernBERT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: cl-nagoya/ruri-v3-pt-310m) con cabeza de encoder disperso (SAE) |
| Parámetros totales | 314.611.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 con `max_seq_length` |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,5 GB); librería sentence-transformers |
| Pipeline | feature-extraction |
| Dimensión del vector | 65.536 latentes del autoencoder disperso |
| Prompt de consulta | `検索クエリ: ` (lo añade `encode_query`) |
| Prompt de documento | `検索文書: ` (lo añade `encode_document`) |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de cl-nagoya/ruri-v3-pt-310m, un encoder de tipo ModernBERT para japonés. Sobre ese backbone se entrena un encoder disperso cuyas dimensiones corresponden a los 65.536 latentes de un autoencoder disperso, lo que da lugar a vectores compatibles con búsqueda por índice invertido mediante producto escalar. El modelo se carga con `muscari.evaluation.models.load_model` sin necesidad de `trust_remote_code` (aunque `SparseEncoder` de sentence-transformers lo requiere si no se usa `load_model`).

El entrenamiento consiste en una única ejecución sobre 330.078 filas compuestas por una consulta, un positivo y cuatro negativos, con pérdida contrastiva. Las filas proceden de cl-nagoya/ruri-v3-dataset-ft (subconjuntos auto-wiki-qa-nemotron, jsquad, jaquad, mkqa, miracl, mr-tydi y quiz-works), hpprc/mqa-ja (FAQ web, CC0) y hotchpotch/JFWIR (páginas web con consultas generadas, ODC-By). El autoencoder, entrenado en paralelo, vio pasajes relevantes sin etiquetas de JQaRA y MIRACL. No se documenta uso de RLHF o DPO. El entrenamiento se hizo con textos de 256 tokens.

## Capacidades
- Generación de representaciones dispersas para consultas y documentos con prompts diferenciados.
- Recuperación y reranking solos con producto escalar, aptos para índices invertidos (Lucene, OpenSearch, Elasticsearch, Qdrant y similares).
- Recorte de vectores: hasta 64 pesos por consulta y 256 por documento mediante `max_active_dims`, con pérdida máxima de 0,005 en los conjuntos medidos.
- Soporte de secuencias largas hasta 8.192 tokens ajustando `max_seq_length`.
- Fusión opcional con el modelo multi-vector astilbe-ja-310m sumando puntuaciones, útil a 512 tokens.
- Especialización en japonés, con evaluación en recuperación, reranking y preguntas tipo quiz.
- No es un modelo generativo: no realiza chat, code generation, tool calling ni razonamiento multi-paso conversacional.

## Casos de uso
- Búsqueda web y corpus documentales en japonés: desplegar el modelo como recuperador de primera fase en Lucene o OpenSearch; los vectores dispersos se indexan directamente y el producto escalar sustituye a BM25 sin cambiar la infraestructura.
- Reranking dentro de un pipeline de búsqueda: tras recuperar candidatos con BM25 o un retriever denso, puntuar los pares consulta-documento; en JMTEB-lite obtiene 0,811 de media en las cinco tareas de reranking.
- Atención al cliente sobre FAQ en japonés: indexar bases de preguntas frecuentes (dominio similar a hpprc/mqa-ja) y recuperar la respuesta más relevante con vectores recortados a 64/256 dimensiones para bajar coste de almacenamiento.
- Búsqueda semántica en documentos largos: activar 8.192 tokens de contexto para resúmenes o artículos extensos; en MultiLongDoc alcanza 0,562 en recuperación y 0,980 en reranking.
- Recuperación en entornos con presupuesto de cómputo limitado: 2,0 ms por consulta sobre 105.064 documentos con un hilo de CPU y vectores cortos, adecuado para servicios de búsqueda de baja latencia sin GPU dedicada.
- Pipelines RAG sobre documentación interna japonesa: usar el modelo junto con su variante de dimensiones legibles (muscari-ja-310m-vocab) para depurar y explicar qué términos activan la puntuación.

## Benchmarks y rendimiento
nDCG@10 en JMTEB-lite frente a cl-nagoya/ruri-v3-310m (datos del autor; una ejecución por modelo, por lo que diferencias de 0,02 o menos no se interpretan):

| Tarea | muscari 512 | ruri-v3-310m 512 | muscari 8.192 | ruri-v3-310m 8.192 |
|---|---:|---:|---:|---:|
| Jaqket (lite) | 0,749 | 0,739 | **0,765** | 0,733 |
| Mr. TyDi (lite) | 0,609 | 0,622 | 0,611 | 0,622 |
| JaGovFaqs | 0,730 | **0,773** | 0,729 | **0,773** |
| NLP Journal title-abs | 0,978 | 0,979 | 0,978 | 0,979 |
| NLP Journal title-intro | 0,892 | 0,873 | 0,971 | 0,965 |
| NLP Journal abs-intro | 0,961 | 0,947 | 0,992 | 0,990 |
| NLP Journal abs-article | 0,963 | 0,949 | 0,996 | 0,996 |
| JaCWIR (lite) | **0,910** | 0,840 | **0,909** | 0,840 |
| MIRACL (lite) | 0,692 | 0,705 | 0,691 | 0,706 |
| Mintaka | 0,234 | **0,336** | 0,234 | **0,336** |
| MultiLongDoc | **0,383** | 0,359 | **0,562** | 0,440 |
| ESCI, reranking | 0,824 | 0,839 | 0,824 | 0,839 |
| JQaRA (lite), reranking | 0,715 | 0,699 | 0,715 | 0,699 |
| JaCWIR (lite), reranking | **0,931** | 0,876 | **0,930** | 0,876 |
| MIRACL, reranking | 0,669 | 0,684 | 0,669 | 0,684 |
| MultiLongDoc, reranking | **0,918** | 0,888 | **0,980** | 0,935 |
| Media, 11 tareas de recuperación | 0,737 | 0,738 | 0,767 | 0,762 |
| Media, 5 tareas de reranking | 0,811 | 0,797 | 0,824 | 0,807 |
| Media, 16 tareas | 0,760 | 0,757 | 0,785 | 0,776 |

Advertencia del autor: la evaluación no es independiente de los datos de entrenamiento (Mr. TyDi y MIRACL están entre las fuentes de entrenamiento, igual que preguntas tipo quiz de Jaqket, y el autoencoder vio pasajes relevantes de JQaRA y MIRACL sin etiquetas).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; con 314 M de parámetros en fp32 (1,5 GB de pesos en el repo) se estima aproximadamente 2 GB en fp32 y alrededor de 1 GB en fp16/bf16; no se publican cifras oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 2-4 GB de VRAM libre es suficiente en fp16/bf16, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: carga con `muscari` (`load_model`), `SparseEncoder` de sentence-transformers con muscari instalado, e integración con Lucene, OpenSearch, Elasticsearch y Qdrant según la guía del autor; el tag `text-embeddings-inference` indica compatibilidad declarada con TEI. No se documenta soporte de vLLM ni llama.cpp.
- Latencia y throughput: 2,0 ms por consulta sobre 105.064 documentos en Lucene con un hilo de CPU (consulta ya codificada, vectores cortos).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | JMTEB-lite medio (16) | Disponibilidad |
|---|---|---:|---|---|---:|---|
| muscari-ja-310m-sae | Disperso (SAE) | 314,6 M | 512 / 8.192 | Apache-2.0 | 0,760 (512) / 0,785 (8.192) | Hugging Face, librería muscari |
| cl-nagoya/ruri-v3-310m | Denso | ~310 M (no exacto) | 512 / 8.192 | no disponible | 0,757 (512) / 0,776 (8.192) | Hugging Face |
| astilbe-ja-310m | Multi-vector | ~310 M (no exacto) | no disponible | no disponible | no disponible | Hugging Face |
| muscari-ja-310m-vocab | Disperso con dimensiones de vocabulario | ~310 M (no exacto) | no disponible | Apache-2.0 (declarado) | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo japonés; cualquier uso en otros idiomas carece de evaluación.
- Entrenado con textos de 256 tokens; el rendimiento con 8.192 tokens se mide extrapolando, aunque se han publicado resultados.
- Inferior al denso ruri-v3-310m en JaGovFaqs (0,730 frente a 0,773) y en Mintaka, tarea de documentos que son solo un nombre (0,234 frente a 0,336).
- Las dimensiones no tienen nombre: `SparseEncoder.decode` no es aplicable; para dimensiones legibles hay que usar muscari-ja-310m-vocab.
- La evaluación no es independiente de los datos de entrenamiento (Mr. TyDi, MIRACL y preguntas tipo quiz presentes; el SAE vio pasajes sin etiquetas de JQaRA y MIRACL).
- Licencia Apache-2.0, pero el autor advierte de que los datasets de entrenamiento incluyen material CC BY-SA (jsquad, jaquad, mkqa) y que la aplicación de esas licencias a los pesos no está resuelta legalmente.
- Riesgo de alucinación no aplica como en modelos generativos, pero sí existe riesgo de relevancia errónea en dominios fuera de la distribución de entrenamiento; no se han publicado análisis de sesgos.
- Diferencias de 0,02 o menos en los benchmarks no son significativas según el autor (una sola ejecución por modelo).

## Enlaces
- Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Documentación de muscari: https://tkhshtsh0917.github.io/muscari/
- Librería muscari en PyPI: https://pypi.org/project/muscari/
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo denso de referencia: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Variante con dimensiones de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo multi-vector complementario: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Guía de fusión con astilbe: https://tkhshtsh0917.github.io/astilbe/guides/fusion/
- Guía de motores de búsqueda: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Evaluación detallada: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae/blob/main/docs/evaluation.md
- Dataset cl-nagoya/ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset hpprc/mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset hotchpotch/JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
