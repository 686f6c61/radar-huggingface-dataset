# sharar-project/NemoChonk-Nano-95B-A7B-DFly2

## Resumen

NemoChonk-Nano-95B-A7B-DFly2 es un modelo borrador (draft model) de decodificación especulativa de 4 capas, entrenado por sharar-project para acelerar la inferencia de `NemoChonk-Nano-95B-A7B-Preview`. No es un modelo de generación autónomo: se usa junto al modelo objetivo para proponer tokens que este verifica en paralelo, reduciendo la latencia de decodificación.

Implementa la arquitectura DFly2, que reutiliza la atención dispersa (sparse attention) y los índices KV del modelo objetivo en las capas `[22, 27, 32, 36]`. Con 1.318.106.113 parámetros en pesos completos (2,6 GB en safetensors, bfloat16) y un contexto de entrenamiento de hasta 16.512 tokens, está diseñado específicamente para decodificación especulativa en contextos largos, donde los borradores convencionales pierden efectividad.

Su relevancia radica en que, según las mediciones del autor en vLLM, alcanza una aceleración de 2,01× en contextos cortos y 1,79× en AgentLongBench (hasta 256k), superando a los métodos MTP de referencia. El checkpoint publicado corresponde al paso 1.801 de un entrenamiento de 3 épocas aún en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFly2 (draft model de 4 capas, NoPE MQA, reutiliza KV/índices dispersos del modelo objetivo) |
| Parametros totales | 1.318.106.113 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16, 2,5 GB) |

## Arquitectura y entrenamiento

El modelo consta de 4 capas DFly2 que reutilizan la atención dispersa y los índices KV del modelo objetivo en las capas `[22, 27, 32, 36]` (`target_layer_ids = [21, 26, 31, 35]`). La atención es NoPE MQA con 16 cabezas de consulta, 1 cabeza KV y `head_dim = 256`, con `target_index_topk = 2048`. Las dimensiones son `hidden_size = 3072`, `intermediate_size = 9216` y `vocab_size = 262144` con embeddings no atados y `mask_token_id = 999`. Incluye los componentes DFly2 `mtp_fusion = "slot0"`, `enable_hidden_correction = true`, `enable_confidence_head = true` y `markov_rank = 0`.

El entrenamiento se realizó con AngelSpec usando las pérdidas oficiales de DFly2 y el optimizador Muon, con contexto de hasta 16.512 tokens, `dflash_packing = false` y 512 anclas por conversación. El checkpoint publicado es `iter_0001801` (paso 1.801 de 2.952, época 2 de 3), con evaluación en held-out de `loss = 2.3056`, `acc = 0.4942` y `sim_acc_len = 1.47`.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre `NemoChonk-Nano-95B-A7B-Preview`.
- Reutilización de la atención dispersa del modelo objetivo para mantener eficacia en contextos largos (hasta 256k en las pruebas de AgentLongBench).
- Cabeza de confianza (`enable_confidence_head`) y corrección oculta (`enable_hidden_correction`) para mejorar la aceptación de borradores.
- Fusión MTP mediante `slot0`.
- No es un modelo de chat ni de generación de texto independiente: no dispone de tool calling, capacidades multimodales ni soporte multilingüe documentado.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: el modelo se configura como borrador de `NemoChonk-Nano-95B-A7B-Preview` para elevar el throughput de generación de 206,0 a 412,5 tok/s en contextos cortos (2,01×).
- Servicio de agentes con contextos largos: en AgentLongBench mantiene 371,8 tok/s de media entre 32k y 256k, lo que resulta adecuado para pipelines de agentes con historiales extensos.
- Evaluación de razonamiento y código: los benchmarks del autor cubren GSM8K, MATH500, MBPP, HumanEval y MT-Bench con `temp = 0.0`, útil para validar la ganancia de velocidad sin degradar la salida.
- Despliegue con tensor parallelism: las mediciones se realizaron con TP=2 en H100, un escenario típico de servidores de inferencia con dos aceleradores.
- Investigación en decodificación especulativa: sirve como referencia reproducible de la arquitectura DFly2 y del pipeline AngelSpec para experimentos con atención dispersa compartida.
- Pruebas de latencia en entornos de desarrollo: al ocupar 2,6 GB en bfloat16, puede cargarse junto al modelo objetivo para medir ganancias de velocidad antes de escalar a producción.

