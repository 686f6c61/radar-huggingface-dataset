# ziouf/Qwen4-35B-A3B-Loom

## Resumen

Qwen4-35B-A3B-Loom es un port optimizado del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) hibrido que combina Gated DeltaNet (GDN) con atencion QSA, desarrollado originalmente por el equipo Qwen y adaptado por el usuario ziouf para el runtime Loom. El modelo cuenta con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, con un contexto nativo de 1 048 576 tokens. Esta ficha distribuye los programas de ejecucion y la configuracion del port, no los pesos GGUF en si, que se referencian desde el repositorio de origen loom-fun/Qwen4-35B-A3B-GGUF.

La relevancia de este port reside en las optimizaciones aplicadas sobre el motor de inferencia para hardware AMD integrado, concretamente el Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151). Frente al port base sin optimizaciones, el modelo mantiene una tasa de decodificacion estable a lo largo de contextos largos: la caida entre 4k y 128k tokens se reduce del 51 % al 12 %, lo que lo hace practico para cargas de trabajo con ventanas de contexto extensas en equipos de escritorio con memoria unificada.

El modelo esta publicado bajo licencia Apache 2.0, soporta frances e ingles de forma declarada, y se distribuye en cuantizacion GGML Q4_K_M. Su proposito es ofrecer inferencia de un MoE de 35B en hardware de consumo AMD con memoria unificada de 122,7 GB, un escenario que tradicionalmente requeria GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + atencion QSA) |
| Parametros totales | 35 000 millones |
| Parametros activos | ~3 000 millones |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | GGML Q4_K_M (decodificacion mixta q4_k/q6_k en MoE) |
| Idiomas soportados | Frances, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (referenciados, no incluidos en este repositorio); programas y configuracion en formato Loom |

## Arquitectura y entrenamiento

La arquitectura combina capas de Gated DeltaNet (GDN), un mecanismo de estado recurrente con puertas, con atencion QSA (Query-Sparse Attention o similar, segun la nomenclatura del autor). El modelo es de tipo MoE con aproximadamente 3 000 millones de parametros activos sobre 35 000 millones totales. El port aplica decodificacion diferenciada por tipo de tensor dentro del MoE (`gu:q4_k`, `dn:q6_k`, `dn:q4_k`), lo que sugiere que las proyecciones de puerta y las de bajada usan precisiones distintas para equilibrar calidad y velocidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. Las innovaciones tecnicas documentadas corresponden al motor de inferencia, no al entrenamiento: cache compacto del indexador QSA (`QSA_COMPACT_CACHE`, de 512 a 260 bytes por posicion y capa), seleccion QSA compartida por span de verificacion (`QSA_SPAN_SHARE`), decodificacion especulativa con MTP (Multi-Token Prediction) con `PROPOSE_HEAD_ROWS=32768` y `PROPOSE_RESCORE=8`, y un conjunto de 24 palancas de decodificacion. Tambien se aplican optimizaciones de GEMM con padding de 64 (`GEMM_XPAD=64`) y de GDN (`GDN_CHUNK11`, `GDN_FOLD`, entre otras).

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, con ventana nativa de 1 048 576 tokens.
- Razonamiento multi-turno con contexto extenso, respaldado por las pruebas de `context-multi-turn` y `context-128k` del harness lemonade.
- Generacion y explicacion de codigo, con escenarios de benchmark dedicados (`code-short`, `code-explain`, `code-debug`).
- Decodificacion especulativa mediante MTP, con tasas de aceptacion medidas de 0,428 a 4k y 0,527 a 128k.
- Soporte bilingue declarado en frances e ingles.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Analisis de repositorios de codigo completos: con 1M de tokens de contexto, el modelo puede ingerir varios ficheros fuente y documentacion en una sola pasada para tareas de revision o explicacion, manteniendo 65,4 tok/s de decodificacion a 128k segun las mediciones del autor.
- Asistencia de depuracion en produccion: el escenario `code-debug` del harness muestra 97,7 tok/s de decodificacion con entradas de 364 tokens, adecuado para ciclos interactivos de diagnostico de errores.
- Chat multi-turno con historial extenso: la prueba `context-multi-turn` (2 282 tokens de entrada, 75,3 tok/s) indica que el modelo sostiene conversaciones largas sin degradacion severa del throughput.
- Procesamiento de documentacion tecnica en frances e ingles: el soporte bilingue declarado permite resumir y consultar manuales o normativas en ambos idiomas dentro de la misma ventana de contexto.
- Inferencia local en estaciones de trabajo AMD: con 85 GB de memoria recomendada y un consumo medido de 41,8 a 49,2 GB de RAM en los escenarios de benchmark, el modelo cabe en equipos con Ryzen AI Max+ 395 y 128 GB de memoria unificada.
- Servicio de generacion de codigo de baja latencia: con TTFT de 2,0 a 2,3 s en prompts cortos y prefill de 1 035 a 2 436 tok/s en contextos largos, es viable para asistentes de autocompletado o generacion en IDE.
- Procesamiento por lotes de contexto largo: el prefill sostenido de ~2 275 tok/s a 128k permite clasificar o resumir lotes de documentos extensos en hardware de escritorio.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor corresponden al harness `perf.py` y a `lemonade bench`, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks academicos en la informacion disponible.

Rendimiento de decodificacion frente a longitud de contexto (128 tokens generados, hardware AMD Ryzen AI Max+ 395 / Radeon 8060S, 122,7 GB RAM):

