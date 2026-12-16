# Sanicee/CARAT-PQ

## Resumen

CARAT-PQ (Codebook-Adjoint Regularized Asymmetric Transport for Zero-Reindex Cross-Model Upgrades in Product-Quantized Vector Databases) es un conjunto de 23 operadores precalibrados en formato `.safetensors` (427,80 MiB en total) desarrollado por Sanicee. No es un modelo de lenguaje, sino un conjunto de operadores de transporte matematico para bases de datos vectoriales con cuantizacion de productos (PQ). Su proposito es permitir actualizar el modelo de embeddings subyacente de un indice FAISS IVF-PQ sin necesidad de reindexar los vectores almacenados.

El problema que resuelve es concreto: cuando se cambia un modelo de embeddings (por ejemplo, de MiniLM-L6 de 384 dimensiones a E5-Large de 1024 dimensiones), los indices vectoriales existentes quedan inservibles y hay que recalcular todos los embeddings y reconstruir el indice, con el coste de computo y tiempo que ello implica a escala de millones de vectores. CARAT-PQ calibra operadores de transporte asimetrico que mapean el espacio de consulta del modelo nuevo al espacio codificado del indice antiguo, manteniendo la compatibilidad hacia atras.

Los operadores cubren escenarios de recuperacion aumentada (BEIR/RAG), recuperacion multimodal (DomainNet, MSCOCO, SOP) y escala millonaria (NQ-1M con 1.000.000 de pasajes reales de Wikipedia y un indice de 10.000.000 de vectores CLIP-B/16 a SigLIP2-B/16). La implementacion de busqueda en linea esta en C++17 (`search_cpu()`) y la memoria activa retenida es de 33,50 MiB en NQ-1M y 153,50 MiB en el indice de 10M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operadores de transporte asimetrico con rotacion global (`W_glob_rot`), celdas (`h_cells`), vector nativo (`nu_native`) y tablas de normas FP16 (`S_lut`); no es una red neuronal |
| Parametros totales | No aplica (operadores precalibrados; 427,80 MiB en 23 ficheros `.safetensors`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | Product quantization (PQ/OPQ) sobre codigos `uint8`; tablas de normas en FP16 |
| Idiomas soportados | No disponible (operadores independientes del idioma; dependen del modelo de embeddings) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (mas `MANIFEST.json` y `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

CARAT-PQ no es un transformer ni un MoE. Se compone de operadores de transporte calibrados sobre indices FAISS IVF-PQ congelados. Cada operador serializa tensores de isometria de variedad y de enrutamiento legacy: `W_glob` (1,50 MiB), `mu_legacy` (8,00 MiB), `pq_codebooks` (0,50 MiB) y medias/sesgo (0,0078 MiB), que suman aproximadamente 10,01 MiB adicionales respecto a la memoria activa en linea. La memoria activa en linea retiene solo `(W_glob_rot, h_cells, nu_native, S_lut)`: 153,50 MiB en el indice de 10M y 33,50 MiB en NQ-1M, medidos en MiB binarios (2^20 B).

La calibracion se realiza por sesion: el `MANIFEST.json` recoge `fit_stats` con tiempos de exportacion en lote de sesion caliente (por ejemplo, 0,52 s y 0,62 s en NQ-1M) frente a la primera llamada en sesion fria (1,70 s y 0,49 s en la Tabla 6, que incluye la inicializacion de LAPACK/OpenMP y del workspace CUDA). El diseno es asimetrico: la consulta se transporta al espacio del indice antiguo en lugar de reindexar los vectores. Los operadores cubren cambios de dimension (384-D a 768-D o 1024-D) y cambios de modelo con la misma dimension (CLIP-L/14 768-D a DINOv2-B/14 768-D).

## Capacidades

- Transporte de consultas entre espacios de embeddings de modelos distintos sin reindexar el indice IVF-PQ existente.
- Compatibilidad con cambios de dimension (384-D a 768-D/1024-D) y con cambios de modelo a igual dimension.
- Recuperacion cross-modal: texto a imagen y vision cross-modal (DomainNet, MSCOCO T2I, SOP 80k).
- Busqueda aproximada de vecinos mas cercanos (ANN) sobre indices FAISS IVF-OPQ48, IVF-OPQ64 e IVF1024-OPQ48.
- Enrutamiento legacy (`mu_legacy`) para auditar la correspondencia con el indice original.
- Verificacion de integridad mediante `SHA256SUMS.txt` y `MANIFEST.json` con checksums SHA-256.
- Busqueda en CPU mediante `search_cpu()` en C++17, con parametros `topk` y `nprobe`.
- No ofrece generacion de texto, razonamiento, codigo, tool calling ni agentes: no es un LLM.

## Casos de uso

- Actualizacion de un indice RAG de produccion sin reindexar: si un indice FAISS IVF-PQ de 1.000.000 de pasajes de Wikipedia se construyo con MiniLM-L6 (384-D) y se migra a E5-Large (1024-D), el operador `nq1m_minilm_l6_384_to_e5_large_1024.safetensors` transporta las consultas al espacio antiguo y evita recalcular un millon de embeddings.
- Migracion de un indice de 10.000.000 de vectores CLIP-B/16 a SigLIP2-B/16: el operador `prod10m_clip_b16_to_siglip2_b16.safetensors` (IVF4096-OPQ64) permite seguir usando el indice existente mientras se planifica una reindexacion completa en segundo plano.
- Recuperacion cross-modal en vision: los 8 operadores de `vision_crossmodal/` cubren DomainNet (tres upgrades 512-D a 768-D y un cambio CLIP-L/14 768-D a DINOv2-B/14 768-D), SOP 80k con clases disjuntas y MSCOCO T2I zero-shot.
- Evaluacion comparativa de modelos de embeddings sobre BEIR: los 12 operadores de `beir_rag/` (FiQA, SCIDOCS, NFCorpus, SciFact, Quora-523k) permiten medir el impacto de cambiar de modelo de embeddings sin reconstruir los indices de referencia.
- Auditoria de deriva entre modelos: los tensores `mu_legacy`, `W_glob` y `pq_codebooks` permiten inspeccionar la relacion entre el espacio nuevo y el indice legacy antes de fijar un plan de migracion.
- Despliegue en memoria restringida: con 33,50 MiB de memoria activa en NQ-1M y 153,50 MiB en el indice de 10M, el operador puede convivir con el indice FAISS en el mismo proceso sin duplicar los codigos PQ (`610,35 MiB` en 10M, `45,78 MiB` en NQ-1M) ni el array de identificadores `int64` (`76,29 MiB` / `7,63 MiB`).
- Integracion en pipelines de recuperacion existentes: la API `CARATPQTransport.from_safetensors(...)` y `bind_snapshot(...)` permite acoplar el operador a un snapshot `.faiss` congelado y llamar a `search_cpu(q1_queries, topk=100, nprobe=16)`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `MANIFEST.json` recoge unicamente tiempos de exportacion en lote (`fit_stats`): 0,52 s y 0,62 s en sesion caliente sobre NQ-1M, frente a 1,70 s y 0,49 s en la primera llamada en sesion fria (Tabla 6), incluyendo la inicializacion de LAPACK/OpenMP y del workspace CUDA. No se proporcionan metricas de recall, latencia de busqueda ni throughput.

## Requisitos de hardware

- VRAM: no disponible. La busqueda en linea es en CPU (`search_cpu()` en C++17); el workspace CUDA solo se menciona en la inicializacion de la primera llamada en sesion fria.
- Memoria RAM activa del operador: 33,50 MiB en NQ-1M y 153,50 MiB en el indice de 10M, ademas del indice FAISS compartido (610,35 MiB de codigos PQ y 76,29 MiB de IDs en 10M).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria Python `carat_pq` (`CARATPQTransport`, `load_faiss_ivfpq_snapshot`) con backend C++17; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible (solo tiempos de carga/exportacion del operador).

## Comparativa con modelos similares

| Aspecto | CARAT-PQ | Reindexacion completa (baseline) | OPQ / transformacion lineal sobre PQ |
|---|---|---|---|
| Tipo | Operadores de transporte precalibrados | Recalculo de embeddings e indice | Reentrenamiento del codebook PQ |
| Reindexado necesario | No | Si | Si (reentrenamiento) |
| Cambio de dimension | Si (384-D a 768-D/1024-D) | Si | No de forma nativa |
| Cambio de modelo a igual dimension | Si (CLIP-L/14 a DINOv2-B/14) | Si | No |
| Memoria activa anadida | 33,50 MiB (NQ-1M) / 153,50 MiB (10M) | N/A (se reconstruye) | No disponible |
| Licencia | MIT | Depende del pipeline | Depende de la implementacion |
| Disponibilidad | 23 operadores en Hugging Face | N/A | Implementaciones en FAISS |

No se dispone de datos de rendimiento (recall, latencia) para comparar cuantitativamente con estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier ficha o uso que lo trate como LLM es incorrecto.
- Los operadores estan calibrados para pares concretos de modelos de embeddings e indices IVF-PQ especificos; no son universales ni extrapolables a otros modelos o configuraciones de indice.
- No se han publicado metricas de recall ni de degradacion de calidad tras el transporte; en produccion seria necesario validar el recall efectivo antes de sustituir una reindexacion completa.
- El `MANIFEST.json` y `SHA256SUMS.txt` son imprescindibles para verificar integridad; los operadores no deben desplegarse sin comprobar los checksums.
- La memoria activa reportada (33,50 MiB / 153,50 MiB) excluye los tensores de auditoria offline (`W_glob`, `mu_legacy`, `pq_codebooks`, medias/sesgo) que si se serializan en el `.safetensors` (unos 10,01 MiB adicionales).
- Los tiempos de la primera llamada en sesion fria incluyen inicializacion de LAPACK/OpenMP y workspace CUDA; no deben interpretarse como latencia de busqueda.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos de embeddings y de los datasets subyacentes (BEIR, DomainNet, MSCOCO, SOP, NQ) por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue dependera exclusivamente del modelo de embeddings original del indice.

## Enlaces

- Hugging Face: https://huggingface.co/Sanicee/CARAT-PQ
- Codigo y suite de benchmarks: https://github.com/Sharizilla/CARAT-PQ
- Software Zenodo v1.0.0: https://doi.org/10.5281/zenodo.25265412
- Preprint y pruebas suplementarias: https://doi.org/10.5281/zenodo.25265417
