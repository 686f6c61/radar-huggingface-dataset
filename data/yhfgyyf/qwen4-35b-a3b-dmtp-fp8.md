# yhfgyyf/Qwen4-35B-A3B-DMTP-FP8

## Resumen

Qwen4-35B-A3B-DMTP-FP8 es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario yhfgyyf como cuantizacion FP8 del DMTP en BF16 de Piggy12, derivado a su vez de la familia Qwen4-35B-A3B. Su funcion es acelerar la inferencia del modelo objetivo Qwen4-35B-A3B (en variantes NVFP4 o FP8) prediciendo bloques de tokens candidatos que el modelo grande verifica despues, garantizando una distribucion de salida matematicamente identica a la del objetivo.

Tecnicamente es una red de 5 capas (4 con atencion de ventana deslizante de 2048 y 1 con atencion completa), hidden de 2048, 16 cabezas de consulta y 2 de clave/valor con dimension de cabeza 256, block_size de 8, un selector top-16 de rango 256 y un acondicionador de residuo MTP de rango 256. El checkpoint cuantizado ocupa 519,8 MB frente a los 685 MB del BF16 original y requiere unos 0,54 GB de VRAM.

Es relevante porque implementa el algoritmo D-MTP descrito en el paper arXiv:2611.37561: usa el MTP nativo del modelo objetivo para predecir el primer token candidato y condiciona el borrador paralelo sobre ese token y su representacion residual. Segun las mediciones del autor en una RTX 4090 de 48 GB, esto eleva la longitud media aceptada por paso y el throughput entre un 6 % y un 17,7 % respecto al borrador DFlash2 anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificacion especulativa: 5 capas (4 sliding-window 2048 + 1 full-attention), hidden 2048, 16Q/2KV (hd 256), block_size 8, selector top-16 rango 256, acondicionador de residuo MTP rango 256 |
| Parametros totales | 358.857.216 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; ventana deslizante de 2048 en 4 de las 5 capas; el contexto efectivo lo fija el modelo objetivo (hasta 1.048.576 tokens segun el ejemplo de lanzamiento) |
| Tipos de cuantizacion | FP8 E4M3 per-channel con escalas F32 (W8A8, activaciones FP8 dinamicas per-token), formato compressed-tensors float-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); 41 tensores F8_E4M3 + 41 escalas F32, 80 tensores preservados en BF16 nativo |

## Arquitectura y entrenamiento

El modelo es un borrador D-MTP (D-MTP, "A Better First Token for Block Drafting via MTP") de 5 capas que combina atencion de ventana deslizante (2048 tokens en 4 capas) con una capa de atencion completa. Incorpora un selector de candidatos top-16 de rango 256, un acondicionador de residuo MTP de rango 256, mezcladores hc_mixer por capa (attn_hc y mlp_hc), convoluciones de atencion y MLP, y pesos RMSNorm, todos ellos preservados en BF16 nativo. El bloque de borradorrado paralelo genera 8 tokens candidatos (block_size 8) por paso.

La innovacion central es el condicionamiento sobre el MTP nativo del modelo objetivo: DMTP usa el MTP del Qwen4-35B-A3B para predecir el primer token candidato T1 y despues condiciona el borrador sobre T1 y su representacion residual E(T1) + W_up W_down RMSNorm(h_MTP). La cuantizacion se hizo offline desde el checkpoint BF16 de 685 MB a 519,8 MB, aplicando FP8 E4M3 con escalas per-channel optimizadas por MSE sobre 41 tensores (fc.weight y las proyecciones q, k, v, o, output_gate, gate, up y down de las 5 capas). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; el autor declara que la verificacion especulativa mantiene una perdida del 0 % en la distribucion del objetivo.

## Capacidades

