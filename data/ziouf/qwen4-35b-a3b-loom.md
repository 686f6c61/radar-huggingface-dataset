# ziouf/Qwen4-35B-A3B-Loom

## Resumen

Qwen4-35B-A3B-Loom es una tarjeta de despliegue optimizada (una "Loom card") para el modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con atención híbrida que combina Gated DeltaNet (GDN) y QSA-attention. El modelo original cuenta con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y esta tarjeta lo empaqueta en cuantización GGML Q4_K_M para servir su ventana de contexto nativa completa de 1.048.576 tokens. La publica el usuario ziouf sobre los pesos de loom-fun/Qwen4-35B-A3B-GGUF, bajo licencia Apache 2.0.

La relevancia de esta ficha reside en su enfoque en el rendimiento a contexto largo. Frente al port upstream, la tarjeta mantiene velocidades de decodificación de 92 tok/s a 64k y 89 tok/s a 128k, donde el upstream cae a 65 y 44 tok/s respectivamente, a costa de un prefill entre un 1% y un 6% inferior. Además, demuestra que la ventana nativa completa es utilizable: un prompt de 1.047.921 tokens se admite y completa en 773 segundos.

La tarjeta no incluye los pesos GGUF, sino los programas, la configuración y los punteros a los pesos (model.json.lock). Está pensada para ejecutarse con el runtime Loom sobre hardware AMD, en concreto una APU Ryzen AI Max+ 395 con gráficos Radeon 8060S (gfx1151) y 122,7 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida GDN + QSA-attention |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGML Q4_K_M (pesos); splits MoE gu:q4_k, dn:q6_k, dn:q4_k |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (referenciados, no incluidos en la tarjeta) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos, que combina dos mecanismos de atención: Gated DeltaNet (GDN) y QSA-attention. La tarjeta aplica un conjunto amplio de optimizaciones de inferencia sobre el runtime Loom/hrx v0.3.0, entre ellas GEMM_XPAD=64 (padding de 64 valores en las GEMM m256, con un arreglo en gen_xpad que aporta un +5% de prefill), varias optimizaciones de MoE (MOE_F16_CHAIN, MOE_ROUTE_GEMM, MOE_WS128, MOE_ROUTE_OVERLAP=2, MOE_ROUTE_LG=2), de GDN (GDN_CHUNK11, GDN_AB_LIVE, GDN_REC_QK, GDN_FOLD, GDN_LAZY_FOLD, GDN_FOLD_U=2), de hyper-connections y RoPE (HC_PF_REBUILD, HC_PF_MIXTAIL, HC_PF_MIX128, HC_PF_DTILE, HC_POST_SKIP, HC_DECODE_FUSED=3, ROPE_SPREAD=3, ROPE_QG_DEC) y de QSA (QSA_SPLIT_SELECT, QSA_PROJ_TILE64, QSA_CHUNK_LISTED, QSA_GEMV_U=8, QSA_ATTEND_KVONCE, QSA_COMPACT_CACHE).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La tarjeta emplea decodificación especulativa con MTP (multi-token prediction), con una tasa de aceptación que se mantiene entre 0,47 y 0,61 en todo el rango de contexto, y un preset de muestreo por defecto (temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 0,2, frequency_penalty 0,2, repeat_penalty 1,05, min_p 0,05, ventana de 64 tokens) para evitar bucles de razonamiento. El pool de KV (1.310.720 posiciones) se comparte entre 4 filas de batch, de modo que cuatro flujos obtienen ~327k de contexto cada uno.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo thinking configurable (enable_thinking y reasoning_effort), con la posibilidad de desactivarlo para acortar la fase de razonamiento.
- Generación y explicación de código, y depuración de código (escenarios code-short, code-explain y code-debug medidos en la tarjeta).
- Procesamiento de documentos largos reales, con una ventana nativa completa verificada a 1.047.921 tokens.
- Decodificación especulativa MTP integrada en el runtime para acelerar la generación.
- Capacidades multilingües limitadas a inglés y francés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir grandes bases de código o documentación técnica en una sola petición y responder preguntas transversales, apoyándose en el prefill sostenido de más de 2.300 tok/s hasta 128k.
- Asistentes de conversación de largo recorrido: el pool de KV compartido entre 4 filas permite atender cuatro sesiones concurrentes de ~327k tokens cada una, adecuado para chat multi-turno con historial extenso.
- Generación de código en pipelines de desarrollo: los escenarios de coding alcanzan 103-114 tok/s de decodificación a 4k de contexto, lo que lo hace viable para autocompletado y explicación de código en herramientas de desarrollo.
- Depuración asistida de código: el escenario code-debug rinde 103,6 tok/s con 364 tokens de entrada, útil para analizar trazas de error y proponer correcciones en un bucle interactivo.
- Procesamiento de documentación legal o técnica extensa: la ventana nativa completa permite resumir o extraer información de contratos y manuales de cientos de miles de tokens sin truncar.
- Despliegue en estaciones de trabajo AMD: al ejecutarse en una APU Ryzen AI Max+ 395 con 122,7 GB de RAM y consumir entre 43,6 y 51,0 GB según el escenario, encaja en equipos de sobremesa de gama alta sin GPU dedicada.
- Investigación sobre atención a contexto largo: la tarjeta sirve como banco de pruebas reproducible para medir el comportamiento de GDN y QSA a escalas de 1M tokens.

## Benchmarks y rendimiento

Hardware de referencia: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), 122,7 GB RAM, lemonade-server 2026.50.7, loom/hrx v0.3.0.

