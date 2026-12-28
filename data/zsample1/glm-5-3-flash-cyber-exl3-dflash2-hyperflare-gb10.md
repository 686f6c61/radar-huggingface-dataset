# zsample1/GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10

## Resumen
GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10 es un *drop* de inferencia y un conjunto de parches publicado por el usuario zsample1 sobre el modelo base GLM-5.3-Flash de zai-org. No es un modelo entrenado desde cero, sino una receta reproducible que integra los pesos cuantizados ExLlamaV3 MCG de 2,33 bits por peso (2/3 bits en los expertos enrutados) de Mia-AiLab con el borrador especulativo DFlash2 de incoai, ejecutada sobre NVIDIA Hyperflare/Ignition en hardware DGX Spark GB10 (sm_121, Blackwell).

El problema que resuelve es practical: hacer que un modelo MoE tipo GLM-5.3-Flash quepa y corra a velocidad razonable en una o dos estaciones DGX Spark con memoria unificada de 128 GiB, manteniendo el modo de razonamiento por defecto del modelo. La receta añade decodificación especulativa paralela por difusión de bloques (drafting), cuantización online MXFP8 en el cuerpo del draft y NVFP4 en su cabeza, así como soporte nativo de kernels `b12x` con codebook MCG K=2 y split de bits en `fc2_trellis_bits`.

Es relevante porque demuestra que es viable servir un MoE grande en un único nodo Blackwell consumer/prosumer con 95,77 GiB residentes y 2,26 millones de tokens de caché KV, o en doble nodo con 50,06 GiB por rank y 20,29 millones de tokens de KV. El repo tiene 0 descargas y 0 likes en el momento de la consulta y su tamaño declarado es de 0,0 GB, ya que los pesos no se suben: se exportan localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con kernels `trellis_t256` W4A16, cuantizacion ExLlamaV3 MCG; borrador especulativo DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan capacidades de KV cacheadas, no ventana nominal) |
| Tipos de cuantizacion | EXL3 MCG 2,33 bpw (routed MoE split 2/3-bit: `w13_bits=2`, `w2_bits=3`); body del draft en MXFP8; cabeza del draft en NVFP4; `--online-mxfp8` |
| Idiomas soportados | en, zh |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, `license: other` con `license_name: mitnc-1.0`) |
| Formato de pesos | Exportados via `ignition export` a partir de ExLlamaV3 MCG + DFlash2 (no se incluyen en el repo); repos base en safetensors/EXL3 |
| Metodo de decodificacion especulativa | DFlash2 (parallel block-diffusion speculative drafting), `--mtp-draft-tokens 7` |
| Hardware objetivo | NVIDIA DGX Spark GB10 (`sm_121`), TP=1 y TP=2 (2x DGX Spark sobre CX7 dual-rail RoCEv2) |
| Runtime | Stock `flare v0.7.11` (NVIDIA Hyperflare/Ignition), cero cambios en el motor Rust |

## Arquitectura y entrenamiento
El modelo base es GLM-5.3-Flash de zai-org, del que esta ficha no dispone de datos de arquitectura internos (número de capas, dimensiones, número de expertos ni composición del dataset). El autor del drop indica que se trata de un MoE y que la cuantización se aplica mediante kernels fusionados `trellis_t256` W4A16 en `b12x`, añadiendo soporte para codebook MCG `K=2` y un split de bits para `fc2_trellis_bits`. Según el README, el parche `b12x_mcg_split.patch` (59 KB, 14 ficheros) logra una similitud coseno de `0,999999` frente a la referencia exacta Hadamard sobre `sm_121`.

El segundo parche, `glm53_exl3_dflash2.patch` (189 KB, 10 ficheros), añade la receta `recipes/glm53/`, soporte de `--online-mxfp8`, la estrategia `--speculative-method dflash2` con `--draft-body-quantization mxfp8 --draft-head-quantization nvfp4`, y taps de contexto mHC a 4 flujos sin kernels extra (coseno `0,999998`). No se menciona el régimen de entrenamiento (RLHF/DPO) del modelo base, ni el número de tokens de entrenamiento, ni la composición del dataset; toda la innovación del drop es de inferencia y cuantización.

