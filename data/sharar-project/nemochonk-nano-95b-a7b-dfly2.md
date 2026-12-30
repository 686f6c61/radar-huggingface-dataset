# sharar-project/NemoChonk-Nano-95B-A7B-DFly2

## Resumen

NemoChonk-Nano-95B-A7B-DFly2 es un modelo borrador (*draft model*) de 4 capas para decodificacion especulativa (speculative decoding) de tipo DFly2, entrenado especificamente para el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario `sharar-project` en Hugging Face con fecha de creacion del 27 de diciembre de 2026. No es un modelo de proposito general: su unica funcion es proponer secuencias de tokens candidatas que el modelo objetivo verifica, acelerando la generacion autoregresiva en despliegues con vLLM.

La relevancia de este checkpoint radica en que aplica la arquitectura DFly2 (arXiv:2611.34776), que reutiliza la esparsidad de atencion del modelo objetivo para mantener la aceleracion incluso en contextos largos, algo que los metodos MTP tradicionales degradan. Segun la model card, el modelo objetivo tiene 95B parametros totales con 7B activos (MoE), mientras que este borrador tiene aproximadamente 1,32B parametros y ocupa 2,5 GB en safetensors en precision bfloat16, por lo que el coste de memoria adicional de desplegarlo es minimo.

El checkpoint publicado corresponde al paso final `iter_0002953` (2952 de 2952, 3 epocas completas), con `loss = 2.1928`, `acc = 0.5126` y longitud media aceptada `sim_acc_len = 1.5445` en evaluacion held-out. Los benchmarks declarados por el autor reportan una aceleracion de hasta 2,08x en contextos cortos y 1,86x en contextos largos frente a la inferencia sin decodificacion especulativa. El modelo es reciente (dos dias de vida en el momento de redactar), con apenas 164 descargas y 1 like, y sin licencia ni idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFly2: 4 capas borrador con atencion NoPE MQA, reutilizando KV e indices de atencion esparsa del modelo objetivo en las capas [22, 27, 32, 36] |
| Parametros totales | 1.318.106.113 (aprox. 1,32B) |
| Parametros activos | No es MoE el borrador; el modelo objetivo asociado es 95B-A7B (95B totales, 7B activos) |
| Longitud de contexto | Hasta 16.512 tokens durante el entrenamiento; entrena con 512 anclas por conversacion. El modelo objetivo maneja contextos de hasta 256k segun los benchmarks |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (heredan del modelo objetivo, no declarados en el Hub) |
| Licencia | No disponible |
| Formato de pesos | safetensors (2,5 GB), compatible con transformers y vLLM |

Datos adicionales relevantes de la model card: `hidden_size = 3072`, `intermediate_size = 9216`, `vocab_size = 262144`, embeddings no ligados, `mask_token_id = 999`, 16 cabezas de consulta y 1 cabeza KV con `head_dim = 256` y `target_index_topk = 2048`. Componentes DFly2 activos: `mtp_fusion = "slot0"`, `enable_hidden_correction = true`, `enable_confidence_head = true`, `markov_rank = 0`.

## Arquitectura y entrenamiento

El modelo implementa la arquitectura DFly2 descrita en arXiv:2611.34776, que se construye sobre DFlash (arXiv:2602.06036). Se trata de un borrador de 4 capas que no ejecuta su propia atencion sobre un KV cache independiente, sino que reutiliza el KV y los indices de atencion esparsa calculados por el modelo objetivo en las capas 22, 27, 32 y 36 (con `target_layer_ids = [21, 26, 31, 35]`). La atencion es NoPE MQA con 16 cabezas de consulta, 1 de KV, dimension por cabeza de 256 y un top-k de indices objetivo de 2048. Incluye correccion de estados ocultos, una cabeza de confianza y fusion MTP en `slot0`, lo que permite emitir varias propuestas por paso.

