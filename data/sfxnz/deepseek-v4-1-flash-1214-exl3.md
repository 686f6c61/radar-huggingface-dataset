# sfxnz/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es un paquete cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario sfxnz. Se trata de una recodificación EXL3 (formato de cuantización de ExLlamaV3) de los expertos MoE enrutados del modelo original, con una media de 2,78 bits por peso (bpw) mediante codebook MCG y K mixto por experto. El objetivo declarado del paquete es permitir servir el modelo en 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2, ya que los pesos nativos MXFP4/MXFP8 ocupan unos 510,3 GB y no caben en la memoria unificada de dos Spark.

El modelo base es multimodal (pipeline image-text-to-text), con arquitectura MoE de 40 capas de backbone y 384 expertos por capa en las capas enrutadas. El paquete conserva intactos los tensores no enrutados (MXFP8/MXFP4/BF16) y la cabeza de salida en BF16 en disco, y mantiene las tablas Engram en NVMe en tiempo de servicio. La licencia del paquete es MIT, y la pila de servicio combina vLLM (Apache-2.0) con el plugin vllm-exl3 y kernels p2b (AGPL-3.0-only).

La relevancia de este paquete es práctica: demuestra que un modelo de esta escala puede servirse en hardware de escritorio de gama alta (dos DGX Spark) con una ventana de KV cache de más de 2,27 millones de tokens en FP8 sin pérdida, manteniendo una calidad cercana al original (MMLU 94,74 %, GSM8K 97 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas de backbone, 384 expertos por capa enrutada); multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; la receta reporta una ventana de KV cache de 500K con capacidad de 2.278.965 tokens |
| Tipos de cuantizacion | EXL3 MCG con K mixto por experto (K en {2,3,4}), media 2,779991 bpw en expertos enrutados; tensores no enrutados en MXFP8/MXFP4/BF16; lm_head en BF16 en disco (servido como MXFP8 online por defecto) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y paquete); pila de servicio Apache-2.0 + AGPL-3.0-only |
| Formato de pesos | safetensors con configuracion de cuantizacion EXL3 (quant_method: "exl3", codebook: "mcg"); requiere ExLlamaV3 v1.7.4 y vLLM con plugin vllm-exl3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas de backbone y 384 expertos por capa en las capas enrutadas (0-39). El paquete EXL3 solo recodifica los expertos MoE enrutados: cada experto tiene un entero K independiente en {2, 3, 4} para sus matrices gu y d, lo que da una media de 2,779991 bpw. La cuantizacion se realizo con ExLlamaV3 v1.7.4 usando `scaled_hessian=True` y `sigma_reg=0.010`, con Hessianos de activacion en dos etapas (la etapa 2, capas 20-39, se capturo a traves de las capas 0-19 ya cuantizadas en la etapa 1) sobre 534.456 tokens de calibracion.

Los tensores no enrutados mantienen sus dtypes originales (MXFP8/MXFP4/BF16), la cabeza de salida `head.weight` se conserva en BF16 en disco y se sirve como MXFP8 online por defecto (o BF16 sin perdida con `DSV41_LMHEAD_MXFP8=0`), y las tablas Engram permanecen en NVMe durante el servicio. Los expertos del drafter DSpark/MTP no se recodifican. La receta de servicio usa vLLM con tensor-parallel 2 y un plugin vllm-exl3 parcheado, porque las ruedas estandar de vLLM y ExLlamaV3 no cargan paquetes EXL3 con K mixto por experto.

## Capacidades

- Generacion de texto y razonamiento, con MMLU del 94,74 % y GSM8K del 97 % medidos en la receta de servicio.
- Generacion de codigo y salida estructurada (el benchmark C1 Code/Structured reporta 67,19 / 122,84 tok/s).
- Capacidades multimodales image-text-to-text (pipeline_tag del modelo).
- Soporte de tool calling y function calling: la receta reporta tools 24/24, incluido paralelo.
- Razonamiento multi-paso y agentes: el paquete incluye un drafter DSpark/MTP para decodificacion especulativa.
- Recuperacion de contexto largo: needle 9/9 y ventana de KV cache de 500K con 2.278.965 tokens de capacidad.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de un modelo multimodal de gran escala en hardware de escritorio de gama alta: el paquete existe para servir DeepSeek-V4.1-Flash-1214 en 2x DGX Spark con TP=2, algo inviable con los pesos nativos de 510,3 GB.
- Atencion al cliente automatizada con contexto muy largo: la ventana de KV cache de 500K y 2,27 millones de tokens en FP8 permite conversaciones multi-turno extensas y documentos largos sin reentrenamiento.
- Generacion de codigo en produccion: el modelo soporta tool calling (24/24 en pruebas) y salida estructurada, con 67,19 tok/s en decodificacion de codigo en la configuracion de referencia.
- Agentes y razonamiento multi-paso: el soporte de tool calling paralelo y el drafter MTP lo hacen adecuado para pipelines de agentes con varias llamadas encadenadas.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite tareas de vision-lenguaje combinadas con recuperacion de contexto largo.
- Evaluacion e investigacion de cuantizacion: el paquete documenta KL servida frente al modelo nativo (0,018067 nats/token, top1 0,9598), lo que lo convierte en una referencia reproducible para estudiar el impacto de EXL3 MCG en modelos MoE.
- Despliegue en entornos con memoria unificada limitada: la receta de dos nodos con Engram en NVMe y KV cache FP8 de 6,0 GiB demuestra un patron de despliegue aplicable a otros modelos MoE grandes.

## Benchmarks y rendimiento

