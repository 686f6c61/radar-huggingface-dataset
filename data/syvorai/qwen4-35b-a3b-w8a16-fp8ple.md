# syvorai/Qwen4-35B-A3B-W8A16-FP8PLE

## Resumen

Qwen4-35B-A3B-W8A16-FP8PLE es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario syvorai. Se trata de una version optimizada para servir el modelo en GPUs AMD Radeon RX 7900 XTX (arquitectura RDNA3, `gfx1100`) bajo ROCm 10.2.0 y vLLM, aplicando cuantizacion INT8 simetrica por canal de salida a las proyecciones de los expertos enrutados del bloque MoE, manteniendo activaciones en BF16 y la tabla n-gram PLE original en FP8 offloaded a RAM del sistema.

El modelo base es un transformer MoE con 256 expertos enrutados, top-8 routing, 40 bloques decodificadores principales y una capa MTP nativa. El checkpoint pesa 60,23 GB en 34 shards Safetensors. La relevancia de esta release es que permite ejecutar un modelo de gran tamano en dos GPU de consumo AMD, con una ventana de contexto validada de 263.168 tokens en una sola peticion y mejoras sustanciales de throughput y TTFT frente a la version FP8 oficial en el mismo hardware.

La licencia es Apache 2.0, lo que facilita uso comercial. El autor proporciona recetas de build, scripts de despliegue, perfiles de tuning MoE y datos de benchmark reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 256 expertos enrutados, top-8 routing, 40 bloques decodificadores + capa MTP nativa |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (top-8 de 256 expertos, cifra exacta no publicada) |
| Longitud de contexto | 263.168 tokens validados en una peticion sobre 2 RX 7900 XTX |
| Tipos de cuantizacion | W8A16: expertos en INT8 simetrico por canal de salida con escala BF16; activaciones BF16; tabla PLE en FP8 (`float8_e4m3fn`); atencion KV en FP8; indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (34 shards, 60,23 GB), formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 256 expertos enrutados y top-8 routing, distribuidos en 40 bloques decodificadores principales mas una capa MTP (multi-token prediction) nativa que se conserva intacta en esta cuantizacion. La release no entrena el modelo: parte del checkpoint BF16 de Qwen/Qwen4-35B-A3B y del checkpoint FP8 oficial para la tabla n-gram PLE.

La conversion cuantiza 31.488 proyecciones gate, up y down de los expertos enrutados a INT8 simetrico: para cada proyeccion calcula el maximo absoluto por fila, lo divide por 127 y lo almacena como escala BF16; redondea el peso escalado al rango −127 a 127, aplica representacion sin signo con offset +128 y empaqueta cuatro valores INT8 por contenedor int32. Las activaciones se mantienen en BF16. Los tensores densos y no tocados conservan su representacion original. La tabla PLE en FP8 se offloadea a RAM de CPU de forma independiente del dtype del KV cache de atencion. El autor incluye un parche Triton para ROCm que permite al launcher leer la escala full-K por canal de salida con el layout offset-binary INT8 del checkpoint.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Soporte de contexto largo: 263.168 tokens validados en una sola peticion.
- Decodificacion MTP (multi-token prediction) nativa para acelerar la generacion.
- Servicio de texto via vLLM con tensor parallelism 2.
- Atencion con KV cache en FP8 e indexador QSA en FP8.
- Capacidades multimodales: no verificadas en esta release (el autor indica que el serving multimodal no esta validado).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de texto de contexto largo en hardware AMD de consumo: el modelo procesa peticiones de hasta 263.168 tokens en dos RX 7900 XTX, adecuado para analisis de documentos extensos, resumenes de repositorios o conversaciones con historial muy largo.
- Despliegue en estaciones de trabajo con GPU AMD: equipos con dos RX 7900 XTX (24 GB cada una) pueden servir el modelo con vLLM y ROCm 10.2.0 sin necesidad de GPU de datacenter, reduciendo coste de infraestructura.
- Inferencia de alto throughput en batch: con 4 peticiones concurrentes y 8.192 tokens de entrada alcanza 22,33 tok/s agregados frente a 12,36 tok/s de la version FP8 oficial, util para pipelines de procesamiento masivo de texto.
- Prototipado e investigacion en ecosistema ROCm: la release incluye recetas de build, scripts de despliegue y perfiles de tuning MoE que sirven como base reproducible para experimentar con cuantizacion W8A16 en RDNA3.
- Evaluacion comparativa de cuantizaciones: los datos de benchmark publicados permiten comparar FP8 oficial frente a W8A16 en el mismo hardware para decidir que checkpoint desplegar.
- Generacion de texto interactiva con baja latencia de primer token: el TTFT p95 baja de 6,05 s a 0,27 s con 1.024 tokens de entrada y una peticion, lo que mejora la experiencia en aplicaciones conversacionales.

