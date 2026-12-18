# r0wdrunner/noxchai-flash-e4b-v1

## Resumen

NoxchAI-Flash-E4B v1.0 es un modelo de traduccion especializado en checheno (`ce`) desarrollado por r0wdrunner, derivado de `google/gemma-4-E4B-it` mediante ajuste completo de parametros (sin PEFT). Cubre traduccion bidireccional entre checheno e ingles, aleman y ruso (cuatro direcciones: `ce↔en`, `ce↔de`, `ce↔ru`), con un vocabulario quirurgico de 48.000 tokens que incluye 2.048 tokens BPE nativos de checheno y 340 tokens de la palochka `ӏ` (U+04CF).

El modelo tiene 4,67B parametros y se distribuye en BF16 (9,23 GB) y en GGUF cuantizado QAT (`Q4_0-Exact`, 2,804 GB), lo que permite ejecutarlo en CPU. Su relevancia radica en que, pese a su tamano compacto, supera en chrF++ a modelos mas grandes de la misma familia (12B y 26B-A4B) en las direcciones hacia checheno, un idioma de bajos recursos con morfologia compleja y ortografia estandarizada en 2020.

El entrenamiento combino destilacion white-box, GKD on-policy, CPO ponderado por fidelidad, GRPO guiado por verificador y un proceso de QAT de 800 pasos, acompanado de un "Omission Radar" bidireccional de 2 capas para detectar omisiones de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma4ForCausalLM) con Per-Layer Embeddings (PLE) de 42 capas |
| Parametros totales | 4,67B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | BF16 (safetensors), Q4_0-Exact (QAT, 2,804 GB), Q5_K_M (3,527 GB); embeddings tied en Q6_K / Q8_0 segun variante |
| Idiomas soportados | checheno (`ce`), ingles (`en`), aleman (`de`), ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_0-Exact, Q5_K_M), MTP drafter Q8_0; artefactos auxiliares `.nxrd` y `.pt` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer decoder-only con Per-Layer Embeddings (PLE) repartidas en 42 capas. Se anadio un vocabulario de 48.000 tokens especifico para checheno (2.048 tokens BPE nativos mas 340 tokens correspondientes a la palochka `ӏ`), lo que reduce la fragmentacion en un idioma con consonantes eyectivas y ortografia propia.

El pipeline de entrenamiento se ejecuto en una NVIDIA A100 con ajuste completo de parametros (`peft=False`) e incluyo: destilacion white-box desde `r0wdrunner/chechen-gemma4-12b-v13`; dos rondas de GKD (Generalized Knowledge Distillation) on-policy; CPO (Contrastive Preference Optimization) de parametros completos ponderado por fidelidad; dos rondas de GRPO guiado por verificador; un "Pareto Soup" en streaming con mezcla 65% GKD + 25% CPO + 10% GRPO; y 800 pasos de Fake-Quant QAT con Group-32.

Como componente auxiliar se incluye un Omission Radar bidireccional de 2 capas y RoPE (3,43M parametros) que accede a las capas (23,29) y (29,41) para detectar palabras omitidas en la traduccion, con AUROC de 0,9942 y recall del 99,0% a un 8% de FPR. Tambien se publica un drafter MTP Q8_0 de 4 capas (23,74M parametros), aunque el autor advierte que la decodificacion CPU de flujo unico estandar es actualmente mas rapida en `llama.cpp` sin entrenamiento MTP acoplado a KV.

## Capacidades

- Traduccion bidireccional checheno ↔ ingles, aleman y ruso (6 direcciones en total: `en→ce`, `de→ce`, `ru→ce`, `ce→en`, `ce→de`, `ce→ru`).
- Traduccion de documentos completos con coherencia gramatical (evaluado en 17 documentos humanos y 10 libros no vistos).
- Preservacion de intencion e idiomatismos en checheno (evaluado en INTENT_30).
- Reduccion de omisiones de palabras (evaluado en OMIT_30).
- Modo conversacional con formato de prompt especifico (`enable_thinking=False`).
- Deteccion auxiliar de omisiones via el Omission Radar incluido.
- Lexicon morfosintactico checheno de 88.272 entradas (2020-orthography) incluido como recurso.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Traduccion de documentacion oficial y administrativa al checheno: el modelo traduce documentos completos con una tasa de 87,5% de frases sin errores en libros no vistos, adecuado para corpus de baja disponibilidad donde los modelos generalistas fallan.
- Localizacion de contenido editorial (libros, articulos): con 40,06 chrF++ en BF16 en WMT24++ 72 y buen rendimiento en SMOL-Doc Blind 17, sirve para pipelines de traduccion asistida con revision humana.
- Traduccion inversa checheno→ruso/aleman/ingles: las direcciones `ce→ru` (47,41 chrF++) y `ce→en` (40,76 chrF++) son las de mejor calidad, utiles para digitalizar y hacer accesible contenido en checheno.
- Despliegue en entornos sin GPU: la variante `Q4_0-Exact` (2,80 GB) corre en CPU x86 de 8 vCPU a 13,6 tok/s con 0 errores gramaticales en Martha-6P, viable para servicios de traduccion de bajo volumen.
- Servicio de traduccion de alta concurrencia: con vLLM BF16 en una A100-40GB alcanza 2.601,5 tok/s en batch de 64 y 1,41 s de latencia para 6 parrafos, apto para APIs de traduccion en produccion.
- Control de calidad de traducciones: el Omission Radar (AUROC 0,9942, recall 99,0% a 8% FPR) permite marcar automaticamente traducciones con palabras omitidas antes de publicarlas.
- Analisis linguistico y normalizacion ortografica: el lexicon de 88.272 entradas y el vocabulario de 48K tokens con palochka facilitan tareas de normalizacion a la ortografia de 2020.