Resultados medidos en 2x DGX Spark con la receta `e23-1214` (reloj de GPU fijado en 2.177-2.184 MHz, KV cache de 6,0 GiB, `DSV41_LMHEAD_MXFP8=1`):

| Metrica | Resultado |
|---|---|
| C1 Prose Decode (512 tok, greedy prose / prose_long) | 42,74 / 49,28 / 41,63 tok/s (56,9 / 52,6 ms/step) |
| C1 Code / Structured | 67,19 / 122,84 tok/s |
| C4 Aggregate (4 streams: prose / prose_long / code / structured) | 100,41 / 92,80 / 135,60 / 288,71 tok/s (picos 113,17 / 177,02) |
| Cold Prefill (4K / 16K / 64K) | 2.711,1 / 3.721,0 / 4.272,8 tok/s (pico 64K: 4.407,1 tok/s) |
| Short-Prompt Cold TTFT | 80,1 ms (gateway) / 83,5 ms (vLLM) |
| Capacidad de KV cache (ventana 500K, batch 8192) | 2.278.965 tokens (6,0 GiB FP8 sin perdida) |
| Arranque en frio | 95,5 s (WARMUP=0) / 100,1 s (WARMUP=1) |
| Calidad y smoke | 9/9 smoke OK, API PASS (0 violaciones), MMLU 94,74 %, GSM8K 97 %, tools 24/24, needle 9/9, vision Red |
| KL servida vs nativo 1214 (n=102.503) | 0,018067 nats/token, dnll=+0,003078, top1=0,9598 |

Curvas AIPerf SLO (512 -> 256, 20 peticiones, gateway :8000):

| Concurrencia | TTFT p50 / p95 / p99 | ITL p50 / p95 | Throughput de salida | Tasa de peticiones |
|---:|---|---|---:|---:|
| c=1 | 530,7 ms / 559,9 ms / 561,7 ms | 24,2 ms / 27,1 ms | 39,2 tok/s | 0,15 req/s |
| c=4 | 696,2 ms / 1.515,5 ms / 1.515,6 ms | 48,3 ms / 59,9 ms | 71,6 tok/s | 0,31 req/s |
| c=8 | 14.152,5 ms / 16.822,6 ms / 17.717,8 ms | 50,7 ms / 66,1 ms | 71,1 tok/s | 0,30 req/s |

## Requisitos de hardware

- VRAM/memoria: los pesos nativos MXFP4/MXFP8 ocupan unos 510,3 GB; el paquete EXL3 a 2,78 bpw en expertos enrutados esta disenado para caber en 2x DGX Spark (GB10, memoria unificada). Cada nodo necesita unos 450 GB de disco libre.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2, segun la receta oficial. No se han publicado estimaciones para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo base no cabe en una unica GPU de consumo.
- Despliegue: vLLM con el plugin vllm-exl3 parcheado y la imagen `dsv41-flash-exl3-sm121:e23-1214` (Dockerfile incluido en la receta). Las ruedas estandar de vLLM y ExLlamaV3 no cargan K mixto por experto. Las tablas Engram requieren NVMe en tiempo de servicio.
- Latencia y throughput: ver la tabla de benchmarks (TTFT en frio de 80-83 ms, decodificacion de prosa de 42-49 tok/s por stream, agregado de hasta 288,71 tok/s en el stream estructurado).
- Almacenamiento: dos shards Engram de ~95 GiB cada uno; mantener xet habilitado (`HF_XET_HIGH_PERFORMANCE=1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 (este paquete, 2,78 bpw) | no disponible (MoE, 40 capas, 384 expertos/capa) | KV cache de 500K, 2.278.965 tokens | MMLU 94,74 %, GSM8K 97 %, KL 0,018067 nats/token vs nativo | MIT (pesos); pila de servicio Apache-2.0 + AGPL-3.0-only | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base, MXFP4/MXFP8 nativo) | no disponible | no disponible | Referencia de calidad del paquete | MIT (segun el paquete) | Hugging Face (modelo base) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; la ventana de contexto nominal del modelo base no se indica, solo la capacidad de KV cache de la receta (500K, 2.278.965 tokens).
- Restricciones de licencia: los pesos son MIT, pero la pila de servicio incluye el plugin vllm-exl3 y kernels p2b bajo AGPL-3.0-only, con obligaciones de divulgacion de codigo fuente cuando se sirve por red. La receta de servicio es Apache-2.0.
- Dependencia de receta: las ruedas estandar de vLLM y ExLlamaV3 no cargan el paquete; es obligatorio usar el plugin parcheado y la imagen Docker de la receta.
- Dependencia de almacenamiento: las tablas Engram residen en NVMe en tiempo de servicio y los dos shards Engram pesan ~95 GiB cada uno; sin xet habilitado la descarga puede fallar o degradarse.
- Calidad: la KL servida frente al nativo es de 0,018067 nats/token, con dnll de +0,003078 y top1 de 0,9598; existe una perdida pequena pero medible respecto al modelo sin cuantizar.
- Escalabilidad: los datos de concurrencia muestran un aumento fuerte de TTFT a c=8 (14,15 s p50 frente a 696,2 ms a c=4), lo que limita el uso en cargas de alta concurrencia sobre 2x DGX Spark.
- Advertencia de uso: el paquete tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar la integridad y reproducibilidad de la receta antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `8108c1f477ea07125394e8be34696f6f9b13cfe`)
- Receta de servicio 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3 (v1.7.4, MIT)
- vLLM: https://github.com/vllm-project/vllm (Apache-2.0)
- Plugin vllm-exl3: https://github.com/vcruz305/vllm-exl3 (AGPL-3.0-only)
