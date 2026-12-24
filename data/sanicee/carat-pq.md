# Sanicee/CARAT-PQ

## Resumen

CARAT-PQ (Codebook-Adjoint Regularized Asymmetric Transport for Zero-Reindex Cross-Model Upgrades in Product-Quantized Vector Databases) es un conjunto de 23 operadores de transporte precalibrados, junto con índices FAISS congelados y paquetes de consultas de evaluación, publicado por el usuario Sanicee en Hugging Face. No se trata de un modelo de lenguaje: es un artefacto de infraestructura para bases de datos vectoriales que permite migrar entre modelos de embeddings sin reconstruir el índice, aplicando una transformación aprendida sobre los códigos de product quantization (PQ) existentes.

El repositorio incluye operadores en formato `.safetensors` (427,80 MiB) para tres escenarios: BEIR/RAG (12 operadores sobre FiQA, SCIDOCS, NFCorpus, SciFact y Quora-523k), visión multimodal (8 operadores sobre DomainNet, SOP 80k y MSCOCO T2I) y escala millonaria (3 operadores sobre NQ-1M con 1.000.000 de pasajes de Wikipedia y Prod-10M con 10.000.000 de vectores). Además se distribuyen 12 índices `.faiss` congelados (814,30 MiB) y 24 paquetes de consultas CSR en `.npz` sin pickle (160,59 MiB) para reproducir las tablas del artículo con un desvío de 0,00 puntos porcentuales.

La relevancia del proyecto radica en que aborda un problema operativo caro en producción: cuando se actualiza el modelo de embeddings, los índices ANN (approximate nearest neighbor) basados en cuantización suelen quedar obsoletos y requieren reindexar millones de documentos. CARAT-PQ propone operadores de transporte asimétricos y regularizados que preservan la estructura del codebook y la isometría de la variedad, con soporte declarado de búsqueda CPU en C++17 y CUDA, y una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo neuronal; operadores de transporte asimetrico sobre codigos product quantization (PQ/IVF-OPQ) |
| Parametros totales | no disponible (no es un modelo de parametros; 23 operadores .safetensors de 427,80 MiB en total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el artefacto opera sobre vectores, no sobre secuencias de texto) |
| Tipos de cuantizacion | Product quantization (PQ) con indices IVF-OPQ48 (NQ-1M, Quora-523k, FiQA, NFCorpus, SciFact), IVF-OPQ64 (MSCOCO T2I, Prod-10M) e IVF1024 (NQ-1M); tablas S_lut en FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` para los 23 operadores; `.faiss` para los 12 indices congelados; `.npz` sin pickle (`allow_pickle=False`) para las 24 suites de consultas |

## Arquitectura y entrenamiento

CARAT-PQ no es un transformer ni un SSM: es una familia de operadores de transporte aplicados al dominio de códigos PQ. El procedimiento descrito en la model card se organiza en torno a un operador de rotación global (`W_glob_rot`), celdas de hash o centroides (`h_cells`), parámetros nativos (`nu_native`) y una tabla de normas estáticas en FP16 (`S_lut`). En inferencia, el núcleo `search_cpu()` en C++17 mantiene en memoria únicamente esos cuatro componentes (153,50 MiB a escala 10M y 33,50 MiB en NQ-1M), de modo que la huella online es sensiblemente menor que el archivo `.safetensors` completo.

El archivo serializa además tensores de auditoría que no se usan online: `W_glob` (1,50 MiB), `mu_legacy` (8,00 MiB), `pq_codebooks` (0,50 MiB) y medias/bias (0,0078 MiB), lo que suma +10,01 MiB respecto al consumo activo. Los códigos PQ en `uint8` pesan 610,35 MiB a escala 10M y 45,78 MiB en NQ-1M; FAISS y CARAT-PQ comparten el mismo array `int64` de document-ID de `N x 8 B` (76,29 MiB y 7,63 MiB respectivamente). Las métricas de ajuste en `MANIFEST.json` reportan tiempos de exportación por lotes en sesión caliente de 0,52 s y 0,62 s en NQ-1M, frente a 1,70 s y 0,49 s en la primera llamada en frío (con inicialización de LAPACK, OpenMP y workspace CUDA). No se detalla en la información disponible el volumen exacto de datos de calibración ni si hubo etapas de RLHF o DPO, por lo que se considera no disponible.

## Capacidades

- Transporte de operadores entre modelos de embeddings de distinta dimensión: se documentan transiciones `384-D -> 768-D / 1024-D`, `512-D -> 768-D` y misma dimensión `384-D -> 384-D` o `768-D -> 768-D` (CLIP-L/14 a DINOv2-B/14).
- Búsqueda aproximada de vecinos más cercanos sobre índices FAISS congelados mediante `carat-pq search`, incluyendo carga directa desde `hf://`.
- Evaluación reproducible de suites: `carat-pq hub-eval` reproduce las tablas 2, 3, 4 y 6 del artículo con desvío reportado de 0,00 puntos porcentuales.
- Verificación criptográfica de integridad: `hub-list` y `hub-inspect` comprueban SHA-256 y los invariantes de la variedad.
- Benchmarking de kernels C++17 y CUDA con `--bench-kernel` sobre códigos sintéticos (`bind_synthetic_codes(n_docs=65536, seed=42)`) sin necesidad de descargar datasets.
- Recuperación cross-modal: operadores sobre DomainNet, SOP 80k (clases disjuntas) y MSCOCO T2I con índice IVF-OPQ64.
- Escala millonaria: operador sobre Prod-10M con índice IVF4096-OPQ64 y NQ-1M con IVF1024-OPQ48.
- No dispone de generación de texto, código, matemáticas, tool calling, agentes ni razonamiento multietapa: no es un modelo de lenguaje.