## Benchmarks y rendimiento

Medidos en `iter_0001701`, TP=2 H100, bs=1, vLLM.

### Contexto corto (5 datasets, 32 muestras cada uno, `temp = 0.0`)

| Metodo | GSM8K | MATH500 | MBPP | HumanEval | MT-Bench | Avg (tok/s) | Speedup | Mean τ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 196.5 | 207.8 | 207.5 | 210.8 | 207.5 | 206.0 | 1.00× | — |
| Stock MTP-5 | 322.6 | 345.1 | 335.7 | 302.0 | 271.9 | 315.5 | 1.53× | 2.97 |
| Stock MTP-3 | 333.1 | 359.7 | 344.1 | 330.6 | 299.5 | 333.4 | 1.62× | 2.67 |
| DFly2 (K×K-64, N=7, Adaptive + Varlen GDP) | 486.5 | 451.3 | 428.5 | 363.1 | 333.3 | 412.5 | 2.01× | 3.34 |

### Contexto largo: AgentLongBench (pure decode, tok/s)

| Metodo | 32k | 64k | 128k | 256k | Avg (tok/s) | Speedup | Mean τ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 206.2 | 210.0 | 208.2 | — | 208.1 | 1.00× | — |
| Stock MTP-5 | 298.9 | 311.3 | 315.2 | 308.3 | 308.4 | 1.48× | 2.84 |
| Stock MTP-3 | 339.5 | 337.6 | 357.1 | 347.2 | 345.4 | 1.66× | 2.64 |
| DFly2 (K×K-64, N=7) | 370.2 | 343.5 | 401.1 | 372.3 | 371.8 | 1.79× | 2.96 |

## Requisitos de hardware

- VRAM del borrador: 2,5-2,6 GB en bfloat16; no se documentan versiones cuantizadas.
- GPU recomendadas: las mediciones oficiales se hicieron con TP=2 sobre H100. No hay datos publicados para A100, RTX 4090 u otras GPU.
- Consumer GPU: por tamaño de pesos (2,6 GB) cabe en GPU de consumo, pero el requisito real lo marca el modelo objetivo de 95B, que no cabe en una sola GPU de consumo.
- Despliegue: vLLM (único backend documentado y usado en las mediciones).
- Latencia y throughput: 412,5 tok/s de media en contexto corto y 371,8 tok/s en AgentLongBench con TP=2 H100, bs=1.

## Comparativa con modelos similares

| Metodo | Tipo | Speedup (corto) | Speedup (largo) | Mean τ | Licencia |
|---|---|---:|---:|---:|---|
| DFly2 (este modelo) | Draft de 4 capas con atención dispersa compartida | 2,01× | 1,79× | 3,34 / 2,96 | no disponible |
| Stock MTP-5 | Draft MTP estándar | 1,53× | 1,48× | 2,97 / 2,84 | no disponible |
| Stock MTP-3 | Draft MTP estándar | 1,62× | 1,66× | 2,67 / 2,64 | no disponible |
| Baseline | Sin decodificación especulativa | 1,00× | 1,00× | — | — |

## Limitaciones y advertencias

- Modelo borrador, no autónomo: sin `NemoChonk-Nano-95B-A7B-Preview` no produce salidas útiles.
- Licencia no disponible: no puede asumirse uso comercial hasta que el autor la publique.
- Checkpoint intermedio: `iter_0001801` de un entrenamiento de 3 épocas aún en curso; los resultados pueden variar.
- Los benchmarks corresponden a `iter_0001701`, no al checkpoint publicado.
- Idiomas soportados no documentados.
- Evaluación limitada: 32 muestras por dataset, `temp = 0.0`, TP=2 H100 y vLLM; no hay datos para A100, otras GPU ni otros backends.
- No hay información sobre sesgos ni riesgo de alucinación específica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sharar-project/NemoChonk-Nano-95B-A7B-DFly2
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Paper AngelSpec: https://arxiv.org/abs/2607.25852
- Paper DFlash: https://arxiv.org/abs/2602.06036
