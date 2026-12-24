# Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD

## Resumen

NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD es un contenedor de pesos en formato `.rad` para el modelo multimodal de tipo mezcla de expertos Mistral 5 NemoChonk Nano, publicado por el usuario Pearcenator y derivado del checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo tiene 95,2B parámetros totales con 6,7B activos por token, incorpora un codificador de visión Pixtral de 30 capas y procesa entradas de imagen y texto (`image-text-to-text`). El contenedor está preparado para tensor-parallel de grado 4 (`TP4`) sobre GPUs AMD RDNA4 (`gfx1201`), con pesos cuantizados `IQ8R` (`w8a8`, `fwht128`), expertos enrutados en `MXFP4` nativo y una cabeza LM `int8` sin rotar.

La relevancia de esta publicación es de infraestructura más que de investigación: es una receta de cuantización y despliegue orientada a ROCm sobre GPUs AMD Radeon AI PRO R9700 de 32 GB. El contenedor pesa 54,93 GiB y, según el autor, cabe en 4x R9700 con `placement: all_vram` (16,37 GiB por tarjeta de pesos más 12,16 GiB por tarjeta de caché KV en FP8) o en una configuración mixta de 2x R9700 con 128 GB de RAM en modo `expert_tiered`. Incluye además una lista de vocabulario reducida (`nemochonk-draft-vocab.txt`, 65.536 IDs) para decodificación especulativa con cabecera MTP acoplada.

Su interés práctico es inmediato para quien quiera servir un MoE multimodal de ~95B en hardware AMD de gama profesional con alta tasa de tok/s por stream, aunque la licencia `mistral-5-ecosystem-open-weight-license` impone condiciones específicas que conviene revisar antes de cualquier uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados) + codificador de visión Pixtral de 30 capas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 131K (sesiones full de 131K citadas en la configuración de 4x R9700) |
| Tipos de cuantizacion | IQ8R (`w8a8`, `fwht128`, grupo 256 en tronco y bloque MTP), expertos enrutados en MXFP4 nativo, cabeza LM en int8 sin rotar (`logits_gemm_i8`, grupo 128), caché KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | `.rad` (contenedor Radiance, 54,93 GiB / 58.977.361.920 bytes), TP4-safe |

## Arquitectura y entrenamiento

El checkpoint base es un MoE multimodal de 95,2B totales y 6,7B activos. Además del tronco de mezcla de expertos, incorpora un codificador visual Pixtral de 30 capas y una cabecera de predicción multi-token (MTP) acoplada que se emplea para decodificación especulativa. La publicación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de Mistral y no está recogida aquí.

Lo específico de este contenedor es el esquema de cuantización diseñado para tensor-parallel 4. El tronco y las lineales del bloque MTP usan `IQ8R` con transformada `fwht128` y grupos de 256 entradas; los pesos `*blk.*.gdp_out.weight` se rotan con grupos de 128 para que la dimensión `K / 4 = 384` divida de forma entera en TP1, TP2 y TP4. Los expertos enrutados se mantienen en `MXFP4` nativo sin pérdida, y la cabeza `output.weight` va en `int8` sin rotar. La lista `nemochonk-draft-vocab.txt` reduce el vocabulario Tekken v15 (262.144 tokens) a 65.536 IDs ordenados por frecuencia, con una rodaja de 49.152 IDs en servicio por defecto; esto reduce unas 10,7 veces las lecturas de la cabecera de borrador MTP manteniendo verificación sin pérdida en el tronco.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento expuesto en el perfil de evaluación (`reasoning`).
- Generación de código y edición de ficheros (`code`, `file_edit` en los perfiles medidos).
- Matemáticas y generación de JSON estructurado (`math`, `json`).
- Comprensión de imágenes mediante el codificador Pixtral de 30 capas: la model card confirma reconocimiento de imágenes verificado.
- Tool calling y function calling: se cita explícitamente la estructura `[TOOL_CALLS]` verificada.
- Decodificación especulativa con cabecera MTP acoplada y shortlist de vocabulario de borrador.
- Capacidades multilingües: no disponible (la ficha de Hugging Face no lista idiomas).
- Ventana de contexto larga: hasta 131K tokens en sesión completa según la configuración de 4 tarjetas.

## Casos de uso

