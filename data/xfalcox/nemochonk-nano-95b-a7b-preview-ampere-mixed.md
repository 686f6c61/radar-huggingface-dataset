# xfalcox/NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed es una cuantizacion mixta de precision adaptada al hardware de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE multimodal de Mistral (95.200 millones de parametros totales, 6.700 millones activos, contexto de 1.048.576 tokens, vision Pixtral y decodificacion especulativa MTP de 3 tokens). La variante la publica el usuario `xfalcox` y esta disenada especificamente para GPU NVIDIA Ampere (`sm_80`, como la A100 de 80 GB).

El problema que resuelve es de huella de memoria: el checkpoint oficial ocupa 58,94 GiB, lo que deja poco espacio para cache KV en una A100 de 80 GB cuando se quiere explotar el contexto completo de 1M tokens. Esta version reduce el peso en disco a 53,15 GiB (-5,79 GiB) mediante una receta de cuantizacion por componentes (MXFP4 nativo en expertos enrutados, W4A8 y W8A8 en atencion y FFN denso, BF16 sin tocar en embeddings, LM head y routers), lo que permite alojar 2.151.694 tokens de cache KV y mantener cerca de dos peticiones concurrentes a 1M de contexto en una sola A100.

Su relevancia practica es que demuestra que se puede servir un MoE multimodal de casi 100B en hardware Ampere con perdida de calidad marginal (+0,43 % de perplejidad agregada, 96,27 % de acuerdo top-1) y ganancias de velocidad de decodificacion de hasta el 19 % frente al checkpoint oficial con el mismo motor vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5 Nano) con atencion GDP, atencion dispersa DSA, torre de vision Pixtral de 30 capas y MTP de 3 tokens |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mixta: MXFP4 nativo (QAT) en expertos enrutados, W4A8 INT4 en `wqkv_gate` y `w1`, W8A8 INT8 en `o_proj`, `w2`, atencion dispersa, MTP y vision; BF16 sin cuantizar en embeddings, LM head, routers e indexer |
| Idiomas soportados | 30 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el repo) |
| Formato de pesos | Pesos cuantizados para vLLM (tamano del repo: 57,1 GB); no se indica GGUF ni safetensors como formato alternativo |
| Libreria de inferencia | vLLM (con kernels SM80 Triton de `duggasco` y Humming/CUTLASS INT8) |
| Pipeline | `image-text-to-text` (multimodal vision-texto) |
| Perfil de cuantizacion | `ampere_production` (53,15 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral: 95,2B parametros totales con 6,7B activos, atencion GDP (probablemente atencion con compuerta) y atencion dispersa DSA para soportar el contexto de 1M tokens, torre de vision Pixtral de 30 capas con adaptador, y una cabeza MTP de 3 tokens para decodificacion especulativa. Los expertos enrutados (512 por capa, 59.392 tensores en total, 46,22 GiB) provienen de un checkpoint QAT de Mistral en formato MXFP4 y se mantienen bit-exactos en esta cuantizacion.

El trabajo de esta variante no es de entrenamiento sino de cuantizacion consciente del hardware. Se calibro con Hessians exactas de entrada y perfilado de valores atipicos por canal sobre un corpus multidominio disjunto (WikiText-2 de entrenamiento, codigo Python, GSM8K de entrenamiento, prosa tecnica en portugues de Brasil y ChartQA de entrenamiento). La receta combina SmoothQuant, transformada de Hadamard de bloque 128 y GPTQ por componente, con SQNR calibrado entre 26,2 dB y 63,4 dB segun la capa; la torre de vision Pixtral se cuantiza a W8A8 INT8 con SQNR de 57-63 dB. Los kernels de ejecucion son SM80 Triton (proyecto `duggasco`), Humming para `MXFP4xINT8`, `W4A8+H128` y `W8A8+H128`, y CUTLASS para W8A8. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M tokens, con recuperacion de agujas (5-needle NIAH) del 100 % entre 64k y 1M.
- Razonamiento matematico y resolucion de problemas de competicion.
- Generacion y ejecucion de codigo (HumanEval, Python).
- Vision multimodal: comprension de graficos (ChartQA), diagramas cientificos (AI2D) y OCR/conteo.
- Tool calling y function calling con esquemas OpenAI multi-herramienta (25/25 en la evaluacion).
- Decodificacion especulativa con MTP de 3 tokens para acelerar la inferencia.
- Soporte multilingue en 30 idiomas, incluidos espanol, portugues, aleman, frances, italiano, japones, coreano, ruso, chino, arabe, hindi y vietnamita.
- Capacidad de seguir instrucciones en tareas de razonamiento de multiples pasos (segun la evaluacion de MMLU-Pro y tool calling).
- Modo de pensamiento extendido: no se menciona en la informacion disponible.

## Casos de uso

- Analisis de documentos largos con vision: informes, contratos o expedientes de cientos de miles de tokens con tablas e imagenes incrustadas. El contexto de 1M tokens y la torre Pixtral permiten procesar el documento completo en una sola pasada sin trocear, manteniendo coherencia entre texto y figuras.
- Atencion al cliente automatizada multi-turno: conversaciones largas con historial extenso e integracion de herramientas (consultas a CRM, gestion de pedidos). El modelo soporta tool calling con esquemas OpenAI y contextos de hasta 1M tokens, lo que evita perder informacion de sesiones anteriores.
- Generacion de codigo en produccion: asistente de programacion integrado en pipelines de CI/CD o IDE. La evaluacion reporta 92,7 % en HumanEval y la cuantizacion mantiene el rendimiento en codigo (perplejidad en Python +0,58 %), por lo que es viable para autocompletado y revision de parches.
- Analisis de graficos y diagramas cientificos: extraccion de datos de ChartQA e AI2D para informes financieros, publicaciones cientificas o paneles de control. La torre de vision cuantizada a W8A8 con SQNR de 57-63 dB conserva la fidelidad visual con 1,55 GiB menos de VRAM.
- Razonamiento matematico asistido: resolucion de problemas de competicion y verificacion simbolica (MATH-500 con 86 % en esta variante). Util en plataformas educativas o herramientas de analisis cuantitativo.
- Agentes autonomos con memoria larga: agentes que deben recordar decisiones y resultados de pasos previos durante tareas de cientos de miles de tokens. La combinacion de 1M de contexto, tool calling y MTP de 3 tokens reduce latencia en bucles de razonamiento multi-paso.
- Despliegue en infraestructura Ampere existente: organizaciones con A100 80GB que quieren servir un MoE multimodal de 95B sin migrar a Hopper. El perfil `ampere_production` libera 5,79 GiB y permite 2,05x de concurrencia a 1M de contexto en una sola GPU.
- Traduccion y procesamiento multilingue: 30 idiomas soportados, con evaluacion especifica en portugues de Brasil (perplejidad +0,09 %), adecuado para pipelines de localizacion o analisis de contenido internacional.

## Benchmarks y rendimiento

Evaluacion comparativa frente al checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview` ejecutando el mismo motor vLLM SM80 (`VLLM_MTP_DRAFT_HEAD=int4`, `--max-model-len 1048576`), en una sola A100 80GB con contexto de 1M, MTP-3 y KV en FP8:

| Benchmark | Split / verificador | Oficial (58,94 GiB) | Ampere Mixed (53,15 GiB) | Delta |
|---|---|---:|---:|---:|
| GSM8K | 250 problemas (exact match) | 245/250 (98,0 %) | 246/250 (98,4 %) | +0,4 pp |
| MATH-500 | 100 estratificados L1-L5 (SymPy) | 85/100 (85,0 %) | 86/100 (86,0 %) | +1,0 pp |
| MMLU-Pro | 200 estratificados, 10 opciones, 14 dominios | 160/200 (80,0 %) | 160/200 (80,0 %) | +0,0 pp |
| HumanEval | 164 tareas (exec pass@1) | 152/164 (92,7 %) | 152/164 (92,7 %) | +0,0 pp |
| ChartQA (vision) | 150 graficos reales | 140/150 (93,3 %) | 139/150 (92,7 %) | -0,7 pp |
| AI2D (vision) | 100 diagramas cientificos | 88/100 (88,0 %) | 88/100 (88,0 %) | +0,0 pp |
| Vision sintetica | 10 pruebas OCR y conteo | 10/10 (100,0 %) | 10/10 (100,0 %) | +0,0 pp |
| Tool calling | 25 tareas con esquemas OpenAI multi-herramienta | 25/25 (100,0 %) | 25/25 (100,0 %) | +0,0 pp |
| 5-Needle NIAH (64k-1M) | 25 agujas en 5 profundidades | 25/25 (100,0 %) | 25/25 (100,0 %) | +0,0 pp |

Perplejidad y divergencia KL en 21.268 tokens:

| Dominio | Tokens | PPL oficial | PPL Ampere Mixed | KL media (top-10) | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 (ingles) | 6.254 | 9,1313 | 9,1646 (+0,36 %) | 0,02786 | 94,31 % |
| Codigo Python | 7.795 | 2,6421 | 2,6574 (+0,58 %) | 0,01776 | 97,23 % |
| Matematicas de competicion | 4.956 | 2,3970 | 2,4076 (+0,44 %) | 0,01283 | 96,79 % |
| Portugues (PT-BR) | 2.263 | 2,4923 | 2,4945 (+0,09 %) | no disponible | no disponible |

Rendimiento de inferencia en una A100 80GB:

| Metrica | Valor |
|---|---:|
| Decodificacion B=1 | 191,0 tok/s (vs. 160,5 tok/s oficial, +19,0 %; vs. 124,6 tok/s en PR 15+16, +53,3 %) |
| Prefill a ~995k tokens | 7.129 tok/s |
| Decodificacion a ~995k tokens | 230,1 tok/s |
| Capacidad de cache KV | 2.151.694 tokens (2,05x de concurrencia a 1M de contexto) |
| Perplejidad agregada (4 dominios) | +0,43 % vs. oficial |
| KL media | 0,01926 |
| Acuerdo top-1 | 96,27 % |

## Requisitos de hardware

- VRAM de inferencia: 53,15 GiB de pesos en disco para el perfil `ampere_production` (frente a 58,94 GiB del checkpoint oficial), mas cache KV en FP8. En una A100 80GB quedan 2.151.694 tokens de capacidad KV.
- GPU objetivo: NVIDIA Ampere `sm_80`, en concreto A100 80GB. Los kernels SM80 Triton (`duggasco`) y Humming/CUTLASS INT8 estan compilados para esa arquitectura.
- Compatibilidad con GPU de consumo: no se indica soporte para RTX 4090 u otras GPU consumer en la informacion disponible; el modelo requiere 53 GiB de pesos mas cache KV, lo que excede la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: vLLM con los kernels SM80 de `duggasco` y Humming (`MXFP4xINT8`, `W4A8+H128`, `W8A8+H128`) y CUTLASS. No se mencionan llama.cpp, Ollama ni TGI. El flag `VLLM_MTP_DRAFT_HEAD=int4` y `--max-model-len 1048576` se usan en la evaluacion.
- Latencia y throughput: 191,0 tok/s en decodificacion B=1, 7.129 tok/s de prefill y 230,1 tok/s de decodificacion a ~995k tokens en una A100 80GB.
- Requisito de cuantizacion: la receta `ampere_production` necesita los kernels SM80 especificos; no se garantiza funcionamiento en Hopper o Ada sin recompilar o adaptar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed (esta ficha) | 95,2B totales / 6,7B activos | 1.048.576 | GSM8K 98,4 %, HumanEval 92,7 %, MMLU-Pro 80,0 %, ChartQA 92,7 % | `mistral-5-ecosystem-open-weight-license` | Hugging Face (repo de 57,1 GB) |
| NemoChonk-Nano-95B-A7B-Preview (oficial) | 95,2B totales / 6,7B activos | 1.048.576 | GSM8K 98,0 %, HumanEval 92,7 %, MMLU-Pro 80,0 %, ChartQA 93,3 % | `mistral-5-ecosystem-open-weight-license` | Hugging Face (58,94 GiB) |
| Mistral 5 Nano (base) | 95,2B totales / 6,7B activos | 1.048.576 | no disponible en la informacion proporcionada | `mistral-5-ecosystem-open-weight-license` | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Mistral 5 Nano, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible. La evaluacion se centra en tareas con verificador (exact match, SymPy, exec pass@1), no en generacion abierta.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M tokens, la evaluacion de agujas (NIAH) cubre 64k-1M con 25 agujas; el rendimiento en tareas de recuperacion mas densas o con distractores no se reporta. El multilingue se evalua solo en portugues de Brasil ademas del ingles; el resto de los 30 idiomas no tiene evaluacion publicada en esta ficha.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el repo). No es una licencia permisiva tipo Apache 2.0; antes de uso comercial hay que revisar los terminos del archivo `LICENSE.md` del repositorio. No se detallan en la informacion disponible las condiciones concretas de uso comercial.
- Dependencia de hardware: los kernels SM80 Triton y Humming/CUTLASS estan compilados para Ampere (`sm_80`). El despliegue en Hopper (H100) o Ada (RTX 4090) no esta validado en la informacion disponible.
- Cuantizacion: aunque la perdida de calidad es marginal (+0,43 % de perplejidad agregada), la cuantizacion W4A8 en `wqkv_gate` y `w1` tiene SQNR calibrado de 26,2-36,5 dB, inferior al de otras capas; en tareas sensibles a precision numerica conviene validar con datos propios.
- Repo con pocas descargas (7) y 0 likes en el momento de la consulta: es una publicacion reciente (creada el 21 de diciembre de 2026) sin validacion comunitaria extensa.
- El modelo base es un "Preview": puede haber cambios en versiones posteriores de Mistral 5 Nano que invaliden la receta de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/xfalcox/NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Toolkit de cuantizacion y serving (GitHub): https://github.com/falcosfailsafe/nemochonk-ampere-quant
- Kernels SM80 Triton (GitHub): https://github.com/duggasco/Mistral5-NemoChonk-A100
