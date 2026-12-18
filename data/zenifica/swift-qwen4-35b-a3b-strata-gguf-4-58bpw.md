# Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-4.58bpw

## Resumen

Swift-Qwen4-35B-A3B-Strata-GGUF-4.58bpw es una cuantizacion GGUF de precision mixta del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B, publicada por Zenifica. El modelo base es un MoE (Mixture of Experts) de 35.896.231.808 parametros totales con 3B de parametros activos, segun la nomenclatura del identificador. La cuantizacion se realizo directamente desde los pesos BF16 originales usando una importance matrix (imatrix) en espanol e ingles, con un peso medio de 4,5828 bits por peso (bpw).

El repositorio no solo contiene el GGUF completo, sino tambien un paquete Strata (trunk, pack con tokenizer, draft MTP nativo y perfiles de configuracion para 256k y 128k de contexto) disenado para servir el modelo en una unica RTX 3090 de 24 GB con ventana de 256.000 tokens. Segun el autor, el rendimiento es practicamente equivalente al IQ4_XS de ukisai (mismo tamano con +-0,3 % de diferencia), con una mejora de throughput de texto plano del 1-6 % y un 2,1 % peor en perplejidad de texto corto.

Su relevancia radica en la combinacion de un MoE de 35B con 3B activos, contexto de 262.144 tokens y despliegue en GPU consumer de 24 GB mediante cuantizacion agresiva y decodificacion especulativa con MTP (Multi-Token Prediction), un perfil poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP (Multi-Token Prediction); 40 capas + capa MTP 40 |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (perfil normal); 131.072 (perfil 128k); 524.288 en el repo hermano de 5,83 bpw |
| Tipos de cuantizacion | GGUF mixta: 4,5828 bpw medio; IQ4_XS (expertos enrutados gate/up), Q4_K (expertos down), Q5_K (expertos MTP capa 40), Q8_0 (expertos compartidos), Q4_0 (KV cache) |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas trunk/pack/MTP en formato Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 35,9B de parametros totales y 3B activos, al que se anade una capa MTP (capa 40) para decodificacion especulativa. El modelo del que deriva es un fine-tune de Qwen/Qwen4-35B-A3B realizado por ukisai, orientado a conversacion en ingles y espanol. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune.

La cuantizacion se genero con llama.cpp build b12977: conversion de los 34 safetensors BF16 a GGUF con `--outtype bf16 --no-ple` (911 tensores), seguida de `llama-quantize --imatrix` con tipo base Q4_K_M y sobrescrituras por tensor. La importance matrix se construyo especificamente para espanol e ingles. La tabla PLE (Positional Language Embedding) se excluye del GGUF principal y se carga por separado desde el shard Q6_K_XL de ukisai, regenerada con `quantize_row_q8_0_ref` sin diferencias en 160.003.584 filas.

La innovacion tecnica destacable es el empaquetado Strata: separa el trunk (40 capas, MTP aparte, 320 divisiones de expertos), un pack con arena densa, indice, conversiones BF16 y tokenizer, y un draft MTP nativo (capa 40 con expertos Q5_K) que se usa con `--spec 4`. Esto permite servirlo en 24 GB con cache de expertos y presupuesto residente de 5 GiB.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Razonamiento multi-paso mediante modo de razonamiento (etiquetas think) y decodificacion especulativa con MTP.
- Capacidades de codigo y matematicas heredadas del modelo Qwen4 base (no se detallan benchmarks en la informacion disponible).
- Soporte de vision mediante proyector multimodal externo (`mmproj-BF16.gguf`) compatible con el modelo.
- Contexto largo de hasta 262.144 tokens en el perfil normal, con advertencia de degradacion de recall por encima de esa cifra sin escalado RoPE.
- Servido mediante motor Strata con cache de conversacion, prompt cache, batch 4 y KV cache Q4_0.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline text-generation.

## Casos de uso

