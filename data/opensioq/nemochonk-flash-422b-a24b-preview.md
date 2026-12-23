# OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview (SiOQ v0.9.8) es un repack cuantizado del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por OpenSiOQ. Se trata de un modelo vision-language con arquitectura MoE de 92 capas híbridas GDP + DSA + MTP-3 y un ViT Pixtral de 30 capas, con 435,47B parámetros totales y una ventana de contexto máxima de 1M tokens.

El repack utiliza el formato propietario SiOQ v0.9.8 (SIOQ0001, P3_INT8_EXACT) con carga zero-copy mediante mmap, servido por TensorFold (rama sioq, tag sioq-v0.9.8). Se ofrecen tres variantes orientadas a hardware distinto: Apple Silicon de 512 GiB UMA (4,4 bpw), Apple Silicon de 256 GiB UMA (2,5 bpw) y 2× NVIDIA Blackwell GB10 de 128 GiB cada una con TP=2 (2,3 bpw).

Es relevante porque demuestra la viabilidad de servir un modelo MoE multimodal de más de 400B parámetros en hardware de consumo de gama alta (Apple Silicon y Blackwell GB10) con precisión mixta y decodificación especulativa MTP-3, manteniendo calidad cercana al modelo original en benchmarks verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (92 capas GDP + DSA + MTP-3) con ViT Pixtral de 30 capas |
| Parametros totales | 435,47B |
| Parametros activos | 24B (A24B, 512 expertos) |
| Longitud de contexto | 1M tokens (max) |
| Tipos de cuantizacion | SiOQ v0.9.8: 4,4 bpw (MXFP4 expertos + HI6 trunk), 2,5 bpw y 2,3 bpw (CPT-FP8 MoE + trunk idéntico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ0001 v0.9.8 (mmap zero-copy, shards con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido MoE con 92 capas que combina GDP (gated dense path), DSA (Deep Sparse Attention) y MTP-3 (multi-token prediction con 3 cabezas de borrador), más un codificador visual Pixtral de 30 capas. Emplea 512 expertos enrutados con 24B parámetros activos sobre 435,47B totales, y soporta hasta 1M tokens de contexto mediante atención dispersa DSA.

El repack SiOQ v0.9.8 reorganiza los 1.730 tensores en tres recetas de precisión. En la variante 4.4bpw-nax los expertos enrutados y MTP (74 tensores, 95,8% de los parámetros) se almacenan en MXFP4 (E2M1 + UE8M0 1×32) sin pérdida; la atención, indexer y salida (233 tensores) usan HI6 + LUT int8 de 64B con rotación ROT_H128 (SQNR 32,14–32,34 dB); los expertos compartidos y FFN denso (120 tensores) usan HI6 uniforme; y embeddings, ViT Pixtral, routers y normas se mantienen en BF16/FP32 sin pérdida. Las variantes 2.5bpw-nax y 2.3bpw-sm12x comparten el trunk no-MoE (1.656 tensores, 17,90 GiB) y comprimen los expertos con SIOQ_TIER_TRELLIS_I8 (tier=6) y codebook CPT-FP8 con escalas ROW_U4_G128. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) desactivable (`thinking=off` en benchmarks).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el ViT Pixtral de 30 capas.
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU) evaluados en la suite de calidad.
- Contexto largo verificado con NIAH hasta 256K tokens (4/4 PASS) y ventana máxima de 1M mediante DSA.
- Decodificación especulativa MTP-3 (hasta 1,93× de aceleración en decodificación con c=1).
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana de 1M tokens y al ViT Pixtral, el modelo puede procesar informes con tablas, gráficos y texto largo en una sola pasada, manteniendo coherencia hasta 256K tokens verificados en NIAH.
- Asistentes locales en Apple Silicon de gama alta: la variante 4.4bpw-nax cabe en un M3/M5 Ultra de 512 GiB UMA y ofrece decodificación de 34–66 tok/s con MTP-3, adecuada para uso interactivo en estación de trabajo sin GPU dedicada.
- Inferencia distribuida en clústeres Blackwell GB10: la variante 2.3bpw-sm12x con TP=2 sobre 2× GB10 (128 GiB cada una) permite servir el modelo en nodos de borde con 131,29 GiB de pesos.
- Procesamiento por lotes de imágenes con descripción textual: el pipeline image-text-to-text con latencias de 1,01–1,05 s por imagen en M5 Ultra permite pipelines de etiquetado o moderación visual.
- Razonamiento matemático asistido: los resultados de GSM8K (94–95 sobre 228 en quality_suite) lo hacen apto para resolución de problemas paso a paso con modo thinking activado.
- Evaluación de contexto largo en investigación: los resultados NIAH 4/4 hasta 256K y prefill de 1.627–1.728 tok/s a 32K permiten experimentos de recuperación de información en documentos masivos.
- Despliegue en memoria unificada de Apple con cold-pack: la variante 2.5bpw-nax reduce el peso a 141,15 GiB para equipos de 256 GiB UMA, útil en prototipado local.

