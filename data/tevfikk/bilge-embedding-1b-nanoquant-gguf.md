# tevfikk/Bilge-embedding-1B-NanoQuant-GGUF

## Resumen

Bilge-embedding-1B-NanoQuant-GGUF es una cuantizacion de 1 bit del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y empaquetado en formato GGUF por el usuario tevfikk. El modelo base es un encoder bidireccional de ~1.300 millones de parametros con dimensión de embedding de 2048 y enfoque principal en turco, aunque tambien soporta ingles. Esta version NanoQuant reduce el peso de 5,08 GB en FP32 a 292,5 MB (279 MiB), una reduccion de 17,4 veces, mediante lineales binarios de bajo rango (1 bit) combinados con embeddings de tokens en q4_g128 y escalas/normas en FP32.

La relevancia de esta ficha radica en que permite ejecutar un encoder de 1.300 millones de parametros en CPU sin dependencias externas (via bitllm.c) o con aceleracion Vulkan opcional, manteniendo una paridad de similitud coseno de 0,9985-0,99995 frente a la version PyTorch NanoQuant. Segun los datos del autor, conserva el 99,2% del nDCG@10 hibrido en XQuAD-tr respecto a la version Q8_0 (4,6 veces mas grande) y supera a modelos multilingues populares en recuperacion de turco dificil (TurHistQuad). Es una opcion interesante para RAG y busqueda semantica en entornos con recursos limitados o despliegues en el borde, especialmente para turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (base: Bilge-embedding-1B) |
| Parametros totales | ~1.300 millones (metadatos del Hub: 71.866.368 parametros de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (entrenamiento contrastivo a 2048; evaluado a 1024; Vulkan GPU limitado a 1024 con fallback a CPU) |
| Tipos de cuantizacion | NanoQuant 1-bit (lineales binarios de bajo rango V_bin/U_bin) + q4_g128 para embeddings de tokens + FP32 para escalas y normas |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF |
| Dimension de embedding | 2048 (mean pooling incluyendo BOS + normalizacion L2; sin truncamiento Matryoshka/MRL) |
| Tokenizador | Byte-BPE nativo de Bilge (eficiente morfologicamente para turco) |
| Tamano del archivo | 279 MiB (292,5 MB) |
| Paridad vs PyTorch NanoQuant | Similitud coseno 0,9985-0,99995 |

## Arquitectura y entrenamiento

El modelo base BILGEM-AI/Bilge-embedding-1B es un encoder transformer bidireccional de ~1.300 millones de parametros con dimension de embedding de 2048, disenado especificamente para turco con soporte de ingles. Utiliza un tokenizador byte-BPE nativo optimizado para la morfologia aglutinante del turco. El entrenamiento contrastivo se realizo con secuencias de hasta 2048 tokens, aunque el modelo soporta hasta 8192 tokens en inferencia.

La cuantizacion NanoQuant aplicada por tevfikk sustituye las capas lineales por representaciones binarias de bajo rango (matrices V_bin y U_bin de 1 bit, ~120 MB) y mantiene los embeddings de tokens en q4_g128 (166 MB) junto con escalas y normas en FP32 (3 MB). Esta combinacion reduce el peso total a 279 MiB. El autor reporta que la implementacion en bitllm.c (kernel int8/VNNI) mantiene una similitud coseno de 0,9985-0,99995 respecto a la version PyTorch NanoQuant. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de embeddings de 2048 dimensiones para similitud semantica y recuperacion de informacion.
- Recuperacion asimetrica (RAG/busqueda) mediante prefijo de instruccion en turco aplicado solo a las consultas.
- Soporte de similitud de frases (sentence-similarity) y extraccion de caracteristicas (feature-extraction).
- Capacidades multilingues limitadas a turco e ingles.
- Inferencia en proceso sin dependencias via bitllm.c (CPU AVX-VNNI / ARM64) o con GPU Vulkan opcional.
- Integracion con gleann para pipelines RAG con HNSW y busqueda hibrida HNSW + BM25.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en turco en entornos con recursos limitados: el modelo cabe en 279 MiB y puede ejecutarse en CPU, lo que permite desplegar recuperacion semantica en dispositivos de borde o servidores sin GPU, manteniendo un nDCG@10 de 0,924 en XQuAD-tr.
- RAG para documentacion turca: con contexto de hasta 2048-8192 tokens y el prefijo de instruccion oficial, se puede usar para recuperar pasajes relevantes en sistemas de preguntas y respuestas sobre corpus turcos (TQuAD, XQuAD-tr).
- Recuperacion de documentos historicos en turco: el modelo obtiene un R@100 de 0,822 en TurHistQuad, superior a multilingual-e5-small (0,691) y qwen3-embedding:0.6b (0,689), lo que lo hace adecuado para archivos y corpus historicos.
- Sistemas de recomendacion basados en similitud de texto: los embeddings de 2048 dimensiones permiten calcular similitud coseno entre items y usuarios en turco o ingles sin necesidad de GPU.
- Clasificacion y agrupamiento de textos: los embeddings pueden alimentar clasificadores o algoritmos de clustering para documentos turcos, aprovechando la eficiencia morfologica del tokenizador byte-BPE.
- Despliegue en aplicaciones de escritorio o moviles: la inferencia en proceso con bitllm.c (sin dependencias) y el tamano reducido permiten integrar busqueda semantica en aplicaciones locales con CPU ARM64 o x86.
- Filtrado y deduplicacion de corpus: la similitud coseno entre embeddings permite detectar duplicados o near-duplicates en grandes colecciones de texto turco con un coste computacional bajo.

## Benchmarks y rendimiento

### Recuperacion vectorial exacta por similitud coseno: FP32 vs NanoQuant 1-bit (max_len=1024)

| Dataset (Consultas) | Precision | nDCG@10 | R@1 | R@10 | R@100 | MRR@10 | Tiempo de evaluacion |
|---|---|---:|---:|---:|---:|---:|---:|
| TQuAD (892 TR) | FP32 (5,08 GB) | 86,02 | 74,66 | 97,20 | 100,00 | 82,43 | 18,7 s |
| TQuAD (892 TR) | NanoQuant 1-bit (292 MB) | 85,28 | 71,97 | 97,76 | 100,00 | 81,21 | 5,2 s (3,6x) |
| XQuAD-tr (1.190 TR) | FP32 (5,08 GB) | 94,76 | 89,41 | 99,16 | 100,00 | 93,30 | 21,1 s |
| XQuAD-tr (1.190 TR) | NanoQuant 1-bit (292 MB) | 92,51 | 85,29 | 98,40 | 99,92 | 90,55 | 5,6 s (3,8x) |
| XQuAD-en (1.190 EN) | FP32 (5,08 GB) | 97,08 | 93,70 | 99,58 | 100,00 | 96,23 | 22,6 s |
| XQuAD-en (1.190 EN) | NanoQuant 1-bit (292 MB) | 93,97 | 88,32 | 98,57 | 99,92 | 92,44 | 5,9 s (3,8x) |
| TurHistQuad (1.024 TR) | FP32 (5,08 GB) | 49,89 | 50,88 | 86,43 | 97,66 | 62,50 | 25,0 s |
| TurHistQuad (1.024 TR) | NanoQuant 1-bit (292 MB) | 46,57 | 47,36 | 85,55 | 97,36 | 60,49 | 7,3 s (3,4x) |

### RAG end-to-end en gleann (HNSW vectorial y HNSW + BM25 hibrido, alpha=0,7)

| Modelo | Tamano / Dim / Contexto | XQuAD-tr (vec / hyb nDCG@10) | XQuAD-en (vec / hyb nDCG@10) | TurHistQuad (vec / hyb nDCG@10) | TurHistQuad R@100 |
|---|---|---:|---:|---:|---:|
| Bilge-embedding-1B (Q8_0) | 1,26 GiB / 2048d / 2k | 0,949 / 0,951 | 0,970 / 0,977 | 0,505 / 0,507 | 0,883 |
| Bilge-embedding-1B NanoQuant 1-bit | 279 MiB / 2048d / 2k | 0,924 / 0,943 | 0,939 / 0,961 | 0,469 / 0,488 | 0,822 |
| multilingual-e5-small (Q8_0) | 126 MiB / 384d / 512 | 0,944 / 0,949 | 0,973 / 0,976 | 0,500 / 0,513 | 0,691 |
| bge-m3 (Q8_0) | 605 MiB / 1024d / 8k | — / 0,957 | — / 0,977 | — / 0,500 | 0,736 |
| embeddinggemma-300m (Q8_0) | 318 MiB / 768d / 2k | 0,948 / 0,948 | 0,977 / 0,982 | 0,502 / 0,518 | 0,739 |
| embeddinggemma-2:740m (Q8_0) | 1,30 GiB / 768d / 2k | 0,947 / 0,945 | 0,967 / 0,973 | 0,439 / 0,461 | — |
| qwen3-embedding:0.6b (Q8_0) | 609 MiB / 1024d / 32k | 0,903 / 0,928 | 0,969 / 0,975 | 0,416 / 0,441 | 0,689 |

## Requisitos de hardware

- VRAM estimada para inferencia: 279 MiB (292,5 MB) para los pesos en formato NanoQuant 1-bit; el consumo adicional depende de la longitud de secuencia y del batch.
- GPU recomendadas: no se especifican modelos concretos; se menciona soporte opcional de Vulkan GPU (limitado a secuencias de hasta 1024 tokens, con fallback automatico a CPU por encima).
- Cabe en GPU consumer: si, dado el tamano reducido (279 MiB), es viable en cualquier GPU consumer con soporte Vulkan, aunque el diseno principal es para CPU.
- Opciones de despliegue: bitllm.c (inferencia en proceso sin dependencias, CPU AVX-VNNI / ARM64), gleann (RAG con HNSW y busqueda hibrida), Vulkan GPU opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en la evaluacion con max_len=1024, los tiempos de pared son de 5,2 s (TQuAD), 5,6 s (XQuAD-tr), 5,9 s (XQuAD-en) y 7,3 s (TurHistQuad), entre 3,4 y 3,8 veces mas rapidos que FP32. No se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Contexto | Dimension | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Bilge-embedding-1B NanoQuant 1-bit (este) | ~1,3B / 279 MiB | Hasta 8192 (evaluado a 1024) | 2048 | bilge-community-1.0 | XQuAD-tr hyb nDCG@10 0,943; TurHistQuad R@100 0,822 |
| Bilge-embedding-1B Q8_0 | ~1,3B / 1,26 GiB | 2k | 2048 | bilge-community-1.0 | XQuAD-tr hyb 0,951; TurHistQuad R@100 0,883 |
| multilingual-e5-small (Q8_0) | ~118M / 126 MiB | 512 | 384 | MIT (segun modelo original) | XQuAD-tr hyb 0,949; TurHistQuad R@100 0,691 |
| qwen3-embedding:0.6b (Q8_0) | ~0,6B / 609 MiB | 32k | 1024 | Apache 2.0 (segun modelo original) | XQuAD-tr hyb 0,928; TurHistQuad R@100 0,689 |
| embeddinggemma-300m (Q8_0) | ~300M / 318 MiB | 2k | 768 | Gemma (segun modelo original) | XQuAD-tr hyb 0,948; TurHistQuad R@100 0,739 |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos en la documentacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de embeddings (no generativo), el riesgo de alucinacion no aplica directamente; sin embargo, la calidad de la recuperacion depende de la distribucion del corpus y puede degradarse en dominios muy alejados del entrenamiento.
- Limitaciones de contexto o idioma: el modelo esta enfocado en turco e ingles; no se garantiza un rendimiento adecuado en otros idiomas. El contexto maximo es de 8192 tokens, pero el entrenamiento contrastivo se realizo a 2048 y la evaluacion a 1024; en Vulkan GPU el limite es de 1024 tokens con fallback a CPU.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia "other" que debe consultarse en el enlace del modelo base; no se especifican los terminos exactos de uso comercial en la informacion disponible.
- Caveats para produccion: la cuantizacion de 1 bit introduce una perdida de calidad medible (por ejemplo, XQuAD-tr nDCG@10 baja de 0,949 a 0,924 en modo vectorial y de 0,951 a 0,943 en hibrido); en TurHistQuad la caida es mayor (de 0,505 a 0,469 en vectorial). El modelo no soporta truncamiento Matryoshka/MRL, por lo que la dimension de embedding es fija en 2048. La implementacion depende de bitllm.c y gleann, proyectos del mismo autor, lo que puede limitar la portabilidad. No se han publicado datos sobre latencia en GPU Vulkan ni sobre throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tevfikk/Bilge-embedding-1B-NanoQuant-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/blob/main/LICENSE
- Repositorio bitllm.c: https://github.com/tevfik/bitllm.c
- Repositorio gleann: https://github.com/tevfik/gleann
- Version Q8_0 alternativa: https://huggingface.co/UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF
- Paper NanoQuant (arXiv): https://arxiv.org/abs/2602.06694