- Servicio de chat multiusuario en hardware AMD: con 12,16 GiB por tarjeta de caché KV en FP8 y sesiones completas de 131K, el contenedor permite atender conversaciones largas concurrentes en un nodo de 4x R9700 sin salir de VRAM.
- Atención al cliente con contexto largo: la ventana de 131K y el tool calling permiten mantener historiales extensos y consultar sistemas externos mediante `[TOOL_CALLS]` en una única conversación.
- Asistente de edición de código en IDE: el perfil `file_edit` es el de mayor rendimiento medido (372,4 tok/s en la configuración v2.12.1), lo que lo hace adecuado para bucles de edición de ficheros con respuesta casi inmediata.
- Generación de JSON estructurado para integración de sistemas: el perfil `json` alcanza 389,1 tok/s, útil para extracción de campos y pipelines de automatización.
- Análisis de documentos con imagen: el codificador Pixtral permite procesar capturas, diagramas o páginas escaneadas junto con texto en el mismo flujo `image-text-to-text`.
- Procesado por lotes de resúmenes y matemáticas: los perfiles `summarization` (336,3 tok/s) y `math` (364,6 tok/s) con prefill de 13,4K tok/s a 16K permiten ingesta masiva de documentos con latencia de primer token de ~36 ms.
- Despliegue en estaciones de trabajo con GPU híbrida: el modo `expert_tiered` de 2x R9700 más 128 GB de RAM sirve como alternativa cuando no hay cuatro tarjetas disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia con BetterBench (corpus v1.0, 29 prompts en 8 categorías, 2 pasadas de calentamiento y 5 medidas por categoría, `temp=1.0`, caché de prefijo fría) sobre 4x Radeon AI PRO R9700 a 210 W y -70 mV.

| Metrica (BetterBench 0.6.1, 4x R9700 TP4) | Ref BF16-Trunk TP4 | IQ8R-Head EP4 base | Superopt Width-Split + spec=4 (210 W) | Superopt Width-Split (250 W) |
|---|---:|---:|---:|---:|
| Decode combinado single-stream (mediana ponderada) | 214,7 tok/s | 232,5 tok/s | 319,2 tok/s | 324,8 tok/s |
| `math` / `json` | 237,5 / 254,5 tok/s | 255,3 / 254,0 tok/s | 352,8 / 359,0 tok/s | 374,0 / 368,6 tok/s |
| `summarization` / `file_edit` | 227,8 / 239,1 tok/s | 243,4 / 260,2 tok/s | 362,2 / 353,5 tok/s | 358,4 / 350,1 tok/s |
| `code` / `chat` | 208,9 / 189,1 tok/s | 246,4 / 224,5 tok/s | 325,1 / 291,6 tok/s | 331,0 / 309,5 tok/s |
| `reasoning` / `prose` | 210,0 / 167,8 tok/s | 207,5 / 191,1 tok/s | 293,8 / 249,7 tok/s | 299,4 / 262,9 tok/s |
| TTFT p50 / p99 de actualización | 54 ms / 13,2 ms | 45 ms / 11,2 ms | 41 ms / 9,1 ms | 35 ms / 8,1 ms |
| Concurrencia `c1` / `c4` (32/32 OK) | no disponible / 485,0 tok/s | 220,0 / 561,7 tok/s | 294,9 / 694,8 tok/s | 306,8 / 725,3 tok/s |
| Concurrencia `c8` / `c16` | no disponible | no disponible | no disponible | no disponible |

Resultados adicionales publicados:

| Metrica | Valor |
|---|---|
| v2.13.0 + TP4-Lab (ABI 53), decode combinado | 321,4 tok/s (`code` 328,3, `reasoning` 287,6), p99 8,7 ms, TTFT 36,0 ms, KV 12,74 GiB/tarjeta |
| v2.12.1 + TP4-Lab, decode combinado | 329,9 tok/s, p99 8,7 ms, TTFT p50 35,9 ms |
| Perfiles por categoría (v2.12.1) | `chat` 325,6, `code` 339,1, `file_edit` 372,4, `json` 389,1, `math` 364,6, `prose` 265,6, `reasoning` 295,5, `summarization` 336,3 tok/s |
| Prefill en frío (v2.12.1) | 2K 11.602,2; 8K 13.370,8; 16K 13.421,5; 32K 13.423,9; 64K 13.170,9 tok/s |
| KLD mediana frente a oráculo BF16-trunk | 0,004457 nats (media 0,008149) |
| Acuerdo top-1 de token | 94,25 % |
| Perplejidad | 14,2059 frente a 14,0727 (factor 1,0095x) |
| Determinismo TP4 | 300/300 respuestas greedy idénticas bit a bit |

## Requisitos de hardware

