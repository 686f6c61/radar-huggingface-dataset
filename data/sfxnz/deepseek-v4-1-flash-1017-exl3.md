# sfxnz/DeepSeek-V4.1-Flash-1017-EXL3

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3 es un checkpoint cuantizado en formato EXL3 del modelo multimodal DeepSeek-V4.1-Flash-1017, publicado por el usuario sfxnz el 19 de octubre de 2026. Se trata de una cuantizacion agresiva a 2,70 bits por peso promedio (bpw) que reduce el peso original de aproximadamente 510 GB (MXFP4/MXFP8 nativo) hasta los 405 GB del repositorio, con el objetivo de que el modelo quepa en dos nodos NVIDIA DGX Spark (GB10) servidos en tensor-parallel 2.

El modelo base es una arquitectura MoE con capacidades de imagen y texto (pipeline image-text-to-text), e incluye mecanismos propios de DeepSeek como las tablas Engram y el drafter DSpark/MTP. La ficha corresponde a la version 1017, ya superada por la version 1214 publicada por el mismo autor, que recomienda usar para despliegues nuevos.

Es relevante para desarrolladores que quieran ejecutar un modelo de gran escala en hardware local de consumo profesional (GB10) sin recurrir a GPUs de datacenter, aunque el proceso de despliegue exige un recetario Docker especifico y una red RoCE entre nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tablas Engram y drafter DSpark/MTP; base: deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 500.000 tokens en ventana de servicio (configuracion del recetario); 1.048.576 tokens en la version de lanzamiento |
| Tipos de cuantizacion | EXL3 MCG (mixed K en {2, 3, 4}) a 2,70 bpw promedio en expertos enrutados; lm_head en MXFP8; resto de tensores en dtype original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 (pensado para ExLlamaV3 y vLLM); tablas Engram en NVMe en tiempo de servicio |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE entrenado por DeepSeek (no se dispone de detalles del dataset ni del numero de tokens en esta ficha). Sobre esa base, el checkpoint EXL3 solo re-codifica los expertos enrutados usando un esquema EXL3 MCG (trellis) con un entero K en {2, 3, 4} por capa y grupo de proyeccion, ajustado segun la sensibilidad medida del modelo 1017 oficial; la media resultante es de 2,70 bpw y la codificacion se ha realizado con Hessians de activaciones reales.

La innovacion tecnica principal de este pack es el despliegue bajo: la cuantizacion mixta deja el modelo en unos 405 GB, lo que permite servirlo en 2× DGX Spark con TP=2 mediante vLLM y el drafter DSpark/MTP. Las tablas Engram permanecen en disco NVMe durante el servicio, no en memoria. El lm_head se mantiene en MXFP8 y el resto de tensores conserva su dtype original.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think, activables).
- Capacidades multimodales: pipeline image-text-to-text, con evaluacion especifica de vision (prueba "vision Red").
- Tool calling / function calling verificado (22/22 exact args, 8/8 no-call en la auditoria).
- Razonamiento multi-paso y agentico via drafter DSpark/MTP.
- Ventana de contexto muy larga: evaluaciones de aguja en 8K, 32K, 128K, 256K y 500K tokens (3/3 en cada profundidad).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente de largo horizonte: conversaciones multi-turno con historiales de hasta cientos de miles de tokens, gracias a una ventana de 500.000 tokens verificada con pruebas de aguja (9/9) y 3M+ tokens de capacidad de KV cache.
- Asistentes de codigo y agentes locales: tool calling verificado (22/22 en auditoria) y razonamiento en modo thinking permiten agentes autonomos sin salida a la nube.
- Analisis de documentos extensos: 500K tokens de contexto permiten procesar libros completos, expedientes o bases de codigo en una sola pasada.
- Asistencia multimodal: clasificacion y descripcion de imagenes combinada con texto mediante el pipeline image-text-to-text.
- Investigacion matematica y razonamiento: GSM8K 98% sin thinking y 38/40/40 con thinking, util para entornos de investigacion con hardware local.
- Despliegue privado en 2× DGX Spark: para laboratorios con GB10 que necesitan servir un modelo MoE de gran escala sin salida a internet y con licencia MIT que permite uso comercial.

## Benchmarks y rendimiento

Los datos proceden de la auditoria del autor en 2× DGX Spark con la receta e22-perf7 (2026-12-04), sin comparacion frente a modelos externos en la informacion disponible.

