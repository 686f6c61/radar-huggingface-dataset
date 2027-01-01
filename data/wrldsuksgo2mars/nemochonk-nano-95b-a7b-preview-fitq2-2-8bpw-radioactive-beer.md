# wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-radioactive-beer

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-radioactive-beer es una cuantización de precisión mixta del modelo multimodal MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario wrldsuksgo2mars mediante el formato FITQ 2.0 desarrollado por Morrowmake. El checkpoint comprime los pesos del modelo base hasta una media de 2,80 bits por peso (bpw), reduciendo el peso total en GPU a 34,64 GiB (32,23 GiB de decodificador más codificador de visión y drafter MTP) frente a los 37,229 GB en disco.

La relevancia de esta variante radica en la técnica de calibración de sensibilidad denominada "Radioactive Beer", que introduce una perturbación de Stein con signo Rademacher sobre el gradiente de Fisher durante la pasada de retropropagación empleada para estimar la salida H_out, combinada con una calibración inline de sigma_l. Según la model card, frente a la variante `-auto` de igual tamaño de bytes, mantiene o mejora métricas de fidelidad (Top-1 93,55 %, PPL 6,4010 en QuantMark) y reduce las inversiones de router y la KL en dominios clave como código, STEM y contextos largos de 8K-16K.

