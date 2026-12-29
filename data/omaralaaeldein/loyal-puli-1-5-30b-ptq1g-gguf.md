# OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF

## Resumen

Loyal-Puli-1.5-30B-PTQ1G-GGUF es una cuantización ternaria de 1,8125 bits por peso (bpw) del modelo Loyal-Puli-1.5-30B de LoyalAI, publicada por el usuario OmarAlaaeldein el 25 de diciembre de 2026. Se trata de un reempaquetado sin pérdida del formato TQ1_G oficial de Loyal al formato PTQ1_G (tipo GGUF 146) para permitir inferencia nativa en CUDA mediante el fork PrismML de llama.cpp.

El modelo base tiene 27.875.486.208 parámetros y una arquitectura de 52 capas con atención completa y atención de ventana deslizante (13 capas full-attention y 39 capas sliding-window de 2048 tokens). Con el reempaquetado PTQ1_G, los 24.986.517.504 pesos ternarios ocupan aproximadamente 6,4 GB, lo que permite ejecutar el modelo completo con una ventana de contexto de 131.072 tokens (KV cache q4_0) o 65.536 tokens (KV cache q8_0) dentro de 8 GB de VRAM.

La relevancia de esta publicación radica en que el parche oficial TQ1_G de Loyal solo incluye kernels para CPU y Apple Metal. Este repack añade kernels CUDA optimizados (mmvq con FWHT fusionado y mmq con tensor cores Ampere) que logran alrededor de 41 tok/s en decodificación sobre una RTX 3070 Laptop de 8 GB, manteniendo una divergencia KL media de 0,000273 frente al modelo oficial en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (13 capas full-attention + 39 capas sliding-window de 2048 tokens); pesos ternarios con rotación Hadamard |
| Parametros totales | 27.875.486.208 (metadatos del Hub); 24.986.517.504 pesos ternarios |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens con KV q4_0 (8 GB VRAM); 65.536 tokens con KV q8_0 |
| Tipos de cuantizacion | PTQ1_G (tipo GGUF 146, 29 B / 128 pesos, 1,8125 bpw) en capas ternarias; Q4_1 en token_embd/output; Q8_0 en attn_k/attn_v; F32 en normas/scales; F16 en matrices Hadamard |
| Idiomas soportados | No disponible |
| Licencia | other (no-anthropic-license-v1.0, archivo LICENSE-NAL.txt) |
| Formato de pesos | GGUF (7.603.581.504 bytes, SHA-256 cdea16b42a93c0ab433529766e07f3afdd9f364fcb56d6902e0497c1376f3e34) |

## Arquitectura y entrenamiento

El modelo base Loyal-Puli-1.5-30B emplea una arquitectura transformer de 52 capas con un patrón híbrido de atención: 13 capas de atención completa y 39 capas de ventana deslizante con tamaño 2048. Los pesos ternarios se almacenan en bloques de 29 bytes por cada 128 pesos, con un diseño que incluye 24 bytes de trits empaquetados (qs), 2 bytes de orden base-3 (qh), 2 bytes de índices de ganancia de 2 bits (g, con valores en {0,62; 0,86; 1,12; 1,48} uno cada 16 pesos) y 1 byte de código de escala logarítmica (s, con fórmula 2^((s-128)/24)).

Esta publicación no modifica los pesos: los 312 tensores ternarios se verificaron bit-exactos y los 1.203 tensores no ternarios se copiaron byte a byte del GGUF TQ1_G oficial. Los detalles sobre datos de entrenamiento, proceso de alineación (RLHF/DPO) y composición del dataset no están disponibles en la información proporcionada. La innovación técnica destacable de esta versión es el reempaquetado a la disposición planar-transpuesta de PrismML, que permite decodificación mmvq fusionada con FWHT y prefill mmq con tensor cores Ampere m16n8k16 sin scratch de dequantización en VRAM.

## Capacidades

- Generación de texto conversacional multi-turno.
- Tool calling y function calling (etiquetas `tool-use` en el Hub).
- Razonamiento (etiquetas `reasoning` en el Hub).
- Capacidades multilingües: no disponibles en la información.
- Capacidades especiales: decodificación con rotación Hadamard (pre y post-transformada FWHT) integrada en los kernels CUDA; etiquetas think mencionadas en la nomenclatura de la serie, sin confirmación explícita de modo thinking en la information disponible.
- Inferencia en contexto largo: hasta 131.072 tokens con KV cache cuantizada q4_0.