## Capacidades
- Generación de texto en inglés y chino.
- Mantiene el modo de razonamiento por defecto del modelo GLM-5.3-Flash (el run de Hyperflare conserva el modo thinking con 256 chunks de razonamiento, mientras que el benchmark de contraste de TensorFold corrió en modo directo sin thinking).
- Decodificación especulativa paralela por difusión de bloques DFlash2, con hasta 7 tokens de draft por paso MTP.
- Soporte de serving compatible con OpenAI (SSE streaming) y concurrencia configurable (`--max-concurrency 8`).
- Ejecución en modo `--language-model-only` (sin torre de visión).
- Coincidencia de caché KV de hasta 2,26 M tokens en TP=1 y 20,29 M tokens en TP=2 (prefijo cacheado con hit 100% y TTFT ~7-9 ms).
- No hay evidencia en la info de soporte de tool calling, function calling, agentes ni visión.

## Casos de uso
- Despliegue de un MoE grande en una única DGX Spark: con `TP=1` los pesos y el draft ocupan 95,77 GiB gestionados y se puede servir texto con 2,26 M tokens de contexto cacheado. Apropiado cuando no hay clúster y se necesita correr GLM-5.3-Flash en un nodo Blackwell de memoria unificada.
- Servicio multi-turno con prompts largos repetidos: el prefijo cacheado alcanza hits del 100% con TTFT de ~7 ms en TP=1 y ~9 ms en TP=2, útil para agentes que reinyectan el mismo system prompt.
- Generación de código asistida: el README reporta 66,0 tok/s de decodificación en C=1 para un benchmark de código Python, con decodificación especulativa activa.
- Escalado a doble nodo por RoCEv2: usar `TP=2` (50,06 GiB por rank y 20,29 M tokens de KV) para servir a mayor concurrencia (hasta ~92 tok/s agregados en C=4).
- Investigación y benchmarking reproductible: los JSON de `bench_head_to_head.py` permiten comparar recetas (Hyperflare vs TensorFold) en la misma carga de trabajo con `seed=1234` y 0 errores.
- Prototipado y evaluación de técnicas de cuantización: los parches `b12x` y `recipes/glm53` sirven como banco de pruebas para MCG K=2 y decodificación especulativa de bloques.
- Aplicaciones bilingües en/zh con modelo pequeño de footprint (2,33 bpw) y sin salida a clúster, por ejemplo asistencia documental interna en chino o inglés.

## Benchmarks y rendimiento
Todos los datos son del README del autor del drop, medidos en DGX Spark GB10 con 128 GiB de memoria unificada, SSE streaming, `seed=1234`, `max_tokens=256`, `C=4`, 0 errores:

| Metrica | Flare TP=1 No-MTP | TensorFold TP=1 DFlash2 (T=0)* | Flare TP=1 DFlash2 Q-Draft (T=0→0.01) | Flare TP=2 DFlash2 Q-Draft (T=0→0.01) |
|---|---:|---:|---:|---:|
| Tiempo de arranque en frío | 51,1 s | 101,1 s | 40,4 s | 35,0 s |
| Memoria GPU por rank | 95,50 GiB | ~110 GiB | 95,77 GiB | 50,06 GiB |
| Capacidad de caché KV | 3,07 M tok | 1,64 M tok | 2,26 M tok | 20,29 M tok |
| Decode medio a C=1 | 18,06 tok/s | 38,19 tok/s* | 28,70 tok/s | 50,16 tok/s |
| Decode en telemetría de prefijo | 18,00 tok/s | 47,45 tok/s | 47,46 tok/s | 75,32 tok/s |
| TTFT cold / warm (prefijo) | 3013,1 / 281,3 ms | 2810,5 / 1345,1 ms | 3036,2 / 410,7 ms | 1975,5 / 238,9 ms |
| Agregado C=4 | 44,80 tok/s | 60,97 tok/s* | 46,46 tok/s | 81,44 tok/s |
| Decode por lane C=4 | 11,59 tok/s | 16,29 tok/s* | 13,29 tok/s | 21,92 tok/s |

