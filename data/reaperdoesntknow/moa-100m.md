# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (denominado también MoAMetricLM-100M en su model card) es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario reaperdoesntknow, publicado en Hugging Face bajo el identificador `reaperdoesntknow/MoA-100M`. Su propuesta principal es sustituir la atención clásica por producto escalar por una arquitectura de "mixture of attentions" (MoA) en la que conviven cuatro mecanismos de atención distintos por bloque, seleccionados token a token mediante un router basado en métricas de distancia.

El modelo tiene aproximadamente 185 millones de parámetros reales y unos 100 millones "efectivos" según el autor, debido a que el router activa solo un subconjunto de cabezas por token. Usa el tokenizador de GPT-2 (vocabulario de 50 257 tokens) y una ventana de contexto de 2048 tokens. Está entrenado con solo 500 000 tokens en CPU y en FP32, por lo que su propósito declarado es la investigación sobre atención geométrica, sparsity estructurada y modelos mixture-of-attention, no el uso como modelo de lenguaje de propósito general.

Su relevancia actual es experimental: explora una línea poco habitual (atención definida mediante distancias L2, coseno o Mahalanobis diagonales, con poda por bolas y penalización de desigualdad triangular) y lo hace con un presupuesto de cómputo muy reducido. Es útil como referencia académica y como banco de pruebas de arquitecturas alternativas, pero no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (Transformer decoder-only con mixture of attentions y FFN HyperFFN) |
| Parametros totales | ~185 M (≈ 100 M efectivos según el autor por el enrutado) |
| Parametros activos | No disponible (no es un MoE clásico; el router selecciona cabezas de atención, no expertos) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (el autor solo documenta entrenamiento e inferencia en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de PyTorch para `transformers` (no se documenta safetensors ni GGUF; tamaño del repo: 1,3 GB) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tokenizador | GPT-2 (`gpt2`), `vocab_size` = 50 257, `pad_token` = `eos_token` |
| Dimension del modelo | 768 |
| Numero de capas | 12 |
| Cabezas de atencion | 8 (`attn_heads`), 8 consultas en MQA (`mqa_q_heads`) |
| Dimensión del FFN y del mixer | 3072 |
| Métrica de atención | L2 / coseno / Mahalanobis diagonal (`metric`: "l2", "cosine", "maha_diag") |
| Router | `router_hidden` = 128, `router_dropout` = 0.1, temperatura 1.0 |
| Dropout | `attn_drop` = 0.1, `proj_drop` = 0.1, `drop_path` = 0.0 |

## Arquitectura y entrenamiento

Cada bloque Transformer combina cuatro cabezas de atención distintas: LocalConvHead (convolución 1D depthwise-separable para contexto de corto alcance), MetricMHAttention (atención multi-cabeza definida mediante distancias L2, coseno o Mahalanobis diagonales con soft-min, es decir, `attn_h(i,j) ∝ exp(-alpha_h * ||q_i - k_j||^2)`), MetricMQA (multi-query attention con K/V compartidas en el mismo espacio métrico) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posiciones). Un router por token decide qué cabezas usar y aplica puertas tipo FiLM y sesgos de router para escalar hacia arriba o hacia abajo. El bloque se completa con un HyperFFN de tres ramas paralelas (SwiGLU, convolución separable y baja diagonal) combinadas por un router de ramas, más LayerScale y DropPath opcional.

El entrenamiento se realizó íntegramente en CPU Intel en FP32, con 500 000 tokens totales (dos pasadas de aproximadamente 256 000 tokens cada una) procedentes de `nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding`. Los hiperparámetros documentados son AdamW con LR = 5e-4, batch de 4 y secuencia de hasta 512 tokens, alcanzando una pérdida final de entrenamiento de aproximadamente 0.30. No se documenta RLHF, DPO ni ningún tipo de ajuste por alineación. Como regularizaciones opcionales la model card menciona una penalización de desigualdad triangular sobre tripletas muestreadas y una "poda por bolas" en la que cada cabeza aprende un origen y un radio y enmascara las claves fuera de la bola, generando sparsity estructurada. El modelo no implementa caché KV, por lo que la generación recalcula el contexto completo en cada paso.

## Capacidades

- Generación de texto causal en inglés (modelado de lenguaje autorregresivo).
- Atención geométrica mixta: cuatro mecanismos de atención combinados por token mediante router.
- Enrutado token a token con puertas FiLM y sesgos que ajustan la escala de características.
- FFN híbrido con tres ramas (SwiGLU, convolución separable, baja diagonal) y router de ramas.
- Sparsity estructurada opcional mediante poda por bolas con origen y radio aprendidos por cabeza.
- Modo de generación determinista (`do_sample=False`) o con muestreo si se ajusta la temperatura.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al inglés; no se documentan idiomas adicionales.
- No dispone de mecanismos de seguridad ni de alineación.

## Casos de uso

