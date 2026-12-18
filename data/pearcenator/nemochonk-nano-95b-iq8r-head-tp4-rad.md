# Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD

## Resumen

NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD es un contenedor de pesos cuantizados en formato `.rad` del modelo Mistral 5 NemoChonk Nano 95B-A7B Preview (95,2B parámetros totales, 6,7B activos), preparado por el usuario Pearcenator para el motor de inferencia Radiance v2.10.1 sobre GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700). El modelo base es una arquitectura Mixture of Experts (MoE) de Mistral con capacidades de visión (Pixtral, 30 capas) y predicción multi-token (MTP).

La ficha resuelve un problema de despliegue concreto: ofrecer una cuantización IQ8R con layout seguro para tensor parallelism de grado 4 (TP4) que cabe en 4x R9700 de 32 GB (16,37 GiB por tarjeta en modo `all_vram`), manteniendo una calidad numérica muy cercana al oráculo BF16 (KLD mediana de 0,004457 nats, acuerdo top-1 del 94,25 %). Es relevante para quienes despliegan modelos MoE grandes en hardware AMD ROCm/RDNA4, un nicho con pocas alternativas optimizadas.

El repositorio ocupa 59,0 GB y se publica bajo la licencia `mistral-5-ecosystem-open-weight-license`. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision Pixtral (30 capas) y cabeza MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 131.072 tokens (sesiones completas de 131K en el preset de referencia) |
| Tipos de cuantizacion | IQ8R rotado (w8a8, fwht128, grupo 256 en tronco y bloque MTP; grupo 128 en `gdp_out`), int8 no rotado para `output.weight` (logits_gemm_i8, grupo 128) y MXFP4 nativo para expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Contenedor `.rad` (Radiance, RAD_ABI_VERSION 51); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Mistral con 95,2B parámetros totales y 6,7B activos por token, lo que permite un coste de cómputo por token propio de un modelo de ~7B mientras se conserva la capacidad de un modelo de ~95B. Incluye un codificador de visión Pixtral de 30 capas (pipeline `image-text-to-text`) y una cabeza de predicción multi-token (MTP) que el contenedor aprovecha para decodificación especulativa acoplada.

La cuantización es la innovación principal de esta ficha: el tronco y el bloque MTP usan IQ8R rotado con transformada FWHT de 128 puntos y grupos de 256, y los pesos `*blk.*.gdp_out.weight` se rotan en grupos de 128 para que K/4 = 384 divida de forma exacta en TP1, TP2 y TP4. Los expertos enrutados se mantienen en MXFP4 nativo sin rotación, y la cabeza LM usa int8 no rotado. El contenedor incluye además una lista corta de vocabulario para el borrador MTP (`nemochonk-draft-vocab.txt`, 65.536 IDs ordenados por frecuencia, con un corte de servicio por defecto de 49.152 filas que reduce 10,7x las lecturas de la cabeza borrador). Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso (categorías `reasoning`, `math`, `prose` evaluadas en BetterBench 0.6.1).
- Generación de código y edición de ficheros (categorías `code` y `file_edit`).
- Comprensión de imágenes: pipeline `image-text-to-text` con visión Pixtral de 30 capas; el autor verifica reconocimiento de imágenes en el contenedor.
- Tool calling estructurado mediante el formato `[TOOL_CALLS]`, verificado en las pruebas del autor.
- Decodificación especulativa acoplada con cabeza MTP y vocabulario borrador reducido (hasta 3 tokens especulativos, `draft-coupling: on`, `draft-verify: traversal`).
- Salidas JSON estructuradas (categoría `json` evaluada).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches y edición de ficheros, con 347 tok/s en `file_edit` y 327 tok/s en `code` (configuración superopt a 210 W), y tool calling estructurado `[TOOL_CALLS]` para invocar herramientas del entorno.
- Atención al cliente multi-turno: con 131.072 tokens de contexto y 285-310 tok/s en `chat`, puede mantener conversaciones largas con historial extenso y TTFT p50 de 35 ms en el preset de referencia.
- Procesamiento de documentos con imágenes: al ser un modelo `image-text-to-text` con visión Pixtral, puede extraer información de capturas, formularios o diagramas junto con texto, útil en flujos de digitalización y resumen.
- Razonamiento matemático y análisis estructurado: la categoría `math` alcanza 338-374 tok/s y la de `json` 338-369 tok/s, adecuado para generación de informes con esquema fijo o resolución de problemas paso a paso.
- Resumen de documentos largos: con prefill de 64K a 8.789-9.187 tok/s y contexto de 131K, es viable resumir contratos, informes o hilos completos en una sola pasada.
- Servicio de inferencia de alta concurrencia en hardware AMD: en modo `expert_tiered` con 2x R9700 y 128 GB de RAM, o en `all_vram` con 4x R9700, soporta hasta 16 secuencias concurrentes con 1.084,7 tok/s agregados a c16, apto para backends compartidos por varios usuarios.
- Despliegue en clústeres ROCm/RDNA4: el contenedor TP4 con `tp-wire: exact` y determinismo bit a bit (300/300 respuestas greedy idénticas) facilita entornos reproducibles de investigación en GPUs AMD.

## Benchmarks y rendimiento

Resultados medidos por el autor en 4x AMD Radeon AI PRO R9700 (gfx1201, 32 GiB GDDR6, PCIe 4.0 x16, offset -70 mV, `tp-wire: exact`, `placement: all_vram`, KV en FP8, lista MTP de 49.152 filas) con BetterBench 0.6.1 (corpus v1.0, 29 prompts en 8 categorías, 2 calentamientos + 5 pasadas medidas por categoría, temp=1.0, caché de prefijo en frío):

