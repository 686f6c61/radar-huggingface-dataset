# shisuiki/Qwen3.8-27B-DFly2

## Resumen

Qwen3.8-27B-DFly2 es un drafter de decodificacion especulativa publicado por el usuario shisuiki para el modelo objetivo Qwen/Qwen3.8-27B. No es un modelo de lenguaje autonomo: es un cabezal auxiliar de 1.416 millones de parametros que propone tokens candidatos que el modelo grande verifica, acelerando la generacion sin alterar la distribucion de salida del modelo base. Su rasgo distintivo es que opera con 0 bytes de cache KV propio ("Zero-KV"): lee las claves y valores post-RoPE del modelo objetivo en las capas 47, 55 y 63, de modo que no necesita mantener estado autoregresivo propio.

El artefacto principal es un piloto on-policy (step 956) en BF16 con 54 tensores, compuesto por un bloque paralelo de 3 capas (block_size=6, gamma=5) mas un corrector secuencial AttentiveCorrection. Se distribuye tambien una variante cuantizada NVFP4-FP8 orientada a Volta con TP4. El entrenamiento acumula 2.005B tokens: 1.002B off-policy mas 1.003B hibridos on-policy.

La relevancia practica esta en el ahorro de memoria y en la tasa de aceptacion: al no duplicar cache KV del drafter, el coste de servir decodificacion especulativa sobre Qwen3.8-27B se reduce al minimo, y las metricas reportadas por el autor muestran una aceptacion media de 4.123 tokens por paso a temperatura 0 frente a 3.202 del checkpoint off-policy anterior. El modelo se publica bajo licencia Apache 2.0 y esta pensado para integrarse con el stack honeycomb (packages/q27fuse) sobre vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa: bloque paralelo de 3 capas (block_size=6, gamma=5) + corrector secuencial AttentiveCorrection; lee KV post-RoPE del modelo objetivo (capas 47, 55, 63) |
| Parametros totales | 1.415.892.760 (1.416B), 54 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; evaluado sobre prompts de hasta 19.5K y chat de hasta 22K; el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | BF16 (raiz del repo) y NVFP4-FP8 (MLPs NVFP4 en capas 0..2, linears FP8 por canal, block_gate FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors en raiz y en nvfp4_fp8/) |

## Arquitectura y entrenamiento

El drafter combina dos componentes. El primero es un bloque paralelo de 3 capas que genera propuestas en bloque (block_size=6, con gamma=5), lo que permite verificar varios tokens candidatos por paso del modelo objetivo. El segundo es un corrector secuencial AttentiveCorrection que refina las propuestas. La innovacion central es el esquema Zero-KV: el drafter no mantiene cache KV propia (0 B de draft KV cache) y en su lugar consume las claves y valores post-RoPE ya calculados por Qwen3.8-27B en las capas 47, 55 y 63. Ademas, comparte embed_tokens y lm_head con el modelo objetivo, que no se duplican en los pesos publicados.

El entrenamiento se realizo en dos fases: 1.002B tokens off-policy y 1.003B tokens hibridos on-policy, con lr=5e-4 antes del cooldown, sumando 2.005B tokens. La continuacion on-policy (step 478 a 956) mezclo trayectorias abiertas de Qwen3.8-27B (DaoCloud/Qwen3.8-27B-Drafter-SFT, el subconjunto qwen38_27b/ de nvidia/Open-SWE-Traces y ukisai/Qwen3.8-27B-multi-turn-agent-sft) con 250M tokens de rollouts especificos del profesor BF16 publicados en hedgedhog/Qwen3.8-27B-OnPolicy-Targeted-250M. El objetivo de entrenamiento es la aceptacion bajo verificacion especulativa del modelo objetivo, no la modelizacion del lenguaje de forma autonoma.

## Capacidades