| Contexto (tokens reales) | 4 289 | 16 625 | 33 419 | 66 790 | 133 521 |
|---|---|---|---|---|---|
| Decodificacion (tok/s) | 83,9 | 82,9 | 87,6 | 76,6 | 83,5 |
| Aceptacion MTP | 0,428 | no disponible | no disponible | no disponible | 0,527 |

Comparativa con el port base sin optimizaciones QSA (mismo hardware y harness):

| Contexto | 4k | 16k | 32k | 64k | 128k |
|---|---|---|---|---|---|
| Modelo base (tok/s) | 86,3 | 76,1 | 74,1 | 57,2 | 42,3 |
| Qwen4-35B-A3B-Loom (tok/s) | 83,9 | 82,9 | 87,6 | 76,6 | 83,5 |
| Diferencia | -2,8 % | +8,9 % | +18,2 % | +33,9 % | +97,4 % |

Resultados de `lemonade bench` (escenarios coding y long-context, 2 ejecuciones, 1 de calentamiento):

| Escenario | Categoria | Contexto | Entrada | Decode (tok/s) | Prefill (tok/s) | TTFT | RAM |
|---|---|---|---|---|---|---|---|
| code-short | coding | 4k | 48 tok | 84,4 | 23,9 | 2,0 s | 41,8 GB |
| code-explain | coding | 4k | 195 tok | 97,2 | 84,7 | 2,3 s | 42,0 GB |
| code-debug | coding | 4k | 364 tok | 97,7 | 173,7 | 2,1 s | 42,2 GB |
| context-4k | long-context | 4k | 3 222 tok | 69,1 | 1 035,0 | 3,1 s | 45,5 GB |
| context-multi-turn | long-context | 4k | 2 282 tok | 75,3 | 824,9 | 2,8 s | 45,8 GB |
| context-32k | long-context | 32k | 24 802 tok | 69,2 | 2 393,1 | 10,4 s | 46,8 GB |
| context-64k | long-context | 64k | 49 567 tok | 82,3 | 2 436,1 | 20,3 s | 47,9 GB |
| context-128k | long-context | 128k | 99 097 tok | 65,4 | 2 275,1 | 43,6 s | 49,2 GB |

Prefill medido con `perf.py --long`: ~3 100 tok/s a 8k, ~3 067 tok/s a 16k y ~2 960 tok/s a 32k.

## Requisitos de hardware

- Memoria recomendada: 85 GB para contexto de 1M (pool de 1 310 720 posiciones, pesos de 36,2 GB, workspace de 10,7 GB).
- VRAM/RAM estimada en ejecucion: entre 41,8 GB (escenarios de codigo cortos) y 49,2 GB (contexto de 128k) segun las mediciones del autor.
- GPU recomendada segun la documentacion: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con 122,7 GB de memoria unificada. No se documentan pruebas en A100, H100 ni RTX 4090.
- No se dispone de datos sobre ejecucion en GPUs de consumo NVIDIA; el port esta orientado a `amdgpu://` segun el comando de servicio.
- Opciones de despliegue: `loom-serve` con presets (`--preset=chat`), o lemonade-server (version 2026.50.7) con una receta `loom` apuntando al repositorio. Runtime loom/hrx v0.3.0.
- Latencia y throughput: TTFT de 2,0 a 2,3 s en prompts cortos y de 3,1 a 43,6 s en contextos de 4k a 128k; decodificacion de 65,4 a 97,7 tok/s segun escenario.

## Comparativa con modelos similares

No se dispone de datos de benchmarks academicos ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el port base sin optimizaciones QSA del mismo modelo:

| Criterio | Qwen4-35B-A3B-Loom | Port base (sin QSA optimizado) |
|---|---|---|
| Parametros totales / activos | 35B / ~3B | 35B / ~3B |
| Contexto | 1 048 576 tokens | 1 048 576 tokens |
| Decode a 4k | 83,9 tok/s | 86,3 tok/s |
| Decode a 128k | 83,5 tok/s | 42,3 tok/s |
| Caida 4k-128k | -12 % | -51 % |
| Licencia | Apache 2.0 | Apache 2.0 |
| Hardware objetivo | AMD gfx1151 | AMD gfx1151 |

Comparacion con alternativas de otros fabricantes (Llama, Mistral, DeepSeek): no disponible.

## Limitaciones y advertencias

- El repositorio contiene programas y configuracion, no los pesos GGUF; es necesario descargar los pesos desde loom-fun/Qwen4-35B-A3B-GGUF para poder ejecutar el modelo.
- El modelo solo declara soporte de frances e ingles; el rendimiento en castellano no esta verificado y podria degradarse.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad en la informacion disponible.
- Los benchmarks publicados son mediciones de throughput y latencia en un unico hardware (Ryzen AI Max+ 395), no evaluaciones de calidad de tarea; no permiten comparar la calidad del modelo con alternativas.
- El TTFT en prompts cortos incluye el recargado del modelo entre ejecuciones y no es representativo, segun advierte el propio autor; las cifras fiables de prefill son las de contexto largo.
- El modelo esta atado al runtime Loom y a hardware AMD gfx1151; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero los pesos subyacentes dependen de los terminos de Qwen4-35B-A3B y de su repositorio de origen; conviene verificar la licencia del modelo base antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Loom
- Modelo base (pesos GGUF): https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/loom-fun
- lemonade-server: https://lemonade-server.ai
