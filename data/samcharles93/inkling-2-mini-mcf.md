# samcharles93/Inkling-2-Mini-MCF

## Resumen

Inkling-2-Mini-MCF es un conjunto de contenedores cuantizados en formato Model Container Format (MCF) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario samcharles93 y orientado a su motor de inferencia Mantle. El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) con capas MoE repetidas en bucle tres veces (L6-L17), atencion de texto densa, modulo visual y multi-token prediction (MTP). La ficha describe dos variantes empaquetadas: `nvfp4-nq4-q8` (16,06 GiB, casi sin perdida) y `nvfp4-tq64-q8` (13,62 GiB, mas rapida en GPU de 12 GiB).

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra como comprimir un MoE multimodal de ~17,2 GB de tensores cuantizados manteniendo en precision original (f32/bf16) los 977 tensores no-experto de control, enrutamiento y multimodal, con manifiestos de integridad BLAKE3 y soporte de streaming asincrono de expertos entre CPU y GPU. Las cifras de calidad (KL medio de 0,0045 y 97,06 % de coincidencia top-1 en la variante insignia) y de rendimiento (hasta 132,6 tok/s de prefill y 38,6 tok/s de decodificacion en una RTX 3060 de 12 GiB) estan medidas por el autor con `mantle compare` y `mantle benchmark`, no con benchmarks academicos estandar.

