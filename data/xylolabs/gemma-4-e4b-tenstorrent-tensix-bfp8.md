# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 E4B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team), publicado en 2026 junto con su informe tecnico. Este repositorio concreto, Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8, no es el modelo original, sino una cuantizacion del mismo realizada por Xylolabs para su ejecucion en NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge. Los pesos se almacenan como tiles Tensix en formato block-floating-point bfloat8_b (BFP8) en las capas de atencion y MLP, mientras que el resto de tensores permanece en bf16.

El modelo base resuelve tareas multimodales de entrada y salida (texto, imagen y, segun el pipeline any-to-any, potencialmente otras modalidades), y esta orientado a razonamiento y generacion. La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para aceleradores no-GPU, con metricas de divergencia respecto a BF16 (KL medio de 0,00186 sobre 8.176 posiciones en ingles y coreano) y cifras de rendimiento en hardware Blackhole. El repositorio ocupa 16,0 GB e incluye tanto la variante BFP8 como la BFP4 empaquetada.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. No obstante, el despliegue requiere el runtime tensix-runner y hardware Tenstorrent, por lo que no es un checkpoint directamente consumible por transformers sin desempaquetar previamente a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (modelo base Gemma 4 E4B); pesos cuantizados a block-floating-point para Tensix |
| Parametros totales | no disponible (el recuento del hub figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atencion y MLP, resto bf16; BFP4 (bfloat4_b) en atencion y MLP, resto bf16 |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para transformers |
| Tamano del repositorio | 16,0 GB |
| Tamano carpeta BFP8 (empaquetada) | 13,720 GB |
| Tamano carpeta BFP4 (empaquetada) | 11,775 GB |
| Modelo base | google/gemma-4-E4B |
| Runtime requerido | tensix-runner e4361257 o posterior |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4, disenado para tareas any-to-any, es decir, con capacidad de recibir y producir distintas modalidades. La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al informe tecnico del modelo base (arXiv:2607.02770), no reproducidos aqui.

La innovacion tecnica de este repositorio es el pipeline de cuantizacion post-entrenamiento (GPTQ) hacia formatos block-floating-point propietarios de Tensix. Las capas de atencion y MLP se almacenan como bfloat8_b o bfloat4_b, mientras que el resto de tensores se mantiene en bf16. Los pesos se empaquetan como bytes de tile TT-NN, con metadatos en `tensix_pack.json` y `quant4.json`. La calidad se mide con divergencia KL frente a BF16 sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia coreana), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. El resultado es 0,00186 para BFP8 y 0,05101 para BFP4, lo que indica que BFP8 preserva la distribucion de salida con mucha mayor fidelidad que BFP4.

## Capacidades

- Generacion de texto y razonamiento multimodal, heredados del modelo base Gemma 4 E4B.
- Procesamiento de imagen en el modelo base; en este repositorio la torre de vision no se ejecuta en el dispositivo Tenstorrent (solo se admiten prompts de texto).
- Salida any-to-any segun el pipeline del modelo base; no verificada en el runtime Tensix.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas del modelo base no se detalla en esta model card.
- Modo thinking: no disponible en la informacion proporcionada.
- Inferencia en NPU Tenstorrent Wormhole y Blackhole con decodificacion trazada (traced decode) y sin MTP (multi-token prediction) en las mediciones publicadas.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar Gemma 4 E4B sobre NPUs Wormhole o Blackhole en lugar de GPU, aprovechando el formato de tiles Tensix y el runtime tensix-runner para reducir el consumo energetico (54,5 W en decodificacion segun la medicion en Blackhole).
- Servicio de chat de texto de baja latencia: con 105,2 ms hasta el primer token para un prompt de 512 tokens y 26,0 tok/s de decodificacion en un chip Blackhole, es adecuado para asistentes conversacionales de texto con cargas moderadas.
- Procesamiento por lotes de texto en ingles y coreano: la validacion KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generacion y resumen en esos idiomas con fidelidad cercana a BF16.
- Investigacion en cuantizacion de bajo bit: la pareja BFP4/BFP8 con metricas KL publicadas sirve para estudiar el compromiso entre tamano (11,775 GB frente a 13,720 GB) y degradacion de calidad en aceleradores no-GPU.
- Integracion en pipelines tt-forge: el modelo puede formar parte de flujos de compilacion e inferencia sobre el stack de Tenstorrent para prototipos de aplicaciones de IA en hardware propio.
- Evaluacion comparativa de hardware: las cifras de prefill (4.865 tok/s en pp512) y decodificacion permiten comparar el rendimiento de Blackhole frente a GPU en cargas de LLM de tamano medio.
- Recuperacion a bf16 para transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 utilizable en entornos estandar, lo que permite reutilizar los pesos cuantizados en herramientas convencionales.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL medio frente a BF16, 8.176 posiciones, ingles y coreano):