## Benchmarks y rendimiento

| Benchmark | BF16 (greedy) | Q4_0-Exact (QAT) | Q5_K_M | Notas |
|---|---:|---:|---:|---|
| WMT24++ 600 (6-dir avg chrF++) | 39,23 | no disponible | no disponible | `into_ce: 36,23`; supera a 26B-A4B v14.0 (37,97) y 12B v13.0 (36,07) |
| WMT24++ 72 (clean single BOS) | 40,06 | 39,09 | 38,32 | Q4_0-Exact retiene 97,6% de BF16 |
| SMOL-Doc Blind 17 | `ru→ce 43,68`, `en→ce 36,98`, `ce→ru 43,48`, `ce→en 45,77` | no disponible | no disponible | Supera a 26B-A4B v14.0 en `ru→ce` y `en→ce` |
| Blind 10 Unseen Books (600 sents) | 87,5% zero-error (97 errs) | no disponible | no disponible | Mejor gramatica blind de la serie |
| INTENT_30 | 23/30 (24/30 morph), 0 errs | no disponible | no disponible | Record bruto frente a 12B v13.1 (20/30) |
| OMIT_30 | 15/30 (21/30 morph), 0 leaks | no disponible | no disponible | +8,83 chrF++ y +6,3% recall frente a 12B v13.1 |

Rendimiento medido:

| Modo | Hardware | Throughput | Latencia Martha-6P | Memoria Linux |
|---|---|---:|---:|---|
| vLLM BF16 (batch 64) | 1× A100-40GB | 2.601,5 tok/s | 1,41 s (batch) / 3,97 s (secuencial, 105,5 tok/s) | 9,23 GB pesos GPU |
| llama-server Q4_0-Exact | 8 vCPU x86 Xeon (CPU) | 13,6 tok/s | 36,54 s (0 errores) | RssAnon 3.592 MB, VmRSS 6.282 MB |
| llama-server Q5_K_M | 8 vCPU x86 Xeon (CPU) | 10,1 tok/s | 47,15 s (0 errores) | RssAnon 1.474 MB, VmRSS 4.854 MB |

## Requisitos de hardware

- VRAM para inferencia BF16: aproximadamente 9,23 GB solo de pesos, mas KV cache; una GPU de 16-24 GB es suficiente para lotes moderados.
- GPU recomendadas: NVIDIA A100-40GB para vLLM en batch (medido a 2.601,5 tok/s); cualquier GPU con 16 GB o mas para BF16 en `transformers`.
- Consumer GPU: la variante Q4_0-Exact (2,80 GB) cabe en GPUs consumer de 8 GB o menos; Q5_K_M (3,53 GB) en 8 GB.
- CPU: Q4_0-Exact corre en CPU x86 de 8 vCPU a 13,6 tok/s con 6,28 GB VmRSS; Q5_K_M a 10,1 tok/s con 4,85 GB VmRSS.
- Despliegue: vLLM y `transformers` para BF16; `llama.cpp` / `llama-server` para GGUF. No se documentan plantillas para Ollama ni TGI.
- Latencia: 1,41 s para 6 parrafos en batch de 64 (A100); 36,54 s en CPU con Q4_0-Exact.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WMT24++ 600 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxchAI-Flash-E4B v1.0 | 4,67B | no disponible | 39,23 | Apache 2.0 | HF (4 descargas) |
| NoxchAI-Flash-E2B v1.0 | 2,38B | no disponible | 36,40 | Apache 2.0 | HF |
| chechen-gemma4-12b v13.0 | 12B | no disponible | 36,07 (`into_ce`) | no disponible | HF |
| chechen-gemma4-26B-A4B v14.0 | 26B (MoE) | no disponible | 37,97 (`into_ce 33,10`) | no disponible | HF |

El modelo E4B supera en chrF++ a sus hermanos de mayor tamano en la direccion hacia checheno, lo que respalda la tesis del autor de que un vocabulario nativo y un pipeline de destilacion bien disenado compensan la escala.

## Limitaciones y advertencias

- Modelo altamente especializado: solo traduce entre checheno y en/de/ru; no se documentan capacidades generales de razonamiento, codigo o matematicas.
- Riesgo de alucinacion y omisiones: aunque el Omission Radar reduce el riesgo, la evaluacion OMIT_30 solo alcanza 15/30 en bruto (21/30 morfologico), lo que indica omisiones residuales.
- Calidad desigual por direccion: `en→ce` (34,22) y `de→ce` (32,78) son las direcciones mas debiles, frente a `ce→ru` (47,41).
- Contexto efectivo no especificado; el ejemplo de despliegue usa 4.096 tokens, por lo que documentos largos pueden requerir troceado.
- Licencia Apache 2.0 heredada de `google/gemma-4-E4B-it`, pero el autor afirma que no contiene pesos de Qwen ni de Gemma-Terms-of-Use; conviene verificar la cadena de licencias antes de uso comercial.
- El drafter MTP incluido no acelera la decodificacion CPU estandar en `llama.cpp`; no debe asumirse ganancia de rendimiento.
- Recuento de parametros sin verificar segun la metadata de Hugging Face; el tamano del repo (61,7 GB) incluye todos los artefactos, no solo los pesos.
- Higiene de prompts: al usar `llama-server /completion` hay que omitir el `<bos>` inicial y fijar `repeat_penalty` a 1,05; ignorarlo degrada la salida.
- Advertencia de la metadata: el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v1
- Modelo hermano E2B: https://huggingface.co/r0wdrunner/noxchai-flash-e2b-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo destilado origen: https://huggingface.co/r0wdrunner/chechen-gemma4-12b-v13