El entrenamiento se realizo con la herramienta AngelSpec (arXiv:2607.25852) usando las perdidas oficiales de DFly2 y el optimizador Muon, durante 3 epocas y 2952 pasos, con contexto de hasta 16.512 tokens, `dflash_packing = false` y 512 anclas por conversacion. No se ha hecho RLHF ni DPO: el borrador se entrena de forma supervisada frente a las trayectorias del modelo objetivo. No se indica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion especulativa de tokens para el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview`: propone hasta 7 tokens por paso (`num_speculative_tokens: 7`, configuracion `K×K-64`, `N=7`).
- Verificacion en bloque con fusion MTP en `slot0` y cabeza de confianza para filtrar propuestas.
- Mantiene la aceleracion en contextos largos (hasta 256k en los benchmarks declarados) gracias a compartir la esparsidad de atencion del modelo objetivo.
- Integracion directa con vLLM mediante `speculative-config` con `"method":"dfly"` y soporte del PR #1 del fork `sharar-project/vllm`.
- Compatible con transformers como checkpoint standalone (aunque su uso previsto es como borrador).
- No tiene capacidades propias de razonamiento, codigo, matematicas, vision, tool calling ni agentes: eso corresponde al modelo objetivo; los benchmarks reportados miden el rendimiento extremo a extremo (objetivo + borrador) sobre tareas de codigo, matematicas y conversacion.

## Casos de uso

- Aceleracion de inferencia en produccion del modelo objetivo: desplegar `NemoChonk-Nano-95B-A7B-Preview` con este borrador en vLLM reduce la latencia por token y multiplica el throughput (hasta 2,08x en contextos cortos y 1,86x en largos segun los datos del autor), con solo 2,5 GB adicionales de memoria.
- Asistentes de codigo con ventanas largas: en tareas de generacion de codigo con contexto de miles de tokens (repos completos, historial de conversacion), DFly2 mantiene la aceleracion donde el metodo MTP stock la pierde, porque reutiliza los indices esparsos del objetivo.
- Atencion al cliente multi-turno: los benchmarks de MT-Bench muestran 327,8 tok/s frente a 206,0 del baseline (1,59x en esa tarea), relevante para colas de atencion con muchas conversaciones concurrentes.
- Razonamiento matematico interactivo (GSM8K, MATH500): la mejora de throughput (514,6 y 480,4 tok/s frente a ~200 del baseline) reduce los tiempos de respuesta en sesiones de resolucion de problemas con cadenas largas.
- Agentes en contextos largos (`AgentLongBench`): el rendimiento medio declarado de 386,9 tok/s frente a 208,1 del baseline (1,86x) hace viable ejecutar agentes de multiples pasos con ventanas de 32k a 256k sin que la decodificacion especulativa se degrade.
- Evaluacion de baja latencia en research: los investigadores pueden experimentar con parametros de especulacion (`num_speculative_tokens`, configuraciones `K×K-64`) para estudiar el compromiso entre velocidad y tasa de aceptacion sin reentrenar el objetivo.
- Comparativa interna de metodos de especulacion: el checkpoint permite reproducir las comparativas DFly2 frente a MTP-3 y MTP-5 en vLLM con las mismas condiciones del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint `iter_0002953` en vLLM con TP=2 H100, batch size 1 y `temp = 0.0`.

Contextos cortos (5 datasets, 32 muestras cada uno, `reasoning_effort = low`):

| Metodo | GSM8K | MATH500 | MBPP | HumanEval | MT-Bench | Media tok/s | Speedup | Mean tau |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 196,5 | 207,8 | 207,5 | 210,8 | 207,5 | 206,0 | 1,00x | — |
| Stock MTP-5 | 322,6 | 345,1 | 335,7 | 302,0 | 271,9 | 315,5 | 1,53x | 2,97 |
| Stock MTP-3 | 333,1 | 359,7 | 344,1 | 330,6 | 299,5 | 333,4 | 1,62x | 2,67 |
| DFly2 (KxK-64, N=7) | 514,6 | 480,4 | 444,1 | 369,2 | 327,8 | 427,2 | 2,08x | 3,59 |

Contexto largo (`AgentLongBench`, decodificacion pura, tok/s):

| Metodo | 32k | 64k | 128k | 256k | Media tok/s | Speedup | Mean tau |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 206,2 | 210,0 | 208,2 | — | 208,1 | 1,00x | — |
| Stock MTP-5 | 298,9 | 311,3 | 315,2 | 308,3 | 308,4 | 1,48x | 2,83 |
| Stock MTP-3 | 339,5 | 337,6 | 357,1 | 347,2 | 345,4 | 1,66x | 2,64 |
| DFly2 (KxK-64, N=7) | 384,8 | 385,9 | 403,5 | 373,3 | 386,9 | 1,86x | 3,10 |

Eval held-out del borrador (paso final): `loss = 2.1928`, `acc = 0.5126`, `sim_acc_len = 1.5445`. No se han publicado benchmark de calidad del modelo objetivo en la informacion disponible (los anteriores miden velocidad, no precision de las respuestas).

## Requisitos de hardware

- VRAM para el borrador: ~2,5 GB en bfloat16, mas el estado del motor vLLM para pesos y buffers de especulacion. El coste dominante lo marca el modelo objetivo de 95B-A7B.
- Para el modelo objetivo, sin cuantizar en bfloat16, el peso de los 95B parametros requiere del orden de 190 GB de memoria, lo que exige al menos 2 GPU de 80 GB (los datos del autor se obtuvieron con TP=2 sobre H100) o un grupo mayor de GPU de 48-80 GB. No hay datos de cuantizacion publicados para estimar requisitos reducidos.
- GPU recomendadas: H100 de 80 GB en configuracion TP=2 (la usada en los benchmarks); A100 de 80 GB como alternativa habitual en produccion. No es viable en GPU de consumo (RTX 4090 de 24 GB) para el modelo objetivo completo.
- Despliegue: vLLM con el fork `sharar-project/vllm` (rama `nemochonk-dfly2`, PR #1) y la siguiente configuracion: `vllm serve <path-to-NemoChonk-Nano-95B-A7B-Preview> --tokenizer-mode mistral --config-format mistral --load-format mistral --tensor-parallel-size 2 --speculative-config '{"method":"dfly","model":"sharar-project/NemoChonk-Nano-95B-A7B-DFly2","num_speculative_tokens":7}'`. No se mencionan soportes para llama.cpp, Ollama, TGI ni transformers con aceleracion especulativa.
- Throughput y latencia estimados: 427,2 tok/s en medios de contextos cortos y 386,9 tok/s en `AgentLongBench` (batch size 1, temp 0,0, TP=2 H100). La latencia por token es el inverso de esos valores; no se offern cifras de TTFT ni de concurrencia multi-request.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Nano-95B-A7B-DFly2 | Stock MTP-5 | Stock MTP-3 |
|---|---|---|---|
| Tipo | Borrador DFly2 de 4 capas | Multi-token prediction stock (5 tokens) | Multi-token prediction stock (3 tokens) |
| Parametros | ~1,32B | No disponible | No disponible |
| Contexto de entrenamiento | 16.512 tokens | No disponible | No disponible |
| Speedup medios, contexto corto | 2,08x | 1,53x | 1,62x |
| Speedup medios, contexto largo | 1,86x | 1,48x | 1,66x |
| Mean tau (contexto corto) | 3,59 | 2,97 | 2,67 |
| Licencia | No disponible | No disponible | No disponible |

No hay disponibles otros borradores comparables de terceros en la informacion proporcionada. La comparativa con MTP-3 y MTP-5 proviene exclusivamente de los benchmarks del autor.

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo generativo autonomo: sin el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview` y el fork de vLLM de `sharar-project` no produce salidas utiles. La dependencia del PR #1 de vLLM no integrado en la version oficial supone un riesgo de mantenimiento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin aclaracion del autor.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de comportamiento en castellano.
- La evaluacion del autor usa 32 muestras por dataset y `temp = 0.0`, condiciones optimistas: las tasas de aceptacion y speedups en produccion con temperatura alta y cargas concurrentes seran previsiblemente inferiores.
- No se puede verificar si la calidad de las respuestas finales se mantiene identica a la del modelo objetivo (la decodificacion especulativa es exacta por construccion, pero no se han publicado verificaciones independientes).
- Al ser un checkpoint muy reciente y con pocas descargas y likes, no hay evidencia comunitaria de estabilidad, ni issues conocidos ni casos de exito en produccion.
- El modelo objetivo entrena con una ventana de 16.512 tokens para el borrador; aunque los benchmarks reportan aceleracion hasta 256k, no se especifica como se gestionan contextos superiores a la ventana de entrenamiento del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/sharar-project/NemoChonk-Nano-95B-A7B-DFly2
- Fork vLLM (PR #1, rama `nemochonk-dfly2`): https://github.com/sharar-project/vllm/pull/1
- Repositorio AngelSpec (PR #1, rama `nemochonk-dfly2`): https://github.com/sharar-project/AngelSpec/pull/1
- Paper DFly2 (arXiv:2611.34776): https://arxiv.org/abs/2611.34776
- Paper AngelSpec (arXiv:2607.25852): https://arxiv.org/abs/2607.25852
- Paper DFlash (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