Barrido de contexto completo (una petición en streaming por tamaño, 128 tokens greedy, thinking desactivado):

| Contexto (tokens reales) | Prefill (tok/s) | TTFT | Decode (tok/s) | Aceptación MTP |
|---|---|---|---|---|
| 1.140 | 2.809 | 0,4 s | 96,8 | 0,493 |
| 2.217 | 3.259 | 0,7 s | 96,9 | 0,520 |
| 4.291 | 3.172 | 1,4 s | 98,8 | 0,534 |
| 8.193 | 3.410 | 2,4 s | 90,7 | 0,474 |
| 16.627 | 3.197 | 5,2 s | 92,5 | 0,487 |
| 33.421 | 3.046 | 11,0 s | 90,2 | 0,471 |
| 68.549 | 2.756 | 24,9 s | 98,1 | 0,576 |
| 136.888 | 2.383 | 57,4 s | 85,9 | 0,517 |
| 273.289 | 2.029 | 134,7 s | 64,2 | 0,487 |
| 546.687 | 1.663 | 328,7 s | 49,0 | 0,587 |
| 819.743 | 1.451 | 565,0 s | 36,0 | 0,534 |
| 1.047.921 | 1.356 | 772,7 s | 33,5 | 0,612 |

Comparación con el port upstream (loom-fun, rev 807a999), misma máquina y prompts:

| Contexto (tokens) | Prefill upstream → esta tarjeta | Decode upstream → esta tarjeta | Aceptación MTP |
|---|---|---|---|
| 4.281 | 3.305 → 3.113 (−6%) | 90,7 → 93,2 (+3%) | 0,520 → 0,485 |
| 33.412 | 3.126 → 3.042 (−3%) | 97,4 → 90,1 (−8%) | 0,681 → 0,472 |
| 68.540 | 2.822 → 2.751 (−3%) | 64,8 → 92,4 (+43%) | 0,525 → 0,526 |
| 136.881 | 2.383 → 2.368 (−1%) | 43,7 → 88,7 (+103%) | 0,582 → 0,526 |

`lemonade bench` (escenarios coding y long-context):

| Escenario | Categoría | Contexto | Entrada | Decode (tok/s) | Prefill (tok/s) | TTFT | RAM |
|---|---|---|---|---|---|---|---|
| code-short | coding | 4k | 48 tok | 109,8 | 23,6 | 2,0 s | 43,6 GB |
| code-explain | coding | 4k | 195 tok | 114,4 | 94,1 | 2,1 s | 43,8 GB |
| code-debug | coding | 4k | 364 tok | 103,6 | 169,9 | 2,1 s | 44,0 GB |
| context-4k | long-context | 4k | 3.222 tok | 86,8 | 1.089,6 | 3,0 s | 47,3 GB |
| context-multi-turn | long-context | 4k | 2.282 tok | 97,8 | 798,1 | 2,9 s | 47,7 GB |
| context-32k | long-context | 32k | 24.802 tok | 101,2 | 2.383,2 | 10,4 s | 48,6 GB |
| context-64k | long-context | 64k | 49.567 tok | 93,8 | 2.432,3 | 20,4 s | 49,4 GB |
| context-128k | long-context | 128k | 99.097 tok | 95,5 | 2.270,7 | 43,6 s | 51,0 GB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 43,6 y 51,0 GB de RAM según el escenario medido; el serve elástico de referencia usa 85 GB.
- GPU/APU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 122,7 GB de RAM.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la información disponible; las optimizaciones listadas son específicas del stack AMD (lemonade-server, loom/hrx).
- Cabe en hardware de consumo de gama alta tipo APU AMD con memoria unificada; no se confirma su funcionamiento en GPU de consumo con VRAM dedicada.
- Opciones de despliegue: runtime Loom (loom/hrx v0.3.0) sobre lemonade-server; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill máximo de 3.410 tok/s en torno a 8k, superior a 2.300 tok/s hasta 128k y 1.356 tok/s en la ventana completa; decodificación de 98,8 tok/s a 4k, 85,9 tok/s a 128k y 33,5 tok/s a 1.047k; TTFT de 0,4 s a 1.140 tokens y 772,7 s a 1.047.921 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decode a 128k (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom (esta tarjeta) | 35B totales, ~3B activos | 1.048.576 | 88,7 (medido a 136.881 tokens) | Apache 2.0 | Hugging Face |
| loom-fun/Qwen4-35B-A3B-GGUF (upstream) | 35B totales, ~3B activos | 1.048.576 | 43,7 (medido a 136.881 tokens) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La tarjeta no incluye los pesos: solo contiene programas, configuración y punteros (model.json.lock) al origen loom-fun/Qwen4-35B-A3B-GGUF, por lo que requiere descargar los GGUF por separado.
- Idiomas limitados a inglés y francés; no se documenta soporte de castellano.
- La decodificación greedy es propensa a bucles de razonamiento en este modelo, según advierte la propia tarjeta; se recomienda usar el preset de muestreo por defecto.
- El rendimiento a contexto muy largo decae: la decodificación cae un 66% desde 4k hasta 1.047k, y el TTFT en la ventana completa supera los 12 minutos.
- El pool de KV compartido entre 4 filas limita cada flujo concurrente a ~327k tokens cuando se atienden cuatro sesiones.
- Las cifras de prefill en prompts cortos del bench de lemonade no son representativas por incluir la recarga del modelo entre ejecuciones.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Las optimizaciones y el hardware de referencia son específicos de AMD (gfx1151); el rendimiento en otras plataformas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base upstream, que no se detalla en la información disponible.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Loom
- Modelo base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/loom-fun
