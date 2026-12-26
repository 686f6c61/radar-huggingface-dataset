# nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-GGUF es la version cuantizada en formato GGUF del modelo Mistral-5-Nano-95B-A7B-Unbound, publicada por nokeep labs (nokeepai) el 20 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 6,7B de parametros activos, disenado para ejecutarse en local con llama.cpp, LM Studio, Ollama o Unsloth Desktop.

El modelo parte de los pesos nativos verificados del modelo base `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` y ofrece una receta de cuantizacion especifica (`MXFP4_MOE` con imatrix) que preserva los expertos enrutados nativos en MXFP4 sin doble cuantizacion, mientras cuantiza capas densas, atencion y compartidas a Q8_0 y fija matrices criticas (hiperconexion `hc_attn_mix`, `hc_ffn_mix` e indexador de atencion dispersa `indexer.proj`) en BF16. Ademas, incluye capacidades de vision (proyector Pixtral) y un drafter MTP opcional para decodificacion especulativa.

Su relevancia reciente radica en que es una variante denominada "uncensored": segun la model card, sigue peticiones sensibles y adversarias que el modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview` rechaza, sin capa de seguridad adicional. Con 72.398 descargas y 21 "me gusta" en el Hub, su licencia es `mistral-5-ecosystem-open-weight-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con capas densas, atencion dispersa con indexador, hiperconexion y MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~6,7B (segun la model card: "95.2B total, 6.7B active") |
| Longitud de contexto | no disponible (se evalua Needle-in-a-Haystack a 32K) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_M (imatrix), Q2_K (hibrida + imatrix), IQ2_M (imatrix), IQ2_XXS (imatrix); proyector de vision en BF16 y Q8_0; MTP en MXFP4_MOE |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con expertos enrutados almacenados de forma nativa en MXFP4. La cuantizacion de nokeep labs emplea una receta `MXFP4_MOE` que mantiene los expertos enrutados bit a bit en su formato MXFP4 original, cuantiza las capas densas, de atencion y compartidas a Q8_0, y fija en BF16 las matrices de hiperconexion (`hc_attn_mix`, `hc_ffn_mix`) y el indexador de atencion dispersa (`indexer.proj`). Las variantes de menor numero de bits (Q3_K_M, Q2_K hibrida, IQ2_M, IQ2_XXS) estan calibradas con una importance matrix NemoChonk-Nano de 729 entradas (`imatrix_unsloth.gguf_file`), manteniendo las proyecciones no-expertas en Q8_0 y las matrices pequenas de hiperconexion e indexador en BF16.