- Investigación sobre mecanismos de atención alternativos: el modelo permite experimentar con atención basada en distancias (L2, coseno, Mahalanobis diagonal) frente a atención por producto escalar en un entorno de 12 capas y 768 dimensiones, con la configuración expuesta en `config.json` para cambiar la métrica, el radio de las bolas y el peso de la penalización triangular.
- Estudio de enrutado disperso (mixture of attention): el router por token y sus puertas permiten analizar cómo se reparte el uso entre LocalConvHead, MetricMHAttention, MetricMQA y ChannelMixHead, y comparar con modelos MoE equivalentes.
- Experimentos con sparsity estructurada: la poda por bolas (origen y radio aprendidos) sirve para medir el impacto de enmascarar claves fuera de una bola métrica sobre la pérdida de entrenamiento y la calidad de la generación.
- Banco de pruebas de hiperparámetros en CPU: con 500 000 tokens de entrenamiento y FP32 en CPU, el modelo se puede reentrenar o afinar en hardware modesto para validar variantes de arquitectura antes de escalar.
- Docencia y prototipado: ejemplos de código completos en la model card (carga con `AutoModelForCausalLM`, tokenizador GPT-2 con `pad_token = eos_token`, generación con `max_new_tokens=128`) permiten ilustrar cómo se implementa una arquitectura `transformers` personalizada.
- Evaluación de la regularización por desigualdad triangular: con `ti_reg_weight` y `ti_reg_samples` configurables, se puede estudiar si la penalización fuerza a las cabezas a comportarse como métricas válidas.
- Generación de texto exploratoria en inglés con prompts cortos (como "Explain metric-based attention in simple terms:"): útil para inspeccionar cualitativamente el comportamiento de la cabeza métrica, siempre dentro de los límites de un modelo entrenado con 500 000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una pérdida final de entrenamiento de aproximadamente 0.30; no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estandarizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~185 M de parámetros en FP32 (4 bytes por parámetro) se necesitan aproximadamente 0,74 GB solo para los pesos, más el estado de activaciones. Al no existir caché KV, la memoria de activaciones crece con la longitud total del contexto generado.
- GPU recomendadas: no se documentan; el entrenamiento se realizó en CPU Intel en FP32, lo que indica que el modelo es ejecutable sin GPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB en FP32), aunque no hay datos de cuantización publicados (no se ofrecen GGUF ni versiones en 4/8 bits).
- Opciones de despliegue: la única documentada es `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; además, la ausencia de caché KV penaliza especialmente a los motores de inferencia que dependen de ella.
- Latencia y throughput: no disponibles. La model card advierte de que el tiempo de generación crece linealmente con la longitud total del contexto porque se recalcula el contexto completo en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M (`reaperdoesntknow/MoA-100M`) | ~185 M (~100 M efectivos) | 2048 | Decoder-only con mixture of attentions y HyperFFN | Apache 2.0 | Hugging Face, `transformers` |
| GPT-2 small | 124 M | 1024 | Transformer decoder-only estándar | MIT | Hugging Face, amplia disponibilidad |
| GPT-2 medium | 355 M | 1024 | Transformer decoder-only estándar | MIT | Hugging Face, amplia disponibilidad |
| Modelos MoE pequeños de referencia | No disponible | No disponible | Mixture of experts | No disponible | No disponible |

La comparación con GPT-2 es la más directa por tamaño, tokenizador (GPT-2, 50 257 tokens) y tarea (generación de texto en inglés). MoA-100M no reporta benchmarks frente a GPT-2, por lo que no es posible establecer una comparación cuantitativa de rendimiento. En términos de disponibilidad, MoA-100M depende de una arquitectura personalizada (`model_type: "moa_metric"`) que requiere código específico, mientras que GPT-2 funciona en cualquier stack estándar. No se dispone de datos de otros modelos de mixture of attention comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin caché KV: la generación recalcula todo el contexto en cada paso, con coste lineal en la longitud del contexto; el modelo es lento para generación larga.
- Presupuesto de entrenamiento mínimo: 500 000 tokens totales, lo que lo invalida como modelo de lenguaje de propósito general; no se debe esperar coherencia extensa ni conocimiento factual fiable.
- Sin alineación ni fine-tuning de seguridad: los autores advierten de que las salidas pueden ser sesgadas o inexactas.
- Riesgo alto de alucinación por el reducido volumen de datos y la falta de ajuste por instrucciones; no usar en aplicaciones de alto impacto (médicas, legales, financieras) sin evaluación adicional.
- Solo inglés: el campo `language` de la model card indica únicamente `en`; no hay datos sobre comportamiento en castellano u otros idiomas.
- Contexto limitado a 2048 tokens y entrenamiento con secuencias de hasta 512 tokens, lo que sugiere un aprovechamiento pobre más allá de esa longitud.
- Licencia Apache 2.0: permite uso comercial con atribución y distribución de la licencia, pero el modelo está declarado como de uso para investigación.
- Arquitectura personalizada: `AutoModelForCausalLM` requiere que la configuración `moa_metric` esté disponible en el entorno; la compatibilidad con motores de inferencia optimizados (vLLM, llama.cpp, TGI) no está documentada.
- Tokenizador GPT-2: requiere establecer `pad_token = eos_token` y verificar que `vocab_size` coincide con el tokenizador (50 257).
- Dependencia del router: el comportamiento del modelo depende del enrutado por token; no se documentan análisis de estabilidad del router ni de colapso de cabezas.
- Reputación y mantenimiento: el repositorio tiene 1 like y 1404 descargas, creado en septiembre de 2025 y actualizado en diciembre de 2026; no hay garantías de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
- Documentación de Transformers (`AutoModelForCausalLM`): https://huggingface.co/docs/transformers/model_doc/auto
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
