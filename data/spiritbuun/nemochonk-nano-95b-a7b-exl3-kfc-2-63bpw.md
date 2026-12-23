# spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw es una cuantización EXL3 de alta fidelidad del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario spiritbuun. El modelo original es un MoE multimodal de Mistral con 95,2B parámetros totales y 6,7B activos, ventana de contexto de 1M tokens, Lightning Indexer y soporte de visión. Esta ficha corresponde al tier de 2,63 bpw físicos, orientado a GPU de 32 GB como la RTX 5090.

La cuantización emplea la técnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina Block-LDLQ bilateral con Kronecker-Fisher, asignación fraccional de bits por experto (`K ∈ {1.5, 2.0, 2.5, 3.0, 3.5, 4.0}`), calibración KL con Split-LR y una capa MTP de draft especulativo destilada por KL. El paquete es todo-en-uno: incluye torre de visión Pixtral cuantizada a 6,0 bpw (1,19 GiB) y capa MTP EXL3 (0,84 GiB) embebidas en el layout nativo de Mistral, sin sidecars `mmproj` ni GGUF adicionales.

Su relevancia radica en que permite ejecutar un MoE de 95B con contexto de hasta 1M tokens y capacidades multimodales en una única GPU de 32 GB, con un KLD medio de 0,02311 y solo un 0,45% de flips confiados frente al modelo original en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral) con Lightning Indexer y capa MTP |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | EXL3-KFC con `mul1` por experto y K mixto fraccional (`1.5`, `2.0`, `2.5`, `3.0`, `3.5`, `4.0`); tier de 2,6274 bpw físicos (2,35 bpw en expertos enrutados, `gdp=5`, `mqa=6`, `dense_ffn=5`, `shared=5`, `latent=6`, `lm_head=6`); visión a 6,0 bpw EXL3; MTP a `K=2.0` EXL3 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors con layout nativo de Mistral (`params.json`, `tekken.json`, `consolidated.safetensors.index.json`), más `model-mtp-exl3.safetensors` y `model-vision-exl3.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Mistral con 95,2B parámetros totales y 6,7B activos por token. Incorpora Lightning Indexer para atención de contexto largo (hasta 1M tokens), una torre de visión Pixtral y una capa MTP (multi-token prediction) para decodificación especulativa. El checkpoint cuantizado conserva intactos en BF16 los `tok_embeddings` (1,50 GiB), el Lightning Indexer y los pesos de RMSNorm y hyper-connection.

La cuantización EXL3-KFC aplica Block-LDLQ bilateral con Kronecker-Fisher, cosecha de subespacios nulos de neuronas muertas, asignación globalmente óptima de bits fraccionales por experto (9.140 expertos a 1,5; 6.086 a 2,0; 4.862 a 2,5; 3.712 a 3,0; 2.564 a 3,5; 2.308 a 4,0), calibración KL con Split-LR `svh` y pulido por replay. La capa MTP se destila por KL durante 6 épocas a `K=2.0` EXL3. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base MoE.
- Capacidades multimodales de imagen a texto mediante la torre Pixtral embebida (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la capa MTP EXL3 embebida, activable con `--spec-type mtp` en `buun-llama-cpp` (0 MiB extra de VRAM si se desactiva).
- Contexto largo de hasta 1M tokens gracias al Lightning Indexer.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncar.
- Análisis de documentos extensos con imágenes: al combinar la torre Pixtral y el contexto de 1M tokens, puede procesar informes con figuras, capturas o tablas junto al texto completo.
- Generación de código en producción: el modelo base MoE de 95B con 6,7B activos ofrece capacidad de razonamiento y generación de código con un coste de inferencia reducido por token.
- Asistentes de investigación sobre corpus largos: la ventana de 1M tokens permite indexar artículos, patentes o libros completos en una sola pasada sin técnicas de recuperación.
- Despliegue en estación de trabajo con GPU de 32 GB: el tier de 2,63 bpw cabe en una RTX 5090 (27,62 GiB de trunk en GPU), lo que habilita prototipado local de un MoE de 95B con visión y MTP.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia de calidad (KLD medio 0,02311, 0,45% de flips confiados) para medir el impacto de EXL3-KFC frente a GGUF o EXL3 estándar.
- Servicio de inferencia con decodificación especulativa: la capa MTP embebida acelera la generación sin necesidad de un modelo draft separado ni de VRAM adicional cuando se activa.

## Benchmarks y rendimiento

Los datos de la model card provienen de una evaluación held-out de 31 modelos y 9 familias (`sealed_140`, 286.720 tokens en 7 dominios, más `sealed_long_8k` para el Lightning Indexer tras 2048 tokens), con baselines GGUF puntuados con activaciones FP16.

| Tier (bpw físico) | Routed MoE | Texto (GiB) | GPU Trunk | Disco total | KLD mediana | KLD media | Flips confiados | Long 8k KLD mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,84 | 1,55 | 20,38 | 18,88 GiB | 22,41 GiB | 0,02620 | 0,10449 | 2,89% | 0,02423 |
| 2,09 | 1,80 | 23,11 | 21,60 GiB | 25,14 GiB | 0,01147 | 0,04915 | 1,21% | 0,00947 |
| 2,63 (este repo) | 2,35 | 29,12 | 27,62 GiB | 31,15 GiB | 0,00531 | 0,02311 | 0,45% | 0,00411 |
| 3,27 | 3,00 | 36,25 | 34,75 GiB | 38,28 GiB | 0,00300 | 0,01177 | 0,17% | 0,00232 |

Comparaciones declaradas en la model card para el tier de 2,63 bpw: reduce el KLD 3,85 veces frente a `turboderp EXL3 2.60` (con 0,6 GB menos) y supera a `turboderp EXL3 3.60` (43,6 GB) con 12,4 GB menos de disco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 27,62 GiB para el trunk de texto en GPU (29,12 GiB de texto total, 31,15 GiB en disco incluyendo MTP y visión); el tier de 2,63 bpw está pensado para una GPU de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) para este tier; RTX 4090 (24 GB) para los tiers de 1,84 o 2,09 bpw; A100/H100 para despliegues con contexto largo o mayor paralelismo.
- Cabe en GPU de consumo: sí, en RTX 5090 para este tier y en RTX 4090 para los tiers inferiores.
- Opciones de despliegue: `buun-llama-cpp` (con MTP embebido vía `--spec-type mtp`), `llamAmpere` y `REXL3`. ExLlamaV3 estándar no puede cargar este checkpoint directamente porque espera claves convertidas a formato HF y expertos con K entero uniforme.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD mediana / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-KFC 2,63 bpw | 95,2B totales / 6,7B activos | 1M | 0,00531 (KLD mediana), 0,45% flips | mistral-5-ecosystem-open-weight-license | Hugging Face (spiritbuun) |
| turboderp EXL3 2.60 | 95,2B / 6,7B | 1M | KLD ~3,85× superior al de este tier | según modelo base | Hugging Face |
| turboderp EXL3 3.60 | 95,2B / 6,7B | 1M | superado por este tier con 12,4 GB menos | según modelo base | Hugging Face |
| Unsloth UD-Q2_K_XL | 95,2B / 6,7B | 1M | superado por el tier de 2,09 bpw con 13,5 GB menos | según modelo base | Hugging Face |

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones específicas de uso; es necesario revisar `LICENSE.md` antes de cualquier despliegue comercial.
- ExLlamaV3 estándar no es compatible con este checkpoint por el layout nativo de Mistral y los expertos con K mixto fraccional; requiere motores específicos (`buun-llama-cpp`, `llamAmpere`, `REXL3`).
- La cuantización a 2,63 bpw introduce degradación medible: KLD media de 0,02311 y 0,45% de flips confiados frente al modelo BF16.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- El modelo base es una versión "Preview", lo que puede implicar cambios posteriores en la versión estable.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier 1,84 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw
- Tier 2,09 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw
- Tier 3,27 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