| Metrica | Valor (e22-perf7) | Notas |
|---|---|---|
| MMLU (211/228) | 92.54% | modelo base 1017 oficial |
| GSM8K sin thinking / con thinking | 98% / 38/40 | comparativa e21: 97% |
| Tool calls | 22/22 exact args, 8/8 no-call | sin datos de comparativa |
| Needle (8K, 32K, 128K × 3 profundidades) | 9/9 | ademas 256K 3/3 y 500K 3/3 |
| NLL teacher-forced | 0.14583 nats/token | 40 pasajes |
| KL frente a 1017 sin cuantizar | 0.0260 nats/token, top-1 95,2% | 72 filas, 92.818 tokens |
| Cold Prefill 4K / 16K / 64K | 2.684 / 4.059 / 4.499-4.572 tok/s | +2,0% / +14,3% / +16,1% vs e21 |
| Cold TTFT (max_tokens=1) | 91,0 / 118,1 ms (min 89,1 ms) | 0 kernels DSpark |
| KV cache (500K window, batch 8192) | 3.038.615 tokens | FP8 lossless, 8,0 GiB, 6,08× |
| Cold startup | 66,0 s ready / 82,3 s total @ 8 GiB | 60,8 s / 73,6 s @ 6 GiB, 99,3% SOL |
| Auditoria completa | PASS (14/14 full, 8/8 API, 0/0 sanitizer) | soak 1,024M tokens PASS |

El decode esta pendiente de una ejecucion verificada no greedy a T=0,7-1,0 con thinking activado.

## Requisitos de hardware

- 2 nodos NVIDIA DGX Spark (GB10) en paralelo de tensor (TP=2), unidos por cable directo ConnectX RoCE (configurar HEAD_IP, WORKER_HOST, IFACE, HCA).
- ~450 GB de disco libre por nodo; los dos shards Engram ocupan ~95 GiB cada uno y se leen desde NVMe en servicio.
- ~405 GB de pesos totales a 2,70 bpw; la version nativa MXFP4/MXFP8 (~510 GB) no cabe en 2× Spark UMA.
- Requiere Docker y `hf` (o `huggingface-cli`) en ambos nodos y SSH sin contrasena del head al worker.
- No es viable en una GPU consumer de una sola pieza (RTX 4090, etc.) por el tamano del checkpoint; el recetario asume 2× GB10.
- Despliegue: vLLM sobre ExLlamaV3, con imagen construida por el recetario (`dsv41-flash-exl3-sm121:e22-perf7`). Stock vLLM y ExLlamaV3 no cargan este modelo y la imagen `canonical-e14` tampoco soporta mixed K.
- Throughput: prefill hasta ~4.572 tok/s a 64K, KV cache de 3,03M tokens con 8 GiB FP8, startup ~66 s ready.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3 (esta ficha) | no disponible (405 GB en 2,70 bpw) | 500K (servicio) / 1M (release) | MMLU 92,54%, GSM8K 98%, tool 100% | MIT | HF + recetario 2× DGX Spark |
| DeepSeek-V4.1-Flash-1017 (base) | ~510 GB nativo | no disponible | KL 0,026 vs cuantizado | no disponible | HF |
| DeepSeek-V4.1-Flash-1214-EXL3 (version posterior del mismo autor) | no disponible | no disponible | no disponible | MIT | HF |

La informacion proporcionada no incluye otros modelos comparables con datos de benchmarks; la unica comparativa directa disponible es frente al base 1017 y a la version 1214.

## Limitaciones y advertencias

- Cuantizacion agresiva (2,70 bpw): aunque la KL frente al original es de 0,026 nats/token y el top-1 de 95,2%, se observa degradacion en dominios enciclopedicos (NLL 0,112, top-1 87,5%). No apto para tareas que exijan precision de pesos completa.
- El decode no esta verificado en modo no greedy con thinking; usar unicamente tras repetir la auditoria.
- Dependencia fuerte de un recetario concreto y una imagen Docker propia: no funciona con vLLM ni ExLlamaV3 stock.
- Requiere infraestructura 2× DGX Spark con red RoCE; no cabe en una unica GPU.
- Las tablas Engram se leen desde NVMe en servicio, lo que introduce latencia y dependencia de disco.
- Licencia MIT en el pack; el modelo base se distribuye bajo su propia licencia de DeepSeek, a consultar antes de uso comercial.
- Riesgo de alucinacion propio de modelos de razonamiento, atenuado por modo thinking pero no eliminado.
- Idiomas soportados no documentados; comportamiento multilingue no verificado.
- Version 1017 obsoleta: el autor recomienda la 1214 para despliegues nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Version posterior: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Space Fit Explorer: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Recetario de despliegue: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw-vLLM-2x-DGX-Spark
- Recetas Spark: https://github.com/sfxnz/spark-recipes
- Sparkline: https://github.com/sfxnz/sparkline
- Perfil del autor en X: https://x.com/sfxnz
