# tiggychan/Pack-of-Pups-35B-A3B-Hexagon-NPU-GGUF

## Resumen

Pack-of-Pups-35B-A3B-Hexagon-NPU-GGUF es una conversión cuantizada del modelo `LoyalAI/Pack-of-Pups` (un MoE ternario derivado de `Qwen4-35B-A3B`) orientada específicamente a la NPU Hexagon HTP v75 de Qualcomm presente en los Snapdragon 8 Gen 3. El autor, `tiggychan`, introduce un formato de pesos propietario `GGML_TYPE_PUP_T2` (id 44) que evita la re-cuantización destructiva a 2 bits, manteniendo la precisión ternaria original de forma que el autor describe como "100% lossless". El modelo base tiene 40 capas, 256 expertos enrutados y 8 activos por token, con 55.518.065.792 parámetros totales en los metadatos del Hub.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un MoE de gran tamaño (35B-A3B nominales) en hardware móvil de consumo (Snapdragon 8 Gen 3 con 24 GB de RAM), con un tamaño de 18,15 GB y benchmarks medidos en silicio real. No obstante, se trata de un repositorio experimental con 0 descargas y 1 like en el momento de la consulta, que requiere un parche específico de `llama.cpp` y no dispone de información de idiomas ni de benchmarks estándar publicados (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE ternario (Qwen4-35B-A3B), 40 capas, 256 expertos enrutados, 8 activos por token |
| Parametros totales | 55.518.065.792 (metadatos Hub); denominación comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 2048 en los benchmarks reportados (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | `PUP_T2` (ternario lossless, 74 B/256 pesos) para 120 tensores de expertos; `Q8_0` bit-exact para 426 capas compartidas, embeddings e indexer; `Q2_0` ternario para `per_layer_token_embd` (shard 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tipo propio `GGML_TYPE_PUP_T2 = 44` |

## Arquitectura y entrenamiento

El modelo base `LoyalAI/Pack-of-Pups` es un MoE ternario derivado de `Qwen4-35B-A3B`, con 40 capas, 256 expertos enrutados y 8 expertos activos por token. La arquitectura incluye componentes adicionales como `ssm_out` (reordenado con `hv=128`), un `indexer` con proyecciones `q_proj`/`k_proj`, y una tabla de embeddings por capa `per_layer_token_embd` (Engram/PLE) de 5,76 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La innovación técnica principal de esta conversión es el formato `PUP_T2`: en lugar de desempaquetar a BF16 y re-cuantizar a `IQ2_XXS`/`Q2_K`, almacena los trits ternarios exactos con signos plegados sin pérdida, un paso de niveles no lineal de 2 bits exacto y una escala FP16 exacta, con un tile HTP de 296 B (384 B con padding) y kernels HVX `vlut32`+`vlut16` sin scratch de VTCM. Además, aplica una rotación de activaciones `prism.hadamard` nativa (`block_size=512`) ejecutada mediante FWHT-512 en HVX sobre la NPU Hexagon. El autor reporta verificación de equivalencia matemática: `cos = 1.000000` en 33 slices de expertos frente a `unpack.py` BF16, `max_abs_err = 0.000e+00` en tensores `Q8_0` compartidos, y 10/10 pruebas de operaciones en silicio HTP v75 real (Snapdragon 8 Gen 3).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el autor reporta 15/15 en el conjunto de matemáticas (15 problemas) y 13/15 en K&IF (15 problemas) en sus benchmarks propios.
- Generación de código: 10/10 en el conjunto de código (10 problemas) según los benchmarks del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base es un MoE con capacidad de razonamiento general.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Capacidades especiales: modo ternario lossless con rotación Hadamard nativa en NPU Hexagon; carga perezosa del shard 2 (`per_layer_token_embd`) desde flash; cuantización `Q2_0` para la tabla Engram/PLE.

## Casos de uso

- Inferencia local en dispositivos móviles Snapdragon 8 Gen 3: el modelo cabe en 18,15 GB y se ejecuta con `llama.cpp` parcheado sobre 4×HTP con `ctx=2048`, `ubatch=64`, `Q8_0 KV` y `flash_attn=on`, logrando 3,60 tok/s en generación. Es adecuado para asistentes offline en smartphones de gama alta con 24 GB de RAM.
- Evaluación de cuantización ternaria lossless: investigadores que estudian el impacto de la cuantización en MoE pueden usar este repo como referencia frente a `IQ2_XXS`, con métricas de perplejidad (WikiText-2 PPL 9,0429 frente a 10,8210 de `IQ2_XXS`).
- Prototipado de kernels Hexagon HTP v75: el parche `llama-pack-of-pups-lossless.patch` incluye kernels CPU/Hexagon y registro de `GGML_TYPE_PUP_T2 = 44`, útil para desarrolladores que quieran integrar formatos ternarios en `llama.cpp`.
- Razonamiento matemático y de código en entornos sin conexión: con 15/15 en matemáticas y 10/10 en código en los benchmarks del autor, puede emplearse en tareas de resolución de problemas y generación de código en dispositivos con NPU.
- Benchmarking de despliegue móvil: el repo incluye mediciones apples-to-apples con `4×HTP`, `power=burst`, `threads=4`, `MTP=off` y greedy, útil como referencia para comparar configuraciones de offload y `tensor_split`.
- Investigación en arquitecturas MoE con tablas Engram/PLE: el shard 2 de 5,76 GB con carga perezosa desde flash permite estudiar el impacto de embeddings por capa en modelos ternarios.

## Benchmarks y rendimiento

El autor publica benchmarks medidos en un Snapdragon 8 Gen 3 (24 GB, HTP v75) con configuración idéntica (`4×HTP`, `ctx=2048`, `ubatch=64`, `Q8_0 KV`, `flash_attn=on`, `offload_kqv=false`, `power=burst`, `threads=4`, `MTP=off`, greedy):

| Modelo | Disco (S1 + S2) | Carga | pp128 / pp512 / pp1500 | tg128 | WikiText-2 PPL (10 chunks) | Código (10) | Matemáticas (15) | K&IF (15) | Total (40) |
|---|---|---|---|---|---|---|---|---|---|
| Pack-of-Pups `PUP_T2` (este repo) | 18,15 GB | 22,76 s | 54,96 / 67,67 / 51,64 tok/s | 3,60 tok/s | 9,0429 | 10/10 | 15/15 | 13/15 | 38/40 (95%) |
| Pack-of-Pups `IQ2_XXS` (re-cuant. 2-bit) | 16,81 GB | 28,22 s | 43,25 / 70,25 / 48,81 tok/s | 3,18 tok/s | 10,8210 | 6/10 | 13/15 | 13/15 | 32/40 (80%) |
| `Qwen4-35B-A3B HEX-IQ2_XXS` oficial | 22,55 GB | 22,48 s | 53,33 / 58,64 / 44,27 tok/s | 3,49 tok/s | 8,8939 | 9/10 | 13/15 | 12/15 | 34/40 (85%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son conjuntos propios del autor (código, matemáticas, K&IF) y perplejidad WikiText-2.

## Requisitos de hardware

- VRAM/RAM estimada: 18,15 GB en disco (12,39 GB shard 1 + 5,76 GB shard 2); en ejecución sobre 4×HTP el autor reporta `HTP0=2719,37`, `HTP1=2692,26`, `HTP2=2697,68`, `HTP3=2692,26 MiB` más 17,59–19,63 MiB de buffer de cómputo por sesión, con 455+ MiB de margen bajo el límite de vmem de 3192 MiB.
- GPU/NPU recomendadas: Qualcomm Hexagon HTP v75 (Snapdragon 8 Gen 3) con 24 GB de RAM; el repo está orientado a NPU, no a GPU de escritorio.
- Cabe en GPU de consumo: no está validado en GPU de consumo en la información proporcionada; el despliegue documentado es exclusivamente sobre NPU Hexagon.
- Opciones de despliegue: `llama.cpp` parcheado con `llama-pack-of-pups-lossless.patch` (aplicado sobre el commit `6d8a8886fa44a4a404c58ace93052ea680193981`), que registra `GGML_TYPE_PUP_T2 = 44`, kernels CPU/Hexagon HTP v75 y habilita `LLM_ARCH_QWEN4EXP` en `prism.hadamard`.
- Latencia y throughput: carga de 22,76 s; `pp128` 54,96 tok/s, `pp512` 67,67 tok/s, `pp1500` 51,64 tok/s; `tg128` 3,60 tok/s (Snapdragon 8 Gen 3, 4×HTP).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Total benchmark propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pack-of-Pups `PUP_T2` (este repo) | 55,5B totales / 3B activos | 2048 (benchmark) | 9,0429 | 38/40 (95%) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Pack-of-Pups `IQ2_XXS` | 55,5B totales / 3B activos | 2048 (benchmark) | 10,8210 | 32/40 (80%) | Apache 2.0 | Hugging Face |
| `Qwen4-35B-A3B HEX-IQ2_XXS` oficial | 35B-A3B | 2048 (benchmark) | 8,8939 | 34/40 (85%) | Apache 2.0 | Hugging Face |

Frente a `IQ2_XXS`, `PUP_T2` mejora la perplejidad (9,04 frente a 10,82) y el total de benchmark propio (38/40 frente a 32/40), a costa de 1,34 GB más de disco. Frente al `Qwen4-35B-A3B HEX-IQ2_XXS` oficial, `PUP_T2` es 4,4 GB más pequeño y obtiene mejor total (38/40 frente a 34/40), aunque el oficial tiene mejor perplejidad (8,89 frente a 9,04).

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 1 like en el Hub, creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción.
- Requiere un `llama.cpp` parcheado con `llama-pack-of-pups-lossless.patch` sobre un commit concreto (`6d8a8886fa44a4a404c58ace93052ea680193981`); sin el parche, el formato `PUP_T2` (id 44) no es reconocido.
- Orientado exclusivamente a NPU Hexagon HTP v75 (Snapdragon 8 Gen 3); no hay validación documentada en GPU de escritorio ni en otros aceleradores.
- Idiomas soportados: no disponible; el campo de idiomas está vacío, por lo que no se puede garantizar cobertura multilingüe.
- Contexto limitado a 2048 tokens en los benchmarks reportados; el contexto nativo del modelo base no está documentado en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `LoyalAI/Pack-of-Pups` y `Qwen/Qwen4-35B-A3B` deben respetar sus propias condiciones.
- Los benchmarks propios (código, matemáticas, K&IF) son conjuntos del autor, no estándar; no sustituyen a MMLU, HumanEval o GSM8K.
- El shard 2 (5,76 GB) se carga de forma perezosa desde flash, lo que puede afectar a la latencia en almacenamiento lento.

## Enlaces

- Hugging Face: https://huggingface.co/tiggychan/Pack-of-Pups-35B-A3B-Hexagon-NPU-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche de llama.cpp: `./llama-pack-of-pups-lossless.patch` (incluido en el repositorio)
