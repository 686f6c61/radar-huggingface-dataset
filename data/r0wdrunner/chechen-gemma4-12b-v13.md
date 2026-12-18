# r0wdrunner/chechen-gemma4-12b-v13

## Resumen
`chechen-gemma4-12b-v13` es un modelo de traduccion especializado en checheno (nohchiyn), desarrollado por el usuario r0wdrunner como un fine-tune del modelo base `google/gemma-4-12B-it`. Su proposito es cubrir la traduccion literaria y cotidiana en cuatro direcciones: checheno hacia ingles, aleman y ruso, y viceversa. El modelo destaca por una intervencion quirurgica sobre el vocabulario BPE que anade 2.048 tokens nativos de checheno, incluyendo 340 tokens para la palochka (`ӏ`), lo que reduce un 41,32% el numero de tokens necesarios para representar texto checheno.

La relevancia del modelo radica en que el checheno es un idioma de bajos recursos con escasa representacion en los grandes modelos multilingues, y esta ficha ofrece una alternativa con licencia Apache 2.0 completamente comercial-safe, sin dependencias de modelos Qwen. El repositorio incluye varias revisiones (v13.0, v13.1 y v13.2) con diferentes compromisos entre calidad y velocidad, y se distribuye en formatos safetensors con soporte para inferencia en vLLM con cuantizacion FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `gemma4_unified`), fine-tune de `google/gemma-4-12B-it` |
| Parametros totales | 12B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (W8A8), BF16 |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 191,5 GB) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-12B-it` y aplica un pipeline de entrenamiento en varias etapas documentado en la model card: CPT (continued pre-training) en la etapa 5A, SFT en la 5B, GRPO en la 5C y un "soup" de pesos en la 5D. La revision `v13.1` (marcada como `@main`, recomendada) se construye como un "Dual-Anchor Pareto Soup" que combina un 45,5% de CPO, un 24,5% de GRPO-R4 y un 30,0% de v13.0.

El entrenamiento incorpora datos de gramaticas de checheno, 40 libros de entrenamiento no vistos, pistas de diccionarios impresos (Karasaev-Maciev, Ismailov, Govzalla), contexto de frase anterior y 26.000 pares de memoria de traduccion difusa (fuzzy translation-memory). La innovacion tecnica principal es la expansion del vocabulario BPE con 2.048 tokens chechenos nativos, manteniendo un 100% de identidad byte a byte en ingles, aleman y codigo. La revision `v13.2` se presenta como un especialista en "zero-drop" (omision quirurgica, ecuativos y pureza de script) entrenado con SFT, CPO y Anchor Soup sobre v13.1.

## Capacidades
- Traduccion literaria y cotidiana en cuatro direcciones: checheno hacia ingles, aleman y ruso, y viceversa.
- Traduccion con contexto de frase anterior (contexto multi-turno/documental).
- Manejo de vocabulario nativo checheno mediante tokens BPE dedicados, incluida la palochka (`ӏ`).
- Preservacion byte a byte de texto en ingles, aleman y codigo durante la traduccion.
- Capacidad de traduccion de documentos completos (evaluado en el conjunto `Martha-6P` de 6 parrafos).
- Soporte de inferencia en vLLM con cuantizacion FP8 y prefix caching.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (ce, en, de, ru).

## Casos de uso
- Traduccion de documentacion oficial y administrativa chechena: el modelo puede traducir textos legales o institucionales del checheno al ruso o al ingles, aprovechando el vocabulario BPE nativo que reduce la fragmentacion de tokens en un 41,32%.
- Localizacion de contenido literario: la model card menciona entrenamiento con 40 libros y gramaticas, lo que lo hace adecuado para traduccion de narrativa y poesia chechena hacia ingles, aleman o ruso con calidad literaria.
- Atencion al ciudadano multilingue en la region del Caucaso: el modelo puede gestionar conversaciones en checheno con contexto de frase anterior, util para servicios publicos que atienden a hablantes nativos.
- Traduccion inversa (en/de/ru hacia checheno) para señalizacion, formularios y comunicaciones oficiales, con evaluacion especifica en `Into-Chechen` (37,51 en BF16 para v13.1).
- Integracion en pipelines de traduccion automatica con vLLM: el soporte de FP8 W8A8 y prefix caching permite desplegar el modelo en GPUs de 24 GB como la NVIDIA L4 con latencias de 744 ms de TTFT en documentos de 6 parrafos.
- Traduccion de documentacion tecnica preservando codigo: la garantia de identidad byte a byte en ingles, aleman y codigo permite traducir manuales tecnicos sin corromper bloques de codigo o identificadores.
- Investigacion en lenguas de bajos recursos: el modelo sirve como base para experimentos de expansion de vocabulario BPE en idiomas con alfabetos no latinos y poca representacion en corpus.

## Benchmarks y rendimiento

Evaluacion ciega con decodificacion greedy (`temperature=0.0`) en vLLM, sin fuga de evaluacion (285.014 hashes prohibidos excluidos):

| Modelo / Precision | WMT24++ 600 (6-dir) | Into-Chechen (en/de/ru→ce) | SMOL-Doc Blind 17 (ru→ce / en→ce) | Blind 10 Unseen Books (600 sents) | INTENT_30 (legacy / morph) | OMIT_30 (legacy / morph) | Martha-6P (batch / seq) |
|---|---:|---:|---:|---|---|---|---|
| v12.0 (Tower-9B, Gemma 2) | 39,67 | 35,44 | (solapamiento) | — | — | 15/30 | — |
| v13.0 (Gemma-4-12B, BF16) | 40,76 | 36,07 | 42,20 / 42,80 | 85,50% clean · 104 errs · rt 38,02 | 18/30 (rt 56,33) | 14/30 (rt 59,27) | 3,04s / 8,90s |
| v13.1 (Gemma-4-12B, BF16, @main) | 41,53 (+0,77) | 37,51 (+1,44) | 45,79 / 41,61 | 85,67% clean · 101 errs · rt 42,09 | 20/30 (rt 57,66) | 11/30 (rec 67,0%) | 3,30s / 9,17s |
| v13.1 (Gemma-4-12B, FP8, @main) | 41,30 (+0,54) | 37,26 (+1,19) | 45,34 / 43,33 | 87,00% clean · rt 41,75 · rec 47,7% | 18/30 (3 errs) | 14/30 (rt 59,39) | 2,21s / 5,96s |
| v13.2 (Gemma-4-12B, FP8, @v13.2) | 41,17 | 36,66 | 44,92 / 42,26 | 83,83% clean · 226 errs · rt 41,35 | 19/30 / 20/30 | 16/30 / 20/30 (1 err) | 9,22s / 25,48s |

Inferencia profunda en vivo (v3.2.1) sobre NVIDIA L4 con vLLM Ada FP8 W8A8 (v13.1 @main):
- OMIT_30: 17-19/30 legacy (24/30 en comprobacion morfologica chechena real, 0 errores gramaticales, rt_chrF++ = 69,35, 75,7% recall).
- INTENT_30: 18/30 legacy (22/30 morfologico, 1 error gramatical, rt_chrF++ = 59,39, 64,3% recall, 0 fugas CJK/Latin).
- Martha-6P Blind 6-Paragraph Document: 15,79s Deep (744 ms TTFT), 0 errores / 0 avisos / 0 flags.
- WMT24++ x12 Live Studio Deep: 47,97 (en→ce 38,15, de→ce 40,00, ru→ce 51,34, ce→en 46,64, ce→de 47,49, ce→ru 64,20).

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base es de 12B parametros; en BF16 requiere aproximadamente 24 GB de VRAM para pesos, mas overhead de KV cache (el repo completo ocupa 191,5 GB por incluir multiples revisiones y checkpoints). En FP8 W8A8 el peso se reduce aproximadamente a la mitad.
- GPU recomendadas: NVIDIA L4 (24 GB) validada en la model card con vLLM FP8; A100 (40 GB+) o H100 para BF16 segun la seccion Quick Serving.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; un modelo de 12B en FP8 podria caber en RTX 4090 (24 GB) con cuantizacion adicional, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve r0wdrunner/chechen-gemma4-12b-v13 --dtype bfloat16 --quantization fp8 --language-model-only --enable-prefix-caching`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: Martha-6P (6 parrafos) en 2,21s batch / 5,96s secuencial con FP8 en L4; 744 ms de TTFT en inferencia profunda; 15,79s para el documento completo en modo Deep.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en checheno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chechen-gemma4-12b-v13 (v13.1 FP8) | 12B | No disponible | WMT24++ 41,30; Into-Chechen 37,26 | Apache 2.0 | Hugging Face (108 descargas) |
| v12.0 (Tower-9B, Gemma 2) | 9B | No disponible | WMT24++ 39,67; Into-Chechen 35,44 | No disponible | Mencionado en la model card |
| Modelos base Gemma 4 12B-it | 12B | No disponible | Sin evaluacion especifica en checheno | Apache 2.0 (familia Gemma 4) | Hugging Face (google) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos publicados de otros modelos especializados en checheno en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar omisiones o errores gramaticales en checheno; los benchmarks reportan tasas de error de 3 a 226 errores segun la revision y el conjunto de evaluacion.
- Limitaciones de idioma: solo soporta ce, en, de y ru; no se garantiza comportamiento en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta documentada, aunque el entrenamiento usa contexto de frase anterior.
- Restricciones de licencia: Apache 2.0 declarada, pero el modelo base es `google/gemma-4-12B-it`, por lo que conviene verificar que los terminos de la familia Gemma 4 permitan el uso comercial en la practica.
- Caveats de produccion: la revision `v13.2` tiene un compromiso en `de→ce` y en `Blind 10 Books` (87,00% → 83,83%), por lo que la model card recomienda `v13.1` como `@main`; la cuantizacion FP8 reduce ligeramente el rendimiento respecto a BF16 (WMT24++ 41,30 frente a 41,53); el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos del recuento del repo (191,5 GB incluye varias revisiones).

## Enlaces
- Hugging Face: https://huggingface.co/r0wdrunner/chechen-gemma4-12b-v13
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
