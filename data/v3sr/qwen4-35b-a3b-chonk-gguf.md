# V3sr/Qwen4-35B-A3B-chonk-GGUF

## Resumen

Qwen4-35B-A3B-chonk-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario V3sr. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de texto, codigo, razonamiento, matematicas y vision (pipeline image-text-to-text), con enfasis en ejecucion eficiente en GPUs de consumo de 16 GB y 24 GB.

El paquete no es una simple conversion: incluye cuantizaciones Q5_K_M y Q6_K con precision F16 para ciertas capas ("F16p"), una tabla de embeddings "engram" cuantizada en Q8_0 que reside en RAM del host, un modelo borrador dflash2 para decodificacion especulativa, un modulo de vision (mmproj) y un adaptador LoRA de rango 1. El autor proporciona verificaciones cuantitativas (KLD frente a Q8_0, perplejidad en WikiText 2, paridad greedy y hashes de tokens) y comandos concretos para servidores llama.cpp con 24 GB de VRAM.

Es relevante porque demuestra que un MoE de 35B/3B activos puede servirse en una RTX 3090 con contexto de 8K-16K a velocidades de decodificacion de 170-247 tok/s gracias a la combinacion de PLE en host, decodificacion especulativa dflash2 y offload selectivo de la tabla de embeddings. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con tabla de embeddings por capa ("engram") y soporte de vision |
| Parametros totales | 35B por nombre del modelo (recuento sin verificar; el autor no publica desglose) |
| Parametros activos | 3B por token (segun el sufijo A3B del modelo base) |
| Longitud de contexto | 8.192 tokens (draft dflash2) y 16.384 tokens (configuracion MTP) en los comandos proporcionados |
| Tipos de cuantizacion | GGUF Q5_K_M, Q6_K (capas F16p), Q8_0 (engram y vision), Q4_K_M (draft dflash2), LoRA FP16 rango 1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con 3B activos, lo que permite un coste de computo por token comparable al de un modelo denso de ~3B manteniendo la capacidad representacional de 35B. La cuantizacion de V3sr incorpora dos componentes diferenciales: una tabla de embeddings grande (20,27 GiB en Q8_0, denominada "engram") que se mantiene en RAM del host mediante `CHONK_QWEN4_HOST_PLE=1` y offload selectivo (`per_layer_token_embd=CPU`), y un modelo borrador dflash2 para decodificacion especulativa. Tambien se incluye un LoRA de rango 1 en FP16 que mejora la adherencia a instrucciones (de 15/56 a 26/56 en cumplimiento estricto en un conjunto reservado, y de 1/20 a 15/20 en Terminal Bench estricto).

No se dispone de informacion sobre el corpus de entrenamiento original, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion usa cuantizacion de precision mixta e "imatrix" (según los tags) para preservar capas sensibles en F16, verificada frente a Q8_0 con KLD medio de 0,0373 (Q5_K_M) y 0,0288 (Q6_K), perplejidad en WikiText 2 de 6,9495 y 7,0386 respectivamente (frente a 7,0236 del Q8_0 de referencia) y un acuerdo top-1 del 92,89% y 93,68%.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `conversational`).
- Razonamiento de varios pasos, incluyendo pruebas matematicas formales (validado con prompts de "minimum spanning tree proof" y "queue latency reasoning" en el benchmark del autor).
- Generacion y edicion de codigo en lenguaje Rust y Python (validado con "Rust interval tree" y "Python cache edit").
- Capacidades de vision (image-text-to-text) mediante el modulo mmproj-Qwen4-35B-A3B-Q8_0, con offload en GPU y 200 HTTP en 1,484 s sobre RTX 3090.
- Decodificacion especulativa con borrador dflash2 (Q4_K_M) y con MTP (multi-token prediction) como alternativas de aceleracion.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes: indirecto a traves del adaptador LoRA (`qwen4_astra_wsp_v4`) que mejora el cumplimiento estricto en tareas tipo Terminal Bench (1/20 a 15/20).
- Capacidades multilingues: no disponible.
- Etiquetas think: la model card no menciona su uso; no disponible.

## Casos de uso

