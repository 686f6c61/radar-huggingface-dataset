# s1mply-parad0x1cal/Qwen3.5-27B-IDP-PDX

## Resumen

Qwen3.5-27B-IDP-PDX es un contenedor `.pdx v2` (formato propietario de Paradox Engine) que empaqueta una version comprimida del checkpoint Qwen/Qwen3.5-27B, un modelo de lenguaje de 27.000 millones de parametros desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El contenedor, publicado por el usuario s1mply-parad0x1cal, aplica una compresion de pesos IDP-Trellis de 3,11 bits por peso (bpw) que reduce el checkpoint de 16,00 bpw (BF16) a 10,77 GB, con una perdida de fidelidad medida de 0,01173 nats de KL medio frente a BF16.

El modelo base Qwen3.5-27B emplea una arquitectura hibrida GDN (Gated DeltaNet) mas GQA (Grouped-Query Attention), y este contenedor esta disenado para ejecutarse con el runtime `paradox-run` (>=0.5.1) sobre una arena GPU estatica de 13,71 GB, permitiendo contexto completo de 65.536 tokens en una GPU de 16 GiB (probado en RX 6900 XT, gfx1030). La relevancia del proyecto radica en su estrategia de despliegue: mediante verificacion especulativa Hot K=6 alcanza 93,19 tok/s a 4.096 tokens de contexto y 63,33 tok/s a 65.536, con una telemetria de energia de 4,5750 J/tok.

