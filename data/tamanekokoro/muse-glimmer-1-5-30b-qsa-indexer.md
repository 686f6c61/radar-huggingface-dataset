# tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer

## Resumen

Muse-Glimmer-1.5-30B-QSA-Indexer es un conjunto de pesos destilados para el indexador QSA (Qwen Sparse Attention) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el mantenedor `tamanekokoro` (mismo autor que `Tamanekokko` en GitHub). No es un modelo completo, sino un shard de 55,38 millones de parametros en BF16 que anade proyecciones de indexacion dispersa a las 13 capas `full_attention` del modelo base, permitiendo que el prefill y la decodificacion en contexto largo seleccionen paginas KV dispersas en lugar de atender sobre todos los bloques globales.

El modelo base emplea 52 capas decodificadoras con un patron repetido `[sliding_attention x 3, full_attention x 1]`, lo que situa las capas de atencion global en los indices 3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47 y 51. El indexador destilado anade a cada una de ellas una proyeccion `index_qk_proj` de dimensiones `[640, 6656]`, normalizaciones `q_layernorm` y `k_layernorm` de 128 elementos, y una RMSNorm `ONE_PLUS`. La configuracion del indexador usa 4 cabezas de consulta, 1 cabeza KV, dimension de cabeza 128, ratio de compresion 4, presupuesto de 2048 tokens y RoPE con theta 10.000.000.

