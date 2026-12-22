# xfalcox/clef-2-Ampere-W4A8-H128

## Resumen

`xfalcox/clef-2-Ampere-W4A8-H128` es una cuantización W4A8 INT4 con transformada de Hadamard de bloque 128 y GPTQ del modelo `Cloudflare/clef-2`, publicada por el usuario xfalcox. El objetivo es reducir el consumo de VRAM del modelo original en BF16 (66,47 GiB) hasta 20,77 GiB, un factor de 3,20x, manteniendo la fidelidad de decisión del modelo base y habilitando su despliegue en GPUs NVIDIA Ampere (SM80/SM86) mediante vLLM estándar sin plugins personalizados.

El checkpoint emplea el método de cuantización nativo `humming` de vLLM (a partir de la versión 0.36.0rc1) y combina tres estrategias: expertos enrutados MoE en W4A8 group-128 con Hadamard-128, tronco de atención y capas lineales GDN en W8A8 channel-wise INT8, y componentes sensibles (cabezal de esquema conjunto, encoder de visión, `lm_head`, routers MoE, tabla de embeddings PLE n-gram) mantenidos en BF16 nativo. La tabla PLE de 38,15 GiB se mantiene en RAM de host mediante offload de CPU.

Su relevancia radica en que permite servir un modelo de 26.819.467.155 parámetros con 1,76M tokens de caché KV y 107,5x de concurrencia en peticiones de 16k tokens sobre una única A100 80GB, con un rendimiento global del 87,79% frente al 87,56% del BF16 oficial, y con capacidad de ejecutarse en GPUs de 24 GiB (RTX 3090/4090, L4) acompañadas de 48 GiB o más de RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas GDN y QSA, encoder de visión, tabla PLE n-gram y cabezal JointSchemaHead |
| Parametros totales | 26.819.467.155 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | W4A8 INT4 group-128 con Hadamard-128 (expertos MoE); W8A8 INT8 channel-wise (atención y GDN); BF16 nativo (componentes sensibles y tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-2` es un transformer MoE con 40 capas y 256 expertos por capa, complementado con capas lineales GDN (in_proj_qkvz, out_proj, in_proj_ba) y QSA (qkv_proj, o_proj, indexer), un encoder de visión, conexiones HyperConnections, un router MoE (`mlp.gate`), un experto compartido y una tabla de embeddings PLE n-gram distribuida en 128 shards (38,15 GiB en BF16). El checkpoint cuantizado elimina limpiamente la cabeza MTP (1,60 GiB) porque `Clef2ForJointSchema` es un modelo de pooling que nunca ejecuta Multi-Token Prediction.

La cuantización aplica Block-Cholesky GPTQ con búsqueda de rejilla MSE y clipping sobre los expertos enrutados (40 capas × 256 expertos, de 60,0 GiB BF16 a 15,4 GiB), con `b_dtype="int4"`, `a_dtype="int8"`, `weight_scale_group_size=128`, `hadamard_block_size=128` y `allow_fallback=False` para activar los Tensor Cores INT8 de SM80 (624 TOPS). La calibración se realizó con acumulación de Hessian sobre 300 registros `/v1/systemone` estrictamente disjuntos (158.662 tokens reales, incluyendo imágenes de visión, M-RoPE y lookups PLE en CPU), lo que supone aproximadamente 4.958 tokens por experto. El tronco de atención y GDN se cuantiza a W8A8 channel-wise INT8, mientras que los componentes sensibles permanecen en BF16 nativo (4,33 GiB): `JointSchemaHead`, encoder de visión, `lm_head`, `embed_tokens`, HyperConnections, router MoE, experto compartido, `in_proj_ba` de GDN, indexer de QSA y capas de proyección/conv de PLE.

## Capacidades

- Generación de texto y razonamiento con fidelidad de decisión medida frente al BF16 oficial (87,79% global frente a 87,56%).
- Respuesta a preguntas de opción múltiple y tareas de decisión estructurada mediante el cabezal `JointSchemaHead` con tipos `noul`, `choice` y `score`.
- Procesamiento de visión: el encoder visual se mantiene en BF16 y se han evaluado 160 imágenes reales en ChartQA y AI2D.
- Flujos de decisión multi-pregunta de extremo a extremo con hasta 14,9k tokens de contexto.
- Soporte de M-RoPE para modelado posicional multimodal.
- Recuperación léxica sin pérdida mediante la tabla PLE n-gram mantenida en BF16 nativo con offload a CPU.
- Compatibilidad con vLLM upstream (`quant_method: "humming"`) sin plugins personalizados.
- No se ha documentado soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Servicio de decisión estructurada a gran escala: el modelo responde preguntas tipadas (`noul`, `choice`, `score`) mediante `JointSchemaHead`, lo que permite integrarlo en pipelines de clasificación, enrutado y evaluación automática con 107,5x de concurrencia en peticiones de 16k tokens sobre una A100 80GB.
- Atención al cliente con contexto largo: la caché KV de 49,59 GiB (1,76M tokens) permite gestionar conversaciones multi-turno extensas y múltiples sesiones concurrentes en una sola GPU, con latencias p50 de 46,2 ms a 512 tokens y 771,1 ms a 14,9k tokens.
- Análisis de documentos e imágenes: el encoder de visión en BF16 y el soporte M-RoPE habilitan tareas de ChartQA y AI2D con latencia p50 de 90,3 ms por imagen, adecuadas para extracción de información de gráficos y diagramas en producción.
- Despliegue en GPUs de consumo: con 20,77 GiB de VRAM y 48 GiB o más de RAM de host para la tabla PLE, el modelo cabe en RTX 3090, RTX 4090 o L4, lo que permite prototipado y despliegues locales sin infraestructura de centro de datos.
- Verificación de afirmaciones y detección de alucinaciones: los resultados en HoVer (76,67%) y HaluEval QA (84,00%) lo hacen adecuado para pipelines de control de calidad factual en generación aumentada por recuperación.
- Evaluación de modelos y benchmarking interno: la coincidencia Top-1 del 97,33% con BF16 y la KL media de 0,00826 permiten usar el checkpoint como sustituto económico del BF16 en evaluaciones comparativas sin perder fidelidad estadística.
- Enrutado de herramientas y decisiones multi-paso: los flujos de decisión multi-pregunta alcanzan un 85,00% de coincidencia exacta con BF16, lo que respalda su uso en agentes que encadenan decisiones condicionales.

## Benchmarks y rendimiento

Evaluación sobre 940 peticiones `/v1/systemone` estrictamente disjuntas (1.200 preguntas tipadas) en una única NVIDIA A100 80GB, comparando con el BF16 oficial de `Cloudflare/clef-2`.

| Benchmark | BF16 oficial | Ampere W8A8 | Ampere W4A8-H128 | W6A8 referencia |
|---|---:|---:|---:|---:|
| When2Call MCQ (150) | 96,00% | 96,00% | 96,00% | 95,33% |
| MMLU-Pro 10-opt (150) | 91,33% | 90,67% | 90,67% | 90,67% |
| HoVer Claims (150) | 75,33% | 76,00% | 76,67% | 77,33% |
| HaluEval QA (150) | 83,33% | 83,33% | 84,00% | 83,33% |
| BoolQ (100) | 90,00% | 91,00% | 92,00% | 89,00% |
| AI2D Vision (80) | 86,25% | 86,25% | 83,75% | 86,25% |
| ChartQA Vision (80) | 93,75% | 95,00% | 93,75% | 93,75% |
| Global etiquetado (860 Q) | 87,56% | 87,79% | 87,79% | 87,56% |
| Coincidencia Top-1 con BF16 (1.200 Q) | referencia (ruido: 98,55%) | 97,83% | 97,33% | 97,58% |
| KL media / mediana vs BF16 | referencia (ruido: 0,00449) | 0,00440 / 0,000185 | 0,00826 / 0,000295 | 0,00433 / 0,000207 |
| Coincidencia exacta en flujos multi-pregunta (80) | referencia | 88,75% | 85,00% | 80,00% |

| Métrica de memoria y rendimiento | BF16 oficial | Ampere W8A8 | Ampere W4A8-H128 |
|---|---:|---:|---:|
| VRAM del modelo | 66,47 GiB | 35,36 GiB | 20,77 GiB |
| RAM de host para tabla PLE BF16 | 38,15 GiB | 38,15 GiB | 38,15 GiB |
| Caché KV disponible | 5,80 GiB (176k tok) | 35,00 GiB (1,23M tok) | 49,59 GiB (1,76M tok) |
| Concurrencia máxima a 16k tokens | 10,8x | 75,1x | 107,5x |
| Throughput C=1 | 8.484 tok/s (6,45 req/s) | 15.532 tok/s | 15.119 tok/s |
| Throughput pico C=64 | 14.149 tok/s (10,79 req/s) | 27.119 tok/s (20,0 req/s) | 24.001 tok/s (17,7 req/s) |
| Latencia p50 de imagen de visión | 187,8 ms | 93,5 ms | 90,3 ms |
| Latencia p50 512 / 2k / 8k / 14,9k (ms) | 63,7 / 148,4 / 585,3 / 1.151,7 | 51,0 / 111,1 / 346,1 / 694,1 | 46,2 / 119,2 / 381,9 / 771,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,77 GiB en W4A8-H128 sobre A100 80GB con `--gpu-memory-utilization 0.92`; el BF16 oficial ocupa 66,47 GiB.
- RAM de host: 38,15 GiB adicionales para la tabla PLE n-gram en BF16 con `EngramConfig.cpu_offload=True`; se recomiendan 48 GiB o más.
- GPUs objetivo: NVIDIA Ampere SM80/SM86 (A100, RTX 3090, RTX 4090, L4). El checkpoint está optimizado para los Tensor Cores INT8 de SM80 (624 TOPS).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GiB) siempre que se disponga de 48 GiB o más de RAM de host.
- Opciones de despliegue: vLLM upstream >= 0.36.0rc1 con `quant_method: "humming"` y sin plugins personalizados; el repositorio del autor incluye un toolkit de cuantización, evaluación y parches de vLLM.
- Configuración recomendada: `--dtype bfloat16`, `--max-model-len 16384`, `--max-num-batched-tokens 16384`, `--gpu-memory-utilization 0.92`, `--no-enable-prefix-caching` y `--compilation-config` con `prefill_cudagraph_capture_token_sizes` alineados al prefill.
- Throughput y latencia estimados: 24.001 tok/s de pico a C=64 en A100 80GB y latencia p50 de 46,2 ms a 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xfalcox/clef-2-Ampere-W4A8-H128` | 26.819.467.155 | 16.384 tokens (configuración recomendada) | 87,79% (860 Q) | Apache-2.0 | Hugging Face, 1 descarga |
| `xfalcox/clef-2-Ampere-W8A8` | 26.819.467.155 (misma base) | 16.384 tokens | 87,79% (860 Q) | Apache-2.0 | Hugging Face |
| `Cloudflare/clef-2` (BF16 oficial) | 26.819.467.155 | 16.384 tokens | 87,56% (860 Q) | Apache-2.0 | Hugging Face |

El checkpoint W4A8-H128 reduce el consumo de VRAM a 20,77 GiB frente a los 35,36 GiB del W8A8 y los 66,47 GiB del BF16, con un throughput pico de 24.001 tok/s (frente a 27.119 tok/s del W8A8 y 14.149 tok/s del BF16) y una coincidencia Top-1 con BF16 del 97,33% (frente al 97,83% del W8A8). La variante W6A8 de referencia, con 87,56% global, no está publicada como checkpoint en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al derivar de `Cloudflare/clef-2`, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: los benchmarks HaluEval QA (84,00%) y HoVer (76,67%) indican una tasa no despreciable de errores factuales; se recomienda validación adicional en producción.
- Limitaciones de contexto: la configuración recomendada fija `--max-model-len 16384`; no se especifica si el modelo base soporta ventanas mayores.
- Limitaciones de idioma: no hay información sobre idiomas soportados; la evaluación se ha realizado únicamente en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el checkpoint cuantizado conserva la licencia del modelo base.
- Caveats de producción: el checkpoint requiere vLLM >= 0.36.0rc1 y está optimizado para SM80/SM86; en otras arquitecturas de GPU el método `humming` puede no estar soportado. La tabla PLE de 38,15 GiB debe residir en RAM de host, por lo que sin suficiente memoria el despliegue falla. El checkpoint tiene 1 descarga y 0 likes, lo que implica una validación comunitaria muy limitada.
- La cabeza MTP se ha eliminado, por lo que no es posible usar decodificación especulativa basada en Multi-Token Prediction con este checkpoint.
- Los resultados de benchmarks provienen del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xfalcox/clef-2-Ampere-W4A8-H128
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Checkpoint hermano W8A8: https://huggingface.co/xfalcox/clef-2-Ampere-W8A8
- Toolkit de cuantización, evaluación y parches de vLLM: https://github.com/falcosfailsafe/clef2-ampere-quant