El modelo conserva la arquitectura MoE del base, con 10.184.054.973 parámetros en los metadatos del Hub y capacidad multimodal image-text-to-text (codificador de visión Pixtral incluido), además de un drafter MTP y cuantización de activaciones dinámica A8 por bloques de 128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal con decodificador transformer; incluye codificador de visión Pixtral y drafter MTP |
| Parametros totales | 10.184.054.973 (metadatos Hub); el nombre comercial indica 95B, no verificado en la informacion proporcionada |
| Parametros activos | 7B segun el nombre del modelo (A7B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 con codigos mixtos: fq1p25, fq1p5, fq1p75, fq2, fq2p5, fq3, fq3p5, fq4, fq4p5, fq5, fq5p5, fq6 y plain8; cuantizacion de activaciones Block-128 dinamica A8 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (section 2 exige licencia comercial separada con Mistral a ciertos negocios) |
| Formato de pesos | safetensors (12 shards, FITQ 2.0, tile_order input_major); tamano en disco 37,229 GB (34,65 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Mistral, con 28 capas MoE segun los diagnosticos de enrutamiento de la model card, y capacidad image-text-to-text. La cuantizacion FITQ 2.0 aplica una asignacion natural de bits con fq6 en la cabeza LM, 2,71 bpw en los expertos enrutados y 2,91 bpw efectivo en el decodificador. Se integran ademas un codificador de vision Pixtral cuantizado a fq6 y un drafter MTP (fq6 en el core, fq3 en los expertos, con mtp_linear.weight en BF16 exacto).

El metodo "Radioactive Beer" (exact_renorm, r=1) anade una perturbacion Rademacher de signo medio cero al gradiente de Stein durante la pasada `fisher_sens --emit-hout`, empleando deltas de intercambio top-K con renorm exacta y calibracion sigma_l inline (r=0,9960 frente a la verdad empírica cuantizada en las 28 capas MoE). La calibracion se realizo con el panel `wrldsuksgo2mars/agentic-quant-panel-fitq-v1` (256 filas x 2048, P=4, seed=0). No se mencionan datos de entrenamiento adicionales, fine-tuning con RLHF o DPO en la informacion disponible: el checkpoint es una cuantizacion del base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text con codificador Pixtral).
- Soporte de razonamiento con plantilla de chat (tokenizacion Tekken v15 verificada para turnos de no-reasoning, reasoning y tool-call).
- Soporte de tool calling segun la verificacion del chat template.
- Compatibilidad con paralelismo tensorial nativo TP=1 y TP=2.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Despliegue multimodal en servidor: el checkpoint combina decodificador, codificador de vision y drafter MTP en 34,64 GiB de pesos GPU, permitiendo inferencia image-text-to-text en una sola GPU de 40-48 GB con cuantizacion A8.
- Descripcion de imagenes y extraccion de informacion visual: el codificador Pixtral a fq6 permite tareas de captioning y VQA dentro del flujo conversacional.
- Razonamiento con tool calling y agentes: el chat template soporta turnos de tool-call, adecuado para pipelines que requieren invocar funciones externas.
- Decodificacion especulativa en produccion: el drafter MTP empaquetado (con pesos mtp_linear en BF16) permite acelerar la generacion en integraciones compatibles con MTP.
- Investigacion en cuantizacion: la ficha detalla codigos por capa y diagnosticos de router, util para reproducir el A/B frente a `-auto` y validar el impacto en KL de domino.
- Servicios bilingues/multilingues moderados: siempre que se valide el idioma, aunque la lista de idiomas no se publica.
- Inferencia de alto contexto moderado (8K-16K): los diagnosticos KL de la model card indican mejor comportamiento en ventanas 8K-16K con esta variante.

## Benchmarks y rendimiento

Comparativa A/B publicada en la model card frente a `-auto` (igual numero exacto de bytes: 34.603.898.238 B):

| Benchmark | Metrica | -auto (2.80 bpw) | radioactive-beer | Delta |
|---|---|---:|---:|---:|
| QuantMark [e,e,e] (10 dominios, 210 filas, pack 0e715b62) | Macro KL | 0.026151 | 0.026472 | +1.23% (p=0.168) |
| QuantMark | Fidelidad / Top-1 / PPL | 97.42% / 93.53% / 6.3928 | 97.39% / 93.55% / 6.4010 | -0.03 pp / +0.02 pp |
| QuantMark | realmark_sessions KL (Fid) | 0.083037 (92.03%) | 0.080090 (92.30%) | -3.55% (+0.27 pp) |
| FITQ A8 Eval (8 dominios, 288 docs, 247.6K tokens) | Pooled FwdKL | 0.020022 | 0.020010 | -0.06% (149/288 wins) |
| FITQ A8 Eval | Pooled / Macro RevKL | 0.020252 / 0.019111 | 0.020100 / 0.018956 | -0.75% / -0.81% |
| FITQ A8 Eval | Domain Geom / Core Geom KL | 0.016121 / 0.014098 | 0.016063 / 0.014045 | -0.36% / -0.37% |
| FITQ A8 Eval | Doc Macro / Equal-Domain Macro KL | 0.018765 / 0.018546 | 0.018981 / 0.018677 | +1.15% (p=0.763) / +0.71% |
| FITQ A8 Eval | Top-1 / High-Confidence Flips | 95.62% / 33 | 95.63% / 29 | +0.01 pp / -12.1% |
| FITQ A8 Eval | Key Domains (code / stem / agentic) | 0.01041 / 0.00947 / 0.01165 | 0.00979 / 0.00915 / 0.01143 | -5.92% / -3.39% / -1.86% |
| FITQ A8 Eval | Long Context (2K-8K / 8K-16K) | 0.014086 / 0.020214 | 0.013860 / 0.016285 | -1.61% / -19.44% |
| Empirical Routing Diag (55 filas, A8, 28 capas MoE) | Mean Flips/Tok (All / Early L05-25) | 0.6751 / 0.4755 | 0.6601 / 0.4507 | -2.21% / -5.21% (28/28 down) |
| Empirical Routing Diag | Routing KL Gap (Q_Q - Q_T_full) | 0.006294 (47.03%) | 0.005818 (44.54%) | -7.56% (Q_Q -2.40%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras corresponden a metricas de fidelidad de cuantizacion.

## Requisitos de hardware

- VRAM de inferencia estimada: pesos en GPU 34,64 GiB (32,23 GiB de decodificador + 1,20 GiB de vision + 1,21 GiB de MTP), mas memoria de activaciones y KV cache no especificada; en la practica, ~35-40 GiB.
- GPU recomendadas: A100 80 GB, H100 80 GB, A6000 48 GB o RTX 4090 24 GB no apta en una sola tarjeta (se requiere TP=2); TP nativo soportado: TP=1 y TP=2.
- Cabe en consumer GPU: no en RTX 4090 (24 GB) con los 34,64 GiB de pesos; si en GPUs workstation de 48 GB como RTX A6000.
- Opciones de despliegue: verificacion con `fitq verify .`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible (formato FITQ propietario, no GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cuant.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-radioactive-beer | 10.184.054.973 en metadatos (nombre 95B-A7B) | no disponible | Ver tabla de benchmarks (QuantMark Top-1 93,55%) | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto | identicos (34.603.898.238 B) | no disponible | Ligeramente inferior en KL de dominios clave y contexto largo | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | no disponible | no disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base de Mistral, hereda los sesgos del base.
- Alucinacion: el checkpoint es una cuantizacion agresiva (2,80 bpw medios, con codigos de hasta 1,25 bpw), lo que puede degradar la coherencia en dominios no cubiertos por el panel de calibracion; las metricas publicadas solo afirman fidelidad frente al original, no rendimiento absoluto.
- Contexto: no se documenta la longitud de contexto nativa; el analisis de calidad se limita a ventanas 2K-16K.
- Idiomas: no disponibles; la verificacion del tokenizador se limito a text-chat Tekken v15, sin lista de idiomas.
- Licencia: la seccion 2 de la Mistral 5 Ecosystem Open-Weight License obliga a algunos negocios a negociar una licencia comercial separada con Mistral antes de usar el modelo o sus derivados; verificar antes de uso comercial.
- Disponibilidad baja: 0 descargas y 0 likes, modelo publicado el 2027-01-01; no se recomienda para produccion sin validacion propia.
- Dependencia del stack FITQ: el formato FITQ 2.0 y el comando `fitq verify` provienen de Morrowmake; puede no ser compatible con toolchains de inferencia estandar.
- Para entradas multimodales con imagenes se debe usar `tekken.json` con `mistral-common` (no el tokenizador de chat por defecto).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-radioactive-beer
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante -auto, comparativa A/B: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Pull request del metodo H_out: https://github.com/Morrowmake/fitq/pull/228
- Panel de calibracion: https://huggingface.co/wrldsuksgo2mars/agentic-quant-panel-fitq-v1
