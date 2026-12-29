# slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24-v2

## Resumen

Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24-v2 es una cuantización de alta fidelidad del modelo base meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b405), publicada por el usuario slybase. Se trata de un checkpoint de 30.000 millones de parámetros comprimido a 4,4 bits por peso efectivos mediante EXL3 (ExLlamaV3) con codebooks mul24 y embeddings de tokens en 8 bits, lo que reduce el tamaño en disco a 17,82 GB (16,60 GiB) repartidos en tres shards de safetensors.

La relevancia de esta ficha radica en que es una cuantización optimizada específicamente para hardware AMD RDNA4 (gfx1201), en concreto una Radeon AI PRO R9700 de 32 GiB con límite de 210 W, usando el motor TensorFold con kernels HIP nativos. El autor reporta una fidelidad del 99,12 % (Macro-KL 0,008875) frente al profesor BF16 en el conjunto QuantMark full_standard, y un rendimiento de decodificación de 143,8 tok/s en mediana ponderada, con 465,9 tok/s en modo multistream C16.

El modelo está orientado a generación de texto y conversación en inglés, con licencia Apache-2.0, y su perfil de despliegue es text-only (la torre de visión de 6 bits se incluye en el checkpoint pero no se sirve en el perfil recomendado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Muse-Glimmer), con torre de visión acoplada en el checkpoint base; cuantización EXL3 con codebooks mul24/mul1 |
| Parametros totales | 30B nominales (27,85B en el decoder de texto); 8.909.741.056 parámetros de pesos según metadatos del Hub |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 64K y 131K verificados en las mediciones de VRAM del autor (ctx=64K y ctx=131K) |
| Tipos de cuantizacion | EXL3 4,4 bpw efectivos: atención de texto 6-bit mul24 (260 tensores), MLP 4-bit mul24 (156 tensores), lm_head 6-bit mul1, embed_tokens 8-bit EXL3 mul1 (trellis + signs), visión 6-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 17,82 GB / 16,60 GiB); librería tensorfold |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Muse-Glimmer con 27,85B parámetros en el decoder de texto y una torre de visión acoplada. Esta ficha corresponde a una cuantización post-entrenamiento (PTQ) realizada con EXL3 sobre el checkpoint BF16 de meta-models/Muse-Glimmer-1.5-30B en la revisión 4bc2b405. La cuantización emplea una mezcla de precisión por tipo de tensor: atención en 6 bits con codebook mul24, capas MLP en 4 bits con mul24, lm_head en 6 bits mul1 y embeddings de tokens en 8 bits EXL3 con representación trellis + signs.

La innovación técnica principal de la versión v2 respecto a v1 es el embedding de tokens en 8 bits EXL3, que reduce el checkpoint en 1,33 GB (1,25 GiB) manteniendo una similitud coseno de 0,999994 frente al embedding BF16 y una fidelidad QuantMark idéntica (99,12 %, Macro-KL 0,008875). El motor TensorFold cand7c añade kernels nativos HIP para el embedding EXL3 de 8 bits, caché KV global i8_wht, decodificación especulativa Tree15 con ramificación raíz ampliada (adaptiveBranch >= 4), KV-keep por lotes en las 52 capas y planificación multistream con TF_DRAFT_FRAME_STREAMS=3. El autor reporta además un borrador companion (Muse-Glimmer-1.5-30B-assistant, DFlash-2) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multiturno en inglés.
- Razonamiento con modo de pensamiento configurable (el autor menciona effort=xhigh y effort=high en las mediciones; las etiquetas think se gestionan en el motor).
- Generación de código, con categorías específicas medidas en BetterBench: code, file_edit, json.
- Matemáticas (categoría math medida en BetterBench).
- Razonamiento multi-paso y tareas agénticas (categoría agentic en QuantMark, con KL 0,001705 y fidelidad 99,83 %).
- Resumen y redacción de prosa (categorías summarization y prose en BetterBench).
- Decodificación especulativa mediante el borrador companion Muse-Glimmer-1.5-30B-assistant (DFlash-2).
- Capacidad de visión presente en el checkpoint (torre de 6 bits), aunque el perfil de servicio recomendado es text-only.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código en local sobre GPU AMD: el modelo mantiene 132,9 tok/s en la categoría code de BetterBench y 173,5 tok/s en file_edit, lo que permite integrarlo en editores o pipelines de revisión de parches con latencia interactiva en una única R9700 de 32 GiB.
- Atención al cliente automatizada en inglés: con contexto verificado de 64K y 131K tokens y 181,7 tok/s en chat, puede gestionar conversaciones multiturno largas con historial extenso sin salir de una GPU consumer/prosumer.
- Procesamiento de documentos largos y resumen: el prefill frío de 2.170 tok/s a 64K y los 209,9 tok/s de decodificación en summarization permiten resumir contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Servicio concurrente de bajo coste: con 342,5 tok/s a concurrencia c=8 y 465,9 tok/s en C16 128 con paridad 16/16, es adecuado para servir a varios usuarios simultáneos en un nodo único con 210 W de consumo.
- Automatización agéntica y flujos multi-paso: la fidelidad del 99,83 % en el dominio agentic de QuantMark indica que la cuantización preserva el comportamiento del modelo base en tareas de planificación y uso de herramientas, siempre que el motor exponga esas capacidades.
- Generación de JSON estructurado y extracción de datos: la categoría json rinde 167,0 tok/s, útil para pipelines de extracción de entidades o rellenado de esquemas en backends de datos.
- Evaluación e investigación de cuantización: el checkpoint incluye métricas reproducibles (QuantMark, WikiText-2 KL 0,014993, Top-1 95,54 %) y pines de motor y receta, lo que lo convierte en una referencia para estudiar el impacto de EXL3 en modelos de 30B.