Su relevancia radica en que reduce el coste de atencion en contextos largos sin reentrenar el modelo base: la destilacion se hizo contra un profesor congelado en 4 bits NF4, y los pesos resultantes se integran en el runtime nativo de QSA del proyecto `Tamanekokko/shelf` (rama `feat/muse-glimmer`), disenado para GPUs ROCm/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shard de indexador QSA (block-sparse) para transformer decodificador con patron `[sliding_attention x 3, full_attention x 1]` |
| Parametros totales | 55,38 M (solo el indexador; el modelo base tiene 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a `seq_len = 4096`; probado hasta 12K NIAH; comportamiento a 128K-1M no evaluado |
| Tipos de cuantizacion | Pesos del indexador en BF16; el modelo base asociado se distribuye en EXL3-INT8 4bpw |
| Idiomas soportados | No disponible (destilacion con muestras alternas de ingles `fineweb-edu` y japones `wikimedia/wikipedia`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model-qsa-indexer.safetensors`, 105,64 MiB, 39 tensores BF16) |

## Arquitectura y entrenamiento

El indexador QSA se compone de proyecciones `index_qk_proj.weight` de forma `[640, 6656]` en BF16 por cada una de las 13 capas `full_attention`, acompanadas de `q_layernorm.weight` y `k_layernorm.weight` de 128 elementos y una RMSNorm `ONE_PLUS`. La configuracion interna fija `indexer_n_heads = 4`, `indexer_kv_heads = 1`, `indexer_head_dim = 128`, `indexer_compress_ratio = 4` (bloques comprimidos de 4 tokens), `indexer_budget = 2048`, `indexer_rotary_dim = 64` y `indexer_rope_theta = 10000000.0`. Con estos ajustes, el runtime selecciona paginas KV dispersas dentro de un presupuesto de 2048 tokens en lugar de atender sobre todos los bloques globales.

La destilacion se realizo contra el profesor congelado `meta-models/Muse-Glimmer-1.5-30B` cuantizado a 4 bits NF4, aplicando destilacion de probabilidades de atencion sobre las 13 capas `full_attention`. El entrenamiento se ejecuto en una A100 de Google Colab con `seq_len = 4096`, alternando muestras de ingles (`fineweb-edu`) y japones (`wikimedia/wikipedia`), durante 400 pasos con `grad_accum = 4` en 50,1 minutos. Las metricas medidas fueron: divergencia KL de 2,3226 a 0,1841 y `Recall@2048` de 84,42% a 98,74%. El checkpoint integrado listo para ejecutar es `tamanekokoro/Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8` (4bpw EXL3-INT8, sin censura).

## Capacidades

- Indexacion dispersa block-sparse para atencion global en contexto largo, con presupuesto de 2048 tokens y compresion de 4 tokens por bloque.
- Integracion con el runtime nativo QSA de `Tamanekokko/shelf` (rama `feat/muse-glimmer`), orientado a ROCm/HIP.
- Compatible con el modelo base `Muse-Glimmer-1.5-30B`, heredando sus capacidades de generacion de texto y contexto largo.
- Soporte de prefill y decode con seleccion de paginas KV dispersas.
- Paridad de tokens verificada frente a atencion densa en tareas cortas y NIAH (needle-in-a-haystack) de 6K y 12K.
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes, vision o audio de forma independiente.
- Capacidades multilingues del modelo base no documentadas en la informacion disponible.

## Casos de uso

- Evaluacion de atencion dispersa en contexto largo: usar el indexador para comparar la calidad de recuperacion (Recall@2048) frente a atencion densa en tareas NIAH de 6K a 12K tokens, validando la paridad de tokens exactos reportada.
- Despliegue de inferencia en GPUs AMD ROCm: integrar el indexador en una build de `shelf` con soporte QSA para reducir el coste de atencion en GPUs como RX 9060 XT 16 GB con tensor parallelism de 2.
- Servicio de contexto largo con presupuesto de atencion acotado: aplicar el indexador sobre un checkpoint EXL3-4bpw para mantener un presupuesto fijo de 2048 tokens de atencion global y controlar la latencia de decode en entradas de 6K-12K tokens.
- Investigacion en destilacion de indexadores: reproducir el esquema de destilacion de probabilidades de atencion contra un profesor NF4 con 400 pasos y `seq_len = 4096` para estudiar la transferencia de Recall@2048.
- Integracion en pipelines de evaluacion de modelos: incorporar el shard a un directorio EXL3 existente mediante `apply_qsa_indexer.py` y registrar los 39 tensores en `model.safetensors.index.json` para pruebas automatizadas de paridad.
- Desarrollo de runtimes QSA personalizados: usar los pesos como referencia para implementar la seleccion de paginas KV dispersas con `indexer_compress_ratio = 4` y `indexer_budget = 2048` en otros motores de inferencia.

## Benchmarks y rendimiento

Resultados medidos en `Tamanekokko/shelf` (`feat/muse-glimmer`) con `Muse-Glimmer-1.5-30B-Uncensored` EXL3-INT8 (4bpw), 2x RX 9060 XT 16 GB `gfx1200`, TP=2, `--temperature 0`:

| Tarea | Densa (`full_attention`) | QSA (`indexer_budget=2048`) | Paridad / precision |
|---|---|---|---|
| Corta (14 -> 64 tok) | 56,7 ms / 29,31 tok/s | 63,3 ms / 28,89 tok/s | 64/64 tokens exactos |
| 6K NIAH (5.760 tok) | 2.777,5 ms / 25,52 tok/s | 3.522,5 ms / 25,44 tok/s (3.477,3 ms / 25,45 tok/s integrado) | Needle 100%, 64/64 tokens exactos |
| 12K NIAH (11.896 tok) | 6.165,4 ms / 24,29 tok/s | 6.823,4 ms / 25,19 tok/s (+3,7% decode) | Needle 100%, 36/36 tokens exactos (hasta `<\|eom\|>`) |

Nota del autor: optimizar el prefill de ventana deslizante `PAGED_ATTENTION` y el decode split-KV `q_per_kv=16` con salto de paginas QSA en `feat/muse-glimmer` mejoro 6K NIAH de 15.676,1 ms / 6,25 tok/s a 3.522,5 ms / 25,44 tok/s (4,45x en prefill y 4,07x en decode).

Metricas de entrenamiento:

| Metrica | Antes | Despues |
|---|---|---|
| Divergencia KL | 2,3226 | 0,1841 |
| Recall@2048 | 84,42% | 98,74% |

## Requisitos de hardware

- VRAM estimada para el indexador: 105,64 MiB en BF16; el modelo base de 30B en EXL3-INT8 4bpw requiere aproximadamente 15-16 GB, por lo que encaja en GPUs de 16 GB.
- GPU recomendadas: el autor reporta ejecucion en 2x AMD RX 9060 XT 16 GB (`gfx1200`) con TP=2; el entrenamiento se hizo en una A100 de Google Colab.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas con cuantizacion EXL3-INT8 4bpw; el indexador en BF16 es marginal.
- Opciones de despliegue: runtime nativo QSA de `Tamanekokko/shelf` (rama `feat/muse-glimmer`), orientado a ROCm/HIP; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 28,89-29,31 tok/s en tarea corta; 25,19-25,52 tok/s en 6K-12K NIAH; prefill de 6K NIAH en 3,5 s con QSA integrado.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El shard solo es comparable con la atencion densa del mismo modelo base, cuyos datos se incluyen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QSA-Indexer | 55,38 M (indexador) | 4096 entrenamiento; probado a 12K | Recall@2048 98,74% | Apache 2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

## Limitaciones y advertencias

- Destilado a `seq_len = 4096` contra el profesor base; probado hasta 12K NIAH en la variante EXL3-4bpw sin censura, pero el comportamiento a 128K-1M no esta evaluado.
- Requiere una build de Shelf con soporte QSA (rama `feat/muse-glimmer`); no funciona en runtimes que no implementen la seleccion de paginas KV dispersas.
- No es un modelo autonomo: sin el modelo base `Muse-Glimmer-1.5-30B` no genera texto ni ejecuta tareas.
- El checkpoint integrado de referencia es una variante sin censura (`Uncensored`), lo que implica riesgos de contenido no filtrado en produccion.
- La cuantizacion EXL3-INT8 4bpw introduce perdida de precision frente al modelo en BF16; los benchmarks reportados son con esa cuantizacion.
- Sesgos conocidos no documentados en la informacion disponible.
- Riesgo de alucinacion del modelo base no cuantificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint integrado deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- Checkpoint integrado EXL3-INT8: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8
- Runtime Shelf (rama `feat/muse-glimmer`): https://github.com/Tamanekokko/shelf/tree/feat/muse-glimmer
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card)
