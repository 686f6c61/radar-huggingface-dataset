# reaperdoesntknow/MoA-100M

## Resumen

MoAMetricLM-100M es un modelo de lenguaje causal (decoder-only) de aproximadamente 185 M de parámetros nominales, comercializado bajo el nombre MoA-100M por su autor, reaperdoesntknow. Su rasgo diferenciador es la arquitectura de mezcla de atenciones (mixture-of-attentions): en lugar de una única atención dot-product estándar, cada bloque Transformer combina cuatro mecanismos de atención distintos —convolución local, atención métrica multi-cabeza, multi-query attention métrica y mezcla de canales— seleccionados por un router por token.

El modelo está pensado exclusivamente como banco de pruebas para investigación sobre atención basada en geometría, dispersión estructurada y modelos de mezcla de atención, no como un modelo de propósito general. Se entrenó en CPU sobre un presupuesto muy reducido (500 000 tokens en total) con un tokenizador GPT-2 y una ventana de contexto de 2048 tokens.

Su relevancia actual es metodológica: documenta una implementación funcional y compatible con Transformers de atención métrica (distancias L2, coseno y Mahalanobis diagonal) con penalizaciones de regularización opcionales (triángulo de desigualdad y ball pruning), lo que lo convierte en una referencia práctica para quienes experimentan con espacios métricos en atención.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (Transformer decoder-only con mixture-of-attentions y HyperFFN) |
| Parametros totales | ~185 M (≈100 M efectivos según el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en precisión original; cuantización posterior a cargo del usuario) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / safetensors (repo de 1.3 GB) |

Otros datos de configuración: `vocab_size` 50257, `dim` 768, `num_layers` 12, `attn_heads` 8, `mqa_q_heads` 8, `mixer_hidden` 3072, `ffn_hidden` 3072, `router_hidden` 128, `router_dropout` 0.1, `attn_drop` 0.1, `proj_drop` 0.1, `drop_path` 0.0, `metric` configurable entre `l2`, `cosine` y `maha_diag`, `alpha_init` 1.0, `radius_init` 3.0, `use_balls` true, `ti_reg_weight` 0.0.

## Arquitectura y entrenamiento

Cada bloque Transformer combina cuatro cabezas de atención seleccionadas por un router por token: **LocalConvHead** (convolución 1D separable en profundidad para contexto de corto alcance), **MetricMHAttention** (atención multi-cabeza donde los pesos se calculan como softmin sobre distancias L2, coseno o Mahalanobis diagonal, con `attn(i,j) ∝ exp(-α·‖q_i − k_j‖²)`), **MetricMQA** (multi-query attention con K/V compartidas en el mismo espacio métrico, más barata que MHA completa) y **ChannelMixHead** (MLP por token que mezcla dimensiones de canal sin mezcla posicional). El router aplica además compuertas de características tipo FiLM y sesgos de router para escalado ascendente y descendente.

El FFN es un **HyperFFN** con tres ramas paralelas —MLP SwiGLU, convolución separable y rama de bajo rango— combinadas mediante un router de rama. Estabilización mediante LayerScale y DropPath opcional. Incorpora regularización opcional: penalización de desigualdad triangular (ti_reg_weight) sobre triples muestreados para fomentar el comportamiento de métrica real, y **ball pruning**, donde cada cabeza aprende un origen y un radio que enmascaran las claves fuera de la bola, generando dispersión estructurada.

El entrenamiento se realizó íntegramente en CPU (Intel) en FP32, con LR 5e-4 (AdamW), batch 4, secuencia máxima 512 y un presupuesto total de 500 000 tokens (≈256 k tokens por cada uno de los dos datasets: `nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding`). La loss final de entrenamiento fue aproximadamente 0.30 (train). No consta RLHF, DPO ni entrenamiento de alineamiento.

## Capacidades

- Generación de texto causal autoregresiva (decoder-only) en inglés.
- Modelado de lenguaje sobre secuencias de hasta 2048 tokens.
- Enrutamiento dinámico por token entre cuatro mecanismos de atención (convolucional, métrica MHA, métrica MQA y mezcla de canales).
- Dispersión estructurada mediante ball pruning por cabeza (mascarado geométrico de claves).
- Selección de métrica de distancia configurable (L2, coseno, Mahalanobis diagonal).
- Capacidades de razonamiento, código, matemáticas, visión o multilingües: no disponible (no documentadas; el presupuesto de entrenamiento es de 500 000 tokens).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Multimodalidad (visión, audio): no disponible.

## Casos de uso

