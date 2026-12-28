# tevfikk/Bilge-embedding-1B-NanoQuant-GGUF

## Resumen

Bilge-embedding-1B-NanoQuant-GGUF es una cuantizacion de 1 bit en formato GGUF del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por TUBITAK BILGEM (Turquia) y empaquetado por el usuario `tevfikk` para su uso con los motores `bitllm.c` y `gleann`. El modelo base es un encoder bidireccional de aproximadamente 1.300 millones de parametros, especializado en turco y con soporte de ingles, que produce embeddings de 2048 dimensiones mediante mean pooling (incluyendo el token BOS) y normalizacion L2. Esta variante reduce el checkpoint a 279 MiB (292,5 MB), lo que supone 8,7 veces menos que el checkpoint original de 16 bits (2,54 GB) y 17,4 veces menos que su expansion FP32 (5,08 GB).

El problema que resuelve es la inferencia de un modelo de embeddings de calidad competitiva con muy pocos recursos: la cuantizacion NanoQuant sustituye las capas lineales por matrices binarias de bajo rango (`V_bin`/`U_bin`, 120 MB) y mantiene el embedding de tokens en `q4_g128` (166 MB), con escalas y normalizadores en FP32 (3 MB). El resultado se ejecuta llama de forma dependiente ni en red, en proceso, con nucleos de CPU AVX-VNNI o ARM64 y, de forma opcional, con GPU Vulkan.

Su relevancia actual reside en la eficiencia para recuperacion de informacion en turco: el modelo conserva una similitud coseno de 0,9985 a 0,99995 respecto a la implementacion PyTorch NanoQuant, y ofrece un nDCG@10 de 85,28 en TQuAD y 92,51 en XQuAD-tr a 1024 tokens, con tiempos de evaluacion entre 3,4 y 3,8 veces menores que FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional, cuantizacion NanoQuant de 1 bit (lineales binarias de bajo rango `V_bin`/`U_bin` + embedding de tokens `q4_g128` + escalas y normalizadores FP32) |
| Parametros totales | Modelo base ~1.300 millones; metadatos del Hub para este repo: 71.866.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens; entrenamiento contrastivo a 2048; evaluacion a 1024 (la GPU Vulkan de `bitllm.c` soporta hasta 1024 con fallback automatico a CPU por encima) |
| Tipos de cuantizacion | NanoQuant 1-bit (lineales binarias) + `q4_g128` para embedding de tokens; comparado tambien con Q8_0 y FP32 en la model card |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (licencia de tipo "other", heredada del modelo base) |
| Formato de pesos | GGUF, 279 MiB (292,5 MB) de tamano total; repo de 0,3 GB |
| Dimension del embedding | 2048 (mean pooling incluyendo BOS + normalizacion L2; sin truncado Matryoshka/MRL) |
| Tokenizador | Byte-BPE nativo de Bilge, eficiente a nivel morfologico para turco |
| Pipeline | `feature-extraction` |
| Paridad vs PyTorch NanoQuant | Similitud coseno 0,9985 - 0,99995 |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional estilo BERT con aproximadamente 1.300 millones de parametros y 2048 dimensiones de embedding, sin capacidades generativas. Esta variante GGUF aplica la cuantizacion NanoQuant: las proyecciones lineales se representan mediante factores binarios de bajo rango (`V_bin`/`U_bin`, 120 MB), mientras que el embedding de tokens se cuantiza a `q4_g128` (166 MB) y las escalas y normalizadores se mantienen en FP32 (3 MB). Segun la model card, el checkpoint se ha comparado contra la implementacion PyTorch de NanoQuant y obtiene similitudes coseno entre 0,9985 y 0,99995.