- Atencion al cliente en espanol e ingles: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales extensos de cliente y documentacion de producto sin truncar.
- Analisis de documentos largos en una estacion de trabajo con RTX 3090: lectura de contratos, informes o codebases completos en una sola pasada gracias a la ventana de 256k y a la cuantizacion de 4,58 bpw que cabe en 24 GB.
- Generacion de codigo asistida en local: al ser un MoE de 3B activos, la latencia por token es baja para su tamano, y el MTP con `--spec 4` acelera la generacion en pipelines de autocompletado o revision de codigo.
- Razonamiento con modo think para tareas tecnicas: el modelo puede activar razonamiento extendido en problemas de matematicas o logica, con un throughput un 4-8 % superior segun las mediciones del autor.
- Asistente multimodal con proyector de vision: integrando `mmproj-BF16.gguf` se pueden procesar imagenes junto con texto para tareas de descripcion, extraccion de datos o soporte tecnico.
- Despliegue en servidor domestico o edge con systemd: el autor lo ejecuta con `MemoryMax=12G` y `MemorySwapMax=0`, lo que lo hace adecuado para entornos con RAM limitada y GPU de 24 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la receta completa por tensor, la imatrix y los SHA-256, lo que permite reproducir y auditar la cuantizacion en entornos de investigacion.

## Benchmarks y rendimiento

El autor reporta mediciones propias en un test emparejado con el IQ4_XS de ukisai sobre el mismo motor:

| Metrica | Este modelo (4,58 bpw) | IQ4_XS de ukisai |
|---|---|---|
| Tamano | 19.610,50 MiB (4,5828 bpw) | Mismo tamano +-0,3 % |
| Throughput texto plano | 1-6 % mas rapido | Referencia |
| Throughput con razonamiento | 4-8 % mas rapido | Referencia |
| Problemas dificiles resueltos | 33/36 | 32/36 |
| Perplejidad texto corto | 2,1 % peor | Referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el perfil normal de 256k con KV cache Q4_0 requiere dejar al menos 3.296 MiB libres en una GPU de 24 GB, con un presupuesto residente de 5 GiB y una reserva de VRAM de 3.480 MiB.
- GPU recomendada: RTX 3090 (24 GB), configuracion probada por el autor con Strata 0.2.34 y engine q4-lite 0.1.84 sobre Linux CUDA 13.
- Cabe en GPU consumer de 24 GB; no se documenta despliegue en GPUs de menor VRAM.
- Opciones de despliegue: llama.cpp (builds con soporte `qwen4exp`) para el GGUF completo; Strata para el paquete trunk/pack/MTP con decodificacion especulativa.
- RAM: limite de 12 GiB con `MemoryMax=12G` y `STRATA_RAM_KEEP_GIB=2.5`.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo, solo las mejoras relativas frente al IQ4_XS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Zenifica 4,58 bpw) | 35,9B totales / 3B activos | 262.144 | GGUF 4,58 bpw + Strata | Apache 2.0 | 33/36 problemas dificiles; 1-6 % mas rapido que IQ4_XS |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (IQ4_XS) | 35,9B totales / 3B activos | No disponible | GGUF IQ4_XS | Apache 2.0 | Referencia del test; 32/36 problemas; perplejidad 2,1 % mejor |
| Zenifica 5,83 bpw (repo hermano) | 35,9B totales / 3B activos | 524.288 | GGUF 5,83 bpw + Strata | Apache 2.0 | KV INT8, RAM cap 21 GiB, para lecturas largas |
| Qwen/Qwen4-35B-A3B | 35,9B totales / 3B activos | No disponible | BF16 original | Apache 2.0 | Modelo base del fine-tune |

## Limitaciones y advertencias

- La perplejidad en texto corto es un 2,1 % peor que el IQ4_XS de ukisai; si ya se usa ese modelo, el autor no recomienda cambiar.
- Por encima de 262.144 tokens sin escalado RoPE, Strata advierte de posible degradacion del recall.
- Con `--batch 4`, `logprobs` solo funciona con `max_tokens=1` (devuelve HTTP 400 en caso contrario).
- Strata no tiene lista central de tokens prohibidos: el autor reporta que, al pedir una palabra en chino, respondio con caracteres Han en 3 de 3 intentos, mitigado con `logit_bias` por peticion.
- El archivo `expert-profile-40x256.bin` necesario para las mediciones no se redistribuye por origen y licencia no verificados; no se ha probado el funcionamiento sin el.
- El GGUF principal no incluye la tabla PLE: hay que cargarla por separado desde el shard Q6_K_XL de ukisai o Unsloth.
- El proyector de vision (`mmproj-BF16.gguf`) y la tabla PLE son archivos externos que deben descargarse aparte.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero los archivos externos deben verificarse individualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-4.58bpw
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de referencia (IQ4_XS): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano 5,83 bpw (512k): https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-5.83bpw
- GGUF de Unsloth (proyector de vision): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Strata (motor de servido): https://github.com/Niko1221/Strata
- llama.cpp build b12977: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
- Revision del modelo base usada: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
