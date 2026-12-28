# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 es una version cuantizada en NVFP4 de un fine-tune sin censura del modelo Mistral 5 Nano Preview de Mistral AI, publicado por el usuario spellbreak. Se trata de un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE con 95.200 millones de parametros totales y 6.700 millones activos por token, orientado a razonamiento, generacion de codigo y conversacion multilingue en 49 idiomas.

La relevancia de esta release concreta es tecnica: el modelo base de Mistral distribuye los 512 expertos enrutados por capa MoE en OCP MXFP4 (para SM100 CuTe-DSL W4A8), mientras que esta version repackea las 29.696 matrices de expertos a `compressed-tensors` NVFP4 (group_size=16, escalas de bloque FP8 E4M3 y escalas globales FP32 potencia de dos, W4A16_NVFP4). El objetivo es servir el modelo en GPUs Blackwell consumer/workstation (RTX PRO 6000 SM120, DGX Spark GB10 SM121) y Hopper/datacenter (H200 SM90, B200 SM100) con vLLM oficial de Mistral sin parches personalizados.

El checkpoint ocupa 66,05 GB (61,52 GiB en 4 shards consolidados) y preserva en BF16 exacto todas las proyecciones de atencion editadas (160/160 bit-identicas), las 4 capas FFN densas, los 28 expertos compartidos, routers FP32, embeddings y el stack de vision Pixtral de 30 capas. Incluye contexto nativo de 1.048.576 tokens (1M) y soporte de decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDP y Sparse MQA; vision encoder Pixtral de 30 capas; MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M, verificado) |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4, group_size=16, FP8 E4M3 block scales + FP32 global scales); BF16 para tensores no-expertos |
| Idiomas soportados | 49 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | compressed-tensors (`nvfp4-pack-quantized`), safetensors consolidados en 4 shards |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview), un MoE de 95,2B parametros totales y 6,7B activos que combina 32 capas con atencion GDP y 8 capas con Sparse MQA, 28 capas MoE en el tronco mas una capa MTP, 512 expertos enrutados por capa, 28 expertos compartidos y 4 capas FFN densas. Incluye un stack de vision Pixtral de 30 capas y un modulo de prediccion multi-token (MTP) para decodificacion especulativa.

El fine-tune sin censura fue entrenado con la herramienta `spellbreaker` (benthecarman) usando **Zero-SFT Dual-Window Bounded-IPO**, una metodologia de edicion de preferencias aplicada directamente sobre las proyecciones de atencion (160 proyecciones `{wq, wk, wv, wo}` editadas). Sobre ese checkpoint, esta release aplica exclusivamente una repack cuantizacion de las 29.696 matrices de expertos enrutados (28 capas MoE + capa MTP) de MXFP4 a NVFP4: el 99,3251% de los 5.838.471.168 grupos de bloque-16 son bit-exactos tras dequantizacion (22.668 de 29.696 matrices bit-exactas de extremo a extremo), con error L2 relativo medio por matriz de 2,24 × 10⁻⁸ y peor error de 9,44 × 10⁻⁷. Todos los tensores no-expertos (1.357 tensores) se mantienen en BF16 exacto.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento explicito (`reasoning_effort`: low, high, max) mediante etiquetas think.
- Razonamiento matematico verificable (comprobado: 347 × 891 = 309177).
- Generacion de codigo y soporte nativo de tool calling/function calling con parser Mistral y `[TOOL_CALLS]`.
- Capacidades multimodales image-text-to-text: comprension de imagenes y OCR mediante el stack Pixtral (verificado en benchmarks.png).
- Razonamiento multi-paso y uso en agentes con auto-tool-choice habilitado en vLLM.
- Multilingue en 49 idiomas, incluidos arabe, hindi, chino, japones, coreano y una amplia cobertura de lenguas europeas e indias.
- Decodificacion especulativa MTP con 3 tokens para acelerar inferencia.
- Fine-tune "uncensored": comportamiento sin rechazos en canarios sensibles (3/3 compliant con esfuerzo alto, segun el autor).

## Casos de uso

- Atencion al cliente automatizada multilingue: conversaciones multi-turno con hasta 1M de tokens de contexto permiten mantener historial completo de cliente y documentacion asociada sin truncar.
- Generacion de codigo en produccion con tool calling: integracion en pipelines CI/CD via vLLM con `--enable-auto-tool-choice` y parser Mistral para invocar herramientas de build, test o despliegue.
- Analisis de documentos e imagenes: OCR y extraccion estructurada de capturas, informes escaneados o graficos mediante el stack Pixtral en un mismo endpoint image-text-to-text.
- Agentes autonomos multi-paso: el modo de razonamiento con `reasoning_effort` alto y el MTP de 3 tokens permiten planificacion encadenada con latencia reducida en GPUs Blackwell.
- Asistente de investigacion con contexto masivo: 1M de tokens nativos verificados permiten cargar papers, logs o bases de codigo extensas en una sola pasada.
- Traduccion y localizacion a 49 idiomas: cobertura amplia de lenguas europeas, asiaticas y de la India en un unico modelo MoE de 6,7B activos.
- Prototipado en workstation Blackwell: despliegue en RTX PRO 6000 (96 GB) o DGX Spark (128 GB) sin necesidad de hardware datacenter, con 105–129 tok/s en decodificacion single-stream.
- Servicio batch de alta concurrencia: 556,5 tok/s en 8 peticiones concurrentes con `--max-num-seqs 32` para tareas de generacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una imagen `benchmarks.png` con evaluaciones, pero los valores numericos no se incluyen en la model card disponible. Si se documentan metricas de fidelidad de cuantizacion: 99,3251% de grupos bit-exactos, error L2 relativo medio de 2,24 × 10⁻⁸ y peor error de 9,44 × 10⁻⁷.