## Benchmarks y rendimiento

Mediciones del autor en dos RX 7900 XTX con ROCm 10.2.0, 128 tokens de salida, prefix caching desactivado, dos rondas por celda. Throughput agregado en tokens de salida por segundo sobre tiempo end-to-end.

| Tokens de entrada | Peticiones concurrentes | FP8 oficial tok/s | W8A16 tok/s | FP8 TTFT p95 | W8A16 TTFT p95 |
|---:|---:|---:|---:|---:|---:|
| 1.024 | 1 | 6,46 | 6,96 | 6,05 s | 0,27 s |
| 1.024 | 4 | 22,49 | 26,12 | 9,59 s | 1,55 s |
| 8.192 | 1 | 6,39 | 7,40 | 4,17 s | 1,69 s |
| 8.192 | 4 | 12,36 | 22,33 | 27,41 s | 7,41 s |

En la segunda ronda de 8.192 tokens con cuatro peticiones, el throughput agregado fue de 15,28 tok/s para FP8 y 23,05 tok/s para W8A16.

Prueba de contexto largo: 263.040 tokens de entrada + 128 de salida, TTFT de 123,99 s, 141,24 s end-to-end, cero preempciones y 70,3% de ocupacion pico de KV. El perfil reservo 2 GiB de KV por GPU con un pool de 376.532 tokens, prefill chunk de 512 y una peticion concurrente sin MTP.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 60,23 GB en disco; el serving validado usa dos RX 7900 XTX de 24 GB cada una (48 GB totales) con tensor parallelism 2. El perfil de contexto largo reserva 2 GiB de KV por GPU.
- GPU recomendadas: dos AMD Radeon RX 7900 XTX (`gfx1100`, RDNA3). Otras arquitecturas no estan verificadas.
- GPU de consumo: si, en dos RX 7900 XTX. Una sola XTX de 24 GB no es suficiente para el checkpoint completo.
- Software: ROCm Core SDK 10.2.0, HIP 7.17.26434, PyTorch 2.14.0+rocm10.2.0, Triton 3.9.0, vLLM build 0.35.0rc1.dev342+gc0e35334b.rocm102 con el parche W8A16 incluido.
- Opciones de despliegue: vLLM con el build parcheado y los scripts `runtime/build-rocm102.sh` y `runtime/serve-amd-rocm102.sh`. No se mencionan llama.cpp, Ollama ni TGI para esta release.
- Throughput y latencia: ver tabla de benchmarks (6,96 a 26,12 tok/s segun carga; TTFT p95 de 0,27 s a 7,41 s en configuraciones cortas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware validado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A16-FP8PLE (esta release) | 56,8 B totales, MoE top-8/256 | 263.168 tokens | W8A16 + PLE FP8 | Apache 2.0 | 2x RX 7900 XTX, ROCm 10.2 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B totales, MoE top-8/256 | no disponible | BF16 | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales, MoE top-8/256 | no disponible | FP8 | Apache 2.0 | 2x RX 7900 XTX (datos del autor) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se dispone de datos de modelos de otros fabricantes para contrastar.

## Limitaciones y advertencias

- Validacion restringida a dos RX 7900 XTX con ROCm 10.2.0 y vLLM parcheado; otras GPU, motores y serving multimodal no estan verificados.
- El serving multimodal no esta validado en esta release.
- Los benchmarks son de muestra pequena en un unico sistema; el propio autor advierte que son mediciones de rendimiento con muestra reducida.
- La comparacion FP8-first incluye efectos de JIT en frio, lo que puede sesgar los resultados de la primera ronda.
- El contexto largo requiere perfiles de memoria especificos: la reserva inicial de 2,75 GiB y chunks de 1.024 tokens agotaron VRAM temporal en el indexador QSA, y la ejecucion estable registro dos reintentos recuperables del allocator.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben consultarse en su repositorio original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syvorai/Qwen4-35B-A3B-W8A16-FP8PLE
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Modelo base FP8 (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Receta de runtime: runtime/README.md (dentro del repositorio del modelo)
- Metodologia de tuning: tuning/README.md (dentro del repositorio del modelo)
- Guia de benchmarks: benchmarks/README.md (dentro del repositorio del modelo)
- Resultado de contexto largo: benchmarks/reference/w8a16-tp2-263k.json (dentro del repositorio del modelo)
- Manifiesto de conversion: conversion.json (dentro del repositorio del modelo)
- Manifiesto de validacion: provenance/checkpoint-validation.json (dentro del repositorio del modelo)
- CLI de Hugging Face: https://huggingface.co/docs/hub/cli
