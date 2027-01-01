# SbstnErhrdt/CompanySim-Qwen

## Resumen

CompanySim-Qwen es un adaptador LoRA publicado bajo licencia Apache 2.0 que adapta el modelo de embeddings Qwen/Qwen3-Embedding-8B para la tarea de recuperacion de empresas comparables (comparable-company retrieval). Lo desarrolla Sebastian Erhardt y acompana al articulo "CompanySim: Beyond Industry Taxonomies with Open Embeddings for Comparable-Company Retrieval" (arXiv:2612.46667, diciembre de 2026).

El modelo resuelve un problema concreto del ambito financiero: identificar empresas comparables sin depender exclusivamente de taxonomias industriales cerradas como SIC o NACE. Para ello transforma descripciones de negocio en vectores densos de hasta 4.096 dimensiones, con soporte de truncado Matryoshka a 512 y 1.024 dimensiones, y con prefijos de instruccion asimetricos para consultas.

Es relevante porque ofrece una alternativa abierta y permisiva (Apache 2.0) a modelos propietarios de embeddings en tareas de valoracion, analisis de fusiones y adquisiciones, y comparacion de margenes operativos, con mejoras sustanciales frente al modelo base en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-8B) con adaptador LoRA sobre q/k/v/o_proj |
| Parametros totales | 8B (modelo base Qwen/Qwen3-Embedding-8B) |
| Parametros activos | No aplica (no es MoE); 15,3M parametros entrenables en el adaptador LoRA |
| Longitud de contexto | 1.024 tokens en el ejemplo de uso (max_length); no se especifica la longitud maxima del base en la informacion disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-8B y aplica un adaptador LoRA en precision BF16 con rango r=16, alpha=32 y 15,3M parametros entrenables concentrados en las proyecciones q/k/v/o. El adaptador se publica como modulo PEFT y el ejemplo de la model card indica hacer merge_and_unload antes de la inferencia.

El entrenamiento utiliza 82.137 grupos de consultas de entrenamiento procedentes de seis senales de supervision publicas, e incorpora Matryoshka Representation Learning para permitir dimensiones de salida de 512, 1.024 y 4.096. El pipeline de inferencia recomendado emplea padding a la izquierda, prefijo de instruccion asimetrico para consultas, pooling del ultimo token en FP32 antes del truncado Matryoshka y normalizacion L2.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y feature extraction (pipeline sentence-similarity / feature-extraction).
- Recuperacion de empresas comparables a partir de descripciones de negocio.
- Soporte de Matryoshka Representation Learning con dimensiones de 512, 1.024 y 4.096.
- Recuperacion asimetrica con prefijo de instruccion especifico para consultas.
- Capacidad multilingue limitada a ingles y aleman.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Recuperacion de comparables para valoracion (EV/Sales): el modelo produce embeddings que mejoran el R2 out-of-sample de valoracion al 53,5% frente al 40,3% del base, util para pipelines de valoracion relativa automatizados.
- Analisis de fusiones y adquisiciones: recupera empresas comparables para informes de fairness opinion (NDCG@10 de 30,4 en held-out y 38,9 en test PE buyout), adecuado para equipos de corporate finance.
- Analisis de compensacion ejecutiva: el modelo supera al base en la tarea de SBEC held-out consensus (32,8 frente a 21,5), util para benchmarking retributivo sectorial.
- Comparacion de homogeneidad de margenes y I+D: con Pearson r2 del 48,0% en margen operativo y 76,3% en I+D, sirve para construir paneles de conglomerados y analisis sectorial.
- Procesamiento de IPOs recientes: recupera comparables para IPOs estadounidenses 2021-2025 con NDCG@10 de 26,6 frente a 18,2 del base.
- Clasificacion y mapeo sectorial: alcanza P@5 de 71,8 en el experimento con mapping sectorial DBAG e INDUS, aplicable a pipelines de clasificacion de empresas.
- Indexacion semantica de bases de datos financieras: el truncado Matryoshka a 512 y 1.024 dimensiones permite equilibrar coste de almacenamiento y calidad de recuperacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (dimension 1.024, pipeline determinista unificado). Las celdas con "---" indican que el benchmark no se reporta para ese modelo.

