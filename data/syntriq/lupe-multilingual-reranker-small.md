# syntriq/lupe-multilingual-reranker-small

## Resumen

Lupe Multilingual Reranker Small es un cross-encoder de 141 millones de parámetros desarrollado por syntriq, diseñado específicamente para la segunda fase de recuperación (reranking) en sistemas de búsqueda y pipelines RAG. Ordena un conjunto de pasajes candidatos según su relevancia respecto a una consulta, en alemán, inglés y otras 34 lenguas, y sustituye al anterior syntriq/lupe-german-reranker-small, del que es continuación directa.

El modelo parte de una arquitectura ModernBERT (según los tags del repositorio) y se ha destilado a partir de un reranker abierto de mayor tamaño, sin emplear datos personales reales en el entrenamiento. Su relevancia actual reside en que ofrece un rendimiento competitivo en su clase de tamaño: según la model card, encabeza todos los conjuntos de evaluación comparados (MIRACL en 18 idiomas, NanoBEIR, GermanQuAD y GermanDPR) frente a alternativas de 33 a 141 millones de parámetros.

Con licencia Apache 2.0, exportaciones ONNX (fp32 e int8) y compatibilidad con sentence-transformers y Text Embeddings Inference, está pensado como componente desplegable en infraestructura tanto GPU como CPU dentro de arquitecturas de búsqueda en dos etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (según tags del repo) |
| Parametros totales | 140.641.921 (141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (cuantizacion dinamica, `model_qint8_avx512_vnni.onnx`); pesos safetensors en fp32 |
| Idiomas soportados | 36 idiomas: ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fr, he, hi, hu, id, it, ja, ko, nl, no, pl, pt, ro, ru, sk, sv, sw, te, th, tr, uk, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: recibe pares consulta-pasaje y produce una puntuación de relevancia, sin generar embeddings reutilizables. Los tags del repositorio indican una base ModernBERT, y el modelo se ha obtenido por destilación desde un reranker abierto de mayor tamaño, partiendo del checkpoint syntriq/lupe-german-reranker-small y continuando el entrenamiento para extenderlo al ámbito multilingüe. La model card indica que no se emplearon datos personales reales durante el entrenamiento.

Los datos de entrenamiento combinan MIRACL, Wikipedia (wikimedia/wikipedia), FineWeb-2, FinePDFs, WebFAQ-retrieval y el conjunto de datos de cross-encoder/ettin-reranker-v1-data. La model card advierte de que los datos de entrenamiento en inglés incluyen particiones de entrenamiento de conjuntos cuyas particiones de test forman parte de NanoBEIR (NQ, HotpotQA, FEVER, FiQA, entre otros), lo que puede inflar ligeramente los resultados en ese benchmark. No se detalla el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; la información disponible no lo especifica.

## Capacidades

- Puntuación de relevancia consulta-pasaje para reranking en una etapa posterior a la recuperación.
- Soporte multilingüe en 36 idiomas, con especial énfasis en alemán e inglés.
- Integración nativa con `sentence-transformers` mediante la clase `CrossEncoder` y el método `rank`.
- Exportación ONNX para inferencia en CPU, con variantes fp32 e int8.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No genera embeddings: no sirve como modelo de recuperación de primera etapa.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: recuperar entre 50 y 200 candidatos con un modelo de embeddings o BM25 y reordenarlos con este cross-encoder antes de pasarlos al generador, lo que mejora la precisión del contexto inyectado al LLM.
- Búsqueda empresarial multilingüe: ordenar resultados de un buscador interno en organizaciones con documentación en varios de los 36 idiomas soportados, usando un único modelo en lugar de uno por lengua.
- Atención al cliente basada en base de conocimiento: seleccionar el artículo o fragmento más relevante ante consultas de usuarios en alemán, inglés o español antes de que un modelo generativo redacte la respuesta.
- Búsqueda documental jurídica o administrativa: reranking de pasajes largos recuperados por similitud vectorial, donde la puntuación cruzada consulta-pasaje discrimina mejor que la similitud de embeddings.
- Despliegue en CPU sin GPU: gracias a las exportaciones ONNX (fp32 e int8), puede integrarse en servicios con recursos limitados; en un Apple M5 alcanza 12,9 pares/s en ONNX fp32 y 14,2 pares/s en ONNX int8 con lotes de 32 y 512 tokens por par.
- Filtrado de candidatos en motores de recomendación de contenido textual: reordenar titulares, descripciones o resúmenes recuperados por una etapa previa según su afinidad con el perfil o la consulta del usuario.
- Evaluación y ajuste de sistemas de recuperación: usar el modelo como referencia para medir la calidad de la primera etapa de recuperación comparando el orden previo y el posterior al reranking.

## Benchmarks y rendimiento

nDCG@10 según la model card, con hasta 200 consultas por conjunto y el mismo harness de evaluación para todos los modelos:

| Modelo | MIRACL media (18 idiomas) | MIRACL-de | MIRACL-en | NanoBEIR | GermanQuAD | GermanDPR | Parámetros |
|---|---|---|---|---|---|---|---|
| syntriq/lupe-multilingual-reranker-small | 0.787 | 0.739 | 0.714 | 0.707 | 0.991 | 0.858 | 141M |
| Horizon-Labs/multilingual-reranker-small | 0.753 | 0.712 | 0.691 | 0.669 | 0.986 | 0.843 | 141M |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 0.736 | 0.701 | 0.656 | 0.638 | 0.925 | 0.804 | 118M |
| mixedbread-ai/mxbai-rerank-xsmall-v1 | 0.511 | 0.547 | 0.712 | 0.640 | 0.907 | 0.743 | 71M |
| jinaai/jina-reranker-v1-turbo-en | 0.354 | 0.307 | 0.613 | 0.653 | 0.768 | 0.624 | 38M |
| cross-encoder/ms-marco-MiniLM-L12-v2 | 0.307 | 0.302 | 0.660 | 0.665 | 0.844 | 0.592 | 33M |

Conjuntos completos de MIRACL dev (todas las consultas): 0,747 en MIRACL-de (221 consultas) y 0,726 en MIRACL-en (705 consultas). En los conjuntos alemanes completos: 0,989 en GermanQuAD (2.204 consultas) y 0,870 en GermanDPR (1.025 consultas).

Acuerdo entre la versión PyTorch y las exportaciones ONNX (100 pares consulta-pasaje, 50 en alemán y 50 en inglés, y top-1 en 20 listas de 16 pasajes):

| Formato | Diferencia máxima absoluta de puntuación (0 a 1) | Spearman | Acuerdo top-1 |
|---|---|---|---|
| ONNX fp32 | 2,1e-06 | 1,0000 | 100% |
| ONNX int8 | 0,136 | 0,9973 | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: con 141M parámetros en fp32, los pesos ocupan aproximadamente 560 MB; en fp16, unos 280 MB. El consumo adicional depende del tamaño de lote y de la longitud de los pares.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo; tarjetas como RTX 3060, RTX 4090, A100 o H100 lo ejecutan sin problema, aunque el modelo es lo bastante pequeño como para que la GPU no sea imprescindible.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 2 GB o más de VRAM.
- Opciones de despliegue: `sentence-transformers` (backend PyTorch), `sentence-transformers` con backend ONNX, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se mencionan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a un cross-encoder de este tipo.
- Latencia y throughput: en un Apple M5 (CPU, configuración de hilos por defecto, lote de 32, 512 tokens por par) se midieron 19,2 pares/s en PyTorch fp32, 12,9 pares/s en ONNX fp32 y 14,2 pares/s en ONNX int8. En esa CPU ARM, ONNX no resultó más rápido que PyTorch. El archivo int8 está cuantizado para CPUs x86 con AVX-512 VNNI, pero el autor no midió su velocidad en esa plataforma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MIRACL media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syntriq/lupe-multilingual-reranker-small | 141M | no disponible | 0,787 | Apache 2.0 | Hugging Face, ONNX |
| Horizon-Labs/multilingual-reranker-small | 141M | no disponible | 0,753 | no disponible | Hugging Face |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | no disponible | 0,736 | no disponible | Hugging Face |
| mixedbread-ai/mxbai-rerank-xsmall-v1 | 71M | no disponible | 0,511 | no disponible | Hugging Face |

Frente a Horizon-Labs/multilingual-reranker-small, de idéntico tamaño, la ventaja es de 0,034 puntos en la media de MIRACL. Frente a mmarco-mMiniLMv2, con 23M menos de parámetros, la diferencia es de 0,051 puntos. En MIRACL-en la ventaja sobre mxbai-rerank-xsmall-v1 (0,714 frente a 0,712) es demasiado pequeña para considerarla significativa, según reconoce el propio autor.

## Limitaciones y advertencias

- Solo realiza reranking: no genera embeddings ni puede usarse como recuperador de primera etapa.
- La evaluación se hizo con hasta 200 consultas por conjunto y sin pruebas de significación estadística; diferencias de milésimas no son concluyentes.
- Los checkpoints se seleccionaron sobre una partición de validación propia, y la elección entre etapas de entrenamiento y variantes promediadas también tuvo en cuenta estos conjuntos públicos, lo que introduce un posible sesgo de selección.
- Los datos de entrenamiento en inglés incluyen particiones de entrenamiento de conjuntos cuyas particiones de test forman parte de NanoBEIR (NQ, HotpotQA, FEVER, FiQA), por lo que los resultados en ese benchmark pueden estar inflados.
- La cuantización int8 introduce una diferencia máxima de puntuación de 0,136 respecto a fp32, aunque mantiene el 100% de acuerdo en top-1 en las pruebas realizadas.
- En macOS, el proveedor CoreML que ONNX Runtime selecciona por defecto falló en las pruebas del autor; se recomienda forzar `CPUExecutionProvider`.
- No se documentan sesgos específicos ni el impacto de la destilación en la calibración de las puntuaciones; la model card no incluye análisis de sesgo.
- La información disponible no especifica la longitud máxima de contexto, lo que condiciona el tamaño de los pasajes que pueden puntuarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de entrenamiento (MIRACL, FineWeb-2, FinePDFs, entre otros) si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntriq/lupe-multilingual-reranker-small
- Modelo base: https://huggingface.co/syntriq/lupe-german-reranker-small
- Dataset MIRACL: https://huggingface.co/datasets/sentence-transformers/miracl
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Dataset WebFAQ-retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset ettin-reranker-v1-data: https://huggingface.co/datasets/cross-encoder/ettin-reranker-v1-data