*\*TensorFold corrió sin thinking mode (`reasoning_chunks=0`), Flare lo conserva (`reasoning_chunks=256`).* El README también reporta 52,47 tok/s a C=4 y 73,8 tok/s en bursts GPU para TP=1 (T=1,0 warm), y 92,79 tok/s agregados con bursts de 104,2 tok/s en TP=2. No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 95,77 GiB de memoria GPU residente en TP=1 (incluye draft MXFP8 y cabeza NVFP4); 50,06 GiB por rank en TP=2 más 59,0 GiB por rank de caché KV máximo.
- GPU recomendadas: NVIDIA DGX Spark GB10 (memoria unificada 128 GiB, `sm_121`). No hay datos de otros aceleradores.
- ¿Cabe en consumer GPU? No hay evidencia: el modelo en 2,33 bpw excede la VRAM de RTX 4090/5090 típicas y está orientado a GB10. No se reportan pruebas en consumer.
- Opciones de despliegue: NVIDIA Hyperflare/Ignition (`flare v0.7.11`) mediante `ignition export`; no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT en warm con hit de caché ~7,2-9,1 ms; arranque en frío 40,4 s (TP=1) y 35,0 s (TP=2).

## Comparativa con modelos similares

| Modelo / receta | Memoria residente | Caché KV | Decode C=1 (prefijo) | Agregado C=4 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Flare TP=1 DFlash2 Q-Draft | 95,77 GiB | 2,26 M tok | 47,46 tok/s | 46,46 tok/s (52,47 warm) | MITNC-1.0 | Patches en GitHub del autor |
| TensorFold TP=1 DFlash2 (T=0) | ~110 GiB | 1,64 M tok | 47,45 tok/s | 60,97 tok/s | no disponible | no disponible |
| Flare TP=1 No-MTP | 95,50 GiB | 3,07 M tok | 18,00 tok/s | 44,80 tok/s | MITNC-1.0 | Misma receta sin draft |
| Flare TP=2 DFlash2 Q-Draft | 50,06 GiB/rank | 20,29 M tok | 75,32 tok/s | 81,44 tok/s (92,79 warm) | MITNC-1.0 | Requiere 2x DGX Spark |

No se dispone de comparativas de calidad con otros LLM (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias
- Es un *drop* de inferencia, no un modelo nuevo: el comportamiento semántico y de sesgos es el de GLM-5.3-Flash base, sobre el que no hay datos de evaluación en la info.
- Repo con 0 descargas, 0 likes y tamaño declarado 0,0 GB: los pesos no se incluyen y hay que exportarlos localmente. La reproducibilidad depende de aplicar dos parches (`b12x_mcg_split.patch`, `glm53_exl3_dflash2.patch`) y de tener `flare v0.7.11` y los repos base de Mia-AiLab e incoai.
- Licencia MITNC-1.0: cláusula "NO CLAUDE" que excluye su uso con modelos de Claude/Anthropic; verificar compatibilidad comercial antes de producción.
- Solo inglés y chino; sin capacidades de visión (se ejecuta con `--language-model-only`).
- Cifras de benchmark del propio autor, sin auditoría independiente ni evaluación de calidad.
- La comparativa con TensorFold está sesgada por modo thinking activo en Flare, no directamente comparable en tokens generados.
- Requiere hardware específico GB10/Blackwell; no se ha verificado en GPUs consumer como RTX 4090.
- El tamaño de contexto nominal no está documentado; las cifras de KV son емкость de caché, no ventana efectiva.

## Enlaces
- Hugging Face del drop: https://huggingface.co/zsample1/GLM-5.3-Flash-Cyber-EXL3-DFlash2-Hyperflare-GB10
- Repo GitHub del autor: https://github.com/ZackSample/hyperflare-dgx-spark/tree/main/glm53-exl3-dflash2
- Pesos EXL3 MCG base: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-DERISKED-Cyber-EXL3-2.33bpw
- Borrador DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Modelo BF16 derisked: https://huggingface.co/Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
