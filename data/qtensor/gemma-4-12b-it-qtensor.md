# Qtensor/gemma-4-12b-it-qtensor

## Resumen

QTensor v0.03 (`V3-Pro`) es una compresión multimodal en FP8, sin reentrenamiento, del modelo `google/gemma-4-12B-it` desarrollada por Qtensor (equipo ZeroFold). El objetivo es ejecutar el modelo nativo en PyTorch/Safetensors dentro de un presupuesto de VRAM de 12 GiB en GPU, manteniendo el 100 % de los proyectores multimodales de visión y audio en BF16 nativo. El checkpoint ocupa 12,1 GB en el Hub y declara 11.977.699.376 parámetros.

La relevancia técnica está en que combina cuantización FP8 de las 48 capas de atención y los 48 bloques GeGLU con kernels Triton fusionados (GEMV Split-K y un `lm_head` INT8 group-64 con pesos atados), logrando 11,255 GiB de VRAM estática y 11,956 GiB de pico con caché de 4K, sin RAM de host. El pipeline es `any-to-any` (texto, imagen y audio de entrada), con licencia Apache 2.0 y soporte de `AutoModelForCausalLM` y `AutoModelForImageTextToText`.

El modelo está orientado a despliegue en GPU de gama alta con presupuesto ajustado de memoria y a entornos air-gapped; el autor ofrece además variantes GGUF para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "unified" (Gemma 4 Unified): 48 capas de atención (40 de ventana deslizante + 8 globales `k_eq_v`), 48 bloques FFN GeGLU, 339 capas `Gemma4UnifiedRMSNorm`, proyectores de visión y audio encoder-free |
| Parametros totales | 11.977.699.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el benchmark usa caché de 4.608 slots y prompts de 4K |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) por canal de salida en atención y FFN; `lm_head` INT8 group-64 atado; proyectores multimodales en BF16; cuantización NVFP4 solo en una ablación interna no publicada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (checkpoint fragmentado, `custom_code`, librería `transformers`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it` (revisión fijada `43c9d014b231474fa7212dbb48a762566c2b255d`), un transformer multimodal con 48 capas de atención —40 de ventana deslizante y 8 globales con `k_eq_v`— y 48 bloques FFN GeGLU, es decir, 328 proyecciones lineales cuantizadas. La cuantización de QTensor es training-free y sin QAT: comprime atención y FFN a `float8_e4m3fn` con escalas por canal de salida y acelera la inferencia mediante kernels Triton Split-K GEMV. Los 11 tensores de los proyectores de visión (`embed_vision`) y audio (`embed_audio`) permanecen en `bfloat16` nativo dentro del mismo safetensors, sin fichero `mmproj` separado.

Las innovaciones declaradas incluyen un `lm_head` INT8 group-64 atado con un único lanzamiento Triton (1,13–1,16 ms/token, 916 GB/s, 95,4 % del pico GDDR7 de una RTX 5080), RMSNorm en Triton con `tl.sqrt_rn` IEEE para las 339 capas, y un `DualStaticGraphDecoderV3` opcional que cubre los grafos de decodificación de relleno (<1024) y de ventana deslizante (>=1024) con paridad greedy verificada 100/100. La divergencia KL media frente a BF16 exacto es 0,0833, con 95,36 % de top-1 y 8/8 de coincidencia en el siguiente token. Existen fallbacks portables a descompresión PyTorch para prefill por lotes (M > 1), GPUs con `sm < 80` y CPU. No se detallan en la información disponible los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento controlable mediante la plantilla de chat (`enable_thinking`, desactivado por defecto).
- Entrada multimodal: texto, imagen y audio (`image-text-to-text`, pipeline `any-to-any`), con proyectores de visión y audio en BF16.
- Razonamiento matemático y resolución de problemas: 83/100 en MATH-500 (niveles 3–5) en la evaluación del autor.
- Generación de código: 49/50 en HumanEval en la evaluación del autor.
- Estabilidad en cadenas de razonamiento largas: 5/5 en prompts CoT de 4K sin bucles ni NaN.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados en la ficha).

## Casos de uso

- Asistente multimodal en GPU de 12 GiB: el modelo procesa imagen, audio y texto en un único checkpoint safetensors con 11,956 GiB de pico a 4K, lo que permite desplegar un asistente que responde a capturas de pantalla o notas de voz en una RTX 5080 o A10 sin offload a RAM.
- Generación de código asistida en IDE: con 49/50 en HumanEval y 49,77 tok/s de decodificación pura con caché de 512, es adecuado para autocompletado y refactorización interactiva en local.
- Tutor de matemáticas con razonamiento extendido: 83/100 en MATH-500 niveles 3–5 y estabilidad 5/5 en CoT de 4K permiten cadenas de razonamiento largas sin bucles, activando `enable_thinking` en la plantilla de chat.
- Análisis de documentos con imagen y texto: el pipeline `any-to-any` y los proyectores BF16 permiten extraer información de capturas, diagramas o páginas escaneadas junto a texto en una sola pasada.
- Procesamiento de audio en local: los tensores `embed_audio` en BF16 permiten transcribir o interpretar audio de 40 ms por fragmento sin servidor externo, útil en entornos air-gapped.
- Despliegue en entornos sin conexión: el checkpoint no requiere descargas adicionales de `mmproj` ni de código remoto en el flujo PyTorch; para entornos sin Python, el autor publica GGUF para llama.cpp, Ollama y LM Studio.
- Evaluación comparativa de cuantización: al mantener paridad 1:1 de tokens (216/216) y KL media 0,0833 frente a BF16, sirve como referencia reproducible para validar pipelines de cuantización FP8 en modelos multimodales.

## Benchmarks y rendimiento

Evaluación del autor en RTX 5080, decodificación greedy (`do_sample=False`, `top_k=1`, `seed=42`), caché KV `f16`/`bf16` sin cuantizar, `enable_thinking=False`:

| Variante | Runtime | Multimodal | VRAM estática (GiB) | Pico 4K (GiB) | RAM host (GiB) | Decode bs=1 (tok/s) | MATH-500 (100) | HumanEval (50) | Estabilidad CoT 4K |
|---|---|---|---|---|---|---|---|---|---|
| V3-Pro (esta release, all-FP8) | PyTorch + Triton + DualCG | Sí (11 params BF16) | 11,255 | 11,956 (11,656 eager) | 0,000 | 36,92 (49,77 a 512) | 83/100 | 49/50 | 5/5 |
| G12-Q8_0 (`unsloth/gemma-4-12B-it-GGUF`) | llama.cpp CUDA 13.5 | No (solo texto) | 12,771 | 12,785 | 1,036 | 60,60 | 79/100 | 49/50 | 5/5 |
| G12-UD-Q4_K_XL (`unsloth/gemma-4-12B-it-GGUF`) | llama.cpp CUDA 13.5 | No (solo texto) | 7,834 | 7,849 | 0,684 | 91,95 | 82/100 | 49/50 | 4/5 |
| V3-Compact-NVFP4 (ablación interna, no publicada) | PyTorch + Triton + DualCG | Sí (11 params BF16) | 8,060 | 8,972 (8,594 eager) | 0,000 | 38,22 (58,43 a 512) | 75/100 | 49/50 | 4/5 |

Notas de metodología del autor: el throughput de V3-Pro depende del ancho de slot de `StaticCache` (49,77 tok/s a 512 slots, 39,86 tok/s a 2.688 slots, 36,92 tok/s a 4.608 slots, 18,40 tok/s en eager sin CUDA Graph). La paridad de tokenización entre `AutoTokenizer` y `llama-server /tokenize` es 216/216. No hay datos de benchmarks independientes ni de MMLU, GSM8K u otros conjuntos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,255 GiB estática, 11,656 GiB pico eager y 11,956 GiB pico con `DualStaticGraphDecoderV3` y caché de 4.608 slots; 0,000 GiB de RAM de host según el autor.
- GPU objetivo: RTX 5080 (GDDR7, `sm_120`), donde se midieron 916 GB/s en el `lm_head` y 833–857 GB/s en los GEMV FP8 en frío.
- GPUs compatibles con los kernels Triton: requieren `sm >= 80`; para `sm < 80` existe fallback portable a descompresión PyTorch, con menor rendimiento.
- GPU de consumo: sí cabe en una GPU de 12 GiB (RTX 5080, RTX 4070 Ti de 12 GiB, RTX 3060 de 12 GiB) siempre que se cumpla `sm >= 80` para los kernels acelerados; en `sm < 80` el fallback puede exceder el presupuesto.
- Despliegue: PyTorch con `transformers` (`AutoModelForCausalLM`, `AutoModelForImageTextToText`), kernels Triton propios y `DualStaticGraphDecoderV3` opcional. Para llama.cpp, Ollama o LM Studio el autor remite a sus releases GGUF (esta release FP8 no es un GGUF).
- Latencia y throughput: 49,77 tok/s con caché de 512 slots, 39,86 tok/s con 2.688 slots y 36,92 tok/s con 4.608 slots en RTX 5080; 18,40 tok/s en modo eager sin CUDA Graph. El `lm_head` consume 1,13–1,16 ms por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MATH-500 / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor gemma-4-12b-it-qtensor (V3-Pro) | 11,98 B | no disponible (caché de 4.608 slots en benchmark) | 83/100 / 49/50 | Apache 2.0 | Hugging Face, safetensors, multimodal |
| unsloth/gemma-4-12B-it-GGUF Q8_0 | 11,98 B (base) | no disponible | 79/100 / 49/50 | Apache 2.0 | Hugging Face, GGUF, solo texto (sin `mmproj`) |
| unsloth/gemma-4-12B-it-GGUF UD-Q4_K_XL | 11,98 B (base) | no disponible | 82/100 / 49/50 | Apache 2.0 | Hugging Face, GGUF, solo texto (sin `mmproj`) |
| Qtensor/gemma-4-e2b-it-qtensor | no disponible (variante E2B, <4 GiB) | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors |

Frente a las variantes GGUF, V3-Pro conserva los proyectores multimodales en BF16 y reduce la VRAM frente a Q8_0 en 1,52 GiB, a costa de menor throughput de decodificación (36,92 frente a 60,60 tok/s). Frente a UD-Q4_K_XL, V3-Pro usa 4,1 GiB más de VRAM pero mantiene multimodalidad y mejor estabilidad en CoT de 4K (5/5 frente a 4/5).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base `google/gemma-4-12B-it`.
- Riesgo de alucinación: no cuantificado en la información disponible; la divergencia KL media de 0,0833 frente a BF16 indica una degradación pequeña pero no nula en la distribución de salida.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados en la ficha; el benchmark solo valida hasta 4K con caché de 4.608 slots.
- Restricciones de licencia: el campo `license` es Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4; conviene revisar los términos de uso de Gemma 4 antes de un despliegue comercial.
- Dependencia de kernels propios: el rendimiento y el presupuesto de VRAM declarados asumen Triton y `sm >= 80`; en GPUs anteriores o en CPU se usa el fallback PyTorch, con throughput mucho menor y posible consumo de memoria distinto.
- Prefill por lotes: el camino acelerado no cubre `M > 1`; los prefill por lotes caen al fallback portable.
- Reproducibilidad: los benchmarks son del autor, en una única RTX 5080 y con prompts deterministas; no hay validación independiente.
- Multimodalidad en GGUF: las variantes GGUF comparadas en la tabla del autor no incluyen `mmproj`, por lo que no son equivalentes funcionalmente a esta release.
- Estado del arte del repositorio: 58 descargas y 0 likes en el momento de la consulta; es una release reciente (creada el 2026-12-13) sin adopción pública contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Variante E2B: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Releases GGUF del autor: https://huggingface.co/Qtensor
- Variante GGUF de referencia citada: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
