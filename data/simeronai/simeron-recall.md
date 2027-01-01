# SimeronAI/simeron-recall

## Resumen

Simeron Recall (repo `SimeronAI/simeron-recall`) es un sistema de memoria neural y recuperación aumentada (RAG) desarrollado por Simeron que empaqueta la memoria buscable de una aplicación de IA en un único fichero portable (`.srm`), cifrado con AES-256, en lugar de requerir un servidor de base de datos vectorial o directorios de gigabytes sin cifrar. El repositorio no contiene un modelo generativo completo, sino cuatro ficheros de memoria precompilados (checkpoints de memoria, no pesos de un LLM) construidos a partir de SQuAD 1K y Wikipedia 50K con el embedder `BAAI/bge-large-en-v1.5`, en almacenamiento de 1 bit y sin cifrar para permitir pruebas inmediatas.

La librería combina búsqueda semántica vectorial, búsqueda exacta por palabras clave y descifrado AES-256 en una sola pasada sobre CPU, y se integra con cualquier LLM (Ollama, `llama.cpp`, OpenAI o modelos de Hugging Face). Los checkpoints `*_qwen35_4b.srm` están construidos específicamente para `Qwen/Qwen3.5-4B` (`vocab_size = 248.320`, `hidden_size = 2.560`) y los `*_zstd.srm` son agnósticos al modelo y permiten añadir o borrar pasajes. El proyecto se apoya en el paper arXiv:2612.48768 y en el modelo base declarado `Qwen/Qwen3.5-4B` y `SimeronAI/Marlin-4B`, con relación de adaptador.

