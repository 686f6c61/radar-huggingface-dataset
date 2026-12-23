# nxtlvltech/B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-Mix

## Resumen
B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-Mix es un pack de cuantización mixta creado por nxtlvltech (Mark Abass) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con bucle (looped transformer) de 26,4B parámetros totales y aproximadamente 3B activos, con 24 capas físicas que se recorren 48 veces. El pack está diseñado específicamente para caber en una única Intel Arc B580 de 12 GB (precio de referencia de 249 dólares), aplicando una receta de precisión mixta: tronco Q8_0 sin pérdida de 1,602 GiB, controladores de bucle en BF16/F32 exactos, IQ3_S en las 6 capas MoE enrutadas de mayor sensibilidad (L14-L17, L22, L23) e IQ2_S en las 18 restantes, con un total de 9,84 GiB de pesos de texto.

La relevancia de este pack radica en que demuestra que un modelo MoE de 26,4B puede ejecutarse en una GPU de consumo de gama media-baja con cuantización agresiva y aun así mantener una calidad verificada (KL Top-5 de 0,115 con KV int8 y 0,135 con KV int4 sobre un corpus de 2.065 tokens en 5 dominios). El pack incluye además un drafter especulativo DFlare en BF16 (0,59 GiB) y está pensado para el motor B-Line v1.5.0, basado en Xenithium (Apache-2.0) y con kernels SYCL/ESIMD para hardware Intel Arc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas físicas, 48 visitas en bucle) |
| Parámetros totales | 26,4B |
| Parámetros activos | ~3B |
| Longitud de contexto | Hasta 64K en B580 con DFlare-i4 (11,34 GiB); 32K con DFlare-i8 (11,18 GiB); 128K en la variante IQ2_S completa |
| Tipos de cuantización | IQ3_S (6 capas), IQ2_S (18 capas), Q8_0 (tronco), BF16/F32 (controladores de bucle), KV int4/int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards por capa: trunk.safetensors, experts-iq3s-L*.safetensors, experts-iq2s-L*.safetensors, mtp/dflare.safetensors) |

## Arquitectura y entrenamiento
El modelo base es un transformer con bucle: 24 capas físicas que se ejecutan dos veces (48 visitas), con controladores de bucle, routers y normas mantenidos en BF16/F32 exactos para no degradar la dinámica del bucle. La arquitectura es MoE con expertos enrutados; el pack asigna IQ3_S a las capas L14-L17 (salida de bucle) y L22-L23 (coda de salida), que son las de mayor sensibilidad, y IQ2_S al resto. La cuantización IQ2_S usa dithering de signo cero con error de ±1e-7 y es bit-exacta respecto a `libggml-base`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base. El pack incluye un drafter especulativo DFlare en BF16 (0,59 GiB) que puede cuantizarse a int4 mediante `--drafter-int4 1`, habilitando decodificación especulativa.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento multi-paso mediante el mecanismo de bucle del transformer (48 visitas sobre 24 capas físicas).
- Decodificación especulativa con el drafter DFlare incluido (activable o desactivable).
- Soporte de contexto largo: 32K con DFlare-i8, 64K con DFlare-i4, hasta 128K en la variante IQ2_S completa.
- Ejecución multi-usuario concurrente (C=8 slots con 16K de contexto y 11,06 GiB de VRAM).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso
- Asistente conversacional local en una Arc B580: el pack cabe en 11,18 GiB con 32K de contexto y DFlare-i8, permitiendo conversaciones multi-turno largas en una GPU de 249 dólares a 63,85 tok/s (T=1,0).
- Servidor multi-usuario de bajo coste: con `--slots 8 --context 16384 --drafter 0` se obtienen 128,79 tok/s agregados en 11,06 GiB de VRAM, adecuado para equipos pequeños o entornos de desarrollo compartido.
- Procesamiento de documentos largos: con 64K de contexto y DFlare-i4 (11,34 GiB) se pueden resumir o analizar documentos extensos en una sola pasada, con 49,69 tok/s a T=1,0.
- Inferencia en hardware Intel Arc de gama media: los kernels SYCL/ESIMD de B-Line v1.5.0 permiten ejecutar el modelo nativamente en B580, B570, B60 o B50 sin depender de CUDA.
- Prototipado de agentes con razonamiento multi-paso: el bucle de 48 visitas y la decodificación especulativa permiten cadenas de razonamiento más largas con latencia controlada (prefill de 4K a 1.197 tok/s).
- Evaluación de cuantización agresiva en producción: el pack sirve como referencia para medir el impacto de IQ2_S/IQ3_S con KL Top-5 de 0,115-0,135 frente a tiers superiores (NVFP4/MXFP8 con KL de 0,0003-0,0025).
- Despliegue en entornos con restricciones de memoria: 9,84 GiB de pesos de texto permiten ejecutar un MoE de 26,4B en GPUs de 12 GB, algo inviable con cuantizaciones de 4 bits convencionales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Velocidad 32K + DFlare-i8 (T=1,0) | 63,85 tok/s (11,18 GiB VRAM) |
| Velocidad 64K + DFlare-i4 (T=1,0 / greedy) | 49,69 / 58,06 tok/s (11,34 GiB VRAM) |
| Multi-usuario C=8 | 128,79 tok/s agregados (+20,7%, 87,5% del Tier-1) |
| Prefill 4K | 1.197,0 tok/s (96,0% del Tier-1) |
| KL Top-5 (KV int8) | 0,11495 (PPL 4,2595, Top-1 91,86%) |
| KL Top-5 (KV int4, 64K) | 0,13472 (PPL 4,3293, Top-1 91,09%, rúbrica 5/5) |