Los detalles de entrenamiento del modelo base no estan documentados en la informacion proporcionada: la model card solo indica entrenamiento contrastivo con secuencias de 2048 tokens, evaluacion a 1024 y un tokenizador Byte-BPE disenado para la morfologia del turco. El rendimiento se evalua en tareas de recuperacion de pasajes (no de generacion) y en la propia model card se menciona un paper con identificador arXiv 2602.06694. No hay datos sobre composicion del dataset, numero de tokens totales ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Extraccion de features y generacion de embeddings de oraciones de 2048 dimensiones.
- Similitud entre frases y recuperacion de pasajes (retrieval) en turco e ingles.
- Busqueda asimetrica con plantilla de consulta oficial en turco, que se antepone solo a las consultas:
  - `Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin`
  - `Sorgu: <consulta>`
- Recuperacion end-to-end en RAG con indices vectoriales HNSW y busqueda hibrida HNSW + BM25 (integrado en `gleann` con ponderacion alpha=0.7).
- Inferencia en proceso sin dependencias de red mediante `bitllm.c`, con kernel int8/VNNI en CPU y soporte opcional de GPU Vulkan.
- Aplicacion automatica del prefijo de consulta en `gleann` cuando la ruta del modelo contiene `bilge-embedding`.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en corpus turcos: indexar documentos con el encoder y consultar con la plantilla oficial de query; el modelo base supera a `multilingual-e5-small` en XQuAD-tr y mantiene calidad con 292 MB de pesos, lo que facilita desplegarlo en el mismo contenedor que la aplicacion.
- RAG empresarial en turco con busqueda hibrida: combinando HNSW y BM25 en `gleann` (alpha=0.7), el modelo obtiene nDCG@10 de 0,943 en XQuAD-tr y 0,961 en XQuAD-en, util para sistemas de preguntas y respuestas sobre documentacion interna.
- Recuperacion ligera en entornos sin GPU: al ejecutarse en proceso con cpu AVX-VNNI o ARM64 y resistir 279 MiB, resulta adecuado para filtros de busqueda en portatiles, servicios edge o servidores con RAM limitada.
- Deduplicacion y agrupamiento de documentos turcos: los embeddings normalizados L2 de 2048 dimensiones permiten clusterizar articulos, correos o reclamaciones por similitud coseno sin infraestructura de inferencia dedicada.
- Recomendacion de contenido y articulos relacionados: precomputando embeddings de catalogo y calculando vecinos mas cercanos, con evaluacion de calidad contrastada frente a FP32 en TQuAD y XQuAD.
- Busqueda en historico y archivos historicos en turco (TurHistQuad): aunque es el escenario de menor rendimiento (nDCG@10 de 46,57 con 1 bit frente a 49,89 en FP32), la reduccion de tamano y latencia lo hace viable para indexado masivo de acervos.
- Clasificacion de textos por similitud con prototipos: tareas de moderacion o enrutamiento de tickets comparando embebidos contra banco de ejemplos, usando el modelo como extractor de features puro.
- Evaluacion de recetas de cuantizacion: el paquete sirve de banco de pruebas para medir el impacto de la cuantizacion de 1 bit (paridad coseno 0,9985-0,99995 respecto a PyTorch NanoQuant).

## Benchmarks y rendimiento

Resultados de recuperacion con recuperacion exacta por similitud coseno a `max_len=1024`, comparando FP32 (5.077 MB) y NanoQuant 1-bit (292,5 MB):

| Dataset (consultas) | Precision | nDCG@10 | Hit@1 | Hit@10 | Hit@100 | MRR@10 | Tiempo de evaluacion |
|---|---|---:|---:|---:|---:|---:|---:|
| TQuAD (892 tr) | FP32 | 86,02 | 74,66 | 97,20 | 100,00 | 82,43 | 18,7 s |
| TQuAD (892 tr) | NanoQuant 1-bit | 85,28 | 71,97 | 97,76 | 100,00 | 81,21 | 5,2 s (3,6x) |
| XQuAD-tr (1.190 tr) | FP32 | 94,76 | 89,41 | 99,16 | 100,00 | 93,30 | 21,1 s |
| XQuAD-tr (1.190 tr) | NanoQuant 1-bit | 92,51 | 85,29 | 98,40 | 99,92 | 90,55 | 5,6 s (3,8x) |
| XQuAD-en (1.190 en) | FP32 | 97,08 | 93,70 | 99,58 | 100,00 | 96,23 | 22,6 s |
| XQuAD-en (1.190 en) | NanoQuant 1-bit | 93,97 | 88,32 | 98,57 | 99,92 | 92,44 | 5,9 s (3,8x) |
| TurHistQuad (1.024 tr) | FP32 | 49,89 | 50,88 | 86,43 | 97,66 | 62,50 | 25,0 s |
| TurHistQuad (1.024 tr) | NanoQuant 1-bit | 46,57 | 47,36 | 85,55 | 97,36 | 60,49 | 7,3 s (3,4x) |

