# vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw

## Resumen

LFM3-1.7B-SAGE-REXL3-8.00bpw es una cuantización de precisión mixta del modelo LiquidAI/LFM3-1.7B, publicada por el usuario vcruz305 el 23 de diciembre de 2026. Se distribuye en formato EXL3 para la librería exllamav3, con 8,00 bits por peso y un único shard de safetensors de 2.256.189.628 bytes (2,10 GiB). El modelo base pertenece a la familia LFM3 de Liquid AI y tiene 1.128.055.552 parámetros de pesos completos según los metadatos del Hub.

La relevancia de este paquete es práctica: reduce el modelo base a algo más de 2 GiB manteniendo, según el autor, un 99,33 % de acuerdo top-1 y una divergencia KL media de 0,00018 frente al checkpoint original, medidos con logits en float64 y vocabulario completo. Con una ventana de contexto de 262.144 tokens y solo 6 de sus 24 capas con atención completa, el coste de caché KV en BF16 es de 12.288 B/token, lo que permite servir contextos de 128K e incluso 262K en GPUs de consumo de 8 a 24 GB.

El modelo resuelve el problema de inferir un modelo híbrido de 1.7B con contexto ultralargo en hardware modesto. Es relevante porque combina una arquitectura que no es transformer pura (convolución con compuerta, atención de ventana deslizante y atención completa) con una cuantización de precisión mixta no publicada (SAGE) y soporte de decodificación especulativa mediante un drafter DFlash-2 bidireccional complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (24 capas: 13 conv, 5 SWA-256, 6 atención completa) |
| Parametros totales | 1.128.055.552 (pesos completos según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 / REXL3 de precisión mixta (método SAGE), 8,00 bpw |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (EXL3, 1 shard, 2.256.189.628 bytes) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura híbrida LFM3 con 24 capas, de las cuales 13 son convoluciones cortas con compuerta (gated short-convolution, con kernel L = 7), 5 son atención de ventana deslizante con ventana W = 256 y 6 son atención completa. Las capas de atención usan 4 cabezas KV con dimensión de cabeza 128. El checkpoint cuantizado conserva las definiciones de arquitectura del upstream (configuration_lfm3.py, modeling_lfm3.py, lfm3_conv.py) y solo modifica la precisión numérica de los tensores.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se describe la innovación del método SAGE más allá de ser un esquema de cuantización de precisión mixta para EXL3 con valores de K por tensor que se autodescriben desde el trellis y se leen en carga. La model card menciona un paper asociado mediante el identificador arXiv 2612.00514 y un PR de soporte de la familia LFM3 en el motor REXL3 (REXL3/REXL3#250), que incluye además soporte de prefill en FP8 y de DFlash-2.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, con chat template en Jinja incluida).
- Contexto largo de hasta 262.144 tokens, con 6 capas de atención completa y estado fijo de ventana deslizante de ~3 MiB por slot.
- Multilingüismo: 16 idiomas declarados (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Decodificación especulativa mediante el drafter complementario DFlash-2 de 5 capas y 4 bpw (bidireccional).
- Soporte en motor EXL3/REXL3, con kernel que lee el parámetro K por tensor trellis.
- Tool calling, function calling y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en una GPU de 8 GB: con 2,10 GiB de pesos y 12.288 B/token de caché KV en BF16, se puede servir un contexto de hasta 128K tokens en ~4,6 GiB totales, suficiente para sesiones multi-turno largas en una RTX 3060 Ti o similar.
- Análisis de documentos extensos en GPU de consumo: contextos de 128K permiten procesar contratos o informes completos sin truncado, con escritura y lectura en 16 idiomas para documentos técnicos en varios idiomas.
- Despliegue multi-modelo en un DGX Spark GB10: 2,10 GiB ocupan una fracción mínima de VRAM, lo que permite ejecutar el modelo junto a un modelo de 30B en el mismo dispositivo, según la receta de despliegue publicada.
- Decodificación especulativa de alto rendimiento: combinando el paquete con el drafter DFlash-2 de 4 bpw (365,6 MiB) el footprint conjunto es de 2,46 GiB, ideal para reducir latencia en entornos con VRAM limitada.
- Aplicaciones de traducción y generación multilingüe: los 16 idiomas declarados, incluyendo indonesio, tailandés, vietnamita, hindi, ruso y árabe, cubren mercados locales donde modelos normalmente cuantizados en 4 bits pierden calidad.
- Evaluación de método SAGE: con 99,33 % de acuerdo top-1 y KLD 0,00018, sirve como banco de pruebas de cuantización de precisión mixta para quien quiera comparar EXL3 frente a alternativas.
- Integración con agentes sobre hardware pequeño: el tamaño reducido del modelo permite anidar un agente rápido en inferencia sin ocupar la GPU dedicada a un modelo mayor.

## Benchmarks y rendimiento

La información disponible solo incluye las métricas del paquete cuantizado frente al checkpoint float del modelo base:

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 99,33 % |
| KLD media | 0,00018 |
| Tamaño del paquete | 2.256.189.628 B (2,10 GiB) |
| Footprint con drafter DFlash-2 | 2,46 GiB |
| Coste KV cache BF16 | 12.288 B/token (22.528 B/token con drafter) |
| Estado fijo por slot | ~3 MiB (ventana W=256, conv L=7) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,10 GiB de pesos en EXL3; con drafter DFlash-2, 2,46 GiB; ~6,1 GiB totales para contexto completo de 262K sin drafter y ~9,0 GiB con drafter.
- Tabla del autor por VRAM: en 8 GB se sirve 128K ~4,6 GiB sin draft y ~6,2 GiB con draft; en 16 GB se sirve 128K completo con draft y 262K ~6,1 GiB sin draft u ~9,0 GiB con draft; en 24 GB+ o DGX Spark se sirven ambas ventanas (128K y 262K) multi-slot con draft.
- Cabe en GPUs de consumo desde 8 GB, incluyendo RTX 3060 Ti, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: motor EXL3/REXL3 con soporte de la familia LFM3 (PR REXL3/REXL3#250) y prefill FP8; servidor compatible con exllamav3. No se documenta soporte vía llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; la model card sí recomienda el uso del drafter DFlash-2 para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LFM3-1.7B-SAGE-REXL3-8.00bpw | ~1,13B pesos | 262.144 | EXL3 SAGE 8,00 bpw | LFM Open License v1.0 | Hugging Face, 61 descargas |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | 262.144 | BF16 | LFM Open License v1.0 | Hugging Face |
| DFlash-2 drafter (vcruz305) | No disponible | No disponible | EXL3 4 bpw | No indicada en la información disponible | Hugging Face |
| Modelos comparables de ~2B (Qwen, SmolLM, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks comparativos con alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El método SAGE no está publicado; la reproducibilidad de la cuantización depende exclusivamente de los artefactos publicados.
- Este paquete solo cambia la precisión de los pesos; cualquier sesgo o limitación del modelo base LiquidAI/LFM3-1.7B permanece.
- La cuantización introdujo una divergencia respecto al modelo float: 0,67 % de tokens con top-1 distinto, aunque la KLD de 0,00018 indica impacto bajo.
- La licencia LFM Open License v1.0 se etiqueta como "other" en el Hub y no es idéntica a licencias OSI; conviene revisar los términos de uso comercial en el LICENSE antes de producción.
- El paquete está empaquetado para exllamav3 (quant_method: "exl3") y requiere soporte de kernels EXL3 con lectura del parámetro K por tensor; no es directamente compatible con cargadores estándar de safetensors.
- El contexto de 262.144 tokens y el rendimiento en longitudes extremas no están validados en benchmarks disponibles; las cifras de VRAM son estimaciones del autor.
- El número de descargas es bajo (61) y el repositorio se actualizó el mismo día de su creación, sin historial de mantenimiento.
- La identificación de idiomas declarados incluye 16 lenguas, pero no se han publicado evaluaciones por idioma de los resultados cuantizados.

## Enlaces

- Modelo cuantizado: https://huggingface.co/vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter DFlash-2 complementario: https://huggingface.co/vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir
- Receta de despliegue (dos modelos en un DGX Spark): https://github.com/vcruz305/TWOMODELS-ONESPARK-Muse-Glimmer-1.5-and-LFM3-REXL3
- PR de soporte de REXL3 para la familia LFM3: https://github.com/REXL3/REXL3/pull/250
- Paper referenciado (arXiv 2612.00514): https://arxiv.org/abs/2612.00514
