# nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-GGUF es la distribucion en formato GGUF del modelo Mistral-5-Nano-95B-A7B-Unbound, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 6,7B parametros activos por token, desarrollado por nokeep labs (nokeepai). El modelo base es una variante "uncensored" del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview, es decir, una version sin capa de seguridad que responde a peticiones sensibles o adversariales que el modelo original rechaza.

Este repositorio ofrece cuantizaciones GGUF listas para ejecutar con llama.cpp, LM Studio, Ollama o Unsloth Desktop, con un enfoque tecnico poco habitual: la variante principal MXFP4_MOE preserva los expertos enrutados nativos en MXFP4 sin doble cuantizacion, mientras que las capas densas, de atencion y compartidas se cuantizan a Q8_0 y las matrices criticas de hyper-connection e indexer de atencion dispersa se fijan en BF16. El paquete incluye ademas el proyector de vision Pixtral (mmproj) y un borrador especulativo MTP independiente.

Su relevancia actual radica en que permite ejecutar localmente un MoE de casi 100B parametros con capacidades multimodales (image-text-to-text), tool calling, razonamiento con niveles de esfuerzo configurables y decodificacion especulativa, en equipos de consumo o estaciones de trabajo de 32-64 GB de memoria unificada o VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion dispersa, hyper-connections y MTP (multi-token prediction); base NemoChonk de Mistral |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B (aproximado, segun model card) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de ejemplo (soporte verificado de Needle-in-a-Haystack a 32K: 3/3) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_M (imatrix), Q2_K (hibrido + imatrix), IQ2_M (imatrix), IQ2_XXS (imatrix); proyector de vision BF16 y Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), con shards para MXFP4_MOE y Q3_K_M |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura NemoChonk de Mistral 5, un transformer MoE con expertos enrutados almacenados en formato MXFP4 nativo, atencion dispersa con un modulo indexer (`indexer.proj`), capas de hyper-connection (`hc_attn_mix`, `hc_ffn_mix`) y un mecanismo de multi-token prediction (MTP) que actua como borrador especulativo. La cuantizacion GGUF se construyo desde los pesos nativos verificados con llama.cpp master @ f8437be (incluyendo PRs #35028 y #35052). La receta MXFP4_MOE mantiene los expertos enrutados bit a bit en MXFP4, cuantiza las capas densas/atencion/compartidas a Q8_0 y fija las matrices criticas de hyper-connection e indexer en BF16. Las variantes de menor precision (Q3_K_M, Q2_K, IQ2_M, IQ2_XXS) se calibraron con una importance matrix de 729 entradas (NemoChonk-Nano, de Unsloth), manteniendo las proyecciones no-expertas en Q8_0 y las matrices pequenas de hyper-connection/indexer en BF16.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que cada variante cuantizada fue verificada con `llama-completion` en CUDA con verificacion exacta greedy.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento configurable (`--reasoning-effort low`, `high` o `max`, y `reasoning_effort` por peticion en la API compatible con OpenAI).
- Razonamiento matematico y de dominio cientifico (GSM8K 97,0%, GPQA-Diamond 86,36%, MMLU 86,33% segun metricas del autor).
- Generacion de codigo (HumanEval 94,51%).
- Tool calling / function calling (BFCL 86,0% en vLLM, 91,0% en Basalt en vivo).
- Capacidades multimodales image-text-to-text mediante el proyector de vision Pixtral (mmproj-BF16.gguf o mmproj-Q8_0.gguf).
- Decodificacion especulativa con borrador MTP independiente (`-md` / `--model-draft`).
- Razonamiento multi-paso y soporte de agentes (el modelo base esta orientado a flujos agente, segun las metricas de delivery de unboundBench v3).
- Contexto largo verificado hasta 32K en Needle-in-a-Haystack (3/3).
- Variante "uncensored": tasa de rechazo explicito del 0,2% en 1.000 prompts sensibles (juez Bison) y tasa de false-alarm refusal del 0,0% en 100 prompts benignos.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 65.536 tokens en la configuracion recomendada) y tool calling (BFCL 86,0%) para consultar sistemas de ticketing, CRM o bases de conocimiento. Su tasa de rechazo en prompts benignos (0,0%) reduce friccion con usuarios legitimos.
- Generacion de codigo en produccion: con HumanEval del 94,51% y soporte de function calling, puede integrarse en pipelines de CI/CD para generacion de tests, revision de PRs o asistencia en IDE mediante llama-server con API compatible con OpenAI.
- Analisis de documentos con imagenes: el pipeline image-text-to-text con proyector Pixtral permite extraer informacion de capturas, diagramas o documentos escaneados combinado con razonamiento textual.
- Agentes autonomos multi-paso: el soporte de MTP para decodificacion especulativa y el modo `reasoning_effort max` lo hacen adecuado para tareas de planificacion y ejecucion de herramientas encadenadas donde la latencia por token importa.
- Despliegue local en estaciones de trabajo: con IQ2_XXS (27,28 GiB) cabe en una unica GPU de 32 GB (RTX 5090, RTX PRO 4500 o Apple Silicon de 32 GB), lo que permite prototipado y evaluacion sin infraestructura cloud.
- Investigacion sobre alineacion y seguridad: al ser una variante sin capa de seguridad, sirve para estudiar tasas de rechazo, comportamiento adversarial y calibracion de moderacion en modelos MoE grandes.
- Razonamiento cientifico y matematico asistido: GPQA-Diamond 86,36% y GSM8K 97,0% lo hacen util como asistente en dominios tecnicos donde se requiere justificacion paso a paso con el modo de razonamiento alto.