- VRAM para `all_vram` en TP4: 16,37 GiB por tarjeta de pesos más 12,16 GiB por tarjeta de caché KV en FP8, sobre 4 tarjetas de 32 GB (12,74 a 12,16 GiB de KV por tarjeta según la configuración).
- Configuración recomendada: 4x AMD Radeon AI PRO R9700 (32 GiB GDDR6, `gfx1201`, PCIe 4.0 x16), `tp-wire: exact`, `embedding-placement: vram`, `kv-cache-dtype: fp8`.
- Alternativa con menos tarjetas: 2x R9700 de 32 GB más 128 GB de RAM en modo `expert_tiered`, y también existe perfil TP2.
- GPU compatibles por arquitectura: requiere RDNA4 (`gfx1201`) y ROCm; no se documenta soporte en NVIDIA ni en GPUs AMD de generaciones anteriores.
- No cabe en GPU de consumo: el contenedor pesa 54,93 GiB y las cuantizaciones IQ8R/MXFP4 no reducen lo suficiente como para entrar en una tarjeta de 24 GB.
- Motor de despliegue: runtime Radiance (librería `radiance`), con `RadianceTP4-Lab` v2.13.0 + TP4-Lab (PR #54, ABI 53) como receta recomendada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 321,4 a 329,9 tok/s de decode single-stream, TTFT p50 de 35,9 ms, p99 de 8,7 ms y 13,4K tok/s de prefill a 16K en el nodo de 4 tarjetas a 210 W con -70 mV.

## Comparativa con modelos similares

Los únicos modelos comparables documentados en la información disponible son otros contenedores del mismo autor y del mismo linaje NemoChonk.

| Modelo | Parametros | Formato y tamano | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD (este) | 95,2B totales / 6,7B activos | `.rad`, 54,93 GiB, IQ8R + MXFP4 | 321,4 a 329,9 tok/s single-stream en 4x R9700; 13,4K tok/s prefill 16K | mistral-5-ecosystem-open-weight-license | Público en Hugging Face, 0 descargas |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B totales / 24B activos | GPTQ, 165,60 GiB | 145,2 tok/s single-stream; 4.580 tok/s prefill 16K; 4,04 GiB/tarjeta de KV en TP4 | no disponible en la información | Público en Hugging Face |
| NemoChonk-Flash-422B-IQ3R-RAD | 422B totales / 24B activos | `.rad`, 176,27 GiB, IQ3R sin podar | no disponible | no disponible en la información | Público en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | no disponible | no disponible en la información | Público en Hugging Face |

Alternativas de otros fabricantes con tamaño y capacidades análogas no aparecen en la información proporcionada, por lo que no se puede establecer comparación cuantitativa con ellas.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` con nombre de licencia `other`: hay que consultar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se resumen en la ficha.
- Compatibilidad de hardware muy restringida: está construido y validado para ROCm sobre RDNA4 (`gfx1201`); no se documenta funcionamiento en otras GPU ni en CPU.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe equivalente al castellano sin validación propia.
- Riesgo de alucinación propio de un MoE multimodal de 6,7B parámetros activos: la ventana de contexto grande no elimina el riesgo de fabricación de contenido.
- La cuantización IQ8R/MXFP4 es con pérdida en el tronco: la comparación frente al oráculo BF16 arroja KLD mediana de 0,004457 nats, 94,25 % de acuerdo top-1 y una perplejidad un 0,95 % superior; aceptable para inferencia, pero no es un modelo sin pérdida.
- Las métricas publicadas son de inferencia y velocidad, no de calidad en tareas: no hay MMLU, HumanEval ni GSM8K, así que no hay evidencia independiente de capacidades de razonamiento o código.
- La lista de vocabulario de borrador requiere mantener el fichero `nemochonk-draft-vocab.txt` con su SHA-256 exacto para que la decodificación especulativa sea sin pérdida; un desajuste puede degradar la calidad.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 18 de diciembre de 2026: es una publicación muy reciente y sin validación de la comunidad.
- El rendimiento medido es de un único nodo de 4 tarjetas a 210 W con -70 mV; variaciones de vatios, versión del runtime (v2.10.1 frente a v2.13.0) y ajustes de `spec` cambian los números de forma apreciable (de 232,5 a 329,9 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Laboratorio TP4: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio anterior del autor: https://github.com/Pearcenator/RadianceNemoChonk
- Configuración TP4 all-VRAM: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-nemochonk-nano-allvram.yaml
- Pull request upstream de Radiance (fix `--draft-vocab`): https://codeberg.org/StillDeadcode/radiance/pulls/1596
- Contenedor Flash 422B podado: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Contenedor Flash 422B sin podar: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
