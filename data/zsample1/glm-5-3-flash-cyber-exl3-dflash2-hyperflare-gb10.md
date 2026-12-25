# zsample1/GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10

## Resumen

GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10 es un paquete de receta y parches de inferencia publicado por el usuario zsample1 sobre el modelo base zai-org/GLM-5.3-Flash, en su variante cuantizada y "derisked" de Mia-AiLab (EXL3-MCG a 2,33 bits por peso) combinada con el borrador especulativo DFlash2 de incoai. El repositorio no contiene pesos nuevos: aporta dos parches (`b12x_mcg_split.patch` y `glm53_exl3_dflash2.patch`) que integran kernels MoE split 2/3 bits de ExLlamaV3 y decodificacion especulativa por difusion de bloques en el motor NVIDIA Hyperflare/Ignition, con soporte para DGX Spark (GB10, sm_121, Blackwell).

Su relevancia es practica: permite ejecutar un modelo MoE de gran tamano cuantizado a 2,33 bpw en una o dos DGX Spark con memoria unificada de 128 GiB, alcanzando 95,77 GiB residentes en TP=1 y 50,06 GiB por rango en TP=2, con 2,26 M y 20,29 M de tokens de cache KV respectivamente. Segun las mediciones del autor, la decodificacion llega a 28,7-52,2 tok/s con concurrencia 1 en TP=1 y 50,16-87,37 tok/s en TP=2, con arranque en frio de 40,4 s y 35,0 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de GLM-5.3-Flash), con decodificacion especulativa DFlash2 (block-diffusion) y kernels trellis W4A16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (capacidad de cache KV medida: 2,26 M tokens en TP=1 y 20,29 M tokens en TP=2) |
| Tipos de cuantizacion | EXL3-MCG 2,33 bpw con split 2/3 bits (w13_bits=2, w2_bits=3); cuerpo del borrador en MXFP8; cabeza del borrador en NVFP4; BF16 como base sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE), etiquetada como "other" en Hugging Face |
| Formato de pesos | EXL3 (exportado con `ignition export`); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia GLM-5.3-Flash. Esta publicacion no entrena pesos: toma la cuantizacion EXL3-MCG de 2,33 bpw de Mia-AiLab y la combina con el borrador especulativo DFlash2 de incoai, que predice bloques de tokens en paralelo mediante difusion de bloques en lugar de autoregresion token a token. Los parches anaden soporte de codebook MCG con K=2 y bits separados para `fc2_trellis_bits` sobre los kernels fusionados `trellis_t256` W4A16, con una similitud coseno de 0,999999 frente a la referencia exacta de Hadamard en sm_121.

La receta de Hyperflare incorpora `--online-mxfp8` para el cuerpo del borrador, cuantizacion NVFP4 para la cabeza del borrador y cuatro flujos de captura de contexto mHC sin kernels adicionales (coseno de 0,999998). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una receta de inferencia y no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento activado por defecto (el autor indica que Hyperflare preserva el modo thinking del modelo, con etiquetas think y 256 fragmentos de razonamiento en las pruebas).
- Decodificacion especulativa DFlash2 con borrador cuantizado en MXFP8/NVFP4 y hasta 7 tokens de borrador (`--mtp-draft-tokens 7`).
- Soporte de contexto largo mediante cache KV ampliada: 2,26 M tokens en TP=1 y 20,29 M tokens en TP=2.
- Servicio compatible con OpenAI mediante streaming SSE.
- Ejecucion en paralelo de tensores (TP=1 y TP=2) sobre DGX Spark con RoCEv2 dual-rail CX7.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Servicio de chat con contexto muy largo en una sola DGX Spark: los 2,26 M tokens de cache KV permiten mantener conversaciones o documentos extensos sin truncar, algo poco habitual en modelos MoE cuantizados a 2,33 bpw.
- Despliegue en cluster de dos DGX Spark para mayor concurrencia: con TP=2 se alcanzan 81,44-92,79 tok/s agregados con C=4 y 20,29 M tokens de cache, adecuado para servir a varios usuarios simultaneos.
- Asistencia a la programacion: el autor mide 66,0 tok/s en tareas de codigo Python en TP=2, por lo que el modelo es utilizable en asistentes de IDE o revision de codigo con latencia interactiva.
- Procesamiento por lotes de documentos en chino e ingles: el soporte bilingue y la ventana de contexto amplia permiten resumir, traducir o extraer informacion de corpus largos en un unico nodo.
- Evaluacion e investigacion de decodificacion especulativa: los parches y los JSON de benchmarks permiten reproducir y comparar DFlash2 frente a decodificacion autoregresiva sin modificar el motor Rust.
- Prototipado en entornos con memoria unificada limitada: el arranque en frio de 35-40 s y los 50-95 GiB residentes hacen viable levantar el modelo rapidamente en hardware GB10 para pruebas.
- Razonamiento multi-paso en modo thinking: el modelo mantiene su modo de razonamiento por defecto, util para tareas analiticas que requieren cadenas de pensamiento largas.

## Benchmarks y rendimiento

Mediciones del autor en DGX Spark GB10 (128 GiB de memoria unificada), streaming SSE compatible con OpenAI, `seed=1234`, `max_tokens=256`, C=4, sin errores en ninguna ejecucion:

| Metrica | Flare TP=1 sin MTP | TensorFold TP=1 DFlash2 | Flare TP=1 DFlash2 (T=0 a 0,01) | Flare TP=1 DFlash2 (T=1,0) | Flare TP=2 DFlash2 (T=0 a 0,01) | Flare TP=2 DFlash2 (T=1,0) |
|---|---:|---:|---:|---:|---:|---:|
| Arranque en frio | 51,1 s | 101,1 s | 40,4 s | 40,4 s | 35,0 s | 35,0 s |
| Memoria GPU residente | 95,50 GiB | ~110 GiB | 95,77 GiB | 95,77 GiB | 50,06 GiB/rango | 50,06 GiB/rango |
| Capacidad de cache KV | 3,07 M tok | 1,64 M tok | 2,26 M tok | 2,26 M tok | 20,29 M tok | 20,29 M tok |
| Decodificacion C=1 (media) | 18,06 tok/s | 38,19 tok/s | 28,70 tok/s | 29,76 tok/s | 50,16 tok/s | 47,76 tok/s |
| Decodificacion con telemetria de prefijo | 18,00 tok/s | 47,45 tok/s | 47,46 tok/s | 46,10 tok/s | 75,32 tok/s | 77,11 tok/s |
| TTFT en frio / en caliente | 3013,1 / 281,3 ms | 2810,5 / 1345,1 ms | 3036,2 / 410,7 ms | 7,4 / 7,2 ms | 1975,5 / 238,9 ms | 8,3 / 9,1 ms |
| Agregado C=4 | 44,80 tok/s | 60,97 tok/s | 46,46 tok/s | 52,47 tok/s | 81,44 tok/s | 92,79 tok/s |
| Decodificacion por carril C=4 | 11,59 tok/s | 16,29 tok/s | 13,29 tok/s | 13,40 tok/s | 21,92 tok/s | 23,70 tok/s |

Nota del autor: TensorFold se ejecuto sin modo thinking (`reasoning_chunks=0`), mientras que Hyperflare conserva el modo thinking por defecto (`reasoning_chunks=256`). En la carga identica de telemetria de prefijo, Flare TP=1 iguala a TensorFold (47,46 frente a 47,45 tok/s) con arranque 2,5 veces mas rapido, 1,38 veces mas cache KV y TTFT en caliente 3,28 veces menor. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 95,77 GiB residentes en una DGX Spark (TP=1) y 50,06 GiB por rango en dos DGX Spark (TP=2), incluyendo cuerpo del borrador MXFP8 y cabeza NVFP4.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (sm_121, Blackwell) y 128 GiB de memoria unificada; el modelo esta pensado para esta plataforma.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GiB, etc.) con esta cuantizacion de 2,33 bpw, ya que el consumo residente supera los 50 GiB incluso en TP=2.
- Opciones de despliegue: NVIDIA Hyperflare / Ignition con `flare run` y `ignition export`; los parches se aplican sobre `b12x` y `hyperflare-recipes`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,7-52,2 tok/s con C=1 en TP=1 y 50,16-87,37 tok/s en TP=2; TTFT en caliente de 238,9 ms en TP=2 con prefijo cacheado; arranque en frio de 35,0-40,4 s.
- Interconexion: en TP=2 se emplea CX7 dual-rail RoCEv2 entre los dos nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash Cyber EXL3 + DFlash2 (Hyperflare) | no disponible | no disponible (cache KV de 2,26 M a 20,29 M tokens) | 28,70-52,2 tok/s C=1 en TP=1; 50,16-87,37 tok/s en TP=2 | mitnc-1.0 | Receta y parches en Hugging Face y GitHub |
| TensorFold TP=1 DFlash2 | no disponible | no disponible (1,64 M tokens de cache) | 38,19 tok/s C=1; 60,97 tok/s C=4 | no disponible | Motor alternativo comparado por el autor |
| Flare TP=1 sin MTP | no disponible | no disponible (3,07 M tokens de cache) | 18,06 tok/s C=1; 44,80 tok/s C=4 | no disponible | Variante sin decodificacion especulativa |
| zai-org/GLM-5.3-Flash (modelo base) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no incluye pesos: hay que exportarlos localmente desde Mia-AiLab/GLM-5.3-Flash-DERISKED-Cyber-EXL3-2.33bpw y incoai/GLM-5.3-Flash-DFlash2 con `ignition export`.
- La cuantizacion a 2,33 bpw con split 2/3 bits puede degradar la calidad frente al modelo BF16; no se han publicado evaluaciones de calidad (perplejidad, MMLU u otras) en la informacion disponible.
- La licencia mitnc-1.0 (MIT + NO CLAUDE) impone restricciones adicionales sobre el uso con productos de Anthropic; conviene revisar el archivo LICENSE antes de un uso comercial.
- El modelo solo cubre ingles y chino; no se documenta soporte para castellano.
- El despliegue esta atado a hardware GB10/sm_121 y al motor Hyperflare/Ignition; no hay soporte documentado para otras GPUs ni para motores estandar como vLLM o llama.cpp.
- Las cifras de rendimiento provienen de mediciones del propio autor con `max_tokens=256` y C=4; no hay verificacion independiente.
- El modelo conserva el modo thinking por defecto, lo que incrementa el numero de tokens generados y puede afectar a la latencia percibida en comparacion con salidas directas.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion especifica sobre sesgos ni sobre tasas de alucinacion de esta variante.
- La fecha de creacion del repositorio (2026-12-25) y el hecho de que tenga 0 descargas y 0 likes indican que es una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zsample1/GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10
- Repositorio GitHub con parches y benchmarks: https://github.com/ZackSample/hyperflare-dgx-spark/tree/main/glm53-exl3-dflash2
- Pesos cuantizados EXL3: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-DERISKED-Cyber-EXL3-2.33bpw
- Modelo BF16 derisked: https://huggingface.co/Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Borrador especulativo DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
