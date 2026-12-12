# nlpai-lab/KURE-Sparse-nano-inference-free

## Resumen

KURE-Sparse-nano-inference-free es un modelo de recuperación dispersa aprendida (learned sparse retrieval, LSR) para coreano e inglés, desarrollado por el laboratorio nlpai-lab. Se trata de la variante "inference-free" de KURE-Sparse-nano: los documentos se codifican mediante un encoder disperso compacto de 0,1B de parámetros, mientras que las consultas no requieren ninguna pasada por red neuronal, sino únicamente una tokenización y una búsqueda en una tabla de pesos aprendida.

El modelo resuelve el coste de latencia en la fase de consulta de los sistemas de recuperación: en lugar de ejecutar un transformer sobre cada query, cada término de la consulta se busca en una tabla de pesos de 36.282 dimensiones. Esto permite servir búsquedas sin GPU, con unos 3 ms por consulta en un solo hilo de CPU y 0,3 ms por consulta en lotes. Los vectores resultantes viven en un vocabulario fijo, lo que permite indexarlos en un índice invertido y auditar qué términos han contribuido a la coincidencia.

La relevancia actual del modelo reside en su equilibrio entre calidad y coste: obtiene 0,7360 de nDCG@10 de media en las nueve tareas de MTEB(kor, v2) Retrieval, el mejor resultado entre los modelos dispersos inference-free evaluados por el autor, con un tercio de los FLOPs de recuperación de KURE-Sparse-nano (7,9 FLOPs por par consulta-documento frente a 23,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLADE-style sparse encoder (transformer con pooling `log(1 + ReLU(logits))` y max-pooling sobre tokens) + tabla de pesos de consulta aprendida |
| Parametros totales | 0,1B (encoder de documentos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (documentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del vocabulario disperso | 36.282 terminos |
| Dimensiones activas | ~20 por consulta, ~958 por documento |
| Modelo base | nlpai-lab/KURE-v2-unsupervised |

## Arquitectura y entrenamiento

El modelo sigue un esquema de recuperación dispersa aprendida de estilo SPLADE. El encoder de documentos aplica el prefijo `[D] ` a cada documento y lo procesa con un transformer que produce logits por token; estos se transforman con `log(1 + ReLU(logits))` y se agregan mediante max-pooling sobre la secuencia, dando como resultado un vector disperso sobre un vocabulario fijo de 36.282 términos. Las consultas, en cambio, se tokenizan y cada término presente recibe su peso aprendido directamente de una tabla (los términos repetidos cuentan una sola vez y los tokens especiales se ignoran). La tabla de consulta se inicializa con el IDF BM25 de cada término sobre los documentos de entrenamiento y se entrena de forma conjunta con el encoder de documentos.

Un detalle de diseño relevante es que las continuaciones WordPiece y sus formas iniciales de palabra comparten una misma dimensión en ambos lados (por ejemplo, `계약` y `##계약`), de modo que un término de consulta coincide con un término de documento independientemente de cómo se haya segmentado. La puntuación final es el producto escalar entre el vector de consulta y el de documento. El encoder de documentos parte del mismo backbone que KURE-Sparse-nano, se preajusta de forma contrastiva y después se destila desde Qwen3-Reranker-8B sobre datos de recuperación en coreano e inglés, manteniendo el entrenamiento de la tabla de consulta durante todo el proceso.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) sobre documentos en coreano e inglés, con puntuaciones interpretables por término.
- Codificación de consultas sin red neuronal: tokenización más búsqueda en tabla, apta para CPU.
- Indexación en índice invertido gracias a la representación sobre vocabulario fijo.
- Manejo de documentos largos de hasta 8.192 tokens.
- Coincidencia robusta ante la segmentación WordPiece mediante dimensiones compartidas entre formas iniciales y continuaciones.
- Extracción de características (`feature-extraction`) mediante Sentence Transformers con `trust_remote_code=True`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step: es un modelo exclusivamente de representación para búsqueda.

## Casos de uso

- Búsqueda documental a gran escala en coreano: el modelo permite indexar corpus con un encoder de 0,1B y servir consultas sin GPU, lo que abarata el escalado horizontal del servicio de búsqueda.
- Recuperación en pipelines RAG (generación aumentada por recuperación): la consulta se resuelve en milisegundos en CPU y el documento recuperado se pasa a un LLM generador, reduciendo la latencia total del sistema.
- Atención al cliente con base de conocimiento: las consultas de usuarios se buscan contra artículos y FAQ indexados, con la ventaja de que los términos coincidentes son auditables para depurar resultados.
- Búsqueda legal o administrativa en coreano: con documentos largos de hasta 8.192 tokens, encaja en corpus de contratos, normativa o expedientes donde las coincidencias léxicas importan.
- Búsqueda híbrida junto a recuperación densa: al ser disperso y sobre índice invertido, se puede combinar con un retriever denso para mejorar el recall en dominios técnicos con terminología específica.
- Despliegue en entornos con recursos limitados: al no necesitar GPU en inferencia de consultas, es adecuado para edge, contenedores pequeños o servicios con presupuesto de cómputo restringido.
- Filtrado y deduplicación de candidatos en motores de búsqueda: la representación dispersa permite puntuar pares consulta-documento con 7,9 FLOPs por par, útil en etapas de re-ranking barato.

## Benchmarks y rendimiento

Evaluación sobre las nueve tareas de MTEB(kor, v2) Retrieval, métrica nDCG@10. La información proporcionada solo incluye la fila completa del propio modelo; el resto de la tabla aparece truncado.

| Modelo | Tipo | Parametros | Avg | AutoRAG | PubHealthQA | Ko-StrategyQA | LawIRKo | SQuADKorV1 | Belebele (ko-ko) | MrTidy | MLDR | MIRACL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KURE-Sparse-nano-inference-free | Sparse (inference-free) | 0,1B | 0,7360 | 0,9423 | 0,7772 | 0,7568 | 0,5970 | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales aportados por el autor: 7,9 FLOPs por par consulta-documento (frente a 23,0 de KURE-Sparse-nano), ~20 dimensiones activas por consulta y ~958 por documento. No se han publicado en la información disponible los resultados del resto de modelos comparados ni los de las tareas restantes.

## Requisitos de hardware

- VRAM para inferencia de documentos: el encoder es de 0,1B parámetros; en precisión completa ocupa del orden de 0,4 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- VRAM para consultas: ninguna; la codificación de consultas es tokenización más búsqueda en tabla y se ejecuta en CPU.
- GPU recomendadas: no se especifican; para indexación basta una GPU modesta (RTX 3060 o superior) o incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del encoder.
- Opciones de despliegue: Sentence Transformers con `trust_remote_code=True` (requerido por los módulos de pooling propios); el índice invertido resultante puede servirse con motores de búsqueda léxica estándar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: ~3 ms por consulta en un solo hilo de CPU y ~0,3 ms por consulta en lotes, según el autor. Throughput de indexación no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Avg nDCG@10 (MTEB kor v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KURE-Sparse-nano-inference-free | Sparse inference-free | 0,1B | 8.192 | 0,7360 | Apache 2.0 | Hugging Face |
| KURE-Sparse-nano | Sparse (con encoder de consulta) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-Reranker-8B | Reranker denso (profesor de destilación) | 8B | no disponible | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con alternativas dispersas inference-free no está disponible en la información proporcionada; el autor afirma que este modelo es el mejor de su categoría entre los evaluados, pero no se incluyen los resultados de los competidores.

## Limitaciones y advertencias

- Cobertura lingüística limitada a coreano e inglés; el rendimiento en otros idiomas no está evaluado.
- Al ser un modelo de recuperación y no generativo, no puede emplearse para tareas de generación, razonamiento o agentes.
- La representación dispersa depende del vocabulario fijo de 36.282 términos; términos fuera de vocabulario o variantes morfológicas no cubiertas pueden degradar la recuperación.
- La tabla de pesos de consulta se inicializa con IDF BM25 y se entrena sobre los datos del autor; puede presentar sesgos hacia el dominio y la distribución de esos datos.
- No se han publicado análisis de sesgos, robustez ante consultas adversariales ni evaluación fuera de MTEB(kor, v2).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datos de entrenamiento y del modelo profesor (Qwen3-Reranker-8B) antes de un despliegue en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar `pooling.py` antes de usarlo en entornos sensibles.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que la validación comunitaria es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/KURE-Sparse-nano-inference-free
- Variante con encoder de consulta: https://huggingface.co/nlpai-lab/KURE-Sparse-nano
- Modelo base: https://huggingface.co/nlpai-lab/KURE-v2-unsupervised
- Repositorio del proyecto: https://github.com/nlpai-lab/KURE
- Modelo profesor de destilación: https://huggingface.co/Qwen/Qwen3-Reranker-8B
