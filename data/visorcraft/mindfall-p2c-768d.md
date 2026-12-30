# VisorCraft/Mindfall-P2c-768d

## Resumen
Mindfall-P2c-768d es un retriever denso de 768 dimensiones basado en la arquitectura BERT, desarrollado por VisorCraft a partir de BAAI/bge-base-en-v1.5. Su propósito es servir de motor de recuperación semántica (dense retrieval) dentro del ecosistema Mindfall y MongrelDB, especializado en pares de código, documentación y memoria conversacional.

El modelo se ha afinado de forma contrastiva sobre 58.885 pares "commercial-clean" durante 2 épocas en bf16, con pooling CLS y normalización L2, y una longitud máxima de secuencia de 384 tokens. Con 109.482.240 parámetros y pesos en safetensors de 209 MiB, está diseñado para ejecutarse de forma 100 % nativa en un binario de Rust puro mediante `CandleBertEmbeddingProvider` (candle-transformers), sin dependencias de Python, en Linux x86_64 y aarch64 (incluido Orange Pi 6 Plus / CIX P1).

Su relevancia actual radica en que ofrece una alternativa ligera y autocontenida para indexar repositorios de código y memorias conversacionales con buenos resultados de recuperación (recall del 97,0 % en LongMemEval-S empaquetado y nDCG@10 de 0,4243 en un corpus ciego de 63,5K documentos), ejecutable en hardware modesto y con latencias de ~110 ms en Rust puro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base BAAI/bge-base-en-v1.5 afinado por fine-tuning contrastivo |
| Parámetros totales | 109.482.240 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens (`max_seq_len = 384`) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución upstream MIT de BAAI/bge-base-en-v1.5) |
| Formato de pesos | safetensors (`model.safetensors`, 209 MiB, tensores bajo prefijo `backbone.*`) + `tokenizer.json` |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura BERT estándar heredada de BAAI/bge-base-en-v1.5 (encoder transformer de 109,48 M de parámetros y 768 dimensiones de embedding), con pooling sobre el token CLS y normalización L2 de la salida. No incorpora mecanismos de atención lineal ni decodificación especulativa; su innovación es de dominio y de despliegue: fine-tuning contrastivo específico para recuperación densa sobre un corpus propio.

El entrenamiento se realizó sobre el conjunto `p2_contrastive_v1` (58.885 pares de código comercialmente limpio, documentación y memoria conversacional), durante 2 épocas en precisión bf16, hasta el paso 920. Los benchmarks reportados por el autor se obtuvieron en entornos reales de producción de Mindfall/MongrelDB, con empaquetado U-shaped de contexto, chunking de 1.800 caracteres con solapamiento de 200 y fusión Dense+BM25 mediante Reciprocal Rank Fusion (RRF).

## Capacidades
- Generación de embeddings densos de 768 dimensiones para recuperación semántica (feature-extraction).
- Búsqueda híbrida Dense + Sparse (BM25) mediante fusión RRF, demostrada en los benchmarks.
- Indexación de repositorios de código y documentación técnica (integración con `mindfall_runtime --sync-repo --structural`).
- Recuperación sobre memoria conversacional de largo plazo (evaluado en LongMemEval-S).
- Ejecución nativa en Rust con Candle, sin runtime de Python.
- Soporte en Linux x86_64 y aarch64 (incluidos SoCs CIX P1 / Orange Pi 6 Plus).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo exclusivamente orientado a embeddings.

## Casos de uso
- Búsqueda semántica de código en repositorios: indexar un repo con `mindfall_runtime --sync-repo` y `--structural` para permitir consultas en lenguaje natural sobre funciones, archivos y documentación, aprovechando que el modelo se ha afinado sobre pares de código.
- Memoria conversacional de agentes: recuperar turnos previos relevantes de una conversación larga; el benchmark LongMemEval-S (97,0 % de recall answerable empaquetado ≤2.048 tokens) valida su uso para memoria persistente.
- RAG offline sin Python: desplegar un pipeline de recuperación totalmente en Rust (CandleBertEmbeddingProvider) en entornos restringidos donde no se permite intérprete Python, como servidores embebidos o dispositivos edge.
- Búsqueda híbrida en bases de datos documentales: combinar el dense retrieval con BM25 (RRF) en MongrelDB para superar a BM25 puro (+0,0363 nDCG@10 en el piloto de 52K documentos).
- Despliegue en dispositivos ARM (Orange Pi 6 Plus / CIX P1): el modelo cabe en webfs de 209 MiB y admite ejecución nativa aarch64 para indexación y consulta local de documentación interna.
- Deduplicación y análisis de similitud semántica: usar los embeddings normalizados L2 para medir similitud coseno entre fragmentos de código, documentación o mensajes, con latencia p50 de ~110 ms en el benchmark de 63,5K documentos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Contexto |
|---|---|---|---|
| LongMemEval-S pack (1.800-char / 200-overlap, Dense+BM25 RRF top-8 ≤2.048 tokens) | Recall answerable | 97,0 % (456/470) | Corpus anonimizado s01..sN |
| LongMemEval-S pack | Recall overall | 97,2 % (486/500) | Mismo setup |
| Piloto 52K corpus (MongrelDB 0.71.0) | nDCG@10 dense | 0,500 (partiendo de 0,441, +0,059; supera BM25 0,493) | Corpus comercialmente limpio |
| Piloto 52K corpus (RRF Dense+Sparse R7 vs BM25 R6) | ΔnDCG@10 | +0,0363 [+0,0157, +0,0572] | 2-way RRF |
| Piloto 52K corpus | ΔHit@10 | +0,0390 | — |
| Piloto 52K corpus | Stale@10 | 0,000 | Sin hits obsoletos |
| 63,5K corpus ciego (Rust puro, `mindfall_bench_retrieval`) | nDCG@10 | 0,4243 | Corpus no visto |
| 63,5K corpus ciego | Hit@10 | 0,5917 | — |
| 63,5K corpus ciego | Stale@10 | 0,0000 | — |
| 63,5K corpus ciego | Latencia p50 | 109,8 ms | Rust puro |