## Casos de uso

- Atención al cliente automatizada: con 131.072 tokens de contexto en 8 GB de VRAM, el modelo puede mantener conversaciones multi-turno extensas o procesar historiales completos de tickets y documentación de producto sin truncar.
- Asistentes de código en estación de trabajo: el modelo soporta tool calling y cabría en una GPU consumer de 8 GB con cuantización PTQ1_G, permitiendo usarlo como copiloto local en entornos sin conexión o con requisitos de privacidad.
- Procesamiento de documentos largos en equipos de gama media: la combinación de 30B de parámetros con contexto de 131.000 tokens en 8 GB de VRAM lo hace viable para resumen y extracción sobre contratos, informes o expedientes completos en una RTX 3070 Laptop o similar.
- Pipelines de agentes en producción con restricciones de VRAM: el soporte nativo de tool calling junto con el bajo consumo de memoria (7.235 MiB de pico para pesos, KV y buffer de cómputo) permite desplegar agentes de varios pasos en hardware limitado.
- Evaluación e investigación sobre cuantización extrema: el modelo es un caso de estudio reproducible para medir el impacto de cuantizaciones ternarias de 1,8125 bpw con un informe de divergencia KL frente al modelo oficial (KLD medio 0,000273 con KV f16 y 99,314 % de coincidencia top-1).
- Servicio de inferencia en hardware heterogéneo: el fork PrismML de llama.cpp permite usar el mismo GGUF en CUDA (Ampere y Hopper, verificado en RTX 3070 y H200) y, con el parche oficial de Loyal, en CPU y Metal de Apple.
- Fine-tuning o adaptación con LoRA: aunque no hay datos sobre soporte de entrenamiento, el formato GGUF y su integración en llama.cpp facilitan la evaluación comparativa de adaptadores en entornos locales.

## Benchmarks y rendimiento

Rendimiento medido en RTX 3070 Laptop GPU (8 GB VRAM, SM86), CUDA 12.9, Windows 11, con `llama-bench -ngl 99 -ot token_embd=CPU -lm none -fa on -b 2048 -ub 512 -t 4 -r 3`:

| KV cache | Contexto máximo en 8 GB | VRAM pico | pp512 | pp2048 | tg128 |
|---|---:|---:|---:|---:|---:|
| q4_0 | 131.072 (nativo) | 7.235 MiB | 467,16 ± 0,53 t/s | 456,91 ± 1,02 t/s | 41,10 ± 0,10 t/s |
| q8_0 | 65.536 | ~7.232 MiB | 459,75 ± 0,38 t/s | 450,04 ± 0,91 t/s | 40,51 ± 0,08 t/s |

Desglose de VRAM a contexto 131.072 con KV q4_0: pesos en CUDA0 6.436,7 MiB; KV cache 495,5 MiB (468,0 + 27,4 MiB); buffer de cómputo con ub 512: 302,7 MiB; CPU_Mapped (token_embd.weight + in_scale + hadamard) 802,1 MiB.

Verificación de calidad frente a TQ1_G oficial en CPU (llama.cpp b13449), sobre wikitext-2 (4 chunks de 512 tokens):

| Build / KV | PPL medio | PPL ref | Corr | KLD medio | KLD mediana | KLD máx | top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|
| PTQ1_G CUDA, f16 KV | 7,4217 | 7,4043 | 99,96 % | 0,000273 | 0,000123 | 0,0203 | 99,314 % |
| PTQ1_G CUDA, q8_0 KV | 7,4326 | 7,4043 | 99,96 % | 0,000250 | 0,000144 | 0,0091 | 99,608 % |
| PTQ1_G CUDA, q4_0 KV | 7,6181 | 7,4043 | 99,75 % | 0,011158 | 0,006210 | 0,4050 | 95,784 % |