- Decodificacion especulativa de bloques: predice hasta 8 tokens candidatos por paso para el modelo objetivo Qwen4-35B-A3B en variantes NVFP4 y FP8.
- Acondicionamiento sobre MTP nativo: utiliza el primer token predicho por el MTP del objetivo y su residuo para mejorar la aceptacion del bloque.
- Verificacion sin perdida: la salida final es matematicamente identica a la del modelo objetivo (100 % lossless en distribucion).
- Compatibilidad con decodificacion no codiciosa: validado con logprobs no greedy (PASS) y con vision (PASS).
- Soporte de contextos ultralargos: probado con prompts multi-turno de 232K a 245K tokens con TTFT de 87,7 ms a 240K.
- Integracion con SGLang: deteccion automatica del algoritmo DFLASH y del borrador DMTP en el fork sglang-Qwen4-35B-A3B-4090 v2.5.0+.
- No es un modelo de chat autonomo: no genera respuestas por si mismo, solo acelera al modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar Qwen4-35B-A3B con este borrador en SGLang para reducir el tiempo por token en produccion; el autor mide 257,3 tok/s a B=1 con temperatura 0 frente a 235,8 tok/s del borrador DFlash2 anterior.
- Atencion al cliente multi-turno con contexto largo: con prompts de 232K a 245K tokens el modelo mantiene 250,8 a 274,6 tok/s y un TTFT de 87,7 ms a 240K, adecuado para historiales de conversacion extensos.
- Generacion de codigo en pipelines de CI/CD: al acelerar la decodificacion del objetivo, reduce el coste por completion en tareas de autocompletado y generacion de tests con contexto de repositorio largo.
- Despliegue en GPU de consumo: cabe en una RTX 4090 de 48 GB junto al objetivo NVFP4 o FP8, con 1.464.640 tokens de KV en GPU a B=32 en la configuracion NVFP4.
- Razonamiento de varios pasos y agentes: la decodificacion especulativa acelera cadenas largas de pensamiento y llamadas a herramientas del modelo objetivo, donde el numero de tokens generados es elevado.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir longitud media aceptada (al) y throughput frente a DFlash2 en el mismo hardware.
- Servicio concurrente de alta carga: en mezcla diaria concurrente a B=8 y temperatura 1,0 alcanza 549,1 tok/s de media y 752,4 de pico, un 16,6 % mas de pico que DFlash2.

## Benchmarks y rendimiento

Mediciones del autor en una unica RTX 4090 de 48 GB con sglang-Qwen4-35B-A3B-4090 v2.5.0, comparando FP8 + DMTP-FP8 y NVFP4 + DMTP-FP8 frente a las combinaciones con DFlash2 v2.4.0:

| Carga | FP8 + DFlash2 | FP8 + DMTP-FP8 | NVFP4 + DFlash2 | NVFP4 + DMTP-FP8 |
|---|---:|---:|---:|---:|
| KV en GPU / HiCache | 554K (2,22M 3x) / B=10 | 345.216 GPU (1,38M 3x) / B=10 | ~2,14M / B=32 | 1.464.640 GPU (3,66M 1,5x) / B=32 |
| Prompts diarios B=1, temp 0,0 | al=2,87 / 235,8 tok/s | al=3,35 / 257,3 tok/s (+9,1 %) | al=2,80 / 277,2 tok/s | al=3,38 / 311,6 tok/s (+12,4 %) |
| Prompts diarios B=1, temp 1,0 | al=2,74 / 212,3 tok/s | al=3,43 / 245,0 tok/s (+15,4 %) | al=2,70 / 245,2 tok/s | al=3,24 / 288,7 tok/s (+17,7 %) |
| Multiturno ultralargo 232K-245K, temp 0 | ~255 tok/s | 250,8-274,6 tok/s (TTFT 87,7 ms a 240K) | 310,6-341,4 tok/s | 315,3-373,3 tok/s (al=3,85-4,12, +6 % medio) |
| Mezcla concurrente B=8, temp 1,0 | media 456,7 / pico 645,4 | 549,1 media / pico 752,4 (+16,6 % pico) | 701,9 media / pico 948,2 | 785,5 media / pico 1.072,5 (+11,9 %) |
| Pico en regimen alto de aciertos (al~7,97-7,98) | B=1 651 / B=10 3.934 | B=1 674,2 / B=10 4.535,2 (+15,3 %) | B=10 4.751 / B=32 9.640 | B=24 8.555 / B=32 11.100,0 (+15,1 %) |
| Vision + logprob no greedy + NIH 3/3 | PASS | PASS (NIH 3/3) | PASS | PASS (NIH 3/3) |

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,54 GB en GPU (checkpoint de 519,8 MB), adicional a la VRAM del modelo objetivo Qwen4-35B-A3B.
- GPU validadas: RTX 4090 de 48 GB (sm_89) con el fork sglang-Qwen4-35B-A3B-4090 v2.5.0 o superior; no se documentan otros modelos de GPU.
- Cabe en GPU de consumo: si, en una RTX 4090 de 48 GB junto al objetivo en NVFP4 o FP8; en configuracion NVFP4 a B=32 se miden 1.464.640 tokens de KV en GPU (3,66M con HiCache a 1,5x).
- Opciones de despliegue: SGLang (libreria declarada), con el fork especifico para RTX 4090; tambien es posible lanzar con python -m sglang.launch_server usando --speculative-algorithm DFLASH, --speculative-num-draft-tokens 8 y --speculative-draft-kv-cache-dtype fp8_e4m3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 257,3 tok/s (FP8) y 311,6 tok/s (NVFP4) a B=1 y temperatura 0; hasta 11.100 tok/s de pico en NVFP4 a B=32 en regimen de alto acierto; TTFT de 87,7 ms con contexto de 240K.
- Requisito previo: el checkpoint objetivo debe incluir sus pesos MTP nativos actualizados; sin ellos el mecanismo D-MTP no funciona.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-FP8 (este) | Borrador especulativo FP8 | 358,9 M | ventana 2048 (4 de 5 capas); contexto del objetivo hasta 1.048.576 | al=3,35 / 257,3 tok/s (FP8, B=1, temp 0) | Apache 2.0 | Hugging Face y ModelScope |
| Qwen4-35B-A3B-Dflash2-FP8 | Borrador especulativo FP8 | no disponible | no disponible | al=2,87 / 235,8 tok/s (FP8, B=1, temp 0) | no disponible | Hugging Face |
| Piggy12/Qwen4-35B-A3B-dmtp | Borrador especulativo BF16 | no disponible (checkpoint de 685 MB) | no disponible | no disponible | no disponible | Hugging Face y ModelScope |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de decodificacion especulativa junto al objetivo Qwen4-35B-A3B; no genera respuestas por si mismo.
- Dependencia estricta del MTP del objetivo: requiere que el checkpoint objetivo (NVFP4 o FP8) incluya los pesos MTP nativos actualizados; si faltan, el algoritmo D-MTP no opera correctamente.
- Compatibilidad de motor limitada: validado unicamente con el fork sglang-Qwen4-35B-A3B-4090 v2.5.0+ en RTX 4090 de 48 GB; no hay evidencia de funcionamiento en otras GPU ni en otros motores de inferencia.
- Idiomas soportados no documentados: la cobertura linguistica depende enteramente del modelo objetivo.
- Sesgos y alucinacion: no se documentan sesgos propios del borrador; al ser verificacion especulativa sin perdida, la calidad del texto final la determina el modelo objetivo, con sus mismos riesgos de alucinacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base y el paper deben citarse segun corresponda.
- Adopcion muy baja: 64 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las cifras de rendimiento.
- Fecha de publicacion futura (diciembre de 2026): conviene tratar las cifras como mediciones del autor no replicadas.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-DMTP-FP8
- ModelScope (espejo): https://modelscope.cn/models/yhfgyyf/Qwen4-35B-A3B-DMTP-FP8
- Modelo base BF16: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- ModelScope del base: https://modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp
- Paper D-MTP: https://arxiv.org/abs/2611.37561
- Blog D-MTP: https://sylvan820.github.io/D-MTP/
- Motor de inferencia: https://github.com/yhfgyyf/sglang-Qwen4-35B-A3B-4090
- Borrador legacy DFlash2: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
