# Trecto/Inkling-2-Mini-BCQ

## Resumen

Inkling-2-Mini-BCQ es una cuantizacion en formato BCQ (BC-250-native Quantization) del modelo base thinkingmachines/Inkling-2-Mini, realizada por el autor Trecto. El modelo original es un MoE con arquitectura de bucle ("looped MoE") de 24 capas fisicas que, operando con T=3, despliega 48 capas efectivas y ronda los 25.000 millones de parametros totales. Esta ficha cubre la variante cuantizada en Q4-Q6 publicada en Hugging Face, que anade un sidecar Adaptive-Harmonic (Period-3 Orbit-2) de rapid-mlx para escalado adaptativo de profundidad (T=3 a T=6, 48 a 84 capas efectivas).

La relevancia de esta variante es fundamentalmente de despliegue: BCQ es un formato de pesos nativo para GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) que no es compatible con GGUF ni con llama.cpp. Requiere el runtime PreonStar (p36), commit 022569d o posterior. El paquete ocupa 13,6 GB en el repositorio y residente en GPU unos 11,63 GiB de pesos, con 883,4 MiB de embeddings en host-mmap BF16.

El modelo esta pensado para ejecucion local en hardware AMD BC-250 con contexto de hasta 65.536 tokens, y su interes radica en combinar un MoE con bucle de profundidad variable y una cuantizacion mixta por tensor (codecs q6r, nf4b, pv3, q8r) que prioriza precision Q4-Q6 en el nucleo bucleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE), 24 capas fisicas; 48 efectivas con T=3, 84 con T=6 (modo Harmonic) |
| Parametros totales | ~25B (segun la model card: "~25B total parameters") |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (soportado en BC-250 con KV Q4_1; ~13,05 GiB totales con KV Harmonic desplegado) |
| Tipos de cuantizacion | BCQ v3: codecs q6r (6,125 bpw), nf4b (4,125 bpw), pv3 (3,125 bpw), q8r (bucketed lm_head); sin 2-bit/2,5-bit |
| Idiomas soportados | en, multilingual (etiquetas de la model card; lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3 (safetensors por capa: experts_00..23.safetensors, trunk.safetensors, head.safetensors; manifiesto bcq.json) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con bucle: 24 capas fisicas que se recorren T veces, generando 48 capas efectivas con T=3. Cada capa contiene 128 expertos enrutados. La variante BCQ no reentrena el modelo: solo cambia el formato de pesos y anade el sidecar Adaptive-Harmonic de rapid-mlx (Period-3 Orbit-2, 3,95 MiB), que permite modos de profundidad adaptativa (off, phase_latch, adaptive_bal, fixed_t6). Con fixed_t6 se alcanzan 84 capas efectivas.

La cuantizacion se construyo con GPTQ en 3 pasadas sobre el modelo profesor oficial (NVFP4 en capas L0-L19, MXFP8 en L20-L23 y tronco BF16/F32). El reparto de precision es: 10,88 GiB en expertos enrutados (eff_bpw 3,820; 4.329 matrices nf4b, 109 q6r, 1.706 pv3 sobre 6.144 matrices), 470,3 MiB en tronco de atencion densa a q6r sin rotar (144 matrices q/k/v/rel/gate/o_proj), 148,0 MiB en normas F32, ShortConvs, routers, controladores de bucle y mascaras de signo WHT-32, y 300,5 MiB en lm_head por buckets (65.536 filas calientes en q8r, 135.488 frias en nf4b rotado, mas tabla de permutacion). El 85,5% del nucleo bucleado (L06-L17) queda en Q4-Q6. No se especifica el numero de tokens de entrenamiento del modelo base ni detalles de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE y profundidad de bucle configurable (T=3 por defecto, hasta T=6 en modo Harmonic).
- Razonamiento multi-paso mediante el bucle de capas y los modos Adaptive-Harmonic (phase_latch, adaptive_bal, fixed_t6).
- Capacidades multilingues segun la etiqueta "multilingual" (lista de idiomas no detallada).
- Contexto largo: hasta 65.536 tokens en BC-250 con KV Q4_1.
- Compatibilidad con chat template (chat_template.jinja incluido) y generation_config.json del modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia local en AMD BC-250: el empaquetado BCQ esta disenado especificamente para esta placa (15,34 GiB UMA), dejando ~3,7 GiB de margen con contexto de 65.536 tokens; es el caso de uso principal y el unico documentado por el autor.
- Servidor HTTP local con p36-server: la model card muestra el arranque de un servidor en el puerto 8080 con `-c 65536`, adecuado para exponer el modelo a aplicaciones locales o en red domestica.
- Procesamiento de documentos largos: el contexto de 65.536 tokens permite resumir, extraer informacion o responder preguntas sobre textos extensos sin troceado agresivo.
- Razonamiento con profundidad adaptativa: los modos Adaptive-Harmonic permiten ajustar el coste computacional (T=3 frente a T=6) segun la dificultad de la tarea, util para alternar entre respuestas rapidas y analisis mas profundos.
- Evaluacion comparativa de cuantizaciones: con KLD de 0,02832 y 95,92% de acuerdo top-1 frente al profesor, sirve como referencia para medir el impacto de BCQ frente a GGUF u otros formatos en el mismo hardware.
- Experimentacion en investigacion sobre MoE bucleados: la combinacion de bucle de profundidad variable y cuantizacion mixta por tensor permite estudiar el equilibrio precision/latencia en modelos MoE de ~25B en memoria unificada.

## Benchmarks y rendimiento

Calidad frente al profesor oficial (24.576 tokens held-out, GPTQ en 3 pasadas):

| Metrica | Resultado |
|---|---:|
| KLD held-out (top-64, tronco q8r) | 0,02832 |
| Acuerdo top-1 de token | 95,92% |
| RMSE relativo de atencion densa q6r (144 matrices vs BF16) | 0,0299 medio (0,0447 max) |

Velocidad en AMD BC-250 (p36-bench, ctx=2048, 128 tokens generados):

| Modo | Prefill (t/s) | Decode (t/s) | Capas efectivas |
|---|---:|---:|---:|
| Por defecto (stock_t3, T=3) | 863,8 | 77,3 (81,1 en contexto corto) | 48 |
| Harmonic fixed_t6 (T=6) | 398,7 | 43,8 | 84 |
| Referencia: GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | 806,2 | 82,6 | 48 |

El prefill es un 7,1% mas rapido que el paquete GGUF Q3/IQ3 NanoPlus gracias a un MoE GEMM con expert-grouped BM=64 y LDS-tiled; el decode mueve un 26,5% mas de bytes de peso por token para mantener fidelidad Q4-Q6.

## Requisitos de hardware

- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). Es el unico hardware documentado.
- Pesos residentes en GPU: 11,63 GiB (10,88 GiB expertos enrutados + 470,3 MiB tronco + 148,0 MiB auxiliares + 300,5 MiB lm_head).
- Embeddings: 883,4 MiB en host-mmap BF16, sin coste de VRAM.
- Margen libre: ~3,7 GiB de UMA con contexto de 65.536 tokens y KV Q4_1; ~13,05 GiB totales en modo Harmonic con KV desplegado.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con GPUs AMD distintas de BC-250.
- Despliegue: exclusivamente mediante PreonStar (p36), commit 022569d o posterior; no es compatible con GGUF, llama.cpp, vLLM, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (77,3 t/s decode en T=3; 43,8 t/s en fixed_t6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-BCQ (esta ficha) | ~25B (MoE bucleado) | 65.536 | BCQ v3 | Apache 2.0 | AMD BC-250 |
| thinkingmachines/Inkling-2-Mini (base) | ~25B (MoE bucleado) | no disponible | safetensors (BF16/NVFP4/MXFP8) | no disponible en esta ficha | GPU de mayor capacidad |
| rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini | ~25B (MoE bucleado) | no disponible | no disponible | no disponible | no disponible |
| GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | ~25B (misma base) | no disponible | GGUF | no disponible | BC-250 (referencia de velocidad) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- BCQ no es GGUF: solo funciona en PreonStar (p36) commit 022569d o posterior; cualquier otro runtime (llama.cpp, vLLM, Ollama, TGI) no puede cargarlo.
- Hardware restringido a AMD BC-250; no hay soporte documentado para NVIDIA ni otras GPUs AMD.
- La cuantizacion introduce perdida de fidelidad frente al profesor: KLD de 0,02832 y 95,92% de acuerdo top-1 (es decir, ~4% de tokens divergen del profesor).
- El modo Harmonic fixed_t6 reduce el throughput a menos de la mitad (43,8 t/s frente a 77,3 t/s) y el prefill a 398,7 t/s.
- La lista completa de idiomas soportados no esta detallada; solo se indica "en, multilingual".
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El modelo base tiene ~25B parametros totales; no se especifican parametros activos, lo que impide estimar con precision el coste computacional por token fuera del hardware documentado.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta: es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-BCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sidecar Adaptive-Harmonic: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Codec BCQ: https://github.com/Trecto34/bcq-quant
- Documentacion de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