| Metrica (BetterBench 0.6.1, 4x R9700 TP4) | Ref BF16-Trunk TP4 (210 W) | IQ8R-Head EP4 base (210 W) | Superopt Width-Split + lane1 (210 W) | Superopt Width-Split + lane1 (250 W) |
|---|---:|---:|---:|---:|
| Decodificación combinada single-stream (mediana ponderada) | 214,7 tok/s | 232,5 tok/s | 316,8 tok/s (+47,6 %) | 324,8 tok/s (+51,3 %) |
| `math` / `json` | 237,5 / 254,5 tok/s | 255,3 / 254,0 tok/s | 338,1 / 338,4 tok/s | 374,0 / 368,6 tok/s |
| `summarization` / `file_edit` | 227,8 / 239,1 tok/s | 243,4 / 260,2 tok/s | 346,5 / 347,1 tok/s | 358,4 / 350,1 tok/s |
| `code` / `chat` | 208,9 / 189,1 tok/s | 246,4 / 224,5 tok/s | 327,1 / 285,4 tok/s | 331,0 / 309,5 tok/s |
| `reasoning` / `prose` | 210,0 / 167,8 tok/s | 207,5 / 191,1 tok/s | 279,9 / 283,9 tok/s | 299,4 / 262,9 tok/s |
| TTFT p50 / update p99 single-stream | 54 ms / 13,2 ms | 45 ms / 11,2 ms | 35 ms / 8,3 ms | 35 ms / 8,1 ms |
| Concurrencia c1 / c4 (32/32 OK) | — / 485,0 tok/s | 220,0 / 561,7 tok/s | 293,4 / 698,6 tok/s | 306,8 / 725,3 tok/s (326,4 en c1 med) |
| Concurrencia c8 / c16 (32/32 OK) | — | 792,0 / 1.006,1 tok/s | 938,5 / 1.059,8 tok/s | 954,1 / 1.084,7 tok/s |
| Prefill en frío 8K / 16K / 32K / 64K | — / — / — / 7.797 | 8.636 / 8.540 / 8.329 / 7.891 | 9.804 / 9.663 / 9.364 / 8.789 | 9.886 / 9.923 / 9.687 / 9.187 tok/s |

Calidad numérica frente al oráculo BF16-Trunk (539 posiciones sobre 16 documentos retenidos, vocabulario completo de 262.144 tokens): KLD mediana de 0,004457 nats (media 0,008149 nats), acuerdo top-1 del 94,25 %, perplejidad de 14,2059 frente a 14,0727 (1,0095x) y 300/300 respuestas greedy idénticas bit a bit en TP4, con coincidencia exacta entre `spec 3` y `spec 0`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 16,37 GiB por tarjeta en 4x R9700 con `placement: all_vram`, más 12,16 GiB por tarjeta de caché KV en FP8 para 15,2 sesiones completas de 131K. Tamaño del contenedor: 54,93 GiB (58.977.361.920 bytes).
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 de 32 GB (gfx1201/RDNA4) en TP4 `all_vram`; alternativa con 2x R9700 de 32 GB + 128 GB de RAM en modo `expert_tiered`.
- GPUs de consumo: no disponible; el contenedor está orientado a RDNA4 gfx1201 y no se documenta soporte en GPUs de consumo.
- Opciones de despliegue: motor Radiance v2.10.1 (RAD_ABI_VERSION 51) con kernels `libr4d,spechub,libavx,libgeneric,libref`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este contenedor `.rad`.
- Latencia y throughput: TTFT p50 de 35 ms y update p99 de 8,1-8,3 ms en single-stream; 316,8-324,8 tok/s de decodificación combinada; 1.084,7 tok/s agregados a concurrencia c16 (250 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD (esta ficha) | 95,2B totales / 6,7B activos | 131.072 | 316,8-324,8 tok/s single-stream en 4x R9700; KLD 0,004457 frente a BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| Mistral 5 NemoChonk Nano 95B-A7B Preview (modelo base) | 95,2B totales / 6,7B activos | no disponible | Referencia BF16-Trunk: 214,7 tok/s en la misma plataforma | no disponible en la información | Hugging Face (mistralai) |
| NemoChonk-Flash-422B-IQ3R-S-RAD (anunciado por el mismo autor) | 422B totales / 24B activos | no disponible | no disponible (conversión en curso) | no disponible | Pendiente de publicación |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo es de propósito general y no se han publicado tasas de alucinación.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto máximo de servicio documentado es de 131.072 tokens y las pruebas de prefill en frío solo llegan a 64K.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la información disponible las condiciones de uso comercial; debe revisarse el fichero LICENSE.md del repositorio antes de un despliegue en producción.
- Dependencia de hardware y motor: el contenedor `.rad` solo funciona con Radiance v2.10.1 sobre RDNA4 (gfx1201); no hay formato GGUF ni safetensors, lo que limita la portabilidad a otros motores o GPUs.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es nulo.
- Reproducibilidad de las cifras: todos los benchmarks y métricas de calidad proceden del propio autor y no se han replicado de forma independiente.
- Repositorio de 59,0 GB: requiere espacio en disco significativo y una descarga larga antes del despliegue.
- La conversión de la variante Flash 422B-A24B está anunciada pero no publicada, por lo que no es una alternativa disponible hoy.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de conversión: https://github.com/Pearcenator/RadianceNemoChonk
- Repositorio alternativo (constantix): https://github.com/constantix/radiance-nemochonk
- Pull request #1: https://github.com/constantix/radiance-nemochonk/pull/1
- Pull request #2: https://github.com/constantix/radiance-nemochonk/pull/2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