Es relevante ahora porque propone una alternativa compacta y cifrada a las bases de datos vectoriales embebidas: según la model card, en BEIR Quora el índice completo ocupa entre 10 y 45 veces menos que Zvec, LanceDB, Qdrant Edge y DuckDB (con 523.000 documentos), y la búsqueda híbrida completa con descifrado se ejecuta en 1,98 ms de mediana a `B=1` en una CPU AMD EPYC AVX-512, frente a cifras mayores de LanceDB Hybrid, DuckDB Hybrid y `sqlite-vec`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Librería de memoria neural / base de datos vectorial híbrida (vector + keyword exacto + cifrado AES-256), con backend de almacenamiento comprimido zstd o banco neuronal de 1 bit; no es un transformer generativo |
| Parametros totales | No disponible (repositorio de 0,3 GB que contiene ficheros de memoria `.srm`, no pesos de un LLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; almacena pasajes individuales) |
| Tipos de cuantizacion | 1 bit (ficheros publicados) y 4 bits (valor por defecto al crear ficheros con `RecallStore`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.srm` (ficheros de memoria) y safetensors; librería `simeron-recall` |

## Arquitectura y entrenamiento

Simeron Recall no es un transformer ni un MoE: es un formato de memoria y una librería de recuperación. Cada fichero `.srm` contiene los pasajes comprimidos, el índice vectorial (en modo 1 bit para los publicados, 4 bits por defecto) y el índice de palabras clave, con cifrado AES-256 opcional mediante `secret_key` y `passphrase`. El embedder usado para generar los cuatro ficheros publicados es `BAAI/bge-large-en-v1.5` y las fuentes de datos son SQuAD 1K y Wikipedia 50K; los checkpoints `*_qwen35_4b.srm` están dimensionados para la tokenización de `Qwen/Qwen3.5-4B` (`vocab_size = 248.320`, `hidden_size = 2.560`).

El entrenamiento de la memoria neuronal de 1 bit y el procedimiento de unlearning asociado se describen en el paper arXiv:2612.48768, referenciado en la model card; la información disponible no detalla el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo RLHF o DPO. Entre las innovaciones declaradas figuran la ejecución en una sola pasada de búsqueda vectorial, búsqueda exacta de palabras clave y descifrado AES-256, la retención del texto comprimido dentro del fichero, el filtrado por metadatos y la capacidad de añadir o eliminar pasajes (unlearning).

## Capacidades

- Búsqueda híbrida: semántica (vectorial) y exacta por palabras clave en la misma consulta.
- Filtrado por metadatos (por ejemplo, `{"year": 2024}`) al añadir documentos.
- Almacenamiento cifrado con AES-256 y una clave más una passphrase; los ficheros publicados van sin cifrar para pruebas.
- Compresión integrada de los pasajes de texto dentro del propio fichero `.srm`.
- Consulta con LLM: `store.ask(..., llm="ollama:...")` y reranking local con modelos de Hugging Face (por ejemplo, `SimeronAI/Marlin-4B`, modo `listwise` con `top_k=5`, `rerank_candidates=16`).
- Uso agnóstico al modelo en modo `zstd` (compatible con Ollama, `llama.cpp`, OpenAI y cualquier modelo de Hugging Face).
- Adición y eliminación de pasajes (operaciones de unlearning sobre la memoria).
- Recuperación de identificadores exactos a escala: 100 % de precisión Rank #1 en IDs exactos con un millón de tokens, según la model card.
- No es un modelo generativo: no incluye generación de texto propia ni tool calling más allá del LLM que se conecte.

## Casos de uso

- Memoria por usuario en aplicaciones de chat: cada usuario tendría un `.srm` con su historial resumido y comprimido; la búsqueda híbrida con cifrado AES-256 permite recuperar contexto personal sin exponer datos en claro en disco.
- Atención al cliente automatizada: con `wiki_50k_zstd.srm` (50.000 pasajes en 24,58 MiB) y `store.ask()` con Ollama o OpenAI, se pueden resolver preguntas de una base de conocimiento manteniendo el índice en un único fichero portable.
- RAG en entornos con recursos limitados: la búsqueda completa en BEIR Quora (523K documentos) en 1,98 ms a `B=1` sobre CPU permite desplegar recuperación sin GPU ni servidor vectorial.
- Cumplimiento normativo y documentos regulados: el cifrado AES-256 con `secret_key` y `passphrase`, el filtrado por metadatos y la posibilidad de borrar pasajes facilitan políticas de retención y derecho al olvido; el ejemplo de la model card usa un documento normativo con `metadata={"year": 2024}`.
- Asistentes locales con Ollama o `llama.cpp`: al ser agnóstico al modelo en modo `zstd`, sirve de capa de memoria para cualquier modelo servido localmente, incluido `Marlin-4B`.
- Recuperación exacta por identificadores: casos donde una búsqueda vectorial pura degrada a 0 % de acierto en IDs (referencias de expedientes, códigos de artículo, números de ticket); la model card atribuye 100 % de precisión Rank #1 con un millón de tokens.
- Investigación sobre memoria neuronal y unlearning: los checkpoints `*_qwen35_4b.srm` permiten reproducir los experimentos de arXiv:2612.48768 con `Qwen/Qwen3.5-4B`.

## Benchmarks y rendimiento

Los benchmarks de 2026 se ejecutaron en CPU AMD EPYC AVX-512 con `Qwen/Qwen3-Embedding-0.6B`, `B=1` (mediana de consulta única, excluyendo el embedding de la consulta) y `num_threads=8` por defecto.

| Benchmark | Metrica | Simeron Recall (4-bit) | Modo 1-bit | Zvec INT8 | Zvec INT4 | LanceDB Hybrid | DuckDB VSS + FTS | Qdrant Edge | sqlite-vec f32 + FTS5 |
|---|---|---|---|---|---|---|---|---|---|
| Media 4-BEIR | NDCG@10 | 72,60 | 72,32 | 72,05 | 71,65 | 69,19 | 71,73 | 72,00 | 70,81 |

| Benchmark | Metricas | Simeron Recall (4-bit) | Modo 1-bit | Comparativa |
|---|---|---|---|---|
| Quora 523K velocidad | ms | 1,98 | 2,05 | Zvec INT8: 0,68; el dato de Zvec INT4 y del resto queda truncado en la model card (no disponible íntegro) |

Datos adicionales declarados en la model card (sin tabla completa disponible): la búsqueda híbrida completa con descifrado es de 6 a 778 veces más rápida que LanceDB Hybrid, DuckDB Hybrid y `sqlite-vec`; el índice completo es de 10 a 45 veces más pequeño que Zvec, LanceDB, Qdrant Edge y DuckDB; y a un millón de tokens mantiene 100 % de precisión Rank #1 en IDs exactos frente a 0 % de los motores solo vectoriales.

## Requisitos de hardware

- No requiere GPU: los benchmarks publicados se ejecutaron en CPU AMD EPYC AVX-512 con `num_threads=8` y `B=1`.
- VRAM estimada: no disponible; el índice vive en disco y en memoria principal, no en VRAM. Los ficheros publicados ocupan 0,58 MiB (`squad_1k_zstd`), 24,58 MiB (`wiki_50k_zstd`), 6,27 MiB (`squad_1k_qwen35_4b`) y 108,42 MiB (`wiki_50k_qwen35_4b`).
- GPU recomendadas: no se especifican; para el reranking local con `SimeronAI/Marlin-4B` o para servir el LLM de `store.ask()` conviene GPU, pero el repositorio no publica requisitos concretos (A100, H100, RTX 4090, etc.: no disponible).
- Cabe en cualquier equipo de consumo: el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: librería `simeron-recall` instalada desde el repositorio de GitHub; backend de LLM vía Ollama, `llama.cpp`, OpenAI o cualquier modelo de Hugging Face; demo en Hugging Face Spaces y ejemplo en Google Colab.
- Latencia estimada: 1,98 ms (4-bit) y 2,05 ms (1-bit) de mediana por consulta en Quora 523K, excluyendo el embedding de la consulta. Throughput no disponible.

## Comparativa con modelos similares

| Sistema | Naturaleza | Licencia | Compacidad | Velocidad híbrida en Quora 523K | NDCG@10 medio 4-BEIR |
|---|---|---|---|---|---|
| Simeron Recall (este repo) | Fichero `.srm` cifrado, búsqueda híbrida + AES-256 | Apache-2.0 | Base de referencia | 1,98 ms (4-bit) | 72,60 |
| Zvec | Motor vectorial embebido (INT8/INT4) | No disponible | 10x-45x mayor que Simeron | 0,68 ms (solo vectorial, INT8) | 72,05 (INT8) / 71,65 (INT4) |
| LanceDB Hybrid | Base de datos embebida con cifrado | No disponible | 10x-45x mayor que Simeron | 6x a 778x más lenta | 69,19 |
| DuckDB VSS + FTS | Extensión vectorial + búsqueda de texto completo sobre DuckDB | No disponible | 10x-45x mayor que Simeron | 6x a 778x más lenta | 71,73 |
| Qdrant Edge | Motor vectorial embebido | No disponible | 10x-45x mayor que Simeron | No disponible | 72,00 |
| `sqlite-vec` f32 + FTS5 | Extensión vectorial sobre SQLite | No disponible | No disponible | 6x a 778x más lenta | 70,81 |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto por sí mismo; las respuestas dependen del LLM conectado en `store.ask()`.
- Solo inglés: la model card declara `language: en`, y los ficheros publicados se construyen con SQuAD y Wikipedia en inglés.
- Los ficheros publicados son checkpoints de memoria, no modelos: no pueden ejecutarse como un LLM. Los `*_qwen35_4b.srm` solo funcionan con `Qwen/Qwen3.5-4B` (`vocab_size = 248.320`, `hidden_size = 2.560`).
- Los ficheros publicados están sin cifrar y en 1 bit; el cifrado AES-256 y el modo 4 bits solo se aplican al crear ficheros propios con `RecallStore`. El cifrado depende de gestionar correctamente `secret_key` y `passphrase`.
- Riesgo de alucinación: no evaluado en la ficha; el propio sistema no genera texto, pero el LLM conectado puede alucinar sobre los pasajes recuperados. Conviene exigir citas de los pasajes devueltos.
- Los datos de eficiencia de los competidores en la tabla de velocidad están parcialmente truncados en la model card (faltan tiempos de Zvec INT4, LanceDB, DuckDB, Qdrant Edge y `sqlite-vec`), por lo que no deben citarse cifras exactas más allá de las publicadas.
- El ecosistema está vinculado a una librería de terceros reciente (`simeron-recall`, versión 1.0.0) instalable por URL de GitHub; conviene fijar una revisión concreta en producción.
- El aviso de la model card sobre comprimir el texto dentro del propio fichero implica que, si se omite el cifrado, los pasajes quedan legibles en disco.
- Datos de sesgo, toxicidad y rendimiento en idiomas distintos del inglés: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimeronAI/simeron-recall
- Licencia: https://huggingface.co/SimeronAI/simeron-recall/blob/main/LICENSE
- Paper: https://arxiv.org/abs/2612.48768
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/SimeronAI/simeron-recall-demo
- GitHub: https://github.com/simeronAI/simeron-recall
- Notebook de Colab: https://colab.research.google.com/github/simeronAI/simeron-recall/blob/main/examples/simeron_recall_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base alternativo: https://huggingface.co/SimeronAI/Marlin-4B
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