Notas de la model card: TurHistQuad tiene dos pasajes relevantes por consulta, por lo que su recall es inferior al Hit@k (es 24,0 / 53,8 / 81,3 en Recall@1 / @10 / @100 para NanoQuant 1-bit y 25,3 / 58,6 / 86,5 para Q8_0). Una revalidacion del 27 de diciembre de 2026 con una implementacion independiente de PyTorch da nDCG@10 de 85,08 / 92,49 / 93,94 / 46,77 para NanoQuant 1-bit (TQuAD, XQuAD-tr, XQuAD-en, TurHistQuad) y 86,11 / 94,72 / 97,11 / 50,03 para Q8_0. TQuAD se embebio como titulo + espacio + texto; sin los titulos el modelo de 1 bit obtiene 78,5 de nDCG@10.

Recuperacion RAG end-to-end en `gleann` (HNSW vectorial e hibrida HNSW + BM25, alpha=0,7):

| Modelo | Tamano / dimension / contexto | XQuAD-tr (vec / hib nDCG@10) | XQuAD-en (vec / hib nDCG@10) | TurHistQuad (vec / hib nDCG@10) | TurHistQuad R@100 |
|---|---|---:|---:|---:|---:|
| `Bilge-embedding-1B` Q8_0 | 1,26 GiB / 2048d / 2k | 0,949 / 0,951 | 0,970 / 0,977 | 0,505 / 0,507 | 0,883 |
| Bilge-embedding-1B NanoQuant 1-bit | 279 MiB / 2048d / 2k | 0,924 / 0,943 | 0,939 / 0,961 | 0,469 / 0,488 | 0,822 |
| `multilingual-e5-small` Q8_0 (por defecto en `gleann`) | 126 MiB / 384d / 512 | 0,944 / 0,949 | 0,973 / 0,976 | 0,500 / 0,513 | 0,691 |
| `bge-m3` Q8_0 | 605 MiB (datos de contexto y dimension parciales en la informacion disponible) | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- Peso del modelo: 279 MiB (292,5 MB) en disco, ejecutable en CPU sin GPU dedicada.
- CPU: requiere AVX-VNNI (x86) o ARM64 para el kernel int8; el rendimiento de los benchmarks (5,2 a 7,3 s por 892 a 1.190 consultas a 1024 tokens) se ha medido en ese entorno.
- GPU: soporte opcional via Vulkan en `bitllm.c`; con GPU Vulkan solo admite secuencias de hasta 1024 tokens, con fallback automatico a CPU por encima de ese limite.
- Cabe holgadamente en GPU de consumo, pero no hay datos publicados de VRAM minima ni de latencia por consulta individual; los tiempos de la model card son de evaluacion completa de conjuntos.
- Opciones de despliegue: `bitllm.c` (en proceso) y `gleann` (indice HNSW y busqueda hibrida); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Escalado comparado: frente a FP32 (5,08 GB) ocupa 17,4 veces menos; frente a Q8_0 (1,26 GiB) ocupa 4,6 veces menos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Dimension | Contexto | XQuAD-tr nDCG@10 (vec) | XQuAD-en nDCG@10 (vec) | TurHistQuad nDCG@10 (vec) | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| Bilge-embedding-1B NanoQuant 1-bit (este) | ~1.300 M / 279 MiB | 2048 | 2k (hasta 8k en el base) | 0,924 | 0,939 | 0,469 | `bilge-community-1.0` | GGUF en Hugging Face |
| Bilge-embedding-1B Q8_0 (`UlkuTuncerKucuktas`) | ~1.300 M / 1,26 GiB | 2048 | 2k | 0,949 | 0,970 | 0,505 | `bilge-community-1.0` | GGUF en Hugging Face |
| `multilingual-e5-small` Q8_0 | No disponible / 126 MiB | 384 | 512 | 0,944 | 0,973 | 0,500 | No disponible en la informacion | GGUF integrado en `gleann` |
| `bge-m3` Q8_0 | No disponible / 605 MiB | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion | GGUF |