- Servidores de inferencia en GPU de consumer con 24 GB (RTX 3090, RTX 4090): el modelo cabe con cuantizacion Q5_K_M y PLE en host, ofreciendo 195 tok/s de decodificacion en prompts novel y hasta 247 tok/s en edicion de codigo, lo que permite servir un MoE de 35B en hardware no profesional.
- Asistencia de codigo en IDE o pipelines de CI: el modelo ha sido validado en generacion de codigo Rust y Python, y la configuracion Q5_K_M con dflash2 sostiene 169-220 tok/s en prompts de codigo, suficiente para autocompletado y revision en tiempo real.
- Edicion de codigo en repositorios: la prueba "code_edit_2" (616 tokens de entrada) alcanza 247 tok/s con paridad exacta de hashes, adecuada para reescritura de funciones y refactorizacion asistida.
- Razonamiento matematico y pruebas formales: el benchmark "minimum spanning tree proof" muestra 178 tok/s y paridad de salida, valido para asistencia en demostraciones, verificacion de invariantes y resolucion de problemas tipo olimpiada o de contrato.
- Asistencia conversacional multi-turno con vision: el modulo mmproj habilita un chat image-text-to-text sobre el mismo servidor llama.cpp, util para soporte tecnico con capturas, analisis de diagramas o revision de interfaz.
- Investigacion sobre decodificacion especulativa y cuantizacion de MoE: el paquete incluye un borrador dflash2 (229 MiB) con paridad greedy 100% y un LoRA rango 1, lo que permite reproducir experimentos de KLD, perplejidad y aceptacion de borradores.
- Despliegue multi-slot con MTP: la configuracion de 16.384 tokens de contexto con 4 slots (`-np 4`) y cache Q8_0 permite servir varias conversaciones concurrentes en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Calidad de cuantizacion (WikiText 2, 8 x 512 tokens, frente a Q8_0 + engram-Q8_0):

| Fichero | Tamano | KLD medio vs Q8_0 | Perplejidad (base 7,0236) | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B-Q5_K_M-F16p | 25,65 GiB | 0,037270 +/- 0,001893 | 6,9495 | 92,89% |
| Qwen4-35B-A3B-Q6_K-F16p | 29,04 GiB | 0,028761 +/- 0,001770 | 7,0386 | 93,68% |

Componentes auxiliares:

| Componente | Tamano | KLD | Comprobacion |
|---|---:|---:|---|
| dflash2-Qwen4-35B-A3B-Q4_K_M | 229,22 MiB | 0,0000 | Paridad greedy 100% vs Q8_0 (411,15 MiB, -182 MiB VRAM) |
| Qwen4-35B-A3B-engram-Q8_0 | 20,27 GiB | 0,0000 | Top-1 100,0% |
| mmproj-Qwen4-35B-A3B-Q8_0 | 585,74 MiB | N/A | Offload GPU RTX 3090, HTTP 200 en 1,484 s, 0 errores CUDA |
| adapters/qwen4_astra_wsp_v4.gguf | 489,3 KiB | 0,000205 | Rank 1 FP16 LoRA, Top-1 100,0%; cumplimiento estricto 15/56 -> 26/56; Terminal Bench estricto 1/20 -> 15/20 |

Rendimiento en RTX 3090 (24 GB VRAM, 64 GB DDR5, chonk.cpp v2.0, contexto 8.192, 512 tokens de salida, cache off):