| Variante | KL medio | Limite de referencia (1,5x Q4_K_M) |
|---|---:|---|
| BFP8 | 0,00186 | dentro del limite |
| BFP4 | 0,05101 | dentro del limite |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 | 4.865 | 105,2 | 26,0 | 25,4 | 54,5 |
| BFP4 | 4.776 | 107,2 | 26,8 | 26,4 | 55,4 |

En el dispositivo, 32 tokens con decodificacion greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 21 y 41 presentan un PCC de al menos 0,99994. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en un chip p300c de una placa TT-QuietBox 2).
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. El tamano empaquetado es de 13,720 GB (BFP8) y 11,775 GB (BFP4).
- GPU: el repositorio no esta pensado para GPU; para uso en GPU seria necesario desempaquetar a bf16 y disponer de memoria suficiente para el checkpoint completo (16,0 GB de repositorio).
- Consumer GPU: no disponible para el formato Tensix; la version bf16 desempaquetada podria caber en GPUs de 24 GB o mas, pero no se documenta soporte.
- Despliegue: tensix-runner e4361257 o posterior sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). Para transformers, desempaquetar con `tensix_bfp.packed` de tensix-bfp-gptq.
- Latencia y throughput: primer token de 105,2 ms (BFP8) y 107,2 ms (BFP4) con prompt de 512 tokens; decodificacion de 26,0 y 26,8 tok/s respectivamente; prefill de 4.865 y 4.776 tok/s.
- Consumo: 54,5 W (BFP8) y 55,4 W (BFP4) durante la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | Tiles Tensix BFP8, NPU Tenstorrent | Apache 2.0 |
| google/gemma-4-E4B (base) | no disponible | no disponible | safetensors/bf16, GPU y TPU | Apache 2.0 |
| Variante BFP4 del mismo repositorio | no disponible | no disponible | Tiles Tensix BFP4, NPU Tenstorrent | Apache 2.0 |

No se dispone de datos publicados de modelos comparables de otros fabricantes en la informacion proporcionada; la comparacion se limita al modelo base y a la variante BFP4 del mismo autor.

## Limitaciones y advertencias

- Solo se admiten prompts de texto en el dispositivo: la torre de vision del modelo base no se ejecuta en Tenstorrent.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05101, unas 27 veces mayor que BFP8; para tareas sensibles a la fidelidad conviene usar BFP8.
- El formato de pesos es propietario (tiles Tensix); no es cargable directamente por transformers sin desempaquetar a bf16.
- Dependencia estricta de tensix-runner e4361257 o posterior y de TT-NN 0.83.0; versiones anteriores pueden no cargar los pesos.
- Las mediciones de rendimiento corresponden a un unico chip Blackhole p300c con relojes de fabrica y batch 1; no extrapolables a otras configuraciones.
- Riesgo de alucinacion y sesgos: no documentados en esta model card; heredados del modelo base, cuyo informe tecnico no se reproduce aqui.
- Idiomas: la validacion cubre solo ingles y coreano; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el aviso NOTICE del autor.
- El recuento de parametros del hub figura sin verificar; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