- Investigación sobre atención métrica: el modelo sirve como implementación de referencia para estudiar cómo distancias L2, coseno o Mahalanobis diagonal afectan al comportamiento de la atención frente al producto escalar clásico. Se usaría modificando el campo `metric` de la configuración y comparando curvas de pérdida.
- Experimentos con dispersión estructurada: las cabezas con origen y radio aprendidos (ball pruning) permiten medir la ratio de claves enmascaradas y su impacto en la perplejidad, útil para investigar patrones de dispersión en atención.
- Estudio de regularización geométrica: la penalización de desigualdad triangular (ti_reg_weight, ti_reg_samples) permite comparar si forzar propiedades de métrica real mejora el modelado a escala pequeña.
- Ablación de enrutadores: el router por token y el router de rama del HyperFFN hacen del modelo un banco de pruebas para analizar cargas de enrutamiento, colapso de expertos y distribución de uso de cabezas.
- Prototipado rápido en CPU: con 185 M de parámetros nominales y generación sin KV-cache, se puede ejecutar en un portátil o servidor sin GPU para validar código de entrenamiento y pipelines de datos antes de escalar.
- Docencia y formación: el ejemplo de configuración y el bucle de entrenamiento incluido en la model card permiten explicar en aula cómo se implementa una arquitectura personalizada compatible con `AutoModelForCausalLM`.
- Benchmark de eficiencia de atención: al no implementar KV-cache, el modelo permite medir de forma aislada el coste de recalcular el contexto completo en cada paso y compararlo con implementaciones con caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida final de entrenamiento, aproximadamente 0.30 (train), sobre un presupuesto de 500 000 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: ~740 MB en FP32 (185 M × 4 bytes); ~370 MB en FP16/BF16; ~185 MB en una cuantización de 8 bits. Debe añadirse memoria para el contexto, que al no haber KV-cache se recalcula en cada paso y crece de forma lineal con la longitud total (hasta 2048 tokens).
- GPU recomendadas: no requiere GPU para funcionar; el autor lo entrenó en CPU Intel. Para inferencia rápida de este tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente, aunque el cuello de botella real es la ausencia de KV-cache.
- ¿Cabe en GPU consumer? Sí, con margen amplio: en una RTX 4090 (24 GB) o una RTX 3060 (12 GB) sobra memoria incluso en FP32.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo vía `model_type: moa_metric`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible, ya que requieren soporte de arquitectura y KV-cache que el modelo no ofrece.
- Latencia y throughput estimados: no disponibles de forma numérica. El autor advierte que, al no existir KV-cache, el tiempo de generación crece linealmente con la longitud total del contexto porque se recalcula todo en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (≈100 M efectivos) | 2048 | Mixture-of-attentions con atención métrica | Apache-2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer dot-product estándar | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | Transformer dot-product estándar | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Destilación de GPT-2 | Apache-2.0 | Hugging Face |

La comparación en rendimiento de tareas no está disponible porque MoA-100M no publica benchmarks frente a estas alternativas. La diferencia sustantiva radica en la arquitectura (atención métrica y router por token frente a dot-product clásico) y en que MoA-100M carece de KV-cache, lo que empeora su latencia en generación larga frente a GPT-2.

## Limitaciones y advertencias

- Sin alineamiento ni ajuste de seguridad: el autor lo declara explícitamente; las salidas pueden ser sesgadas o inexactas.
- Riesgo alto de alucinación y de texto incoherente: el presupuesto de entrenamiento (500 000 tokens) es muy inferior al de un LM de propósito general, y la pérdida reportada de 0.30 corresponde a entrenamiento, no a generalización.
- Sin KV-cache implementado: la generación recalcula el contexto completo en cada paso, con coste lineal en la longitud total; inadecuado para producción salvo de forma experimental.
- Ventana de contexto efectiva limitada: aunque la configuración admite 2048 tokens, el entrenamiento usó secuencias de hasta 512 tokens, por lo que el comportamiento más allá de esa longitud no está validado.
- Solo inglés: la model card e information de Hugging Face declaran únicamente `en`; no hay evidencia de capacidades en castellano.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no está diseñado para ello y carece de evaluación en seguridad; el uso en aplicaciones de alto riesgo (médico, legal) queda fuera de alcance sin evaluación adicional.
- Tokenizador GPT-2: requiere fijar `pad_token = eos_token` y asegurar que `vocab_size` coincida con 50257, según advierte el autor.
- Documentación incompleta: no se especifican cuantizaciones disponibles, parámetros activos (no es MoE convencional aunque use router) ni benchmarks; cualquier cifra de rendimiento debería medirse en el propio entorno antes de decidir.
- Riesgo de que la configuración por defecto (`use_balls: true`) enmascare claves de forma demasiado agresiva según el radio aprendido; conviene revisar los radios tras entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento 1: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento 2: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