## Benchmarks y rendimiento

Resultados verificados de la variante 4.4bpw-nax con SiOQ v0.9.8 y TensorFold sioq-v0.9.8:

| Metrica | Apple M5 Ultra 512 GiB (Metal 4.1 NAX, MTP-3 lineal) | Apple M3 Ultra 512 GiB (Metal 3.2 SIMD) |
|---|---|---|
| quality_suite (228), thinking=off | 208/228 (91,2%): gsm8k 94, mmlu 86, inst 20, lc 8/8 | 211/228 (92,5%): gsm8k 95, mmlu 88, inst 20, lc 8/8 |
| sioq-bench lite (62) | 48/62 (77,4%), macro 75,8%, ruler_32k 3/3 | 49/62 (79,0%), macro 77,5%, comp 96,0%, ruler_32k 3/3 |
| Decode c=1 (tok/s) | plain 34,3–34,5; MTP-3: 62,0 code (1,81×), 63,9 math (1,86×), 52,8 prose (1,53×), 66,2 det (1,93×) | 23,9 code, 23,9 math, 23,2 prose |
| Decode c=4 | 72,6 wall / 85,6 sum (70,5% accept) | 45,4 e2e / 50,3 sum |
| Prefill | pp2K 1.182–1.300; pp8K 1.531–1.638; pp16K 1.603–1.705; pp32K 1.627–1.728 tok/s | pp2K 78,4; pp8K 68,5; pp16K 59,2 tok/s |
| 1M DSA y NIAH | 16K/64K/128K/256K NIAH 4/4 PASS (1.483–1.656 tok/s, 58–80 dec) | 251,63 GiB wired (26,4 s boot); 4K/16K NIAH 2/2 PASS |
| Pixtral 30L ViT vision | 2/2 PASS (1,01–1,05 s) | 2/2 PASS (2,59–2,97 s) |
| Estabilidad | 0 TooFewDrafts, 15/15 + 4/4 SHA exacto, 0 swapouts | T=0 PASS (greedy bit-idéntico), 0 swapouts |

## Requisitos de hardware

- Variante 4.4bpw-nax: 224,31 GiB de pesos en 16 shards; requiere Apple Silicon con 512 GiB UMA (M3 Ultra o M5 Ultra). En M3 Ultra el modelo ocupa 251,63 GiB wired con 26,4 s de arranque.
- Variante 2.5bpw-nax: 141,15 GiB en 10 shards; orientada a Apple Silicon con 256 GiB UMA. Los kernels de servicio CPT-FP8 MoE están pendientes de finalizar.
- Variante 2.3bpw-sm12x: 131,29 GiB en 9 shards; orientada a 2× NVIDIA Blackwell GB10 (128 GiB cada una, TP=2). Kernels CPT-FP8 MoE pendientes.
- No cabe en GPU de consumo tipo RTX 4090 (24 GiB) ni en A100/H100 individuales.
- Despliegue: exclusivamente mediante TensorFold (rama sioq, tag sioq-v0.9.8) con soporte Metal Tree-MTP y DFlash-2. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill 1.627–1.728 tok/s a 32K en M5 Ultra; decode 62–66 tok/s con MTP-3 c=1).
- Requisito de runtime para M5 NAX: fix dsa_nax.metal (nc_dsa_mqa_nax_sparse para n_heads > 16) incluido en TensorFold sioq-v0.9.8; sin él, el contexto largo cae de 8/8 a 4/8 y NIAH 1M de 4/4 a 0/1.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada (mismos parámetros MoE multimodal servidos en hardware de consumo). El modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview sería el único punto de referencia, pero no se incluyen sus métricas ni especificaciones detalladas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se reportan tasas específicas; como modelo generativo de 435B debe asumirse riesgo estándar.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y conservación de avisos.
- Las variantes 2.5bpw-nax y 2.3bpw-sm12x tienen los kernels dedicados CPT-FP8 MoE pendientes de finalizar; los resultados end-to-end verificados son únicamente de 4.4bpw-nax.
- El formato SiOQ es propietario y requiere TensorFold; no es compatible con runtimes estándar (vLLM, llama.cpp, Ollama, TGI).
- La variante 4.4bpw-nax exige 512 GiB UMA; no se puede ejecutar en hardware por debajo de ese umbral.
- En M5 Ultra NAX es obligatorio el fix dsa_nax.metal (tag sioq-v0.9.8) para contexto largo y NIAH 1M.
- El repack cuantiza atención y expertos compartidos con pérdida (HI6, SQNR ~31,7–32,3 dB); no es una conversión exacta del modelo original salvo en expertos MXFP4 y embeddings/ViT/normas.
- El repositorio ocupa 533,4 GB; el almacenamiento y ancho de banda de carga deben planificarse en consecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Variante 4.4bpw-nax: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview/tree/main/4.4bpw-nax
- Variante 2.5bpw-nax: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview/tree/main/2.5bpw-nax
- Variante 2.3bpw-sm12x: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview/tree/main/2.3bpw-sm12x