## Casos de uso

- Migración de índices RAG en producción: sobre un índice FAISS congelado con MiniLM-L6 de 384 dimensiones, aplicar el operador `nq1m_minilm_l6_384_to_e5_large_1024` permite pasar a E5-large de 1024 dimensiones sin reindexar los 1.000.000 de pasajes de Wikipedia, evitando reconstruir códigos PQ y el ID array de 7,63 MiB.
- Actualización de modelos de visión en búsqueda multimodal: los operadores `512-D -> 768-D` sobre DomainNet permiten reemplazar el encoder de imagen sin recomputar los embeddings almacenados de todo el catálogo.
- Evaluación reproducible de pipelines de retrieval: `carat-pq hub-eval` sobre `beir_scifact_minilm_l6_384_to_e5_large_1024` reproduce las métricas del artículo desde CPU o GPU sin descargar los más de 40 GiB de corpus originales.
- Compatibilidad hacia atrás en bases de datos vectoriales: los operadores permiten convivencia de consultas ejecutadas con el codificador antiguo y el nuevo, manteniendo el índice único y reduciendo coste de doble almacenamiento.
- Recuperación zero-shot texto-imagen: el operador de MSCOCO T2I sobre índice IVF-OPQ64 (proyección a 1024 dimensiones) se orienta a búsqueda cross-modal en catálogos sin reentrenamiento.
- Auditoría de calidad de cuantización: `hub-inspect --bench-kernel` y `MANIFEST.json` permiten medir latencia y verificar invariantes manifiesto antes de desplegar un operador en un índice congelado.
- Prototipado offline sin datasets: `bind_synthetic_codes(n_docs=65536, seed=42)` permite perfilar el kernel sobre códigos sintéticos antes de disponer del índice real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia las tablas 2, 3, 4 y 6 del preprint y afirma una reproducción con desvío de 0,00 puntos porcentuales mediante `carat-pq hub-eval`, pero los valores numéricos concretos no figuran en la información proporcionada. Tampoco se publican métricas de latencia, recall@k o throughput más allá de los tiempos de exportación (`fit_stats`) citados en la sección de arquitectura.

## Requisitos de hardware

- Huella online reducida: 153,50 MiB de estado activo en el operador de 10M y 33,50 MiB en NQ-1M (componentes `W_glob_rot`, `h_cells`, `nu_native` y `S_lut`).
- Almacenamiento total del repo: 1,5 GB; de ellos, 427,80 MiB corresponden a los 23 operadores, 814,30 MiB a los 12 índices FAISS y 160,59 MiB a las 24 suites `.npz`.
- Memoria adicional en el índice: los códigos PQ en `uint8` ocupan 610,35 MiB a 10M y 45,78 MiB en NQ-1M; el array de IDs `int64` supone 76,29 MiB y 7,63 MiB respectivamente.
- GPU recomendadas: no disponible; el proyecto declara kernels CPU en C++17 y CUDA, pero no enumera modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; por la huella activa (33,50–153,50 MiB) y el tamaño de los índices, el despliegue en GPU de consumo es plausible, pero no está documentado.
- Opciones de despliegue: CLI `carat-pq` (`hub-list`, `hub-inspect`, `hub-eval`, `search`) y SDK de Python (`CARATPQTransport`, `evaluate_hub_suite`, `list_hub_operators`, `list_hub_eval_suites`), con soporte de carga desde `hf://`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de búsqueda; solo los tiempos de exportación citados (`fit_stats`) y la nota de que la primera llamada en frío incluye inicialización de LAPACK/OpenMP y CUDA workspace.

## Comparativa con modelos similares

No disponible. El artefacto no compite con modelos de lenguaje y no se han encontrado en la información proporcionada referencias comparativas frente a otras técnicas de adaptación de índices (por ejemplo, reentrenamiento de cuantizadores o ajuste de transformaciones lineales).

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la captura, y su creación es reciente (2026-12-14, actualizado el 2026-12-16): no hay validación externa documentada.
- No es un modelo de propósito general: no genera texto ni razona; su uso requiere un pipeline propio con FAISS o equivalente y el SDK `carat-pq`.
- Los avales de reproducibilidad (desvío de 0,00 puntos porcentuales) provienen del propio autor y del preprint alojado en Zenodo; no consta replicación independiente.
- Los operadores están calibrados sobre modelos concretos (MiniLM-L6 384, E5-large 1024, BGE-large 1024, CLIP-B/16, SigLIP2-B/16, CLIP-L/14 a DINOv2-B/14): fuera de esos pares no hay garantía de que el transporte generalice.
- No se documentan sesgos, cobertura idiomática ni comportamiento fuera de los dominios de calibración (BEIR, DomainNet, SOP, MSCOCO, NQ-1M, Prod-10M).
- La licencia MIT es permisiva y sin restricciones comerciales declaradas, pero la información disponible no incluye términos adicionales sobre datasets subyacentes.
- Depende de compilación nativa (C++17, LAPACK, OpenMP) y de un workspace CUDA para aprovechar el kernel; la disponibilidad de binarios precompilados y su matriz de soporte de sistemas no está documentada.
- Los tiempos de exportación y benchmarks de kernel varían entre sesión fría y caliente (1,70 s vs. 0,52 s en NQ-1M y 0,49 s vs. 0,62 s), lo que puede alterar estimaciones de latencia en despliegues sin precalentamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Sanicee/CARAT-PQ
- Repositorio de código y benchmark: https://github.com/Sharizilla/CARAT-PQ
- Zenodo Software v1.0.2: https://doi.org/10.5281/zenodo.25273229
- Zenodo Concept DOI: https://doi.org/10.5281/zenodo.25265411
- Preprint y pruebas suplementarias: https://doi.org/10.5281/zenodo.25265417
