# opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1

## Resumen
`opensearch-neural-sparse-encoding-asym-multilingual-v1` es un recuperador neural disperso asimétrico multilingüe publicado por el proyecto OpenSearch. Se compone de dos codificadores: un encoder de documentos de 330M parámetros que se ejecuta en el momento de la indexación y un encoder de consultas de 124M parámetros (32M no embeddings) que se ejecuta en tiempo de búsqueda y cabe en CPU. Ambos proyectan la representación de cualquier idioma sobre el vocabulario WordPiece del BERT en inglés, de modo que cada dimensión del vector es una pieza de palabra inglesa legible.

Resuelve el coste computacional de la recuperación dispersa aprendida (modelos tipo SPLADE, MLCO, mSlideOn) sin perder el rendimiento de un codificador grande: obtiene 0,636 de NDCG@10 en MTEB Multilingual v2 Retrieval y 0,565 en BEIR-15, con 8,25 FLOPS medios por consulta frente a los 58,61 de mSlideOn. Codifica una consulta en 28,5 ms (p50) en CPU, por lo que no requiere GPU en el nodo de búsqueda. Soporta consultas de hasta 512 tokens y documentos de hasta 8 192 tokens.

Es relevante ahora porque combina tres cosas poco habituales en la misma pieza: asimetría (indexación offline con un modelo grande y consulta ligera), multilingüismo con expansión de términos (una consulta en chino se expande a `mountain`, `highest`, `everest`, `tallest`, `volcano`...) y licencia Apache 2.0 con pesos ONNX y safetensors listos para OpenSearch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders transformer bi-codificador asimétrico con proyección a vocabulario BERT WordPiece inglés y variante de recuperación dispersa aprendida tipo SPLADE (document expansion); etiquetada como `splade` y `milco_sparse` |
| Parámetros totales | 330 052 980 (330M en el encoder de documentos; 124M en el encoder de consultas, 32M de ellos no embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Consultas: hasta 512 tokens. Documentos: hasta 8 192 tokens |
| Tipos de cuantización | No disponible en la información proporcionada; el repositorio incluye pesos ONNX y safetensors |
| Idiomas soportados | Multilingüe: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (repo de 2,0 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura MILCO (paper arXiv:2510.00671) aplicada al esquema asimétrico de OpenSearch. Un transformer de documentos (basado en `omai-research/milco-300m`, 330M parámetros) codifica cada documento en tiempo de indexación y genera un vector disperso con expansión de términos; un transformer de consultas de 124M parámetros (32M no embeddings) procesa la consulta en tiempo de búsqueda y produce un vector disperso mucho menor (42 dimensiones efectivas de consulta frente a 451 de documento). Un conector multilingüe proyecta la representación interna de cualquier idioma sobre el vocabulario WordPiece de BERT en inglés, lo que convierte cada dimensión en una palabra o subpalabra inglesa interpretable y permite recuperar documentos en un idioma con consultas en otro.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; tratándose de un modelo de recuperación, el entrenamiento se orienta a la función de puntuación dispersa y no a preferencias humanas. Como innovaciones operativas destacan la poda relativa con α=0,1 (cada vector conserva solo los términos cuyo peso represente al menos el 10 % del máximo, reduciendo los FLOPS de 8,25 a 3,9 con NDCG@10 prácticamente idéntico) y el bajo coste de inferencia: 7× menos FLOPS de recuperación que mSlideOn y 2,3–2,8× menos que MILCO. El modelo base declarado es `ibm-granite/granite-embedding-97m-multilingual-r2` junto a `omai-research/milco-300m`.

## Capacidades
- Recuperación de pasajes y documentos mediante vectores dispersos aprendidos, integrable en el motor de OpenSearch.
- Búsqueda multilingüe y multilingüe cruzada: consulta en un idioma, documentos en otro, gracias a la proyección al vocabulario WordPiece inglés.
- Expansión automática de términos (document expansion): la consulta se enriquece con sinónimos y términos relacionados, por ejemplo escalando de «¿cuál es la montaña más alta del mundo?» a `mountain`, `highest`, `everest`, `tallest`, `volcano`.
- Modo asimétrico: encoder de documentos de 330M fuera de línea y encoder de consultas de 124M en línea, apto para CPU.
- Poda de vectores por umbral relativo α (por ejemplo α=0,1) para reducir latencia y almacenamiento.
- Extracción de features para pipelines de sentence-transformers y exportación ONNX para despliegue en contenedores sin GPU.
- No incluye, según la información disponible, tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso
- Búsqueda sobre catálogo empresarial multilingüe: con un índice que contenga fichas en español, alemán y chino, el modelo permite que una consulta en español recupere documentos relevantes en cualquiera de esos idiomas gracias a la proyección al vocabulario inglés y a la expansión de términos; el encoder de documentos se ejecuta una vez en indexación y el de consultas en CPU a 28,5 ms p50.
- Motor de búsqueda de sitio web en OpenSearch sin GPU: el despliegue del encoder de consultas de 124M en un nodo CPU estándar (28,5 ms p50 frente a 56–177 ms de MILCO y mSlideOn) evita aprovisionar instancias GPU para atender tráfico interactivo.
- Recuperación aumentada (RAG) en corpus multilingües: como retriever de primera etapa, el modelo genera vectores dispersos compatibles con índices invertidos de OpenSearch, lo que permite filtrar por metadatos y aplicar BM25-like scoring con expansión semántica antes de un reranker.
- Atención al cliente y soporte documental: consultas de usuarios de hasta 512 tokens contra documentos de hasta 8 192 tokens cubren bases de conocimiento largas (manuales, contratos, normativa) sin truncar el contexto del documento.
- Búsqueda lexicográfica interpretable para equipos de relevancia: al ser cada dimensión una pieza de palabra inglesa, los equipos pueden inspeccionar qué términos activa una consulta (42 dimensiones medias en consulta y 451 en documento) para depurar e interpretar resultados, algo inviable con embeddings densos.
- Indexación masiva de bajo coste con poda α=0,1: aplicar el umbral relativo reduce el tamaño de los vectores a 22 dimensiones de consulta y 321 de documento de media y baja los FLOPS a 3,9, útil en corpus de millones de documentos donde el almacenamiento de índices dispersos es el cuello de botella.
- Búsqueda en mercados con idiomas de recursos medios (suajili, yoruba, télugu, tailandés, bengalí, persa): la proyección compartida al vocabulario inglés da cobertura a 18 idiomas con un único índice, sin un modelo por idioma.

## Benchmarks y rendimiento

| Modelo | Multilingüe | Parámetros | BEIR-15 NDCG@10 | MTEB Multilingual v2 Retrieval NDCG@10 | FLOPS de recuperación | Tiempo de consulta CPU p50 |
|---|---|---|---|---|---|---|
| **opensearch-neural-sparse-encoding-asym-multilingual-v1** | Sí | 124M (query) + 330M (doc) | 0,565 | 0,636 | 8,25 | 28,5 ms |
| **opensearch-neural-sparse-encoding-asym-multilingual-v1; α=0,1** | Sí | 124M (query) + 330M (doc) | 0,562 | 0,636 | 3,9 | No disponible |
| MILCO-300M | Sí | 330M | 0,536 | 0,562 | 23,19 | 57,8 ms |
| MILCO-650M | Sí | 593M | 0,538 | 0,551 | 18,67 | 177,6 ms |
| mSlideOn | Sí | 339M | 0,560 | 0,606 | 58,61 | 56,0 ms |
| opensearch-neural-sparse-encoding-multilingual-v1 | Sí | 160M | 0,483 | 0,467 | 2,22 | 2,45 ms |
| opensearch-neural-sparse-encoding-asym-v1 | No | 41M (query) + 137M (doc) | 0,535 | No disponible | 6,53 | No disponible |
| granite-embedding-30m-sparse | No | 30M | 0,489 | No disponible | 10,17 | No disponible |
| SPLADE-v3 | No | 110M | 0,505 | No disponible | 9,83 | No disponible |
| linkup-sparseup-embed-v2 | No | 150M | 0,572 | No disponible | 6,87 | No disponible |
| linkup-racine-sparse | No | 150M | 0,570 | No disponible | 3,77 | No disponible |
| SlideOn | No | 174M | 0,567 | No disponible | 39,24 | No disponible |

Tamaño medio de embeddings: 42 dimensiones de consulta y 451 de documento (22 y 321 con α=0,1). No se han publicado en la información disponible resultados de benchmarks de generación (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware
- VRAM para inferencia: no se han publicado cifras concretas de memoria; el encoder de consultas (124M parámetros) cabe en CPU, y el encoder de documentos (330M parámetros, 2,0 GB de repositorio con safetensors y ONNX) se ejecuta en indexación off-line.
- GPU recomendadas: el diseño está pensado para no requerir GPU en búsqueda; para indexación masiva cabe cualquier GPU consumer con 8 GB o más (RTX 4090, RTX 3090, L4, A100, H100) o incluso CPU en lotes.
- GPU consumer: el encoder de consultas funciona en CPU (28,5 ms p50 por consulta), por lo que el nodo de búsqueda no necesita GPU; el encoder de documentos puede ejecutarse en GPUs de 8 GB o en CPU para corpus pequeños.
- Opciones de despliegue: OpenSearch (integración nativa de neural sparse), sentence-transformers, ONNX Runtime; los formatos soportados son safetensors y ONNX. No se menciona soporte específico de llama.cpp, Ollama o TGI.
- Latencia y throughput: 28,5 ms p50 por consulta en CPU, alrededor de 2× más rápido que mSlideOn (56,0 ms) y MILCO-300M (57,8 ms) y 6× más rápido que MILCO-650M (177,6 ms). El throughput no está publicado.

## Comparativa con modelos similares

| Criterio | asym-multilingual-v1 | mSlideOn | MILCO-300M | opensearch-neural-sparse-encoding-multilingual-v1 |
|---|---|---|---|---|
| Parámetros | 124M query + 330M doc | 339M | 330M | 160M |
| Multilingüe | Sí (18 idiomas) | Sí | Sí | Sí |
| BEIR-15 NDCG@10 | 0,565 | 0,560 | 0,536 | 0,483 |
| MTEB Multilingual v2 Retrieval | 0,636 | 0,606 | 0,562 | 0,467 |
| FLOPS de recuperación | 8,25 | 58,61 | 23,19 | 2,22 |
| Consulta en CPU (p50) | 28,5 ms | 56,0 ms | 57,8 ms | 2,45 ms |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 |
| Disponibilidad | Hugging Face (opensearch-project), safetensors y ONNX | Hugging Face (lightonai) | Hugging Face (omai-research) | Hugging Face (opensearch-project) |

Frente a `opensearch-neural-sparse-encoding-asym-v1` (41M query + 137M doc, BEIR-15 0,535, 6,53 FLOPS) la versión multilingüe añade cobertura de 18 idiomas a cambio de un mayor tamaño del encoder de documentos (330M frente a 137M). Frente a los modelos monolingües de 150M (linkup-sparseup-embed-v2, 0,572 en BEIR-15) la variante multilingüe queda ligeramente por debajo en BEIR pero aporta MTEB Multilingual v2 y expansión al vocabulario inglés.

## Limitaciones y advertencias
- Es un modelo de recuperación, no un generador: no produce texto, no razona ni responde preguntas; su salida son vectores dispersos sobre el vocabulario WordPiece inglés.
- Los vectores dispersos solo pueden recuperar términos representables en el vocabulario inglés; las entidades y jergas que no se mapean a piezas de palabra inglesas pueden perder señal, especialmente en suajili, yoruba, télugu o tailandés.
- El vector de documento es grande (451 dimensiones medias, 321 con α=0,1), lo que implica mayor tamaño de índice que un esquema monolingüe; conviene aplicar poda α para controlar almacenamiento y latencia.
- Requiere ejecutar el encoder de documentos de 330M durante la indexación, con coste computacional no despreciable en corpus muy grandes.
- Riesgo de expansión excesiva de términos en consultas ambiguas: la document expansion añade términos relacionados (`everest`, `volcano`, etc.) que pueden introducir falsos positivos en dominios muy especializados.
- No hay datos publicados sobre sesgos demográficos o culturales del modelo ni sobre el dataset de entrenamiento, por lo que no puede evaluarse su comportamiento en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial y modificación, pero el repo (2,0 GB) y el despliegue en OpenSearch exigen versiones compatibles del plugin de neural sparse.
- Los resultados de latencia (28,5 ms p50) son en CPU y sin poda; con poda α=0,1 los datos de tiempo no están disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1
- Paper MILCO (arXiv:2510.00671): https://arxiv.org/abs/2510.00671
- Modelo base del encoder de documentos: https://huggingface.co/omai-research/milco-300m
- Modelo base del encoder de consultas: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Modelo asimétrico monolingüe relacionado: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-v1
- Modelo neural sparse multilingüe previo: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1
- Modelo comparable mSlideOn: https://huggingface.co/lightonai/mSlideOn
- Sitio de OpenSearch: https://opensearch.org/
- Descargas de OpenSearch: https://opensearch.org/downloads/
- Documentación de OpenSearch: https://docs.opensearch.org/latest/
- Introducción a OpenSearch: https://docs.opensearch.org/latest/getting-started/intro/
