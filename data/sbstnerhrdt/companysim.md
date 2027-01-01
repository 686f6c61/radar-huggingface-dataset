# SbstnErhrdt/CompanySim

## Resumen

CompanySim es un adaptador LoRA publicado por Sebastian Erhardt (usuario SbstnErhrdt en Hugging Face) sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16`. Su propósito es resolver la recuperación de empresas comparables (comparable-company retrieval) en el ámbito financiero, yendo más allá de las taxonomías sectoriales clásicas como SIC, GICS o NACE mediante representaciones abiertas y semánticas. Forma parte del trabajo "CompanySim: Beyond Industry Taxonomies with Open Embeddings for Comparable-Company Retrieval" (arXiv:2612.46667).

El adaptador se entrenó con BF16 LoRA (r=16, alpha=32, 14,5 millones de parámetros entrenables sobre las proyecciones `q/k/v/o_proj`) a partir de 82.137 grupos de consultas de entrenamiento y seis señales de supervisión públicas. Incluye Matryoshka Representation Learning, lo que permite truncar los embeddings a 512d, 1.024d o 4.096d y adaptar el coste de almacenamiento y búsqueda en función de la precisión necesaria.

Su relevancia radica en que demuestra que un adaptador de bajo coste sobre un modelo de embeddings generalista supera ampliamente a alternativas comerciales y a bases sin adaptar en tareas de recuperación financiera evaluadas con datos reales de la SEC (compensación de directivos, comovimiento de retornos, valoraciones EV/Sales, opiniones de fairness en M&A y co-tenencias de formularios 13F), con mejoras de dos dígitos en NDCG@10 o R² fuera de muestra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings con adaptador LoRA (PEFT) sobre el modelo base `nvidia/Nemotron-3-Embed-8B-BF16` |
| Parámetros totales | No disponible (el adaptador tiene 14,5 millones de parámetros entrenables; el modelo base tiene 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible oficialmente; el ejemplo de uso aplica truncamiento a 1.024 tokens |
| Tipos de cuantización | No disponible (pesos del adaptador en BF16; el modelo base se carga en BF16) |
| Idiomas soportados | Inglés y alemán (en, de) |
| Licencia | OpenMDW-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | safetensors (adaptador LoRA en PEFT) |

## Arquitectura y entrenamiento

CompanySim es un adaptador LoRA de rango 16 con alpha 32 entrenado en BF16 sobre las proyecciones de atención `q/k/v/o_proj` del modelo base `nvidia/Nemotron-3-Embed-8B-BF16`, que a su vez está construido sobre `Ministral-3-8B-Instruct-2512` (Apache-2.0). El adaptador añade 14,5 millones de parámetros entrenables y se resume en 0,1 GB en el repositorio. Se integró con Matryoshka Representation Learning para permitir truncar las representaciones a 512d, 1.024d y 4.096d tras la normalización L2.

El entrenamiento utilizó 82.137 grupos de consultas agrupados a partir de seis señales de supervisión públicas, orientadas a aprender la noción de "empresa comparable" en un sentido económico-financiero y no solo sectorial. El flujo de inferencia del autor exige cargar el modelo base en BF16 (advertencia explícita contra FP16 por deriva de coseno), usar los prefijos `"query: "` y `"passage: "`, realizar mean pooling en FP32 con atención enmascarada y truncar y normalizar L2 en el eje 1. No se mencionan RLHF, DPO ni datos específicos de arquitectura adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de embeddings de texto y puntuación de similitud semántica (`feature-extraction` y `sentence-similarity`).
- Recuperación de empresas comparables a partir de descripciones textuales, con un dominio específicamente afinado a finanzas.
- Representaciones de longitud variable vía Matryoshka: 512d, 1.024d y 4.096d.
- Bilingüe inglés-alemán.
- Integración con el ecosistema PEFT/Transformers (`PeftModel.from_pretrained(...).merge_and_unload()`).
- Funciona con el pipeline `"query: "` / `"passage: "` para búsqueda asimétrica o simétrica.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Recuperación de comparables para valoración: dado el texto de una empresa objetivo (descripción de negocio, 10-K o informe anual), recuperar las compañías cotizadas más similares económicamente para construir la muestra de múltiplos EV/Sales o EV/EBITDA. El modelo obtiene un R²_OOS del 53,6 % frente al 39,7-42,7 % de las alternativas, por lo que reduce el error de selección de comparables.
- Valoración relativa en modelos de equity research: los autores reportan una mejora de MdAPE al combinar texto y fundamentales (58,9 % R²_OOS frente a 53,7-54,3 % de las alternativas), útil para automatizar comparables en modelos de valoración.
- Detección de peers para retribución ejecutiva: la tarea de "SEC Compensation Peers" obtiene un NDCG@10 de 35,5 frente a 18,6-21,9 de las alternativas, lo que permite a equipos de RRHH y consejos encontrar empresas comparables para benchmarking salarial.
- Análisis de comovimiento de retornos: con la tarea FF5 Return Comovement 24m/60m (19,7 / 18,8 %), puede usarse para construir carteras de pares o modelos de riesgo a partir de la similitud semántica.
- Estudios de M&A: con las opiniones de fairness de operaciones históricas (NDCG@10 de 28,3-33,1 frente a 19,0-24,2), puede asistir en la identificación de comparables para transacciones y análisis de operaciones.
- Análisis de co-tenencias con formularios 13F: obtiene 56,7 / 30,3 en la tarea de co-holdings, por lo que se puede usar para construir redes de posiciones institucionales a partir de riesgos conjuntos.
- Búsqueda transfronteriza alemán-inglés: con la tarea DE-to-US masked peers (NDCG@10 de 28,3), es adecuado para equipos paneuropeos que comparan empresas alemanas con pares estadounidenses.
- Ordenación de candidatos de salida a bolsa o adquisición: la tarea de IPOs primerizos en EE. UU. (26,2 NDCG@10) permite priorizar candidatos para procesos de IPO o screening de targets.

## Benchmarks y rendimiento

Resultados publicados por el autor (1.024d, pipeline determinista unificado):

| Tarea | OpenAI-3-L | Base-N | ETNIC-3 | CompanySim |
|---|---|---|---|---|
| SEC Compensation Peers (NDCG@10, N=356) | 18,6 | 21,9 | --- | **35,5** |
| Cross-SIC Compensation Peers (NDCG@10, N=335) | 10,5 | 12,1 | --- | **21,5** |
| Masked DE-to-US Peers (dedup. SEC-test, N=116) | 17,3 | 15,7 | --- | **28,3** |
| FF5 Return Comovement 24m / 60m (%, N=293) | 15,9 / 15,5 | 16,2 / 16,1 | 16,8 / 16,7 | **19,7 / 18,8** |
| Held-Out EV/Sales Valuation (R²_OOS %, N=227) | 39,7 | 42,4 | 42,7 | **53,6** |
| Text + Fundamentals EV/Sales R²_OOS / MdAPE (N=227) | 53,7 / 58,8 | --- | 54,3 / 57,8 | **58,9 / 53,5** |
| Held-Out M&A Fairness Opinions (N=120 / Aud. Non-SPAC 96) | 19,0 / 22,2 | 20,5 / 23,7 | 21,2 / 24,2 | **28,3 / 33,1** |
| Form 13F Co-Holdings Full / <=250 (N=398) | 49,6 / 23,4 | 52,4 / 25,7 | 50,7 / 25,2 | **56,7 / 30,3** |
| Verified 2021-2025 US First-Time IPOs (N=108; Masked) | 15,6 (15,5) | 17,2 (17,3) | cobertura 0% | **26,2** (25,6) |
| DBAG & INDUS Sector-Mapped P@5 (N=73) / Blinded 4-Crit. (N=77) | 66,0 / 3,20 | 61,9 / 2,78 | cobertura 0% | **75,9 / 3,49** |

No se han publicado en la información proporcionada resultados de benchmarks generales (MMLU, HumanEval, GSM8K, MTEB) para este adaptador.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero para inferencia hay que cargar primero el modelo base `nvidia/Nemotron-3-Embed-8B-BF16` de 8B parámetros en BF16 (aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y el hecho de que el pipeline procesa lotes de consultas).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última con margen justo y lotes pequeños). No encaja con fiabilidad en GPUs de 16 GB (por ejemplo RTX 4070 Ti Super o A4000 de 16 GB) sin cuantización adicional del base.
- No se documenta cuantización del modelo base en la información disponible, por lo que el uso previsto es BF16; se advierte explícitamente contra FP16.
- Opciones de despliegue: no se mencionan explícitamente vLLM, llama.cpp, Ollama ni TGI. El autor indica Transformers + PEFT (`PeftModel.from_pretrained(...).merge_and_unload()`), con `device_map="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (EV/Sales R²_OOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **CompanySim** | LoRA sobre Nemotron-3-Embed-8B-BF16 | adaptador 14,5M; base 8B | max_length 1.024 en ejemplo | 53,6 % | OpenMDW-1.1 | Hugging Face, adaptador abierto |
| Base-N (`Nemotron-3-Embed-8B-BF16` sin adaptador) | Embedding generalista | 8B | no disponible | 42,4 % | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| OpenAI-3-L | Embedding comercial | no disponible | no disponible | 39,7 % | propietaria | API OpenAI |
| ETNIC-3 | Embedding financiero especializado | no disponible | no disponible | 42,7 % | no disponible | no disponible |
| CompanySim-Qwen | Adaptador LoRA sobre `Qwen/Qwen3-Embedding-8B` | adaptador | no disponible | no disponible | Apache-2.0 (según nota del autor) | Hugging Face (SbstnErhrdt) |