Es importante senalar que este contenedor no es un GGUF para llama.cpp, Ollama o LM Studio, ni un checkpoint compatible con Hugging Face Transformers o vLLM. Requiere exclusivamente el runtime `paradox-run`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GDN (Gated DeltaNet) + GQA (Grouped-Query Attention) |
| Parametros totales | 27.000 millones (modelo base Qwen3.5-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IDP-Trellis a 3,11 bpw (rango 2,77-3,12 bpw); contenedor `.pdx v2` de 10,77 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (formato propietario de Paradox Engine; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B utiliza una arquitectura hibrida que combina Gated DeltaNet (GDN) con Grouped-Query Attention (GQA). El contenedor `.pdx v2` aplica una compresion ahead-of-time de pesos mediante IDP-Trellis en el rango de 2,77 a 3,12 bpw, reduciendo el checkpoint BF16 de 16,00 bpw a 10,77 GB. La compresion es explicitamente lossy respecto a BF16, con un KL medio de 0,01173 nats frente a BF16 y 0 flips de alta confianza sobre 12.552 tokens evaluados (frente a 6 flips de la alternativa `UD-IQ3_XXS.gguf` de llama.cpp).

La innovacion tecnica principal es la verificacion especulativa Hot K=6, que proporciona paridad exacta con la distribucion objetivo tanto en decodificacion greedy como estocastica respecto a K=0, multiplicando el throughput por 2,51-2,63x a contextos largos. El runtime `paradox-run` permite ademas `PDXE_HOST_Q4`, `--pdxe-demand-paged` y `--pdxe-vram` a partir de la version 0.5.3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto, razonamiento y codigo (HumanEval 94,51% pass@1, 155/164).
- Matematicas: GSM8K 98,00% exact match sobre test[0:100] en modo no-think.
- Tool calling / function calling: ToolUse-24 con 100,00% (24/24, incluyendo 18 llamadas y 6 abstenciones).
- Razonamiento agente multi-paso.
- Contexto largo de 65.536 tokens con throughput sostenido (63,33 tok/s en Hot K=6 greedy).
- Decodificacion especulativa Hot K=6 con verificacion exacta de la distribucion objetivo.
- Modo no-think (los benchmarks reportados se ejecutan con T=0 y no-think).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion: con un 94,51% de pass@1 en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para generacion y revision de codigo asistida.
- Razonamiento matematico automatizado: el 98% de exact match en GSM8K lo hace adecuado para tutoria o resolucion de problemas aritmeticos en entornos educativos.
- Agentes con tool calling: el 100% en ToolUse-24 (18 llamadas y 6 abstenciones) lo posiciona para flujos agenticos que requieren decidir cuando invocar herramientas y cuando abstenerse.
- Procesamiento de documentos largos: los 65.536 tokens de contexto permiten analizar contratos, informes o bases de codigo completas en una sola pasada, con throughput de 63,33 tok/s en Hot K=6.
- Despliegue en hardware de consumo: la arena estatica de 13,71 GB cabe en una GPU de 16 GiB (probado en RX 6900 XT), habilitando inferencia local de un modelo de 27B en equipos de gama alta de consumo.
- Servicios de inferencia con control de energia: la telemetria de 4,5750 J/tok (4,1955 J/tok greedy) y el ajuste de potencia en reposo (4,894 W en GTX 1070 FE) permiten operar workers residentes con bajo consumo.
- Evaluacion y benchmarking reproducible: el flujo con `paradox-probe` y verificacion SHA256 permite auditar la fidelidad de la compresion frente a BF16.

## Benchmarks y rendimiento

| Benchmark / Metrica | Qwen3.5-27B-idp-v2 (10,77 GB, 3,11 bpw) | llama.cpp UD-IQ3_XXS.gguf (12,00 GB) |
|---|---:|---:|
| KL medio sellado (16.384 tokens, BF16\|\|Modelo) | 0,01173 nats | 0,02200 nats |
| Flips de alta confianza (p > 0,90) | 0 / 12.552 (0,000%) | 6 / 12.552 (0,048%) |
| Perplejidad WikiText-2 (ctx=512) | 7,7156 | 7,4141 |
| HumanEval (pass@1, T=0, no-think) | 94,51% (155/164 a 79,7 tok/s) | no disponible |
| GSM8K (test[0:100], exact match, T=0) | 98,00% (98/100 a 78,1 tok/s) | no disponible |
| ToolUse-24 (18 llamadas + 6 abstenciones) | 100,00% (24/24) | no disponible |

Throughput en RX 6900 XT (gfx1030):

| Contexto | K=0 greedy | Hot K=6 greedy | Hot K=6 estocastico (T=0,6, top_p=0,95) | Energia Hot K=6 |
|---:|---:|---:|---:|---:|
| 4.096 | 26,44 tok/s | 93,19 tok/s | — | — |
| 32.768 | 25,19 tok/s | 70,52 tok/s | 65,01 tok/s (2,63x) | — |
| 65.536 | 23,24 tok/s | 63,33 tok/s | 58,12 tok/s (2,51x) | 4,5750 J/tok (4,1955 J/tok greedy) |

## Requisitos de hardware

- VRAM para inferencia: arena GPU estatica de 13.705.961.472 bytes (13,71 GB) para contexto completo de 65.536 tokens, con `alloc=1, free=1` y 0 B de spill a GTT.
- GPU probada: AMD RX 6900 XT (gfx1030, 16 GiB). Tambien se reporta un worker residente en NVIDIA GTX 1070 FE (sm_61) con arena de 5,17 GiB y CUDA Graphs.
- Cabe en GPU de consumo de 16 GiB; no se dispone de datos para GPUs de menor VRAM.
- Opciones de despliegue: exclusivamente `paradox-run` >=0.5.1 (>=0.5.3 para `PDXE_HOST_Q4`, `--pdxe-demand-paged` y `--pdxe-vram`). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni Hugging Face Transformers.
- Latencia y throughput: 93,19 tok/s a 4.096 tokens y 63,33 tok/s a 65.536 en Hot K=6 greedy sobre RX 6900 XT; 26,44 y 23,24 tok/s en K=0 greedy.
- Consumo en reposo: 4,894 W en GTX 1070 FE con driver NVIDIA 580.196.07, tras transicion P2->P5->P8 en 23,02 s. En drivers 590+ puede requerirse `CUDA_DISABLE_PERF_BOOST=1` y `CUDA_DROP_TO_IDLE=1000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen3.5-27B-IDP-PDX | 27B | 65.536 | `.pdx v2` (10,77 GB, 3,11 bpw) | Apache 2.0 | KL 0,01173; HumanEval 94,51%; GSM8K 98% |
| Qwen3.5-27B (BF16) | 27B | 65.536 | safetensors BF16 (16,00 bpw) | Apache 2.0 | Referencia de fidelidad (KL 0) |
| llama.cpp UD-IQ3_XXS.gguf | 27B (derivado) | no disponible | GGUF (12,00 GB) | Apache 2.0 (heredada) | KL 0,02200; WikiText-2 7,4141 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye datos de modelos alternativos de otros desarrolladores. Frente a la cuantizacion GGUF de llama.cpp, el contenedor `.pdx v2` ofrece menor KL (0,01173 frente a 0,02200) y cero flips de alta confianza, a costa de un formato propietario y una perplejidad ligeramente superior en WikiText-2 (7,7156 frente a 7,4141).

## Limitaciones y advertencias

- La compresion IDP-Trellis es lossy respecto a BF16; el termino "lossless" solo aplica a la verificacion especulativa Hot K=6 y a la transcodificacion `.pdx v1 -> v2`.
- El formato `.pdx v2` es propietario y requiere `paradox-run`; no es compatible con llama.cpp, Ollama, LM Studio, Transformers ni vLLM. Esto limita la portabilidad y el ecosistema de herramientas disponibles.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `paradox-run` tiene su propia licencia y requisitos de version que deben verificarse.
- Los benchmarks reportados (HumanEval, GSM8K, ToolUse-24) se ejecutan en modo no-think y T=0; el rendimiento en modo thinking o con temperatura mayor no esta documentado.
- El ajuste de potencia en reposo puede requerir variables de entorno externas en drivers NVIDIA 590+ (Ada/Blackwell).
- El modelo base Qwen3.5-27B no dispone de informacion publica en esta ficha sobre datos de entrenamiento, composicion del dataset o tecnicas de alineacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen3.5-27B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio Paradox Engine: https://github.com/s1mply-parad0x1cal/paradox-engine
- Documentacion de evaluacion de calidad: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/quality-evaluation.md
- Documentacion de ajuste de potencia: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/power-tuning.md
