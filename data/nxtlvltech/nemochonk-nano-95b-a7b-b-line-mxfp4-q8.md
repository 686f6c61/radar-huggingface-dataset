# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8

## Resumen

NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8 es un pack de pesos cuantizado, creado por el usuario nxtlvltech, del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral AI. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada ("B-Line") que combina los expertos MoE en MXFP4 nativo de OCP (copias bit a bit del checkpoint original) con un tronco denso cuantizado a Q8_0, routers e indexadores DSA en BF16 exacto y normativas en F32. Su objetivo es ejecutar este modelo MoE de 95B parámetros (7B activos) en configuraciones de 2 o 4 GPU Intel Arc Pro B70 de 32 GiB, manteniendo una fidelidad prácticamente idéntica a la referencia BF16.

La relevancia de esta ficha radica en la ingeniería de despliegue: el pack reduce los bytes activos por token decodificado un 42,4 % (de 8,512 a 4,906 GiB/token) respecto al baseline MXFP4 con tronco BF16, lo que eleva el techo de ancho de banda de memoria en 1,74× sin pérdida medible de calidad (KL medio de 0,00467 frente a 0,00463 del baseline). Además, incluye un sidecar MTP opcional para decodificación especulativa nativa de 3 pasos, que eleva el throughput un 11,6 % en modo sampling. El repositorio pesa 55,1 GB en disco y está verificado criptográficamente mediante SHA256SUMS (37/37 archivos raíz y 2/2 del sidecar MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (28 capas MoE, 512 expertos enrutados por capa, 14.336 expertos totales) con indexador DSA disperso y trunk denso |
| Parametros totales | 95B (según denominación del modelo base) |
| Parametros activos | 7B (A7B, según denominación del modelo base) |
| Longitud de contexto | no disponible (las pruebas de KV mencionan 16K en una topología concreta; no se publica valor oficial del modelo) |
| Tipos de cuantizacion | MXFP4 nativo OCP (expertos, e2m1 + escalas ue8m0), Q8_0 (trunk denso, embeddings y head), BF16 (routers MoE e indexadores DSA), F32 (normas y sesgos 1D) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (expertos MXFP4 por capas + trunk.safetensors + sidecar mtp/), con SHA256SUMS y pack-validation.json |

## Arquitectura y entrenamiento

Este repositorio no contiene un entrenamiento propio: es una re-cuantización verificada del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview. La arquitectura subyacente es un transformer de mezcla de expertos con 28 capas MoE, cada una con 512 expertos enrutados (57.344 tensores de expertos en total), un tronco denso de 376 proyecciones 2D más embeddings de tokens y cabeza de salida, y un mecanismo de atención dispersa DSA cuyos tensores indexadores se conservan en BF16 exacto. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

Las innovaciones técnicas del pack son de ingeniería de despliegue: (1) los expertos MoE son copias byte-exactas del MXFP4 nativo de Mistral, verificadas por SHA-256 capa a capa (28/28), sin pérdida de re-cuantización; (2) los routers MoE presentan diferencia máxima absoluta de 0,00e+00 respecto a la referencia; (3) incluye un sidecar MTP opcional de 1,675 GiB con 512 expertos MXFP4 bit-exactos para decodificación especulativa nativa de 3 pasos integrada en el runtime; (4) la precisión se valida con un harness kl2k-full de 192 filas de logits sobre vocabulario completo de 262.144 tokens, más una suite de paridad greedy de 8 prompts y 48 tokens.

## Capacidades

- Generación de texto general en diez idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino).
- Razonamiento y generación de código heredados del modelo base NemoChonk-Nano-95B-A7B-Preview (la suite de evaluación incluye prompts de código, como p07-quicksort).
- Soporte de entrada multimodal de imagen mediante el pack complementario de torre de visión NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8 (1,684 GiB, ejecutable en GPU o con offload a CPU sin VRAM).
- Decodificación especulativa nativa de 3 pasos mediante el sidecar MTP opcional.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de thinking mode o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU Intel Arc Pro B70: el pack está diseñado específicamente para 2× B70 (64 GiB), donde ocupa 24,82 GiB por tarjeta en modo solo texto, dejando 6,3–7,2 GiB por tarjeta para KV cache.
- Inferencia de contexto largo en 4× B70 (128 GiB): con 12,41 GiB por tarjeta quedan más de 19 GiB libres por GPU para KV cache de contexto largo o múltiples slots concurrentes.
- Servicios de generación de texto con alto throughput: el runtime medido alcanza 102–111 tok/s en 2× B70 sin MTP y hasta 120 tok/s con decodificación especulativa MTP, adecuado para serving interactivo.
- Prefill de documentos grandes: se han medido 2.285,9 tokens/s de prefill en la topología de 2× B70, útil para ingesta rápida de contextos de 16K.
- RAG y verificación de recuperación: la suite de validación incluye una prueba de aguja (needle) de 4,6K tokens superada, indicativo de uso en pipelines de recuperación de información.
- Vision-language en hardware limitado: combinando este pack con el sidecar de visión de 1,684 GiB (con opción de offload a CPU sin VRAM) se puede montar un sistema multimodal en las mismas GPU Arc.
- Auditoría de integridad de pesos: el pack incluye SHA256SUMS completos y pack-validation.json, útil para entornos que exigen trazabilidad criptográfica de los pesos desplegados.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantización medidos con el harness kl2k-full (192 posiciones, vocabulario completo de 262.144 tokens) y suite de paridad greedy de 8 prompts contra la referencia BF16 (ref_ppl = 4,5624):