En todas las tareas publicadas CompanySim supera a las tres alternativas comparadas; CompanySim-Qwen se ofrece como alternativa para despliegues que exijan Apache-2.0.

## Limitaciones y advertencias

- Es un adaptador de embeddings, no un modelo generativo: no sirve para redacción, código, matemáticas, tool calling ni agentes.
- Sesgos heredados: el modelo base `Nemotron-3-Embed-8B-BF16` y los datos de entrenamiento (señales públicas, mayoritariamente estadounidenses: SEC, 13F, 8-K, fairness opinions) pueden favorecer empresas cotizadas en EE. UU. y penalizar compañías europeas o empresas no cotizadas.
- Cobertura geográfica limitada: la tarea DE-to-US es la única que evalúa el cruce alemán-inglés; el resto de benchmarks son estadounidenses.
- Riesgo de alucinación semántica: como todos los modelos de embeddings, puede devolver vecinos plausibles pero incorrectos en empresas con descripciones genéricas o con pocos datos; no debe usarse como única fuente en valoraciones sin validación humana.
- La model card advierte explícitamente contra el uso de FP16 (deriva de coseno); cualquier despliegue en producción debe cargar el base en BF16.
- La licencia OpenMDW-1.1 no es Apache-2.0 estándar; antes de usar en producción hay que revisar los términos del enlace de licencia en el repositorio base. El autor remite a CompanySim-Qwen (Apache-2.0) si se necesita Apache-2.0.
- El adaptador se distribuye sin el modelo base; se debe descargar y respetar también la licencia del base (`nvidia/Nemotron-3-Embed-8B-BF16`).
- El pipeline de inferencia del autor exige prefijos `"query: "` / `"passage: "`, mean pooling en FP32 y truncamiento Matryoshka: usarlo sin esas convenciones degrada seriamente la calidad.
- El ID del paper (arXiv:2612.46667) y la fecha (diciembre de 2026) son muy recientes; no se han publicado comparativas independientes que repliquen los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/SbstnErhrdt/CompanySim
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Licencia del base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2612.46667
- Código, split manifests y benchmarks: https://github.com/SbstnErhrdt/companysim
- Adaptador alternativo (Apache-2.0): https://huggingface.co/SbstnErhrdt/CompanySim-Qwen