| Tarea | OpenAI-3-L | Base-Q | ETNIC-3 | CompanySim-Qwen |
|---|---:|---:|---:|---:|
| SBEC Compensation Peers (NDCG@10, N=356) | 18,6 | 21,5 | --- | 32,8 |
| Cross-SIC Compensation Peers (NDCG@10, N=335) | 10,5 | 13,2 | --- | 19,1 |
| FF5 Return Comovement 24m / 60m (%, N=293) | 15,9 / 15,5 | 17,1 / 16,8 | 16,8 / 16,7 | 19,1 / 18,8 |
| Held-Out EV/Sales Valuation (R2_OOS %, N=227) | 39,7 | 40,3 | 42,7 | 53,5 |
| Held-Out M&A Fairness Opinions (N=120 / Aud. Non-SPAC 96) | 19,0 / 22,2 | 23,6 / 27,0 | 21,2 / 24,2 | 30,4 / 35,6 |
| Test-Only PE Buyout Fairness Opinions (NDCG@10, N=23) | --- | 31,0 | 27,0 | 38,9 |
| Operating Margin / R&D Homogeneity (Pearson r2 %) | 25,6 / 41,9 | 23,1 / 43,3 | 16,8 / 46,3 | 48,0 / 76,3 |
| Verified 2021-2025 US First-Time IPOs (N=108; Clean PE 59) | 15,6 / 14,5 | 18,2 / 17,4 | 0% cov. | 26,6 / 25,6 |
| DBAG & INDUS Sector-Mapped P@5 (N=73) / Blinded 4-Crit. (N=77) | 66,0 / 3,20 | 69,0 / --- | 0% cov. | 71,8 / 3,35 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 8B parametros en BF16, lo que requiere aproximadamente 16-18 GB de VRAM para pesos, mas overhead de activaciones y batch.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S o RTX 6000 Ada para produccion.
- Compatibilidad con GPU de consumo: el BF16 completo de 8B no cabe holgadamente en GPUs de 16 GB; con cuantizacion (no detallada por el autor) podria caber en RTX 4090 de 24 GB.
- Opciones de despliegue: PEFT + transformers con merge_and_unload; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Rendimiento en tareas financieras |
|---|---|---|---|---|---|
| CompanySim-Qwen | 8B (LoRA 15,3M) | 1.024 tokens en ejemplo | Apache 2.0 | Adaptador PEFT | Mejor en todos los benchmarks reportados |
| Base-Q (Qwen/Qwen3-Embedding-8B) | 8B | No disponible | Apache 2.0 | Modelo base | Segundo mejor en la mayoria de tareas |
| OpenAI-3-L | No disponible | No disponible | Propietaria | API comercial | Tercero en la mayoria de tareas |
| ETNIC-3 | No disponible | No disponible | No disponible | No disponible | Cobertura parcial en varios benchmarks |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles y aleman; no se garantiza rendimiento en otros idiomas.
- La recuperacion se basa en descripciones textuales de empresas; descripciones pobres o desactualizadas degradan la calidad.
- Al tratarse de un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3-Embedding-8B (8B parametros), lo que aumenta la huella de memoria.
- Riesgo de sesgo derivado de las seis senales de supervision publicas empleadas en el entrenamiento; no se documenta auditoria de sesgos.
- Algunos benchmarks tienen N pequenos (por ejemplo N=23 en PE buyout, N=77 en blinded), por lo que la significancia estadistica es limitada.
- La model card no documenta regimen de cuantizacion ni guias de despliegue en servidores de inferencia; su uso en produccion requiere validacion propia.
- En tareas fuera del ambito de comparacion de empresas (por ejemplo generacion de texto o codigo) el modelo no es adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SbstnErhrdt/CompanySim-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Adaptador complementario: https://huggingface.co/SbstnErhrdt/CompanySim
- Articulo: https://arxiv.org/abs/2612.46667
- Codigo y benchmarks: https://github.com/SbstnErhrdt/companysim