## Requisitos de hardware
- VRAM estimada: ~0,2 GB para los pesos en safetensors (209 MiB) en FP32/BF16; muy inferior en cuantizaciones si se convierten manualmente (no documentadas por el autor).
- GPU recomendadas: funciona en GPU consumer de gama media; no requiere A100 ni H100. Cualquier GPU con ≥1 GB de VRAM es suficiente para inferencia.
- Cabe en consumer GPU: sí, en cualquier GPU moderna (RTX 3060/4060/4090 incluida) y también en CPU.
- CPU/edge: ejecución nativa en Linux x86_64 y aarch64, incluido CIX P1 / Orange Pi 6 Plus; el propio autor publica el binario `mindfall_runtime` en Rust.
- Opciones de despliegue: `mindfall_runtime` (Rust) con `CandleBertEmbeddingProvider`; presumiblemente compatible con loaders Python estándar offline (tokenizer.json y safetensors con prefijo `backbone.*`). No se documenta integración oficial con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 = 109,8 ms en el benchmark de 63,5K documentos en Rust puro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mindfall-P2c-768d | 109,48 M | 384 | Apache-2.0 | Fine-tune de BGE-base; nativo Rust; dominio código/memoria |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 | MIT | Modelo base upstream; no afinado al dominio Mindfall |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 | MIT | Alternativa más pequeña (768→384 dims); no evaluada aquí |
| E5-base / E5-large (intfloat) | 109 M / 335 M | 512 | MIT | Retriever alternativo en inglés; sin soporte nativo Rust documentado |

Nota: los datos comparativos de rendimiento de los modelos alternativos no están disponibles en la información proporcionada; solo se dispone de las métricas del modelo Mindfall frente a BM25 y a su propio estado previo (nDCG@10 de 0,441 → 0,500).

## Limitaciones y advertencias
- Solo inglés: no soporta castellano ni otros idiomas; los prompts y documentos en otros idiomas degradarán la recuperación.
- Longitud máxima de 384 tokens: documentos o consultas más largos deben trocearse (el propio benchmark usa chunks de 1.800 caracteres con solapamiento de 200).
- Es un modelo de embeddings, no un generador: no escribe texto, no hace tool calling ni puede usarse como LLM.
- Riesgo de alucinación no aplica en sentido generativo, pero el modelo puede devolver recuperaciones irrelevantes; el conjunto de evaluación es propio y los números son autoinformados por el autor (sin replicación independiente).
- Uso comercial: la licencia Apache-2.0 lo permite, pero debe mantenerse la atribución MIT de BAAI/bge-base-en-v1.5 (ver NOTICE) y respetar las marcas registradas Mindfall, MongrelKV y MongrelDB (TRADEMARKS.md).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción comunitaria.
- El prefijo `backbone.*` en los tensores requiere cargadores que lo gestionen; los loaders estándar de transformadores pueden necesitar reescritura de nombres de capas.
- No se documentan cuantizaciones oficiales ni benchmarks comparativos públicos frente a otros retrievers (E5, Cohere Embed, etc.).

## Enlaces
- Hugging Face: https://huggingface.co/VisorCraft/Mindfall-P2c-768d
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio `mindfall` (Rust): https://github.com/visorcraft/mindfall
- Release v1.0.0 (espejo `mindfall-p2c-768d.tar.gz`): https://github.com/visorcraft/mindfall/releases/tag/v1.0.0
- Artefactos de papers: https://github.com/visorcraft/visorcraft-papers/releases/tag/paper-artifacts-v1
- GGUF complementarios: https://huggingface.co/VisorCraft/Mindfall-Bolt-E4B-Champion-GGUF, https://huggingface.co/VisorCraft/Mindfall-Cascade3-30B-A3B-Champion-GGUF, https://huggingface.co/VisorCraft/Mindfall-Qwen4-35B-A3B-Champion-GGUF
