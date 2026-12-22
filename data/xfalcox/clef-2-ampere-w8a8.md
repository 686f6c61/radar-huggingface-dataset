# xfalcox/clef-2-Ampere-W8A8

## Resumen

`xfalcox/clef-2-Ampere-W8A8` es una cuantización W8A8 INT8 (GPTQ con `quant_method: "humming"`) del modelo base `Cloudflare/clef-2`, publicada por el usuario xfalcox. El objetivo es reducir el consumo de VRAM y aumentar el throughput del modelo original en una única GPU NVIDIA A100 80GB (arquitectura Ampere, SM80), aprovechando los Tensor Cores INT8 de esa GPU (624 TOPS) sin necesidad de plugins personalizados en vLLM.

El modelo base pertenece a la familia `qwen4_moe` (arquitectura MoE) y está orientado a decisiones estructuradas ("structured decisions") mediante el endpoint `/v1/systemone`, con capacidades de visión y un modo de pooling sobre prefill en lugar de decodificación autorregresiva. El checkpoint cuantizado pesa aproximadamente 78,7 GB en el repositorio del Hub, con 30.845.998.995 parámetros reportados en los metadatos.

Es relevante porque demuestra que una cuantización W8A8 bien calibrada puede ser simultáneamente más rápida (hasta 1,92x en throughput pico) y de fidelidad equivalente al BF16 en este tipo de modelos de pooling, reduciendo la VRAM de la GPU de 66,47 GiB a 35,36 GiB y multiplicando por 7 la concurrencia con contexto de 16k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia qwen4_moe), con trunk de atención y GDN, encoder de visión y tabla de embeddings PLE N-Gram; modelo de pooling sobre prefill |
| Parametros totales | 30.845.998.995 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración recomendada en el ejemplo de despliegue) |
| Tipos de cuantizacion | W8A8 INT8 GPTQ channel-wise (pesos INT8, activaciones INT8 dinámicas por token); componentes sensibles en BF16; tabla PLE en BF16 en RAM de CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 78,7 GB) |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-2` es un transformer MoE con 40 capas y 256 expertos enrutados, además de un trunk lineal de 80 capas que combina GDN (`in_proj_qkvz`, `out_proj`) y QSA (`qkv_proj`, `o_proj`). Incluye un encoder de visión, una tabla de embeddings PLE N-Gram distribuida en 128 shards (38,15 GiB en BF16) y una cabeza `JointSchemaHead` para decisiones estructuradas. El checkpoint cuantizado elimina la cabeza MTP (Multi-Token Prediction, 1,60 GiB), ya que el modelo es de pooling y no ejecuta predicción multi-token.

La cuantización emplea Block-Cholesky GPTQ con pesos INT8 channel-wise (`weight_scale_group_size=0`) y activaciones INT8 dinámicas por token (`input_quant_mode="dynamic_token"`). Se mantienen intactos en BF16 los componentes sensibles: `JointSchemaHead`, encoder de visión, `lm_head`, `embed_tokens`, HyperConnections, router MoE (`mlp.gate`), `shared_expert`, `in_proj_ba` de GDN, `indexer` de QSA y las capas de proyección/conv de PLE. La calibración se realizó con acumulación de Hessian sobre 40 capas y 300 registros disjuntos de `/v1/systemone` (158.662 tokens reales, unas 4.958 tokens por experto), incluyendo imágenes, M-RoPE y búsquedas PLE en CPU.

## Capacidades

- Decisiones estructuradas tipadas (`noul`, `choice`, `score`) mediante el endpoint `/v1/systemone`.
- Comprensión de imágenes: el checkpoint conserva el encoder de visión en BF16 y se ha evaluado con ChartQA y AI2D.
- Razonamiento de opción múltiple y preguntas de conocimiento (evaluado en MMLU-Pro con 10 opciones).
- Verificación de afirmaciones y detección de alucinaciones (evaluado en HoVer y HaluEval).
- Preguntas de respuesta binaria (BoolQ).
- Flujos de decisión multi-pregunta de extremo a extremo con contextos de hasta 14,9k tokens.
- Recuperación léxica mediante la tabla PLE N-Gram, mantenida en BF16 sin pérdida.
- No se documentan en la información disponible capacidades de tool calling, agentes o generación de texto libre autorregresiva; el modelo es de pooling sobre prefill.

## Casos de uso

- Clasificación y enrutamiento de decisiones estructuradas: el modelo emite salidas tipadas (`choice`, `score`, `noul`) sobre el esquema `JointSchemaHead`, adecuado para pipelines que necesitan decisiones discretas y verificables en lugar de texto libre.
- Análisis de documentos con imágenes: gracias al encoder de visión en BF16 y a la latencia p50 de 93,5 ms por imagen en A100, puede procesar gráficos y diagramas (ChartQA, AI2D) en flujos de extracción de datos.
- Verificación de afirmaciones en producción: su rendimiento en HoVer (76,00%) y HaluEval (83,33%) lo hace apto para comprobar consistencia factual de respuestas generadas por otros modelos.
- Evaluación de opción múltiple a gran escala: con 27.119 tok/s de throughput pico a concurrencia 64, es viable ejecutar baterías de evaluación o filtrado masivo de candidatos sobre MMLU-Pro.
- Flujos de decisión multi-pregunta: soporta hasta 80 flujos encadenados con contextos de 14,9k tokens y una coincidencia exacta del 88,75% frente a BF16, útil para árboles de decisión automatizados.
- Servicio de baja latencia en una sola A100 80GB: la reducción de VRAM a 35,36 GiB libera 35 GiB para caché KV (1,23M tokens), permitiendo atender 75,1 solicitudes concurrentes de 16k tokens en un único acelerador.
- Despliegue con vLLM estándar: al usar `quant_method: "humming"` nativo, se integra sin parches en vLLM >= 0.36.0rc1, lo que simplifica la operación en clústeres existentes.

## Benchmarks y rendimiento

Evaluación sobre 940 solicitudes disjuntas de `/v1/systemone` (1.200 preguntas tipadas) en una única A100 80GB, comparando BF16 oficial, W8A8 y W4A8-H128:

| Metrica | BF16 oficial | Ampere W8A8 | Ampere W4A8-H128 |
|---|---:|---:|---:|
| VRAM del modelo | 66,47 GiB | 35,36 GiB | 20,77 GiB |
| Cache KV disponible | 5,80 GiB (176k tok) | 35,00 GiB (1,23M tok) | 49,59 GiB (1,76M tok) |
| Concurrencia maxima 16k | 10,8x | 75,1x | 107,5x |
| Throughput C=1 | 8.484 tok/s | 15.532 tok/s | 15.119 tok/s |
| Throughput pico C=64 | 14.149 tok/s | 27.119 tok/s | 24.001 tok/s |
| Latencia p50 imagen | 187,8 ms | 93,5 ms | 90,3 ms |
| Latencia p50 512 tok | 63,7 ms | 51,0 ms | 46,2 ms |
| Latencia p50 14,9k tok | 1.151,7 ms | 694,1 ms | 771,1 ms |

| Benchmark | BF16 oficial | Ampere W8A8 | Ampere W4A8-H128 |
|---|---:|---:|---:|
| When2Call MCQ (150) | 96,00% | 96,00% | 96,00% |
| MMLU-Pro 10-opt (150) | 91,33% | 90,67% | 90,67% |
| HoVer Claims (150) | 75,33% | 76,00% | 76,67% |
| HaluEval QA (150) | 83,33% | 83,33% | 84,00% |
| BoolQ (100) | 90,00% | 91,00% | 92,00% |
| AI2D Vision (80) | 86,25% | 86,25% | 83,75% |
| ChartQA Vision (80) | 93,75% | 95,00% | 93,75% |
| Overall etiquetado (860 Q) | 87,56% | 87,79% | 87,79% |
| Acuerdo Top-1 con BF16 (1.200 Q) | ref (ruido: 98,55%) | 97,83% | 97,33% |
| KL medio / mediano vs BF16 | ref (ruido: 0,00449) | 0,00440 / 0,000185 | 0,00826 / 0,000295 |
| Coincidencia exacta multi-pregunta (80) | ref | 88,75% | 85,00% |

## Requisitos de hardware

- VRAM estimada para inferencia: 35,36 GiB para los pesos en GPU, más 38,15 GiB de tabla PLE en RAM de CPU (`EngramConfig.cpu_offload=True`).
- GPU recomendada: NVIDIA A100 80GB (SM80), que es el objetivo de diseño del checkpoint.
- No cabe en GPUs de consumo con 24 GB de VRAM por el tamaño de los pesos en GPU; no se documenta soporte para otras arquitecturas.
- Despliegue: vLLM >= 0.36.0rc1 con `quant_method: "humming"` nativo, sin plugins; ejemplo de arranque con `--dtype bfloat16 --max-model-len 16384 --max-num-batched-tokens 16384 --gpu-memory-utilization 0.92 --no-enable-prefix-caching`.
- Latencia y throughput medidos en A100 80GB: 15.532 tok/s a C=1, 27.119 tok/s pico a C=64, 51,0 ms p50 a 512 tokens y 694,1 ms p50 a 14,9k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM en A100 | Throughput pico | Licencia |
|---|---|---:|---:|---:|---|
| Cloudflare/clef-2 (BF16) | 30,85B (metadatos) | 16k (config. recomendada) | 66,47 GiB | 14.149 tok/s | Apache-2.0 |
| xfalcox/clef-2-Ampere-W8A8 | 30,85B (metadatos) | 16k (config. recomendada) | 35,36 GiB | 27.119 tok/s | Apache-2.0 |
| xfalcox/clef-2-Ampere-W4A8-H128 | 30,85B (metadatos) | 16k (config. recomendada) | 20,77 GiB | 24.001 tok/s | Apache-2.0 |

La comparativa se limita a las tres variantes de la misma familia documentadas en la información disponible; no se han encontrado modelos externos comparables en los datos proporcionados.

## Limitaciones y advertencias

- El checkpoint está especializado en arquitectura Ampere (SM80) y en una única A100 80GB; no se documenta funcionamiento en otras GPU ni en configuraciones multi-GPU.
- Requiere vLLM >= 0.36.0rc1 con soporte nativo de `quant_method: "humming"`; versiones anteriores no cargarán el checkpoint.
- Necesita 38,15 GiB de RAM de host para la tabla PLE en BF16; sin esa memoria el modelo no arranca correctamente.
- Es un modelo de pooling sobre prefill (`/v1/systemone`), no un modelo generativo autorregresivo: no debe usarse para generación de texto libre.
- La cabeza MTP se ha eliminado, por lo que no hay soporte de decodificación especulativa multi-token.
- El acuerdo Top-1 con BF16 es del 97,83%, no del 100%; en flujos multi-pregunta la coincidencia exacta baja al 88,75%.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos más allá de las métricas de HoVer y HaluEval.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene solo 3 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/xfalcox/clef-2-Ampere-W8A8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Checkpoint hermano W4A8-H128: https://huggingface.co/xfalcox/clef-2-Ampere-W4A8-H128
- Toolkit de cuantización, evaluación y parche de vLLM: https://github.com/falcosfailsafe/clef2-ampere-quant