| Variante | Tamano texto (GiB) | Activos/token (GiB) | KL_all medio | KL_all mediana | Top-1 agree | PPL (all) | PPL (code) | PPL (prose) | Paridad greedy | 48/48 exacto vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | — | — | 0,00000 | 0,00000 | 100,00 % | 4,5624 | — | — | 7/8 | 8/8 |
| MXFP4_REF (trunk BF16) | 53,945 | 8,512 | 0,00463 | 0,00087 | 98,96 % | 4,6681 | 2,4661 | 8,8365 | 7/8 | 5/8 |
| B-Line MXFP4-Q8 (este pack) | 49,636 | 4,906 | 0,00467 | 0,00089 | 97,40 % | 4,6741 | 2,4732 | 8,8336 | 7/8 | 5/8 |

Benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados en la información disponible.

Throughput medido en vivo (B-Line v1.4.2-rc1, FAULT_DELTA = 0, 28/28 expertos MXFP4 nativos, vía xenithium-server):

| Topologia | Modo / KV / contexto | Carga fria | tok/s (temp=1,0, p=0,95) | tok/s (greedy) | VRAM max/tarjeta |
|---|---|---:|---:|---:|---:|
| 2× Arc Pro B70 (TP2) | Plain (16K, int8-v4) | 17,42 s | 102,27 | 111,02 | 25,081 GiB (6,22 GiB libres) |
| 2× Arc Pro B70 (TP2) | MTP nativo 3 pasos (--drafter 1 --mtp-depth 3) | 20,48 s | 114,09 (+11,6 %) | 120,19 (+8,3 %) | 26,029 GiB (5,27 GiB libres) |

Prefill medido: 2.285,9 tokens/s en 2× B70; prueba de aguja de 4,6K tokens superada.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,82 GiB por tarjeta en modo solo texto con 2× B70 (25,66 GiB con MTP en GPU); 12,41 GiB por tarjeta con 4× B70 (12,83 GiB con MTP). Total del payload de texto: 49,636 GiB; con sidecar MTP: 51,311 GiB (51,343 GiB en disco con tokenizador y metadatos).
- GPU recomendadas: Intel Arc Pro B70 (32 GiB) en configuraciones de 2× (TP2) o 4×. Este pack está construido para la línea Intel Arc ("B-Line"); el uso en NVIDIA o AMD no está documentado en la información disponible.
- Consumer GPU: cabe en 2× Intel Arc Pro B70, que son tarjetas de gama pro-consumer; no hay mediciones publicadas para RTX 4090 ni similares.
- Opciones de despliegue: xenithium-server (runtime con el que se han hecho las mediciones, con soporte de MTP nativo y graphs). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible; el formato de expertos MXFP4 nativo con trunk Q8_0 es específico de este ecosistema.
- Latencia y throughput: 102–111 tok/s (2× B70, TP2), hasta 120 tok/s con MTP de 3 pasos; prefill de 2.285,9 tok/s; carga en frío de 17–20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8 (este pack) | 95B (7B activos) | no disponible | safetensors MXFP4 + Q8_0 | mistral-5-ecosystem-open-weight-license | Optimizado para 2×/4× Intel Arc Pro B70, MTP opcional |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B (7B activos) | no disponible | MXFP4 nativo (según la model card) | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral; ocupa 53,945 GiB en variante MXFP4_REF con trunk BF16 |
| nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8 | no disponible (torre de visión compacta) | no disponible | Q8 | other | Pack complementario de visión de 1,684 GiB para entrada de imagen |

Comparativa con modelos de otras familias (Qwen, Llama, DeepSeek) de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base de Mistral, sobre el que no se ofrecen datos de sesgo.
- Riesgo de alucinación: inherente al modelo base; la cuantización de este pack es prácticamente lossless (KL de 0,00467), pero no elimina el riesgo de alucinación del modelo subyacente.
- Limitaciones de contexto: la longitud de contexto oficial no está disponible; las mediciones publicadas usan ventanas de 16K con KV int8-v4 en la topología de 2× B70.
- Restricciones de licencia: se distribuye bajo mistral-5-ecosystem-open-weight-license (etiquetada como "other"); conviene revisar el LICENSE.md para conocer los términos exactos de uso comercial antes de desplegar en producción.
- Caveats de producción: el pack está optimizado y medido exclusivamente sobre Intel Arc Pro B70 con el runtime xenithium-server; no hay garantías documentadas para otras GPU o runtimes. El repositorio tiene 0 descargas y 0 likes registrados, lo que indica adopción mínima y ausencia de validación comunitaria. La prompt p07-quicksort falla una regex de palabras clave incluso en la referencia BF16 (techo de 7/8), lo que sugiere cautela al usar métricas de paridad greedy como criterio absoluto de calidad.
- Los datos de parámetros (95B totales, 7B activos) provienen de la denominación del modelo base; no se publican cifras exactas de parámetros en la model card.

## Enlaces

- Ficha del pack cuantizado: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack de visión complementario: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8
- Documentación de condiciones de release (GitHub): https://github.com/nxtlvlyt/b-line/blob/main/docs/RELEASE-CONDITIONS.md
- Paper, blog o demo del modelo base: no disponibles en la información proporcionada.