- Aceleracion de decodificacion especulativa sobre Qwen3.8-27B: propone bloques de tokens candidatos que el modelo objetivo verifica.
- Operacion con 0 B de cache KV de drafter, lo que reduce el coste de memoria frente a drafters convencionales.
- Aceptacion medida con gamma=5 y tau maximo de 6.0 sobre el profesor BF16 de Qwen3.8-27B.
- Rendimiento evaluado en regimenes de contexto corto (1.6K-2.0K), medio (6.7K-8.2K) y largo (15.5K-19.5K) en /v1/completions, y en chat de 357 a 22K tokens.
- Variante cuantizada NVFP4-FP8 con fidelidad de logits cos = 0.99965 respecto a BF16, orientada a GPUs Volta con TP4.
- Integracion con el stack honeycomb (packages/q27fuse) sobre vLLM; no soporta generacion autonoma, tool calling, vision ni audio por si mismo.
- No dispone de capacidades multilingues propias: hereda el comportamiento del modelo objetivo, no documentado en la informacion disponible.

## Casos de uso

- Servicio de inferencia de Qwen3.8-27B con latencia reducida: el drafter propone bloques de 6 tokens verificados por el modelo grande, con una aceptacion media de 4.123 tokens por paso a temperatura 0, lo que se traduce en menos pasos secuenciales del modelo de 27B.
- Despliegue en hardware limitado (4x V100-SXM2-16GB): la variante NVFP4-FP8 ocupa aproximadamente 267 MB por GPU con TP4, permitiendo reservar casi toda la VRAM al modelo objetivo y a la cache KV.
- Atencion al cliente con contextos largos: en el bucket de chat long_12_30k la aceptacion sube a 4.128 a temperatura 0, por lo que conversaciones multi-turno de 13K-22K tokens se benefician especialmente del drafter.
- Generacion de codigo y trazas de agentes: el entrenamiento on-policy incluye trazas de Open-SWE y de SFT multi-turno de agentes, por lo que el drafter esta ajustado a ese tipo de distribucion de tokens.
- Ampliacion de capacidad de cache KV servida: combinado con TurboQuant K6V4 permite 1.08M tokens de KV servida (+62.5%) manteniendo 36/36 en RULER a 80K, y con TS-QJL2(K6V4) alcanza 2.28M tokens de KV en GPU (3.41x) con el mismo resultado en RULER.
- Evaluacion e investigacion en decodificacion especulativa: los informes de evaluacion incluidos (eval_q27_onpolicy_step956.json, eval_q27_raw_step956.json, eval_q27_raw_step478.json, eval_pilot_report.json) permiten reproducir la comparativa entre el checkpoint off-policy y el on-policy.
- Experimentacion con drafters sin cache KV: el codigo de referencia (reference_model.py, reference_kernels.py) sirve como base para estudiar esquemas Zero-KV en otros modelos objetivo.

## Benchmarks y rendimiento

Aceptacion media de tokens por paso con el profesor BF16 de Qwen3.8-27B, gamma=5 y tau maximo 6.0. Se comparan el checkpoint off-policy (step 478) y el on-policy (step 956).

| Bucket (raw /v1/completions) | T=0.0 step 478 | T=0.0 step 956 | T=0.6 step 478 | T=0.6 step 956 |
|---|---:|---:|---:|---:|
| Overall | 3.202 | 4.123 (+0.921) | 3.040 | 3.930 (+0.890) |
| raw_long_19k (15.5K-19.5K) | 2.911 | 3.892 (+0.981) | 2.966 | 3.868 (+0.902) |
| raw_mid_8k (6.7K-8.2K) | 3.160 | 4.213 (+1.053) | 3.382 | 4.782 (+1.400) |
| raw_short_2k (1.6K-2.0K) | 3.620 | 4.279 (+0.659) | 2.822 | 3.377 (+0.555) |

| Bucket (chat, eval_prompts.jsonl) | T=0.0 step 478 | T=0.0 step 956 | T=0.6 step 478 | T=0.6 step 956 |
|---|---:|---:|---:|---:|
| Overall | 3.071 | 3.648 (+0.577) | 2.646 | 3.766 (+1.120) |
| long_12_30k (13K-22K) | 2.694 | 4.128 (+1.434) | 2.407 | 3.673 (+1.266) |
| mid_4_12k (6.7K) | 2.909 | 3.765 (+0.856) | 3.095 | 3.500 (+0.405) |
| short_1_4k (357-601) | 3.474 | 3.333 (-0.141) | 2.753 | 3.910 (+1.157) |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden exclusivamente la tasa de aceptacion del drafter.