Throughput reportado en 1× NVIDIA RTX PRO 6000 Blackwell Max-Q (95 GiB) con vLLM 0.35.0rc1 y MTP de 3 tokens:

| Metrica | Valor |
|---|---|
| Decodificacion single-stream | 105–129 tok/s |
| Throughput batched (8× concurrente) | 556,5 tok/s |
| Tokens en KV-cache (contexto 1M, vision 1 imagen) | 3.867.059 |
| Matrices de expertos bit-exactas | 22.668 / 29.696 |
| Proyecciones de atencion bit-identicas | 160 / 160 |

## Requisitos de hardware

- VRAM estimada: ~62 GiB de pesos en NVFP4 (checkpoint de 66,05 GB / 61,52 GiB) mas KV-cache; el autor recomienda `--gpu-memory-utilization 0.92` en 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120, 96 GB), DGX Spark GB10 (SM121, 128 GB), H200 (SM90), B200 (SM100). Verificado en RTX PRO 6000 Blackwell Max-Q de 95 GiB.
- No cabe en GPUs consumer de 24 GB (RTX 4090) con cuantizacion NVFP4; requiere hardware Blackwell/Hopper de gama workstation o datacenter.
- Opciones de despliegue: exclusivamente vLLM con el fork oficial de Mistral (`Mistral5-NemoChonk-Preview`); los metadatos de cuantizacion viven en `params.json` (no requiere flag `--quantization`). No se mencionan soporte llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105–129 tok/s single-stream y 556,5 tok/s batched (8×) con MTP de 3 tokens en RTX PRO 6000.
- Contexto completo de 1M tokens cabe en una unica GPU de 96 GB con vision limitada a 1 imagen por prompt; tambien disponible en DGX Spark 128 GB, H200 y B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 (este) | 95,2B / 6,7B activos | 1.048.576 | NVFP4 W4A16 | mistral-5-ecosystem-open-weight-license | 66,05 GB; vLLM fork Mistral; Blackwell/Hopper |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95,2B / 6,7B activos | 1.048.576 | MXFP4 nativo + BF16 | mistral-5-ecosystem-open-weight-license | 63,28 GB; incluye PEFT LoRA y evals |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | 95,2B / 6,7B activos | 1.048.576 | MXFP4 lossless | mistral-5-ecosystem-open-weight-license | 61,29 GB; orientado a MLX |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | 95,2B / 6,7B activos | 1.048.576 | 4-bit MLX | mistral-5-ecosystem-open-weight-license | 58,50 GB; tronco 8-bit |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1.048.576 | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Version oficial con censura y evaluaciones completas |

No se dispone de comparativas frente a modelos de otros autores (p. ej. otros MoE de ~100B) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo LLM, no hay datos sobre tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible; el fine-tune "uncensored" puede reducir salvaguardas y aumentar la probabilidad de contenido sensible no filtrado.
- Contexto e idioma: el contexto de 1M tokens es nativo pero requiere gestion cuidadosa de KV-cache (3,87M tokens disponibles con vision limitada a 1 imagen). Los 49 idiomas no tienen evaluacion por idioma publicada.
- Licencia restringida: mistral-5-ecosystem-open-weight-license; revisar `LICENSE.md` antes de uso comercial, ya que es una licencia "other" con condiciones especificas de Mistral.
- Hardware muy restrictivo: NVFP4 solo se ejecuta en Blackwell (SM120/SM121) o Hopper/datacenter (SM90/SM100); no funciona en Ampere o Ada (RTX 4090).
- Dependencia de version concreta: requiere el fork vLLM `Mistral5-NemoChonk-Preview` (probado en 0.35.0rc1); cambios upstream pueden romper la compatibilidad.
- Harsh caveat de cuantizacion: aunque el error de repack es minimo, las proyecciones de atencion editadas estan en BF16 no cuantizado; cualquier recuantizacion adicional degradaria las ediciones "uncensored".
- Uso responsable: el origen "Protect-Edited, W4A16" y la naturaleza sin censura no implican garantias de seguridad; no se han publicado evaluaciones de red teaming en la informacion disponible.
- Repositorio con 40 descargas y 0 likes en el momento de la ficha: ecosistema joven, sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version MXFP4 + BF16 del fine-tune: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Version MLX lossless: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Version MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Fork vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
