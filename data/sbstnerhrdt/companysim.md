# SbstnErhrdt/CompanySim

## Resumen
CompanySim es un adaptador LoRA para el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16` desarrollado por Sebastian Erhardt. Su proposito es la recuperacion de empresas comparables (comparable-company retrieval) mediante embeddings abiertos, un problema habitual en analisis financiero y valoracion donde las taxonomias sectoriales clasicas (SIC, NAICS) resultan demasiado gruesas. El adaptador se entrena sobre seis senales de supervision publica y utiliza Matryoshka Representation Learning para permitir truncar el embedding a 512, 1.024 o 4.096 dimensiones.

El modelo resuelve la limitacion de los modelos de embeddings generalistas a la hora de capturar similitudes economicas entre companias: segun los benchmarks reportados, mejora de forma consistente a modelos de referencia como OpenAI-3-L, ETNIC-3 y el propio modelo base en tareas de peers de compensacion, comovimiento de retornos Fama-French 5, valoracion EV/Sales, opiniones de fairness en M&A, co-titularidad en formularios 13F y salidas a bolsa recientes. Es relevante ahora porque publica codigo, manifiestos de particiones y benchmarks reproducibles, algo poco frecuente en este nicho.

El adaptador es de tamano reducido (0,1 GB en el repositorio, 14,5 millones de parametros entrenables) y requiere cargar el modelo base de 8.000 millones de parametros en BF16. Soporta ingles y aleman y se distribuye bajo la licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de embeddings `nvidia/Nemotron-3-Embed-8B-BF16`; LoRA en `q/k/v/o_proj` con r=16 y alpha=32 |
| Parametros totales | 14,5 M parametros entrenables en el adaptador; el modelo base asociado es de 8B (no disponible el desglose exacto de parametros totales del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en el ejemplo de uso de la model card (longitud maxima del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (la model card exige cargar el base en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | ingles (en) y aleman (de) |
| Licencia | OpenMDW-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en BF16 |

## Arquitectura y entrenamiento
CompanySim es un adaptador LoRA de precision BF16 (r=16, alpha=32, 14,5 millones de parametros entrenables aplicados a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`) sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16` (revision `13f9e0c9178f17da61b3f311a40b7c5b4d47860f`), construido a su vez sobre `Ministral-3-8B-Instruct-2512` bajo licencia Apache-2.0. El adaptador se entrena con 82.137 grupos de consultas (query groups) procedentes de seis senales de supervision publicas, e incorpora Matryoshka Representation Learning para producir embeddings truncables a 512, 1.024 y 4.096 dimensiones sin reentrenar.

El proceso de inferencia recomendado en la model card es especifico: cargar el modelo base en BF16 (evitando FP16, que provoca deriva de coseno en Nemotron), prefijar las entradas con `"query: "` y `"passage: "`, aplicar mean pooling en FP32 sobre la `last_hidden_state` ponderada por la mascara de atencion y, por ultimo, truncar a la dimension Matryoshka deseada y normalizar en L2. No se documenta en la informacion disponible si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de embeddings de frase orientados a similitud y recuperacion (pipeline `feature-extraction` y `sentence-similarity`).
- Recuperacion de empresas comparables mediante embeddings de companias, optimizada para tareas financieras.
- Embeddings Matryoshka truncables a 512, 1.024 y 4.096 dimensiones, lo que permite elegir el compromiso entre coste de almacenamiento y calidad de recuperacion.
- Soporte bilingue ingles-aleman, incluyendo la tarea de recuperacion de peers alemanes hacia pares estadounidenses.
- Integracion mediante prefijos `query:` y `passage:`, compatible con pipelines de busqueda densa (bi-encoder).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Busqueda de comparables para valoracion: dado el texto de una compania cotizada, recuperar las N empresas mas similares economicamente mediante similitud coseno sobre embeddings de 1.024 dimensiones, superando las restricciones de una codificacion SIC unica.
- Analisis de compensacion ejecutiva: identificar grupos de peers retributivos en formularios SEC y contrastar las politicas salariales de empresas similares, tarea evaluada en el benchmark de held-out SEC compensation peers.
- Estudios de comovimiento de retornos: construir cestas de comparables para analisis factorial estilo Fama-French 5 y evaluar la correlacion de retornos a 24 y 60 meses.
- Screening de operaciones de M&A: localizar opiniones de fairness comparables (fairness opinions) en fusiones y adquisiciones, util para equipos de banca de inversion y asesoria legal.
- Analisis de co-titularidad de fondos: cruzar formularios 13F para detectar empresas que aparecen conjuntamente en las carteras de inversores institucionales, usando el embedding como senal de similitud.
- Deteccion de peers para salidas a bolsa: comparar una empresa candidata a IPO con companias ya cotizadas y con IPOs recientes de 2021-2025, util en research de renta variable.
- Clasificacion cuadrada de valores alemanes: mapear empresas del mercado DBAG e INDUS a sectores y comparables, aplicacion documentada en el benchmark de sector-mapped precision@5.
- Indexacion semantica de bases de datos financieras: generar embeddings de 512 dimensiones para almacenar millones de descripciones de empresas con un coste de almacenamiento reducido y busqueda vectorial rapida.

## Benchmarks y rendimiento

Resultados reportados en la model card con embeddings de 1.024 dimensiones, pipeline determinista unificado. Las celdas con "---" no estan disponibles en la informacion proporcionada.

| Tarea | OpenAI-3-L | Base-N | ETNIC-3 | CompanySim |
|---|---:|---:|---:|---:|
| Held-out SEC Compensation Peers (NDCG@10, N=356) | 18,6 | 21,9 | --- | **35,5** |
| Cross-SIC Compensation Peers (NDCG@10, N=335) | 10,5 | 12,1 | --- | **21,5** |
| Masked DE-to-US Peers (dedup. SEC-test, N=116) | 17,3 | 15,7 | --- | **28,3** |
| FF5 Return Comovement 24m / 60m (%, N=293) | 15,9 / 15,5 | 16,2 / 16,1 | 16,8 / 16,7 | **19,7 / 18,8** |
| Held-Out EV/Sales Valuation (R2_OOS %, N=227) | 39,7 | 42,4 | 42,7 | **53,6** |
| Text + Fundamentals EV/Sales R2_OOS / MdAPE (N=227) | 53,7 / 58,8 | --- | 54,3 / 57,8 | **58,9 / 53,5** |
| Held-Out M&A Fairness Opinions (N=120 / Aud. Non-SPAC 96) | 19,0 / 22,2 | 20,5 / 23,7 | 21,2 / 24,2 | **28,3 / 33,1** |
| Form 13F Co-Holdings Full / <=250 (N=398) | 49,6 / 23,4 | 52,4 / 25,7 | 50,7 / 25,2 | **56,7 / 30,3** |
| Verified 2021-2025 US First-Time IPOs (N=108; Masked) | 15,6 (15,5) | 17,2 (17,3) | 0 % cov. | **26,2** (25,6) |
| DBAG & INDUS Sector-Mapped P@5 (N=73) / Blinded 4-Crit. (N=77) | 66,0 / 3,20 | 61,9 / 2,78 | 0 % cov. | **75,9 / 3,49** |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- El adaptador en si ocupa aproximadamente 0,1 GB, pero la inferencia requiere cargar el modelo base `nvidia/Nemotron-3-Embed-8B-BF16` en BF16: aproximadamente 16 GB de VRAM solo para los pesos, mas el overhead de activaciones y el prefijo de entrada.
- La model card utiliza `device_map="auto"` y `trust_remote_code=True`, por lo que se admite reparto entre varias GPU.
- GPU recomendadas: A100 de 40/80 GB, H100 de 80 GB o L40S de 48 GB para despliegues de produccion con batching; placas de 24 GB (RTX 4090, RTX A5000) pueden resultar insuficientes para BF16 completo y requieren reparto, cuantizacion no documentada o descenso a precision inversa con riesgo de deriva.
- Opciones de despliegue: la model card muestra `transformers` + `peft` con `merge_and_unload()`. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI, ni la existencia de pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CompanySim (SbstnErhrdt) | Adaptador 14,5 M sobre base de 8B (Nemotron-3-Embed) | 1.024 tokens en el ejemplo de uso | Embeddings financieros de companias, Matryoshka | OpenMDW-1.1 | HF, 0 descargas |
| CompanySim-Qwen (SbstnErhrdt) | Adaptador sobre `Qwen/Qwen3-Embedding-8B` | no disponible | Companion adapter con terminos Apache-2.0 | Apache-2.0 | HF |
| nvidia/Nemotron-3-Embed-8B-BF16 | 8B | no disponible | Modelo de embeddings generalista, base de CompanySim | OpenMDW-1.1 | HF |
| OpenAI-3-L | no disponible | no disponible | Embeddings financieros de referencia en los benchmarks | propietaria | API |
| ETNIC-3 | no disponible | no disponible | Embeddings de companias con taxonomia sectorial | no disponible | no disponible |

En los benchmarks reportados, CompanySim supera al modelo base y a OpenAI-3-L y ETNIC-3 en las diez tareas evaluadas, con una cobertura del 100 % frente al 0 % de cobertura de ETNIC-3 en los conjuntos alemanes (DBAG & INDUS e IPOs de EE. UU.).

## Limitaciones y advertencias
- Requiere BF16 obligatoriamente: segun la model card, FP16 provoca deriva de coseno en Nemotron, por lo que no es seguro operar en precision media en GPUs sin soporte BF16 nativo.
- La longitud de secuencia del ejemplo de uso esta limitada a 1.024 tokens, lo que puede truncar descripciones largas de companias o documentos financieros extensos.
- Problema de dependencia de datos publicos: el entrenamiento usa seis senales de supervision publica (SEC, formularios 13F, fairness opinions, entre otras) con sesgo hacia empresas cotizadas estadounidenses principalmente; el rendimiento fuera de ese dominio no esta evaluado.
- Solo se declaran dos idiomas (en, de); no hay soporte documentado para castellano ni para otros idiomas europeos.
- Riesgo de alucinacion no aplicable a un modelo de embeddings, pero la similitud coseno puede dar resultados espuriamente altos entre companias con descripciones textuales similares pero modelos de negocio distintos.
- Restricciones de licencia: OpenMDW-1.1 incluye clausulas especificas distintas de Apache-2.0; si el despliegue necesita terminos Apache-2.0 estandar, la propia model card recomienda usar `CompanySim-Qwen`.
- El repositorio tiene 0 descargas y 0 likes, lo que indica adopcion practicamente nula y ausencia de validacion independiente fuera de los benchmarks del autor.
- No hay resultados publicos de evaluacion generalista de embeddings (MTEB y similares) ni de latencia, por lo que el rendimiento en produccion debe medirse directamente.
- El adaptador no puede funcionar de forma autonoma: depende de la version exacta del modelo base y de cargar su codigo remoto (`trust_remote_code=True`), algo que introduce riesgo de seguridad en despliegues restringidos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SbstnErhrdt/CompanySim
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Licencia del modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/blob/main/LICENSE
- Companion adapter: https://huggingface.co/SbstnErhrdt/CompanySim-Qwen
- Repositorio con codigo, manifiestos de particiones y benchmarks: https://github.com/SbstnErhrdt/companysim