Las mediciones en vivo se realizaron en una Intel Arc Pro B70 (608 GB/s) con B-Line v1.5.0 y Copy Lookup OFF; los footprints de VRAM en B580 se midieron con DFlare activo a contexto completo. El throughput en B580 escala con el ancho de banda de memoria de la tarjeta.

## Requisitos de hardware
- VRAM estimada: 11,18 GiB (32K + DFlare-i8), 11,34 GiB (64K + DFlare-i4), 11,06 GiB (C=8, 16K), 10,893 GiB en modo Plain (64K).
- GPU objetivo: 1× Intel Arc B580 (12 GB), precio de referencia de 249 dólares.
- GPUs compatibles: Intel Arc B570, B60, B50 (16 GB) y B70 (32 GB) mediante B-Line v1.5.0 con kernels SYCL/ESIMD.
- No cabe en GPUs consumer NVIDIA de 8 GB; en RTX 4090 (24 GB) cabría pero el pack está optimizado para Arc.
- Opciones de despliegue: B-Line v1.5.0 (`bline-server`), basado en Xenithium (Apache-2.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,85 tok/s (T=1,0) en 32K; 58,06 tok/s greedy en 64K; prefill 4K de 1.197 tok/s; 128,79 tok/s agregados con 8 slots.

## Comparativa con modelos similares

| Pack | Tamaño texto | Receta | KL (int8/int4) | GPU objetivo | VRAM pico | Velocidad (B70) |
|---|---|---|---|---|---|---|
| NVFP4-MXFP8-Q8 | 16,20 GiB | L0-19 NVFP4 + L20-23 MXFP8 | 0,0003 / 0,0025 | B70 32 GB / B60 24 GB | 18,03 GiB | 77,5-81,0 tok/s |
| B50-IQ3S | 11,78 GiB | 24L IQ3_S | 0,078 / 0,103 | Arc Pro B50 16 GB | 14,87 GiB | 50,1 tok/s |
| B580-IQ2S-Mix (este) | 9,84 GiB | 6L IQ3_S + 18L IQ2_S | 0,115 / 0,135 | Arc B580 12 GB | 11,18-11,34 GiB | 63,85 tok/s |
| B580-IQ2S | 9,19 GiB | 24L IQ2_S | 0,128 / 0,157 | Arc B580 12 GB | 11,22 GiB | 51,2 tok/s |

El pack IQ2S-Mix ofrece el mejor equilibrio calidad/velocidad para B580: frente al IQ2S completo mejora el KL (0,115 vs 0,128) y la velocidad (63,85 vs 51,2 tok/s) a costa de 0,65 GiB adicionales. Frente al B50-IQ3S pierde algo de calidad (KL 0,115 vs 0,078) pero reduce el requisito de VRAM de 14,87 a 11,18 GiB.

## Limitaciones y advertencias
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La cuantización IQ2_S introduce degradación medible: KL Top-5 de 0,115-0,135 frente a 0,0003-0,0025 del tier NVFP4/MXFP8, con PPL de 4,26-4,33.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base no documenta datos de entrenamiento ni ajuste de alineación.
- Requiere el motor B-Line v1.5.0 y hardware Intel Arc con SYCL; no hay soporte documentado para CUDA, ROCm ni CPU.
- El contexto máximo depende del modo: 32K con DFlare-i8, 64K con DFlare-i4, 128K solo en la variante IQ2_S completa.
- Licencia Apache-2.0 permite uso comercial, pero el pack depende de Xenithium (Apache-2.0) y del modelo base de Thinking Machines; verificar términos del modelo base antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un pack recién publicado (23 de diciembre de 2026) sin validación comunitaria.
- Los benchmarks de velocidad se midieron en B70 (608 GB/s); en B580 el rendimiento real será inferior y escala con el ancho de banda de memoria.

## Enlaces
- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-Mix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Pack NVFP4-MXFP8-Q8: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-NVFP4-MXFP8-Q8
- Pack B50-IQ3S: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B50-IQ3S
- Pack B580-IQ2S: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S