No hay datos publicados sobre el numero de parametros totales del modelo base, la longitud de contexto, los idiomas soportados ni el dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas MoE en bucle 3x (L6-L17), atencion de texto densa, modulo visual y MTP |
| Parametros totales | no disponible (solo se indica que los tensores cuantizados suman 17.238.979.176 bytes en la variante `nvfp4-nq4-q8`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `nvfp4`, `mxfp8`, `nq4-32`, `tq-64`, `q8`, `keep` (bf16/f32 sin tocar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (`aligned64`) con manifiestos `integrity.v1` BLAKE3 embebidos |

Variantes publicadas:

| Fichero | Tamano | Expertos L0-L5, L18-L19 | Expertos L6-L17 (bucle 3x) | Expertos L20-L23 | Atencion densa + unembed | Raiz BLAKE3 |
|---|---:|---|---|---|---|---|
| `Inkling-2-Mini.nvfp4-nq4-q8.mcf` | 16,06 GiB | `nvfp4` (keep) | `nvfp4` (keep) | `nq4-32` | `q8` | `e9511232aaa3fa6f...` |
| `Inkling-2-Mini.nvfp4-tq64-q8.mcf` | 13,62 GiB | `tq-64` | `nvfp4` (keep) | `nq4-32` | `q8` | `aea5d9bd9806eb83...` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) en el que las capas L6-L17 se ejecutan tres veces en bucle, con controladores de bucle y tensores `middle_cycle_cross_pass_*` que se conservan en precision original. El contenedor mantiene intactos 977 tensores no-experto en `f32`/`bf16`: `attn_res`, controladores de bucle, pesos y sesgos de las puertas MoE, `attn_sink_proj`, `q_l2_clip.scale`, `rel_l2_clip.scale`, `rel_logits_proj`, normas, convoluciones cortas, `embed`, `visual` y `mtp`. Los tensores cuantizados en la variante insignia son 40 `nvfp4` (10,68 GiB), 8 `nq4-32` (2,14 GiB, frente a 3,92 GiB en MXFP8), 145 `q8` (1,10 GiB), 903 `bf16` (2,12 GiB) y 74 `f32` (948 KiB).

Los formatos de cuantizacion de Mantle son: `nq4-{32,64,128}` (tabla no uniforme de 4 bits con 16 niveles y escalas BF16 por grupo, ponderadas por importancia de activacion via `mantle probe --importance-out`, ~4,1-4,5 bpw); `tq-{64,128,256}` (ternario de 1,58 bits, 5 trits por byte en superbloques de 256 elementos, ~1,7-1,9 bpw); `q8` (cuantizacion simetrica de 8 bits por bloques para proyecciones densas y cabezas de salida); `nvfp4`/`mxfp8` (formatos nativos del checkpoint sin recuantizar); y `keep` para routers, normas, controladores de bucle y embeddings.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El motor Mantle v1.3.0+ implementa colocacion automatica de capas en GPU por densidad de calor, streaming asincrono de expertos con doble buffer a traves de un pool de VRAM acotado, cache de expertos calientes en GPU durante decodificacion, atencion de prefill por mosaicos con sesgo y replay de grafos CUDA.

## Capacidades

- Generacion de texto conversacional y multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento multi-paso mediante el bucle 3x de capas MoE L6-L17.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Vision: los pesos `visual.*` se conservan a precision original, pero el soporte de vision aun no esta activo en Mantle segun la model card.
- Multi-token prediction: los pesos `mtp.*` se conservan intactos, pero el soporte aun no esta activo en Mantle.
- Verificacion de integridad criptografica de los contenedores mediante manifiestos `integrity.v1` BLAKE3.

## Casos de uso

- Inferencia local en GPU de consumo: con 13,62 GiB la variante `nvfp4-tq64-q8` cabe casi entera en una RTX 3060 de 12 GiB (22 de 24 capas MoE en GPU y 1,07 GiB de derrame a host), lo que permite ejecutar un MoE multimodal de gran tamano en hardware asequible.
- Despliegue en estaciones de trabajo con 20 GiB o mas de VRAM: la variante `nvfp4-nq4-q8` cabe completamente en VRAM y ofrece calidad casi sin perdida (0,0045 de KL medio, 97,06 % de coincidencia top-1), adecuada para tareas sensibles a la fidelidad de la salida.
- Servicio conversacional de baja latencia: con 38,6 tok/s de decodificacion en una RTX 3060, el modelo es viable para chats interactivos de un solo usuario o pocos usuarios concurrentes.
- Procesamiento por lotes de prompts largos: el prefill de 132,6 tok/s con prompts de 840 tokens permite clasificar, resumir o extraer informacion de documentos tecnicos en pipelines offline.
- Evaluacion de tecnicas de cuantizacion: los dos contenedores y sus manifiestos de integridad sirven como referencia reproducible para comparar `nq4` frente a `tq-64` en MoE con bucles.
- Integracion en entornos air-gapped: el formato MCF con BLAKE3 embebido y el binario Mantle permiten verificar la integridad de los pesos sin conexion antes de ejecutarlos.
- Investigacion sobre arquitecturas MoE con capas repetidas en bucle: el contenedor expone controladores de bucle y tensores de cruce entre pasadas, utiles para estudiar el efecto del reciclado de capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad frente al contenedor sin cuantizar `Inkling-2-Mini.mcf` (NVFP4 nativo en L0-L19, MXFP8 en L20-L23, tronco BF16) sobre 511 posiciones de siguiente token de prosa tecnica reservada (PPL de referencia 5,3705):

| Variante | KL medio | KL mediana | KL p99 | KL max | Coincidencia top-1 | PPL del modelo |
|---|---:|---:|---:|---:|---:|---:|
| `nvfp4-nq4-q8` | 0,00453 | 0,00171 | 0,03866 | 0,11888 | 97,06 % | 5,3661 |
| `nvfp4-tq64-q8` | 0,09127 | 0,02945 | 1,03965 | 3,00012 | 87,08 % | 5,8461 |

Rendimiento medido en una NVIDIA RTX 3060 de 12 GiB con un Intel Core i7-6700K (8 hilos, AVX2) y Mantle v1.3.0 (`--backend cuda --cache-type q8`):

| Variante | Tamano | Prompt de 840 tokens | `chat-2k --cold` | Decodificacion | VRAM (de 11,65 GiB) | Colocacion MoE |
|---|---:|---:|---:|---:|---|---|
| `nvfp4-nq4-q8` | 16,06 GiB | 89,5 tok/s | no disponible | 27,8 tok/s | Auto pooled | 17/24 GPU + 7/24 pooled |
| `nvfp4-tq64-q8` | 13,62 GiB | 132,6 tok/s | 128,8 tok/s | 37,9 / 38,6 tok/s | 11,23 GiB | 22/24 GPU + 2/24 pooled |

Frente a Mantle v1.1.0 en la misma RTX 3060, `nvfp4-tq64-q8` paso de 85,5-98,2 a 128,8-132,6 tok/s en prefill (+35-55 %) y de 26,6-26,7 a 37,9-38,6 tok/s en decodificacion (+42-45 %); `nvfp4-nq4-q8` paso de 57,3 a 89,5 tok/s en prefill (+56 %) y de 20,2 a 27,8 tok/s en decodificacion (+38 %).

## Requisitos de hardware

- VRAM estimada: 16,06 GiB para `nvfp4-nq4-q8` y 13,62 GiB para `nvfp4-tq64-q8` en disco; la variante `tq64` ocupa 11,23 GiB de VRAM en una GPU de 12 GiB con 1,07 GiB de derrame a host.
- GPU recomendadas: RTX 3060 de 12 GiB como minimo medido; la variante `nvfp4-nq4-q8` cabe completamente en VRAM en GPU de 20 GiB o mas (por ejemplo, RTX 3090, RTX 4090, A6000, A100, H100).
- Cabe en GPU de consumo: si, en RTX 3060 12 GiB (ambas variantes, con colocacion parcial de expertos en la insignia) y en cualquier GPU de 16-24 GiB sin derrame.
- Opciones de despliegue: exclusivamente Mantle v1.3.0 o superior (backend CUDA y CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,8 tok/s de decodificacion y 89,5 tok/s de prefill para `nvfp4-nq4-q8`; 37,9-38,6 tok/s de decodificacion y 128,8-132,6 tok/s de prefill para `nvfp4-tq64-q8`, en RTX 3060 12 GiB con cache `q8`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia interna es el contenedor sin cuantizar `Inkling-2-Mini.mcf` del mismo modelo base:

| Modelo | Tamano | Formato | Licencia | Motor | Calidad frente a referencia |
|---|---:|---|---|---|---|
| `Inkling-2-Mini.mcf` (sin cuantizar) | no disponible | MCF (NVFP4/MXFP8/BF16 nativos) | Apache 2.0 | Mantle | referencia (PPL 5,3705) |
| `Inkling-2-Mini-MCF` `nvfp4-nq4-q8` | 16,06 GiB | MCF v1.4 | Apache 2.0 | Mantle v1.3.0+ | KL medio 0,00453, top-1 97,06 % |
| `Inkling-2-Mini-MCF` `nvfp4-tq64-q8` | 13,62 GiB | MCF v1.4 | Apache 2.0 | Mantle v1.3.0+ | KL medio 0,09127, top-1 87,08 % |

## Limitaciones y advertencias

- El contenedor solo es ejecutable con Mantle v1.3.0 o superior; no hay pesos en safetensors, GGUF ni otros formatos estandar, lo que impide usarlo con vLLM, llama.cpp, Ollama o TGI.
- El soporte de vision (`visual.*`) y de multi-token prediction (`mtp.*`) no esta activo todavia en Mantle, pese a que el pipeline declarado sea `image-text-to-text` y a que los pesos se conserven.
- La variante `nvfp4-tq64-q8` degrada la calidad de forma apreciable frente a la insignia: KL medio 20 veces mayor, p99 de 1,04 y coincidencia top-1 del 87,08 % frente al 97,06 %.
- Las metricas de calidad se limitan a 511 posiciones de siguiente token de prosa tecnica; no hay evaluacion en tareas de razonamiento, codigo, matematicas ni vision.
- No hay datos sobre sesgos, idiomas soportados, contexto maximo ni riesgo de alucinacion; el autor no publica model card del modelo base en esta ficha.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base `thinkingmachines/Inkling-2-Mini` no se detallan en la informacion disponible.
- La cuantizacion `nq4` se pondera por importancia de activacion, lo que puede introducir sesgos especificos en dominios distintos al texto tecnico usado para calibrar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Inkling-2-Mini-MCF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Releases de Mantle: https://github.com/samcharles93/mantle/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
