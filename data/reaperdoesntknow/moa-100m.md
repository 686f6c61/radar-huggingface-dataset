# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (MoAMetricLM-100M) es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parámetros (≈100 M efectivos según el autor, debido al enrutamiento disperso de la mezcla) desarrollado por el usuario independiente reaperdoesntknow. Su propuesta central es sustituir la atención por producto escalar clásica por una atención basada en métricas geométricas (L2, coseno o Mahalanobis diagonal) y mezclar cuatro tipos de cabeza por bloque mediante un router token a token. No es un modelo de propósito general: se plantea como banco de pruebas para investigación sobre atención geométrica, sparsity estructurada y arquitecturas mixture-of-attentions.

El modelo emplea un tokenizador GPT-2 (vocabulario 50257), una dimensión oculta de 768, 12 capas y una longitud de contexto de 2048 tokens. El entrenamiento fue notablemente ligero: solo CPU (Intel), FP32, con unos 500 000 tokens totales procedentes de dos datasets (Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding), batch de 4 y secuencias de hasta 512 tokens. La pérdida final de entrenamiento reportada es ≈0,30, un valor que refleja el ajuste a un corpus muy pequeño más que una competencia lingüística general.

Es relevante ahora por su enfoque arquitectónico poco habitual: la combinación de atención métrica, cabezas convolucionales locales, MQA y mezcla de canales, junto con un FFN híbrido (HyperFFN) de tres ramas, ofrece un caso de estudio reproducible para quienes investigan alternativas a la atención estándar. Su licencia Apache-2.0 y su reducido tamaño facilitan la experimentación, aunque sus limitaciones (sin KV-cache, sin alineamiento, corpus mínimo) lo inhabilitan para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (custom): transformer decoder-only con mezcla de 4 cabezas de atención (LocalConvHead, MetricMHAttention, MetricMQA, ChannelMixHead) y HyperFFN de 3 ramas |
| Parametros totales | ~185 M (≈100 M efectivos según el autor) |
| Parametros activos | no disponible (mezcla por router token a token, sin cifra de activos publicada) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (no se documentan pesos GGUF ni variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors vía `transformers` (repo de 1,3 GB); no se publican GGUF |
| Tokenizador | GPT-2 (`vocab_size` 50257, `pad_token` = `eos_token`) |
| Dimensiones | `dim` 768, `num_layers` 12, `attn_heads` 8, `mqa_q_heads` 8, `ffn_hidden` 3072 |
| Métrica de atención | `l2` por defecto; alternativas `cosine` y `maha_diag` |
| Router | oculto 128, dropout 0,1, temperatura 1,0 |
| Entrenamiento | CPU Intel, FP32, LR 5e-4 (AdamW), batch 4, seq ≤512, ~500 k tokens |
| Pérdida final (train) | ≈0,30 |

## Arquitectura y entrenamiento

Cada bloque Transformer de MoA combina cuatro cabezas que el router selecciona por token: una convolución 1-D depthwise-separable (LocalConvHead) para contexto de corto alcance; una atención multi-cabeza métrica (MetricMHAttention) que calcula pesos como `exp(-alpha_h * ||q_i - k_j||^2)` sobre distancias L2, coseno o Mahalanobis diagonal; una variante Multi-Query (MetricMQA) con K/V compartidas en el mismo espacio métrico; y una cabeza de mezcla de canales (ChannelMixHead) que opera por token sin mezclar posiciones. El router aplica además puertas FiLM y sesgos de enrutamiento para escalar arriba/abajo cada cabeza. El FFN es un HyperFFN con tres ramas paralelas (MLP SwiGLU, convolución separable y rama de bajo rango) combinadas por un router de ramas, con LayerScale y DropPath opcionales para estabilidad.

Como regularización opcional se incluye una penalización de desigualdad triangular sobre tripletas muestreadas (para forzar comportamiento de métrica verdadera) y "ball pruning": cada cabeza aprende un origen y un radio, y las claves fuera de la bola se enmascaran, generando sparsity estructurada. El entrenamiento se realizó en CPU con unos 500 000 tokens en total (2 × ≈256 k) de los datasets Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding, sin RLHF, DPO ni fine-tuning de alineamiento. No se documenta decodificación especulativa ni attention linear; de hecho, la caché KV no está implementada.

## Capacidades

- Generación de texto causal en inglés con el tokenizador GPT-2.
- Modelado de lenguaje autoregresivo básico; útil como base experimental, no como LM generalista.
- Atención geométrica configurable (L2, coseno, Mahalanobis diagonal) con parámetros `alpha` y radio aprendibles.
- Enrutamiento token a token entre cabezas de atención y entre ramas del FFN (sparsity estructurada mediante ball pruning).
- Soporte de `transformers` (`AutoModelForCausalLM`) y generación con `model.generate`.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: solo inglés declarado; sin evaluación en otros idiomas.
- Sin caché KV: la generación recalcula el contexto completo en cada paso.

## Casos de uso

- Investigación sobre atención métrica: reproducir y comparar las variantes `l2`, `cosine` y `maha_diag` modificando la configuración para estudiar cómo afecta la geometría de la atención al modelado.
- Estudio de sparsity estructurada: analizar el efecto del ball pruning (origen y radio aprendidos por cabeza) sobre el coste computacional y la calidad en tareas sintéticas.
- Experimentos de enrutamiento condicionado por token: usar el router y las puertas FiLM como objeto de estudio para mezclas de expertos ligeras en modelos pequeños.
- Prototipado académico de arquitecturas híbridas: servir de plantilla para probar combinaciones de convolución local, MQA y mezcla de canales en un transformer de 12 capas.
- Benchmark de eficiencia en CPU: al entrenar e inferir en CPU con FP32, permite medir latencias de referencia en hardware sin GPU.
- Docencia y divulgación: ejemplo didáctico de implementación de atención no estándar y de un bucle de entrenamiento mínimo con `transformers`.
- Generación de texto de dominio restringido: solo tras fine-tuning adicional sobre un corpus propio, dado el escaso presupuesto de entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB en FP32 (185 M parámetros); ~0,4 GB en FP16/BF16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier RTX 3060 o superior es suficiente. A100/H100 no aportan ventaja práctica por el tamaño del modelo.
- Cabe en GPU consumer: sí, en todas las RTX y en iGPU con suficiente memoria compartida.
- Despliegue: `transformers` (probado por el autor); vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa al ser una arquitectura `moa_metric` personalizada y sin pesos GGUF.
- Latencia y throughput: no disponibles. La ausencia de caché KV implica que el coste de generación crece linealmente con la longitud total del contexto, por lo que la latencia se degrada en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (≈100 M efectivos) | 2048 | Mixture-of-attentions con atención métrica | Apache-2.0 | Hugging Face (`transformers`) |
| GPT-2 small | 124 M | 1024 | Transformer decoder-only clásico | MIT | Hugging Face, ampliamente soportado |
| GPT-2 medium | 355 M | 1024 | Transformer decoder-only clásico | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Transformer decoder-only | Apache-2.0 | Hugging Face |

La comparación relevante es arquitectónica más que de rendimiento: MoA-100M no publica métricas que permitan situarlo frente a GPT-2 small o SmolLM-135M, y su corpus de entrenamiento (~500 k tokens) es órdenes de magnitud menor que el de esos modelos. Su interés está en la innovación de atención, no en la calidad de generación.

## Limitaciones y advertencias

- Sin alineamiento ni fine-tuning de seguridad: las salidas pueden ser sesgadas, incoherentes o inexactas.
- Riesgo alto de alucinación: el corpus de entrenamiento (~500 k tokens) es insuficiente para un conocimiento factual fiable.
- Sin caché KV: la generación es lenta y escala linealmente con la longitud del contexto.
- Contexto limitado a 2048 tokens y solo inglés declarado; sin evaluación multilingüe.
- No apto para aplicaciones de alto riesgo (médicas, legales, financieras) sin evaluación adicional.
- Arquitectura personalizada (`moa_metric`): requiere código de modelado propio; no funciona con motores de inferencia estándar como vLLM o llama.cpp.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo no está entrenado ni validado para producción.
- El valor de pérdida de entrenamiento (≈0,30) no es comparable con métricas de validación de modelos generalistas; no se reportan evaluaciones held-out.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset Nemotron-Math-HumanReasoning: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
- Documentación de `transformers` para modelos causales: https://huggingface.co/docs/transformers/model_doc/auto#automodelforcausallm