Verificaciones adicionales: coincidencia carácter a carácter en generación greedy de 48 tokens (`--temp 0 --seed 42`, f16 KV) frente al build oficial CPU; 44/44 casos `test-backend-ops -b CUDA0` superados en RTX 3070 (CUDA 12.9) y H200 (CUDA 12.8); 273/273 casos de PTQ1_0 MUL_MAT sin cambios. No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM mínima práctica: aproximadamente 7,3 GB con KV q4_0 y contexto máximo; el repack ocupa 6.436,7 MiB para los 52 capas de pesos en CUDA y 802,1 MiB de embeddings en RAM del host si se usa `-ot token_embd=CPU`.
- GPU recomendadas: NVIDIA Ampere o superior con soporte CUDA (verificado en RTX 3070 Laptop 8 GB SM86 y H200 con CUDA 12.8). Los kernels mmq usan tensor cores m16n8k16 de Ampere.
- Cabe en GPU consumer de 8 GB: sí, con KV q4_0 (131.072 tokens) o q8_0 (65.536 tokens), siempre que se mantengan los embeddings en CPU.
- Opciones de despliegue: PrismML-Eng/llama.cpp (rama `prism`, commit e636062 o posterior, o release posterior a prism-b12397-30256a2) para CUDA; el llama.cpp oficial de ggml-org no puede cargar PTQ1_G (RFC abierto en ggml-org/llama.cpp#35906). Para CPU y Apple Metal, usar el parche oficial TQ1_G de Loyal con llama.cpp b13449.
- Latencia y throughput: ~41 tok/s de decodificación y ~467 tok/s de prefill (pp512) en RTX 3070 Laptop 8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Loyal-Puli-1.5-30B PTQ1_G (este) | 27,9 mil M | 131.072 (q4_0 KV) | 1,8125 bpw ternaria + PTQ1_G CUDA | no-anthropic-license-v1.0 | 41,10 tok/s tg128 en RTX 3070 Laptop; KLD 0,000273 vs TQ1_G | Requiere PrismML llama.cpp |
| Loyal-Puli-1.5-30B TQ1_G oficial | 27,9 mil M | No disponible | 1,8125 bpw ternaria, kernels CPU y Metal | no-anthropic-license-v1.0 | No disponible en la información | llama.cpp b13449 con parche propio |
| Modelos de ~30B en Q4_K_M GGUF | ~30 mil M | Variable (hasta 128k según modelo) | ~4-5 bpw | Variable | No disponible | llama.cpp mainline |

No se dispone de resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) del modelo base ni de comparativas directas con otros modelos de 30B en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" con nombre no-anthropic-license-v1.0: las condiciones exactas no aparecen en la información; hay que revisar LICENSE-NAL.txt antes de cualquier uso comercial.
- El modelo no carga en el llama.cpp oficial de ggml-org: es necesario usar el fork PrismML (rama `prism`, commit e636062 o release posterior). No es compatible con Ollama ni con builds estándar sin este soporte.
- Los kernels CUDA solo están verificados en arquitectura Ampere (RTX 3070) y Hopper (H200); el comportamiento en otras arquitecturas no está documentado.
- La cuantización ternaria de 1,8125 bpw reduce la calidad frente a cuantizaciones de mayore precisión: con KV q4_0 la coincidencia top-1 baja al 95,784 % frente al 99,314 % con KV f16, y la PPL sube de 7,42 a 7,62.
- El contexto largo (131.072 tokens) exige KV q4_0, que degrada más la calidad que q8_0.
- Riesgo de alucinación: no hay datos de evaluación de sesgos, tasas de alucinación ni idiomas soportados en la información disponible.
- Los idiomas soportados no están declarados; no se puede asumir comportamiento multilingüe sin verificación.
- El repositorio tiene 0 likes y fue creado el 25/12/2026, lo que limita la evidencia de uso en comunidad (1.964 descargas hasta la fecha del informe).

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- GGUF TQ1_G oficial: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Licencia: https://huggingface.co/OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF/blob/main/LICENSE-NAL.txt
- Fork PrismML de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Pull request de fusión: https://github.com/PrismML-Eng/llama.cpp/pull/556
- Commit de fusión: https://github.com/PrismML-Eng/llama.cpp/commit/e636062762a93e0b24affe62a8565c8a91438c0c
- Script conversor: https://github.com/PrismML-Eng/llama.cpp/blob/prism/scripts/repack-tq1g-to-ptq1g.py
- RFC en llama.cpp oficial: https://github.com/ggml-org/llama.cpp/issues/35906
- Sitio de Loyal: https://loyal.ai