La comparativa se limita a los modelos incluidos en el arnes de evaluacion de la model card (tambien se mencionan `embeddinggemma-2`, `embeddinggemma-300m` y `qwen3-embedding:0.6b` sin resultados detallados en la informacion proporcionada). El modelo destacado pierde entre 2 y 3,6 puntos de nDCG@10 frente a su version Q8_0, pero es 4,6 veces mas pequeno; frente a `multilingual-e5-small` pierde 2 puntos en XQuAD-tr y gana 0,9 puntos de nDCG@10 vectorial en XQuAD-en, con un Recall@100 mucho mayor en TurHistQuad (0,822 frente a 0,691) a cambio de un contexto util mayor (≤1024 frente a 512) y embeddings cinco veces mas grandes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar centrado en turco, su comportamiento en otros idiomas distintos de tr y en no esta evaluado.
- Alucinacion: el modelo no genera texto, por lo que no aplica alucinacion generativa; el riesgo se traslada a la recuperacion (pasajes irrelevantes devueltos como contexto en un pipeline RAG).
- Degradacion por cuantizacion: la perdida de nDCG@10 frente a FP32 es de 0,74 puntos en TQuAD, 2,25 en XQuAD-tr, 3,11 en XQuAD-en y 3,32 en TurHistQuad; frente a Q8_0 la perdida es de 0,9 a 3,6 puntos en las evaluaciones en `gleann`.
- Contexto efectivo: la evaluacion se hace a 1024 tokens aunque el entrenamiento contrastivo es a 2048 y el maximo declarado es 8192; con GPU Vulkan no se pueden superar 1024 tokens, ya que pasa a CPU.
- La calidad depende de la plantilla de consulta oficial en turco; la application automatica del prefijo solo ocurre en `gleann` cuando la ruta del modelo contiene `bilge-embedding`, y usarla con otras herramientas exige anteponerla manualmente y no aplicarla a los pasajes.
- Los detalles de rendimiento y opciones de despliegue del repositorio no suponen una comparativa completa: los resultados de otros modelos se limitan a las pruebas de `gleann` y a los formatos censados.
- Licencia `bilge-community-1.0`: no es una licencia permisiva estandar; hay que revisar los terminos de uso comercial en el enlace de licencia del modelo base antes de integrarlo, porque no se detallan en la informacion proporcionada.
- El tokenizador Byte-BPE nativo no es compatible con tokenizadores habituales de los frameworks de embeddings; la cuantizacion requiere los motores especificos (`bitllm.c` o `gleann`) para aprovechar el kernel binario.
- Numero de parametros del repo (71.866.368 en metadatos del Hub) inconsistente con el tamano del modelo base (~1.300 millones): hay que usar este ultimo como referencia real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tevfikk/Bilge-embedding-1B-NanoQuant-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia del modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/blob/main/LICENSE
- Motor `bitllm.c`: https://github.com/tevfik/bitllm.c
- Motor `gleann`: https://github.com/tevfik/gleann
- Variante Q8_0: https://huggingface.co/UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF
- Dataset TQuAD: https://huggingface.co/datasets/trmteb/tquad
- Dataset TurHistQuad: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
- Referencia paper (arXiv:2602.06694): https://arxiv.org/abs/2602.06694
