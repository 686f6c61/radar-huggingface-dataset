# SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP

## Resumen

GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP es una cuantización mixta en formato MLX del modelo Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16, publicada por el usuario SynnJJ. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresión de precisión mixta pensado específicamente para ejecutarse en Macs con Apple Silicon de 256 GB de memoria unificada (por ejemplo, un Mac Studio con M5 Ultra) mediante los runtimes TensorFold v1.4.2+ u oMLX. El repositorio ocupa 198,9 GB repartidos en 44 shards y contiene 321.323.031.390 parámetros según los safetensors.

El interés técnico del artefacto reside en su receta de cuantización: combina suavizado de outliers en SwiGLU, búsqueda de clipping ponderada por Hessiano, GPTQ con Block-Cholesky y GSQ (Gumbel-Softmax Quantization, referenciado como arXiv:2604.18556), con una asignación de precisión mixta resuelta mediante programación dinámica MCKP. Las capas no enrutadas se mantienen en 8 bits, las proyecciones MoE down_proj en 5 bits y gate_proj/up_proj en 4 bits, mientras que componentes sensibles (mHC, decay de KDA, bias de router) permanecen en float32 y la torre de visión, normas, routers y MTP eh_proj en bfloat16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva con evaluación held-out frente a BF16 exacto; por otro, advierte de que se trata de un artefacto de nicho, sin licencia declarada, sin idiomas declarados, sin pipeline definido y con cero descargas en el momento de la consulta. El modelo base subyacente es un GLM de quinta generación con arquitectura híbrida (atención KDA y DSA, MoE con expertos compartidos y enrutados, torre de visión y capa MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GLM-5 (glm5_next): atención KDA + DSA, MoE con 43 expertos compartidos y expertos enrutados, torre de visión, capa MTP |
| Parametros totales | 321.323.031.390 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado en long_8k, sin ventana máxima declarada) |
| Tipos de cuantizacion | MLX affine g64 mixta: 8 bits (capas no enrutadas), 5 bits GSQ (down_proj MoE), 4 bits GSQ (gate_proj/up_proj MoE y MTP layer 45), float32 (mHC, A_log, dt_bias, router bias), bfloat16 (visión, normas, routers, MTP eh_proj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 44 shards, 198,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un GLM-5.3 con arquitectura híbrida de atención: 34 capas KDA (Kernelized Decoupled Attention) y 12 capas DSA (Decoupled Sparse Attention), incluyendo proyecciones absorbidas embed_q y unembed_out. La componente MoE consta de 42 capas con expertos enrutados y 43 expertos compartidos, además de una torre de visión de 0,56B parámetros y una capa MTP (Multi-Token Prediction) en la posición 45 con expertos enrutados propios. El checkpoint incluye además componentes mHC (base y scale) y parámetros de decay de KDA (A_log, dt_bias).

Esta publicación concreta no entrena el modelo: aplica una receta de cuantización sobre el BF16 de Blackfrost-AI. La receta incluye (1) suavizado de outliers en SwiGLU entre up_proj y down_proj con límite estricto de ±10,0; (2) búsqueda de clipping ponderada por Hessiano más GPTQ con Block-Cholesky y GSQ, calibrada sobre 262.144 tokens de cuatro dominios (FineWeb-Edu, Code, Math, Chat) con cobertura del 100% de los 288 expertos enrutados en cada capa MoE; y (3) asignación exacta de precisión mixta mediante programación dinámica MCKP, resultando en 198,91 GB (185,25 GiB) distribuidos en 44 shards. No se documentan datos de entrenamiento originales, número de tokens de preentrenamiento ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base GLM-5.3.
- Procesamiento de visión mediante torre dedicada de 0,56B parámetros (preservada en bfloat16).
- Decodificación especulativa MTP (Multi-Token Prediction) con capa 45 dedicada, soportada de forma bit-exacta en TensorFold v1.4.2+ y compatible con oMLX.
- Razonamiento multi-paso y soporte de agentes, implícito en la familia GLM-5 (no documentado explícitamente en esta model card).
- Soporte de tool calling / function calling: no documentado en esta model card.
- Capacidades multilingües: no documentadas.
- Modo thinking con etiquetas think: no documentado en esta model card.

## Casos de uso

- Inferencia local en Mac Studio con M5 Ultra (256 GB): el artefacto está dimensionado exactamente para este hardware, permitiendo ejecutar un modelo de 321B parámetros en memoria unificada sin GPU discreta.
- Evaluación de técnicas de cuantización: investigadores pueden reproducir la receta GSQ + MCKP-DP y comparar la degradación frente a BF16 usando las métricas de PPL, KL y acuerdo top-1/top-5 publicadas.
- Desarrollo y depuración de runtimes MLX: sirve como checkpoint de referencia para validar implementaciones de decodificación especulativa MTP bit-exacta en TensorFold u oMLX.
- Prototipado de asistentes multimodales en local: la torre de visión preservada en bfloat16 permite experimentar con entradas de imagen sin salir del equipo.
- Benchmarking de precisión mixta: útil para comparar el impacto de 4/5/8 bits por tipo de proyección (gate_proj, up_proj, down_proj) en tareas de código y matemáticas, donde la receta reporta ΔNLL prácticamente nulo.
- Investigación sobre asignación de bits: la estrategia MCKP-DP con cobertura completa de expertos es un caso de estudio para optimización de memoria en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Evaluación held-out del artefacto cuantizado frente a BF16 exacto (datos de la model card):

| Benchmark | BF16 PPL | GSQ Mixed PPL | ΔNLL vs BF16 | KL medio | KL p99 | Top-1 / Top-5 agree |
|---|---:|---:|---:|---:|---:|---:|
| wikitext2 | 3,3286 | 3,4453 | +0,03444 | 0,14200 | 1,2412 | 90,58% / 99,62% |
| code | 1,4230 | 1,4229 | -0,00010 | 0,01659 | 0,2620 | 98,14% / 99,95% |
| math | 1,3292 | 1,3266 | -0,00199 | 0,01422 | 0,2515 | 98,34% / 99,95% |
| long_8k | 7,0785 | 7,1090 | +0,00430 | 0,17029 | 1,0883 | 91,50% / 99,76% |

Reconstrucción por capa frente a RTN estándar (42 capas MoE, 288/288 expertos):

| Proyección | Bits | MSE RTN | MSE GSQ | Reducción MSE |
|---|---:|---:|---:|---:|
| gate_proj | 4-bit g64 | 0,006098 | 0,001897 | -68,9% |
| up_proj | 4-bit g64 | 0,007324 | 0,002272 | -69,0% |
| down_proj | 5-bit g64 | 0,002342 | 0,001413 | -39,7% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 198,9 GB; se recomienda un Mac con 256 GB de memoria unificada (el autor cita M5 Ultra Mac Studio) para dejar margen a KV cache y overhead del runtime.
- GPU: no aplica GPU discreta; el formato MLX está pensado para Apple Silicon. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (24 GB o menos); el tamaño excede incluso configuraciones multi-GPU de gama alta.
- Despliegue: TensorFold v1.4.2+ (con MTP especulativo bit-exacto) u oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP | 321,3B | no disponible | MLX safetensors, 198,9 GB | no disponible | 0 descargas |
| Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16 (base) | no disponible | no disponible | BF16 safetensors | no disponible | modelo base referenciado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al autor del modelo base.
- Idiomas no declarados: no hay garantía documentada de cobertura multilingüe.
- Artefacto de nicho: cero descargas y cero likes en el momento de la consulta; sin validación comunitaria independiente.
- Dependencia de hardware muy específica: 256 GB de memoria unificada Apple Silicon y runtimes concretos (TensorFold v1.4.2+, oMLX); no es portable a GPU convencional.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización a 4 bits en gate_proj/up_proj MoE puede amplificar errores en dominios fuera de la calibración (FineWeb-Edu, Code, Math, Chat).
- Evaluación limitada: solo se publican métricas de perplejidad y KL; no hay benchmarks de tareas ni evaluaciones de sesgo o seguridad.
- Origen del modelo base: "Derisked" sugiere un proceso de mitigación de riesgos no documentado en esta ficha; conviene revisar la model card del BF16 original.
- Sin pipeline declarado en Hugging Face: la integración automática con librerías de inferencia puede fallar; requiere carga manual vía MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16
- Paper GSQ referenciado: arXiv:2604.18556 (Gumbel-Softmax Quantization)
- TensorFold: no disponible
- oMLX: no disponible