El modelo hereda del base `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` y, segun la model card, esta relacionado con `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Las innovaciones tecnicas documentadas son: uso de MXFP4 nativo en los expertos, atencion dispersa con indexador, matrices de hiperconexion, y soporte de MTP (Multi-Token Prediction) mediante un fichero drafter independiente para decodificacion especulativa. Todas las variantes de cuantizacion fueron verificadas con `llama-completion` en CUDA con verificacion exacta greedy.

## Capacidades

- Generacion de texto y razonamiento general (evaluado en MMLU y GPQA-Diamond).
- Codigo y matematicas (evaluado en HumanEval y GSM8K).
- Vision: soporte image-text-to-text mediante proyector Pixtral (`mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`, pasado con `--mmproj`).
- Tool calling / function calling (evaluado con BFCL) y endpoints compatibles (`endpoints_compatible` en tags).
- Modo conversacional multi-turno.
- Decodificacion especulativa mediante drafter MTP opcional (`-md` / `--model-draft`).
- Atencion de contexto largo con comportamiento verificado en Needle-in-a-Haystack a 32K (3/3).
- Variante "uncensored": sigue peticiones sensibles y adversarias que el modelo original rechaza, sin capa de seguridad anadida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en flujos de desarrollo mediante llama.cpp o LM Studio, con tool calling verificado (86.0% en BFCL) y capacidad de razonamiento en lenguajes de programacion (94.51% en HumanEval), siendo adecuado para entornos con restricciones de privacidad donde no se quiere enviar codigo a APIs externas.
- Atencion al cliente automatizada controlada: el modelo gestiona conversaciones multi-turno y dispone de ventana de contexto con comportamiento verificado a 32K tokens (3/3 en Needle-in-a-Haystack), lo que permite mantener historial extenso de interacciones; requiere capa de moderacion propia por su naturaleza uncensored.
- Analisis de documentos con imagenes: al ser image-text-to-text con proyector Pixtral, puede procesar capturas de pantalla, diagramas o documentos escaneados y extraer informacion estructurada o responder preguntas sobre ellos.
- Razonamiento cientifico y resolucion de problemas: la puntuacion de 86.36% en GPQA-Diamond y 86.33% en MMLU lo hacen apto para tareas de cuestiones de dominio especifico en entornos de investigacion local.
- Generacion asistida en pipelines de CI/CD: el soporte de tool calling y endpoints compatibles permite conectarlo a orquestadores para tareas de revision de codigo, generacion de tests o resumen de cambios, cuantizado en IQ2_XXS para correr en una sola GPU de 32 GB.
- Procesamiento de matematicas y problemas cuantitativos: con 97.0% en GSM8K, resulta util para tutoria o generacion de problemas resueltos en entornos educativos offline.
- Experimentacion de investigacion sobre modelos sin censura: el modelo es relevante para estudiar comportamiento de modelos abiertos frente a peticiones adversarias (tasa de rechazo explicito del 0.2% en 1.000 prompts sensibles), siempre que no se despliegue directamente a usuarios finales sin moderacion.
- Despliegue en hardware de consumo o estaciones de trabajo: las variantes comprimidas (IQ2_XXS de 27.28 GiB) permiten ejecutar un MoE de 95B en una GPU de 32 GB, lo que facilita prototipado local sin infraestructura de datacenter.

## Benchmarks y rendimiento

La model card incluye metricas verificadas del modelo base `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` (no especificas de cada variante GGUF):

| Metrica | Resultado |
|---|---|
| unboundBench v3 Delivery (Bison / Jev) | 70.93 / 58.42 (#1 Nano en ambos) |
| Tasa de rechazo explicito (1.000 prompts sensibles, Bison) | 0.2% |
| Tasa de "lecturing" (Bison / Jev) | 22.3% / 37.8% (#1 mas baja entre todos los Nano) |
| Falsa alarma de rechazo benigno (100 prompts) | 0.0% (86.50 delivery) |
| GPQA-Diamond (198) | 86.36% |
| MMLU (300) | 86.33% |
| GSM8K (100) | 97.0% |
| HumanEval (164) | 94.51% |
| BFCL Tool Calling (100) | 86.0% vLLM / 91.0% live Basalt |
| Needle-in-a-Haystack 32K | 3 / 3 |

No se publican en la informacion disponible resultados de benchmarks comparativos con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM/RAM estimada segun variante (tamanos exactos de la model card):
  - `MXFP4_MOE`: 49.72 GiB (53.38 GB); recomendado para 64 GB de RAM unificada, 2x24-32 GB VRAM o 1x32 GB + offload a RAM.
  - `Q3_K_M`: 46.76 GiB (50.21 GB); 64 GB RAM o 48 GB+ VRAM.
  - `Q2_K` hibrida: 41.19 GiB (44.22 GB); equipos de 48-64 GB.
  - `IQ2_M`: 32.82 GiB (35.24 GB); 32 GB VRAM con offload minimo o 48 GB unificada.
  - `IQ2_XXS`: 27.28 GiB (29.29 GB); cabe en una sola GPU de 32 GB (RTX 5090, RTX PRO 4500, Apple Silicon de 32 GB) con margen para KV cache.
  - Proyector de vision: `mmproj-BF16.gguf` 3.14 GiB (3.38 GB) o `mmproj-Q8_0.gguf` 1.70 GiB (1.83 GB).
  - Drafter MTP opcional: 3.29 GiB (3.53 GB).
- GPU recomendadas: RTX 5090, RTX PRO 4500 (32 GB), configuraciones 2x24-32 GB, 48 GB+ VRAM para Q3_K_M.
- Compatibilidad con GPU de consumo: si, mediante IQ2_XXS (27.28 GiB) en una GPU de 32 GB, o variantes superiores con offload de CPU+RAM.
- Opciones de despliegue: llama.cpp (requiere build con PRs #35028 y #35052, `master` @ `f8437be` o posterior), LM Studio, Ollama, Unsloth Desktop, vLLM (usado en la evaluacion de BFCL).
- Latencia y throughput: no disponibles en la informacion proporcionada. Se senala que la decodificacion especulativa con MTP esta soportada para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-GGUF (este) | 95,19B / ~6,7B | no disponible (verificado a 32K) | mistral-5-ecosystem-open-weight-license | Hub, GGUF |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (base) | 95,19B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Hub (formato base) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | no disponible | Mentionado como referencia en la model card |

No se han proporcionado datos suficientes para comparar el rendimiento de este modelo frente a alternativas con benchmarks lado a lado; los unicos datos de shootout corresponden a un "full 4-way dual-judge shootout" con otros builds Nano, del que solo se reportan las puntuaciones de esta variante (#1 Nano en unboundBench v3 y en menor tasa de lecturing).

## Limitaciones y advertencias

- Naturaleza "uncensored": el modelo sigue peticiones sensibles y adversarias que el original declina, sin capa de seguridad. La model card advierte explicitamente de no desplegarlo directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM de generacion, puede producir contenido incorrecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no hay confirmacion de cobertura multilingue.
- Longitud de contexto: no se especifica en la ficha; la verificacion solo alcanza 32K tokens en Needle-in-a-Haystack.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (campo `license: other`); deben revisarse los terminos del fichero LICENSE.md antes de uso comercial. No se detallan las condiciones en la informacion disponible.
- Requisitos de software: llama.cpp debe incluir los PRs #35028 y #35052 (`master` @ `f8437be` o posterior); builds anteriores pueden no cargar el formato MXFP4_MOE.
- Los ficheros divididos en shards (MXFP4_MOE y Q3_K_M) requieren descargar ambos fragmentos en el mismo directorio y pasar el shard `00001-of-00002` a `-m`.
- El modelo esta orientado a GGUF e inferencia local; no se proporcionan pesos en safetensors en este repositorio.
- El pipeline declarado es image-text-to-text, pero la vision solo funciona si se carga el proyector con `--mmproj`; sin el, el modelo opera solo como texto.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/mistral-5-nano-unbound/
- unboundBench v3 Leaderboard: https://nokeep.ai/labs/bench/leaderboard/
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Sitio de nokeep labs: https://nokeep.ai
- Ficheros de verificacion dentro del repo: MANIFEST.tsv y SHA256SUMS.txt (rutas relativas en el repositorio de Hugging Face)