## Benchmarks y rendimiento

Calidad (QuantMark full_standard, 210 filas públicas, 228.112 tokens; evaluación dequant_ref_only frente al profesor BF16):

| Dominio / metrica | EXL3 4.4bpw v2 (m24-e8) | Fidelidad | Meta NVFP4 (publico) | Ratio KL (NVFP4 / v2) |
|---|---:|---:|---:|---:|
| Macro (10 dominios) | 0,008875 | 99,12 % | 0,040276 (96,05 %) | 4,54x |
| Code (6.269 tok) | 0,006557 | 99,35 % | 0,027290 (97,31 %) | 4,16x |
| Agentic (10.840 tok) | 0,001705 | 99,83 % | 0,011759 (98,83 %) | 6,90x |
| Reasoning (8.954 tok) | 0,002288 | 99,77 % | no disponible | no disponible |
| RealMark Sessions (14.984 tok) | 0,015709 | 98,44 % | 0,084793 (91,87 %) | 5,40x |
| Top-1 Match Rate | 96,05 % (0,960506) | no disponible | no disponible | no disponible |

Referencias del autor: Meta NVFP4 verificado en leaderboard QuantMark con Macro-KL 0,03805 (96,27 % de fidelidad, 14,59 GiB); EXLR8 K4 verificado con 0,00918 (99,09 %, 16,7 GiB).

KL en tiempo de servicio (TensorFold HIP cand7c, exl3_int8=on, head_screen=on): WikiText-2 (8 x 2048 frente a profesor BF16) con kld_mean = 0,014993, Top-1 95,54 %, PPL 6,231, cero salidas no finitas. Paridad greedy m24-e8 frente a m24: 64/64 en flujo único y 16/16 en concurrencia.

Rendimiento (1x AMD Radeon AI PRO R9700, 210 W, BetterBench 26.12.2.2, temp=0,7, caché de prefijo fría, 3 calentamientos + 20 pasadas medidas, effort xhigh, kv=i8_wht, Tree15):

| Metrica | v2 (cand7c + m24-e8, 210 W) | v1 (m24, 210 W) |
|---|---:|---:|
| Mediana ponderada de decodificación | 143,8 tok/s (update p99 39,8 ms) | 68,83 tok/s |
| code / chat / summarization | 132,9 / 181,7 / 209,9 tok/s | no disponible |
| file_edit / math / json | 173,5 / 168,4 / 167,0 tok/s | no disponible |
| reasoning / prose | 119,3 / 111,0 tok/s | no disponible |
| Prefill frío 8K / 32K / 64K | 2.415 / 2.340 / 2.170 tok/s | 2.136 / 1.908 / 1.659 tok/s |
| Concurrencia c=1 / c=2 / c=4 / c=8 (FS=2) | 107,0 / 187,8 / 273,4 / 342,5 tok/s | 68,5 / 104,1 / 130,0 / 162,9 tok/s |
| Multistream C16 128 / C16 256 (FS=3, effort=high) | 465,9 / 421,5 tok/s (paridad 16/16) | no disponible |
| VRAM (ctx=64K, par=1 / ctx=131K, par=1) | 20,57 GiB / 21,28 GiB | no disponible |