| Prompt | Tokens entrada | Decode tok/s | Borrador aceptado | Tiempo pared | VRAM muestreada | Paridad vs referencia |
|---|---:|---:|---:|---:|---:|---|
| Rust interval tree | 17 | 169,53 | 300/844 | 3,183 s | 22.382 MiB | Match |
| Queue latency reasoning | 29 | 214,72 | 341/688 | 2,533 s | 22.416 MiB | Match |
| MST proof | 25 | 178,17 | 306/820 | 3,914 s | 22.416 MiB | Match |
| Short Python function | 46 | 220,20 | 348/648 | 2,479 s | 22.434 MiB | Match |
| Media 4 prompts | 4 prompts | 195,66 | 1.295/3.000 | 3,027 s media | 22.292 MiB carga | 4/4 bit exact |
| Python cache edit | 616 | 247,26 | 369/568 | 2,500 s | 22.476 MiB | Match |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: con Q5_K_M-F16p y PLE en host, el autor muestra cargas de ~22,3-22,5 GiB en RTX 3090, es decir, requiere una GPU de 24 GB; la configuracion se etiqueta para 16 GB y 24 GB, pero no se aportan mediciones especificas para 16 GB.
- RAM del host: 64 GB recomendados porque la tabla de embeddings (engram Q8_0, 20,27 GiB) reside en memoria del sistema con `CHONK_QWEN4_HOST_PLE=1`.
- Almacenamiento: repositorio de 81,3 GB; los ficheros Q5_K_M pesan 27.540.528.480 bytes (25,65 GiB) y Q6_K 31.180.854.624 bytes (29,04 GiB).
- GPU recomendadas: RTX 3090 (medido), RTX 4090 (no medido pero misma VRAM), A100/H100 para mayor concurrencia o contexto; no se aportan datos para estas ultimas.
- Despliegue: llama.cpp (llama-server con `--spec-type draft-dflash2` o `--spec-type draft-mtp`) y chonk.cpp v2.0/v2.4.0, con soporte de offload selectivo (`-ot 'per_layer_token_embd=CPU,token_embd.weight=CUDA0'`), cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) y vision via mmproj. vLLM, Ollama y TGI no aparecen documentados en la informacion disponible.
- Latencia y throughput: 169-247 tok/s de decodificacion en RTX 3090 con contexto 8.192 y 512 tokens de salida; el tiempo de pared medio de 3,027 s en 4 prompts novel; prefill no incluido en la metrica de decode.
- Contexto maximo probado: 8.192 tokens en configuracion dflash2 y 16.384 tokens en configuracion MTP multi-slot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3sr/Qwen4-35B-A3B-chonk-GGUF (este) | 35B totales / 3B activos | 8K-16K segun configuracion | 195 tok/s medio en RTX 3090; KLD 0,037 vs Q8_0 | Apache 2.0 | Hugging Face, 1.736 descargas, 2 likes |
| unmet/unsloth Qwen4-35B-A3B-GGUF (referencia citada) | 35B / 3B | no disponible | Usado como base de prueba (UD-IQ4_XS); sin benchmarks propios en esta ficha | Apache 2.0 (heredada, no confirmada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | Referencia Q8_0 con perplejidad 7,0236 en WikiText 2 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE ~35B con 3B activos y vision) en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones de rendimiento (195-247 tok/s, 22,3-22,5 GiB de VRAM) corresponden exclusivamente a una RTX 3090 con 64 GB de DDR5 y chonk.cpp v2.0; no hay datos para 16 GB, A100 ni otras configuraciones pese al tag "16gb-gpu".
- La tabla de embeddings engram (20,27 GiB) debe residir en RAM; sin 64 GB de RAM el despliegue puede fallar o degradarse.
- La configuracion dflash2 usa un solo slot (`-np 1`); para concurrencia hay que cambiar a MTP con 4 slots, lo que modifica el contexto y el throughput.
- La paridad de tokens solo se ha verificado en 4-5 prompts novel y en la edicion de codigo; no hay evaluacion sistematica de sesgos, alucinacion ni idiomas.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluacion de vision mas alla de la prueba HTTP del mmproj.
- El LoRA qwen4_astra_wsp_v4.gguf no esta activado por defecto; hay que cargarlo explicitamente, y su efecto se ha medido solo en cumplimiento estricto y Terminal Bench.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se detallan restricciones adicionales del autor de la cuantizacion.
- Los recuentos de parametros (35B totales, 3B activos) provienen del nombre del modelo y del modelo base; no se verifica en la model card y el propio autor avisa de que el recuento de parametros no debe usarse para inferir el tamano de pesos o la VRAM.
- El repositorio ocupa 81,3 GB y los ficheros tienen checksums SHA-256 publicados; conviene verificarlos para evitar descargas corruptas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- chonk.cpp v2.4.0 (releases): https://github.com/V3sr/chonk.cpp/releases
- Coleccion de packs verificados de V3sr: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Discusiones de chonk.cpp: https://github.com/V3sr/chonk.cpp/discussions/18
- Cuantizacion de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Contacto del autor: andy@v3sr.ca