## Requisitos de hardware

- VRAM del drafter en BF16: aproximadamente 2.83 GB para model.safetensors.
- VRAM del drafter en NVFP4-FP8: aproximadamente 1.07 GB en total, con unos 267 MB por GPU en configuracion TP4.
- La VRAM dominante la marca el modelo objetivo Qwen3.8-27B, no el drafter; el despliegue documentado usa 4x V100-SXM2-16GB (Volta).
- Cabe en GPU de consumo en lo que respecta al drafter; el modelo objetivo de 27B requiere cuantizacion para GPUs de consumo, no documentada en esta ficha.
- Opciones de despliegue: vLLM a traves de honeycomb (packages/q27fuse) con el script serve_q27.sh; se soportan las variables Q27_DFLY2_CKPT, Q27_K6V4 y Q27_TS_QJL2.
- Cache KV servida: 667K tokens con FP8 KV a util=0.85; 1.08M tokens con TurboQuant K6V4 (+62.5%); 2.28M tokens en GPU con TS-QJL2(K6V4) (3.41x).
- Latencia y throughput absolutos: no disponibles; solo se publican tasas de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFly2 (step 956) | 1.416B (drafter) | fijado por el objetivo; evaluado hasta 22K | Zero-KV, bloque paralelo + AttentiveCorrection | Apache 2.0 | Hugging Face, 23 descargas |
| Qwen3.8-27B-DFly2 (step 478, off-policy) | 1.416B (drafter) | idem | mismo esquema, sin fase on-policy | Apache 2.0 | checkpoint previo del mismo autor |
| Drafters EAGLE/Medusa convencionales | no disponible | no disponible | cache KV propia del drafter | no disponible | no disponible |

No se dispone de datos publicados de otros drafters comparables en la informacion proporcionada; la unica comparacion cuantitativa disponible es interna, entre los checkpoints step 478 y step 956.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera respuestas de forma autonoma ni puede usarse sin Qwen3.8-27B como verificador.
- Las cifras publicadas miden aceptacion especulativa, no calidad de salida; no hay benchmarks de MMLU, HumanEval o GSM8K.
- El bucket de chat corto (357-601 tokens) a temperatura 0 empeora ligeramente con el checkpoint on-policy (3.474 a 3.333), por lo que el beneficio no es uniforme en todos los regimenes.
- La variante NVFP4-FP8 esta pensada para Volta con TP4; su uso en otras arquitecturas no esta documentado.
- Riesgo de alucinacion y sesgos: los hereda integramente del modelo objetivo; el drafter no los corrige y la verificacion especulativa preserva la distribucion del modelo grande, no la mejora.
- Idiomas soportados no documentados; no hay evaluacion multilingue en la model card.
- Dependencia del stack honeycomb y de rutas concretas de despliegue; el nombre del comando de descarga de la model card (Qwen3.8-27B-GLA-g4-DFly2) no coincide con el ID del repositorio, lo que puede provocar errores de descarga.
- El drafter comparte embed_tokens y lm_head con el objetivo, por lo que requiere el checkpoint completo de Qwen3.8-27B para funcionar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene sus propias condiciones, que deben verificarse por separado.
- Repositorio con 23 descargas y 0 likes: validacion externa practicamente nula; conviene reproducir las evaluaciones antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shisuiki/Qwen3.8-27B-DFly2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio honeycomb: https://github.com/shisuiki/honeycomb
- Dataset on-policy: https://huggingface.co/datasets/hedgedhog/Qwen3.8-27B-OnPolicy-Targeted-250M
- Dataset de SFT de drafter: DaoCloud/Qwen3.8-27B-Drafter-SFT (referenciado en la model card)
- Dataset de trazas de agentes: nvidia/Open-SWE-Traces, subconjunto qwen38_27b/ (referenciado en la model card)
- Dataset multi-turno de agentes: ukisai/Qwen3.8-27B-multi-turn-agent-sft (referenciado en la model card)