Nota del autor: la concurrencia de v1 se midió con effort de pensamiento distinto; el dato aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,57 GiB con contexto de 64K y paralelismo 1; 21,28 GiB con contexto de 131K y paralelismo 1, según mediciones del autor en el motor TensorFold.
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GiB, gfx1201, RDNA4) con límite de 210 W. Los kernels EXL3/HIP del motor están optimizados para gfx1201.
- GPU NVIDIA: no disponible; el checkpoint está etiquetado para ROCm/RDNA4 y no se documenta soporte en CUDA.
- Cabe en GPU consumer: sí, en tarjetas con al menos 24 GiB de VRAM si se respeta el perfil de 64K (20,57 GiB); en GPUs de 16 GiB no cabe con el contexto medido.
- Opciones de despliegue: TensorFold (fork SlyBase/TensorFold@muse-glimmer-exl3-v2, Apache-2.0) con receta de servicio SlyBase/tensorfold-r9700-recipes/muse-glimmer-1.5-30b. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: 143,8 tok/s de mediana ponderada en decodificación, 2.170 tok/s de prefill a 64K, 465,9 tok/s en C16 128 multistream, con update p99 de 39,8 ms y cero fallos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (Macro-KL QuantMark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24-v2 (esta ficha) | 30B (27,85B texto), 4,4 bpw | 64K / 131K verificados | 0,008875 (99,12 %) | Apache-2.0 | Hugging Face, motor TensorFold |
| Meta NVFP4 (mismo modelo base, cuantización oficial) | 30B, NVFP4 (14,59 GiB) | no disponible | 0,03805 verificado en leaderboard (96,27 %) | no disponible | no disponible |
| EXLR8 K4 (mismo modelo base) | 30B, 16,7 GiB | no disponible | 0,00918 (99,09 %) | no disponible | no disponible |
| Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24 (v1, mismo autor) | 30B, 4,4 bpw con embedding BF16 | no disponible | 99,12 % (idéntica) | Apache-2.0 | Hugging Face |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la información proporcionada no incluye modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés (en); el rendimiento en castellano u otros idiomas no está verificado.
- Hardware: el checkpoint y el motor están optimizados para AMD RDNA4 (gfx1201) con ROCm; no hay evidencia de funcionamiento en CUDA ni en GPUs NVIDIA.
- Ecosistema: la librería tensorfold y el fork del motor son específicos del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a producción.
- Perfil text-only: aunque el checkpoint incluye una torre de visión de 6 bits (1,30 GiB), el perfil de servicio recomendado no la utiliza; las capacidades de visión no están verificadas en esta cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o tasa de alucinación específicas para esta cuantización; la fidelidad del 99,12 % respecto al profesor BF16 acota la degradación por cuantización, no los errores propios del modelo base.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el borrador companion tienen sus propias condiciones que deben verificarse antes de desplegar.
- Reproducibilidad: los benchmarks de rendimiento dependen de la versión exacta del motor (cand7c), la receta de servicio y el límite de 210 W; otros entornos pueden arrojar cifras distintas.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-29; se trata de una publicación reciente sin validación externa.
- Contexto: las mediciones de VRAM cubren 64K y 131K, pero no se especifica la longitud máxima de contexto soportada por el modelo base.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24-v2
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador companion: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Versión anterior v1: https://huggingface.co/slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24
- Motor TensorFold (fork): https://github.com/SlyBase/TensorFold/tree/muse-glimmer-exl3-v2
- Receta de servicio R9700: https://github.com/SlyBase/tensorfold-r9700-recipes/tree/main/muse-glimmer-1.5-30b
- Repositorio TensorFold: https://github.com/SlyBase/TensorFold
