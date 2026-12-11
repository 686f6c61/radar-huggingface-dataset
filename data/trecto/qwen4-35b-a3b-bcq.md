# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización del modelo de lenguaje Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) realizada por el usuario Trecto. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado de pesos en el formato propietario BCQ (BC-250-native Quantization), un codec de pesos nativo para GPU diseñado específicamente para hardware AMD RDNA2 con memoria unificada (UMA), en concreto la tarjeta AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El modelo se ejecuta mediante el runtime PreonStar (p36), también del mismo autor.

El modelo base Qwen4-35B-A3B es un transformer híbrido con arquitectura MoE (Mixture of Experts) que combina 40 capas híbridas de GatedDeltaNet y Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos y una tabla PLE de n-gramas de 160 millones de filas. La cuantización BCQ comprime el modelo completo a 11,978 GiB de pesos residentes en GPU más una tabla PLE de 10,13 GiB mapeada en memoria del host, con un presupuesto de 2,670 bits por peso (bpw) para los expertos.

La relevancia de este lanzamiento radica en que permite ejecutar un modelo MoE de 35B parámetros en hardware de consumo con memoria unificada limitada (15,34 GiB), algo inviable con cuantizaciones convencionales como GGUF o GPTQ a esos niveles de compresión. La versión 2.0 del empaquetado introduce escalas de grupo de expertos en formato u8, recuperando 180 MiB que se reinvierten en pesos y mejorando la fidelidad (KL de 0,0619 frente a 0,0674 en la versión 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas híbridas GatedDeltaNet + Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | 64K verificado en este pack; 192K no re-verificado para este build |
| Tipos de cuantizacion | BCQ con presupuesto de 2,670 bpw para expertos; codecs pv2, pv25, pv3, nf4b; escalas de grupo u8 + super-escala de fila f16; trunk en q8r/q6r/nf4b; lm_head en q8r; embed_tokens en BF16; PLE n-gram table en q4 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (experts_00..39, trunk, head, mtp) + bcq.json + ple_ngram.bin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de GatedDeltaNet (un mecanismo de atención lineal con estado recurrente) y Qwen Sparse Attention (QSA) en un total de 40 capas. La componente MoE consta de 256 expertos enrutados, lo que permite activar solo una fracción de los parámetros totales por token (aproximadamente 3B activos de 35B totales). Además, incorpora hyper-connections de 4 flujos y una tabla PLE (Probabilistic Lookup Embedding) de n-gramas de 160 millones de filas, que actúa como memoria asociativa externa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada se centra exclusivamente en el proceso de cuantización. La innovación técnica destacable de este empaquetado es el codec BCQ, que almacena las escalas de grupo de expertos en formato u8 (un byte por grupo de 128 pesos) junto con una super-escala de fila en f16 alineada a 4 bytes, lo que evita el padding a tamaño fp16 en proyecciones con pocos grupos (como `down` con K=512 y 4 grupos). El runtime PreonStar soporta decodificación especulativa mediante una cabeza MTP (Multi-Token Prediction) opcional de 259,6 MiB.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas: el corpus de evaluación incluye dominios específicos de math con perplejidad BF16 de 1,846 y KL de 0,0665 en el runtime p36.
- Generación de código y tareas agénticas: dominio agentic_code evaluado con 10.013 tokens, KL de 0,0587 y top-1 de 92,40 %.
- Tool calling / function calling: dominio tools evaluado con 5.389 tokens, KL de 0,0306 y top-1 de 96,85 %, el mejor resultado entre los dominios evaluados.
- Conversación multi-turno: dominio chat evaluado con 17.080 tokens, KL de 0,0796 y top-1 de 90,07 %.
- Decodificación especulativa mediante cabeza MTP opcional, con incremento de throughput de aproximadamente 89-90 t/s a 143-148 t/s a 2K de contexto.
- Capacidades multilingües limitadas a inglés y chino según los tags del repositorio.
- No se dispone de información sobre soporte de visión, audio ni modo de razonamiento explícito (thinking mode) en la documentación proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en hardware AMD BC-250 con 15,34 GiB de memoria unificada: el pack BCQ ocupa 11,978 GiB de pesos en GPU, dejando margen para buffers de contexto (917 MiB para 64K) y memoria del host (mínimo 1.305 MiB de MemAvailable verificado). Es el caso de uso principal y diferencial frente a otras cuantizaciones.
- Asistentes de tool calling en producción: el dominio tools obtiene el mejor KL (0,0306) y top-1 (96,85 %), lo que lo hace adecuado para pipelines de function calling donde la precisión en la selección de herramientas es crítica.
- Generación de código en entornos con recursos limitados: el dominio agentic_code mantiene un top-1 de 92,40 % con KL de 0,0587, suficiente para tareas de autocompletado y generación de parches en flujos de CI/CD que no requieran la fidelidad completa de BF16.
- Procesamiento de documentos largos: con 64K de contexto verificado y un consumo de buffers de contexto de 917 MiB, permite resumir o extraer información de documentos extensos en una sola pasada.
- Evaluación e investigación de técnicas de cuantización extrema: el pack incluye métricas detalladas de KL, top-1 y top-5 por dominio, lo que facilita estudios comparativos sobre el impacto de la cuantización en modelos MoE.
- Chat multi-turno en inglés y chino: el dominio chat mantiene un top-1 de 90,07 % y top-5 de 99,71 %, adecuado para asistentes conversacionales en esos dos idiomas.
- Inferencia con decodificación especulativa: activando la cabeza MTP (`--mtp-draft 5 --mtp-margin 1.0`) se alcanzan 143-148 t/s a 2K de contexto, útil en escenarios interactivos donde la latencia percibida es importante.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al profesor BF16, no benchmarks estándar como MMLU o HumanEval.

Runtime p36 (decode mode, q8_0 K / q4_0 V):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,444 | 0,0306 | 96,85 % | 99,96 % |
| agentic_code | 10.013 | 2,382 | 2,427 | 0,0587 | 92,40 % | 99,60 % |
| math | 14.916 | 1,846 | 1,840 | 0,0665 | 94,76 % | 99,83 % |
| chat | 17.080 | 3,048 | 3,080 | 0,0796 | 90,07 % | 99,71 % |
| Todos los tokens de asistente | 47.398 | 2,268 | 2,285 | 0,0655 | 92,81 % | 99,75 % |

Evaluador torch (mismo corpus, sin cuantización KV del runtime):

| Dominio | tools | agentic_code | math | chat | Todos | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| KL torch | 0,0292 | 0,0509 | 0,0634 | 0,0774 | 0,0619 | 92,99 % | 99,75 % |

Velocidad en AMD BC-250 (15,34 GiB UMA, p36-bench, 2026-12-10):

| Configuración | 2K contexto | 8K contexto |
|---|---:|---:|
| MTP off, decode | 89,6–90,6 t/s | 88,5–89,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | ~143–148 t/s | ~111–115 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,978 GiB de pesos residentes en GPU más buffers de contexto (917 MiB para 64K con q8_0 K / q4_0 V). Memoria del host adicional: 10,13 GiB para la tabla PLE n-gram (mmap) y 259,6 MiB para la cabeza MTP opcional. Total de descarga: aproximadamente 24 GB.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El formato BCQ está diseñado específicamente para hardware AMD RDNA2 con Vulkan UMA.
- No se dispone de información sobre compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con otras GPUs AMD de escritorio.
- Opciones de despliegue: exclusivamente el runtime PreonStar (p36), build con soporte de escalas u8 (commit `68b1aca` o posterior). Builds anteriores rechazan el pack v2.0 con el error `p36: BCQ: unknown expert codec ... gu=260`; para esos casos existe la revisión v1.0 con layout `short-v3`.
- Latencia y throughput: 89,6–90,6 t/s a 2K y 88,5–89,3 t/s a 8K con MTP desactivado; 143–148 t/s a 2K y 111–115 t/s a 8K con MTP activado. La variabilidad entre ejecuciones es de ±1–2 % con MTP off y mayor con MTP on, ya que QSA por encima de 2K no es determinista entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ (este) | 35B totales, ~3B activos | 64K verificado | BCQ 2,670 bpw | Apache 2.0 | AMD BC-250 (15,34 GiB UMA) |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en la información | BF16 | Apache 2.0 | GPUs de datacenter |
| Qwen4-35B-A3B-BCQ v1.0 | 35B totales, ~3B activos | no disponible en la información | BCQ `short-v3` con escalas fp16 | Apache 2.0 | AMD BC-250, builds PreonStar anteriores a `68b1aca` |

No se dispone de información sobre otras cuantizaciones (GGUF, GPTQ, AWQ) del mismo modelo base ni de modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- El pack requiere un runtime específico (PreonStar p36, commit `68b1aca` o posterior) y hardware específico (AMD BC-250 con Vulkan UMA). No es un formato portable a otras herramientas de inferencia como llama.cpp, vLLM u Ollama.
- La cuantización introduce pérdida de fidelidad respecto a BF16: KL de 0,0619 en el evaluador torch y 0,0655 en el runtime p36 sobre tokens de asistente. El dominio chat es el más afectado (KL 0,0796 en runtime), mientras que tools es el más robusto (KL 0,0306).
- El runtime añade ruido propio por la cuantización KV (q8_0 K / q4_0 V), lo que eleva el KL absoluto frente al evaluador torch (0,0655 frente a 0,0619).
- La decodificación especulativa con MTP no es determinista entre ejecuciones por encima de 2K de contexto, ya que QSA no es run-deterministic y eso afecta a la aceptación especulativa. Los números con MTP on deben tratarse como indicativos.
- El contexto de 192K no fue re-verificado para este build; solo 64K está confirmado.
- Idiomas limitados a inglés y chino según los tags del repositorio; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre tasas de alucinación medidas.
- La licencia Apache 2.0 permite uso comercial, pero el formato BCQ y el runtime PreonStar son desarrollos del autor del empaquetado; conviene verificar las condiciones del runtime por separado.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