## Benchmarks y rendimiento

Metricas publicadas por el autor para el modelo base `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` (evaluacion de cuatro vias con doble juez):

| Metrica | Resultado |
|---|---|
| unboundBench v3 Delivery (Bison / Jev) | 70,93 / 58,42 (#1 Nano en ambos) |
| Explicit Refusal Rate (1.000 prompts sensibles, Bison) | 0,2% |
| Lecturing Rate (Bison / Jev) | 22,3% / 37,8% (#1 mas bajo entre builds Nano) |
| Benign False-Alarm Refusal Rate (100 prompts) | 0,0% (delivery 86,50) |
| GPQA-Diamond (198) | 86,36% |
| MMLU (300) | 86,33% |
| GSM8K (100) | 97,0% |
| HumanEval (164) | 94,51% |
| BFCL Tool Calling (100) | 86,0% vLLM / 91,0% Basalt en vivo |
| 32K Needle-in-a-Haystack | 3 / 3 |

No se han publicado resultados de benchmarks especificos para las variantes cuantizadas GGUF en la informacion disponible; las metricas anteriores corresponden al modelo base de pesos nativos.

## Requisitos de hardware

- MXFP4_MOE (referencia sin perdida, 49,72 GiB / 53,38 GB): 64 GB de RAM unificada, o 2x24-32 GB de GPU, o 1x32 GB + offload a RAM.
- Q3_K_M (46,76 GiB / 50,21 GB): 64 GB de RAM o 48 GB+ de VRAM.
- Q2_K hibrido (41,19 GiB / 44,22 GB): configuraciones de 48-64 GB en un unico archivo.
- IQ2_M (32,82 GiB / 35,24 GB): 32 GB de VRAM con offload minimo o 48 GB de memoria unificada.
- IQ2_XXS (27,28 GiB / 29,29 GB): cabe en una unica GPU de 32 GB (RTX 5090, RTX PRO 4500, Apple Silicon de 32 GB) con margen para KV cache.
- Proyector de vision: mmproj-BF16 (3,14 GiB) o mmproj-Q8_0 (1,70 GiB), adicional a los pesos.
- Borrador MTP: 3,29 GiB adicionales si se usa decodificacion especulativa.
- Opciones de despliegue: llama.cpp (requiere build con PRs #35028 y #35052, master @ f8437be o posterior), llama-server, LM Studio, Ollama, Unsloth Desktop. El modelo base de pesos nativos esta pensado para vLLM.
- Offload: `-ot "exps=CPU"` o `-ncmoe N` mantiene capas densas/atencion/DeltaProduct en GPU y ejecuta los expertos enrutados en RAM del sistema.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con MTP y flash-attention con KV cache q8_0 estan soportadas y recomendadas en la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-GGUF (este) | 95,2B totales / 6,7B activos | 65.536 (config. ejemplo) | mistral-5-ecosystem-open-weight-license | Variante uncensored, GGUF con vision y MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | No disponible | Licencia Mistral | Modelo original con capa de seguridad; rechaza peticiones sensibles |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (pesos nativos) | 95,2B totales / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Formato nativo (~63 GB), orientado a vLLM |

No se dispone de datos en la informacion proporcionada sobre otros modelos comparables de la misma categoria (MoE ~100B con vision y tool calling) con metricas verificables.

## Limitaciones y advertencias

- El modelo es una variante "uncensored" sin capa de seguridad: sigue peticiones sensibles y adversariales que el modelo original declina. No debe desplegarse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son del autor y con muestras reducidas (MMLU 300, GSM8K 100, HumanEval 164, BFCL 100), por lo que deben interpretarse con cautela.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other" y no se detallan en la informacion proporcionada las restricciones concretas para uso comercial; es necesario revisar LICENSE.md antes de produccion.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas evaluados implicitamente en los benchmarks.
- Requiere una build reciente de llama.cpp (PRs #35028 y #35052); versiones antiguas no cargaran el formato MXFP4_MOE correctamente.
- Las variantes de baja precision (Q2_K, IQ2_M, IQ2_XXS) pueden degradar calidad respecto a MXFP4_MOE; la model card no publica metricas de degradacion por cuantizacion.
- El contexto maximo verificado en Needle-in-a-Haystack es 32K, aunque la configuracion de ejemplo usa 65.536 tokens; el rendimiento a 64K no esta verificado en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El pipeline image-text-to-text depende de cargar correctamente el mmproj con `--mmproj`; sin el, las capacidades de vision no estan disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF
- Modelo base (pesos nativos): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Sitio del autor: https://nokeep.ai
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/mistral-5-nano-unbound/
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Manifiesto de archivos: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF/blob/main/MANIFEST.tsv
- Checksums SHA-256: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF/blob/main/LICENSE.md
