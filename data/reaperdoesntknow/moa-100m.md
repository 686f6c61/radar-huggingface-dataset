# reaperdoesntknow/MoA-100M

## Resumen

MoAMetricLM-100M es un modelo de lenguaje causal decoder-only de investigación desarrollado por el usuario reaperdoesntknow, que explora una variante arquitectónica denominada Mixture of Attentions (MoA). Sustituye la atención clásica por producto escalar por atención basada en métricas y combina, dentro de cada bloque Transformer, cuatro cabezas distintas (convolución local, atención multi-cabeza métrica, MQA métrica y mezclador de canales) seleccionadas mediante un router por token.

El modelo tiene aproximadamente 185 millones de parámetros totales, de los que unos 100 millones son efectivos por la mezcla y el enrutamiento estructurado. Su ventana de contexto es de 2048 tokens y utiliza el tokenizador GPT-2 con un vocabulario de 50257 entradas. Está entrenado exclusivamente en inglés y con un presupuesto muy reducido (en torno a 500 000 tokens en total, en CPU y en FP32), por lo que no debe considerarse un modelo de propósito general.

Su relevancia es fundamentalmente académica: sirve como banco de pruebas para estudiar atención geométrica, sparsity estructurada mediante poda por bolas y enrutamiento por token en FFN hiperbólicas. La licencia Apache-2.0 y la compatibilidad con la librería Transformers facilitan su reutilización en experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` personalizada, decoder-only con Mixture of Attentions |
| Parametros totales | ~185 M (≈100 M efectivos por la mezcla) |
| Parametros activos | no disponible (el enrutamiento es por token y por cabeza, sin cifra oficial) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch (librería Transformers); repo de 1.3 GB |

Parámetros de configuración relevantes: `vocab_size=50257`, `dim=768`, `num_layers=12`, `attn_heads=8`, `mqa_q_heads=8`, `mixer_hidden=3072`, `ffn_hidden=3072`, `router_hidden=128`, `router_dropout=0.1`, `attn_drop=0.1`, `proj_drop=0.1`. Tokenizador GPT-2 con `pad_token_id=bos_token_id=eos_token_id=50256`.

## Arquitectura y entrenamiento

Cada bloque Transformer incorpora cuatro cabezas de atención alternativas: LocalConvHead (convolución 1D depthwise-separable para contexto a corta distancia), Metric Multi-Head Attention (atención soft-min sobre distancias L2, coseno o Mahalanobis diagonal con la forma `attn_h(i,j) ∝ exp(−α_h·‖q_i − k_j‖²)`), Metric MQA (atención multi-query con K y V compartidas en el mismo espacio métrico, más barata que MHA) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posiciones). Un router por token decide qué cabeza o cabezas activar y aplica puertas de características tipo FiLM y sesgos de router para escalado arriba/abajo. La FFN es una HyperFFN con tres ramas paralelas (SwiGLU MLP, convolución separable y low-rank) combinadas por un router de rama. Se aplican LayerScale y DropPath opcional. Como regularización geométrica opcional hay una penalización de desigualdad triangular sobre ternas muestreadas y una "poda por bolas" en la que cada cabeza aprende un origen y un radio y enmascara las claves fuera de la bola, generando sparsity estructurada.

El entrenamiento se realizó íntegramente en CPU (Intel), en FP32, con AdamW, LR = 5e-4, batch = 4, secuencias ≤ 512 y un total de 500 000 tokens repartidos entre dos conjuntos: `nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding` (unos 256 000 tokens de cada uno). La pérdida final de entrenamiento fue de aproximadamente 0,30. No se documenta RLHF, DPO ni ningún ajuste de alineación o seguridad. No hay caché KV implementada: en cada paso de generación se recalcula todo el contexto.

## Capacidades

- Generación de texto causal en inglés, en modo decoder-only.
- Razonamiento y matemáticas básicas derivadas del dataset Nemotron-Math-HumanReasoning; con el presupuesto de entrenamiento actual el alcance es muy limitado.
- Mezcla dinámica de mecanismos de atención por token (convolución local, atención métrica MHA, atención métrica MQA, mezclador de canal).
- FFN multi-rama con enrutamiento (SwiGLU, convolución separable, low-rank).
- Geometría de atención flexible: métricas L2, coseno o Mahalanobis diagonal seleccionables mediante configuración.
- Sparsity estructurada opcional mediante poda por bolas (origen y radio aprendibles por cabeza).
- No dispone de soporte de *tool calling*, function calling, uso de agentes, modo thinking ni capacidades de visión o audio.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Investigación sobre atención basada en métricas: el modelo sirve como base reproducible para comparar atención por producto escalar frente a atención por L2, coseno o Mahalanobis diagonal en un mismo pipeline de Transformers.
- Estudio de enrutamiento por token: se puede instrumentar el router para analizar qué cabeza (LocalConvHead, MetricMHA, MetricMQA o ChannelMixHead) se activa en distintas posiciones y correlacionarlo con la naturaleza local o global del contexto.
- Experimentos con sparsity estructurada: la poda por bolas permite medir el efecto del radio aprendido y del origen de cada cabeza sobre el coste computacional y la pérdida, útil en trabajos sobre eficiencia de atención.
- Docencia y material divulgativo sobre arquitecturas híbridas: al tener 185 M de parámetros totales y entrenarse en CPU, se puede cargar en una estación de trabajo y exponer variantes de arquitectura sin clustering ni GPU de gran tamaño.
- Prototipado rápido de plugins personalizados de Transformers: el `model_type` `moa_metric` publicado en el repo sirve como ejemplo de implementación de un bloque Transformer con múltiples cabezas combinadas.
- Benchmark de mecanismos de fusión de FFN: las tres ramas de HyperFFN (MLP SwiGLU, convolucional y low-rank) se pueden activar o desactivar para aislar el rendimiento de cada componente en tareas de modelado de lenguaje pequeños.
- Base para experimentos de ajuste fino en un dominio específico en inglés con presupuesto reducido, siempre que se acepte la falta de alineación y el contexto máximo de 2048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente se documenta la pérdida final de entrenamiento (≈0,30) sobre los conjuntos indicados, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 185 M parámetros → del orden de 740 MB de pesos, más activaciones; cabe con holgura en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090, incluso en 8 GB si se procesan secuencias cortas).
- Inferencia en FP16/BF16: aproximadamente 370 MB de pesos; cabe en cualquier GPU con ≥4 GB de VRAM.
- Entrenamiento documentado: exclusivamente en CPU Intel, FP32, con batch=4 y secuencias ≤512, lo que indica un modelo entrenable en recursos modestos.
- Despliegue: carga estándar vía `transformers` (`AutoTokenizer` + `AutoModelForCausalLM`), por lo que puede servirse con Hugging Face TGI; al no haber conversión oficial a GGUF, llama.cpp y Ollama requieren conversión manual previa.
- Latencia y throughput: no disponibles oficialmente. La card advierte que, al no existir caché KV, el coste de generación crece de forma lineal con la longitud total del contexto, por lo que el throughput real será notablemente inferior al de un modelo Transformer equiparable con caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| MoA-100M (este modelo) | ~185 M (≈100 M efectivos) | 2048 | Apache-2.0 | Hugging Face, Transformers | Decoder-only experimental, sin caché KV, entrenado en ~500 k tokens |
| GPT-2 small | 124 M | 1024 | MIT (pesos originales) | Hugging Face, llama.cpp, etc. | Arquitectura estándar con caché KV, entrenado en decenas de miles de millones de tokens |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face, llama.cpp, etc. | Mayor escala y contexto estándar de GPT-2, con tokenizador similar |
| TinyStories-33M / 1B | 33 M / 1B | 512–2048 | MIT/Apache según variante | Hugging Face | Modelos pequeños de dominio restringido con presupuestos de entrenamiento muy distintos |

La comparativa con GPT-2 no es directa: MoA-100M explora arquitecturas de atención alternativas y sparsity estructurada, no optimiza calidad lingüística de propósito general. No se dispone de benchmarks oficiales para respaldar comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card, pero al no existir ajuste de alineación ni de seguridad es esperable que el modelo reproduzca sesgos de sus escasos datos de entrenamiento.
- Riesgo de alucinación: alto, derivado del presupuesto de entrenamiento (~500 000 tokens) y de la ausencia de ajuste instruccional; los textos generados no deben tratarse como informativos.
- Contexto máximo fijado en 2048 tokens; no entrenado para ventanas mayores ni con implementaciones de atención eficiente.
- Sin caché KV: la generación recomputa el contexto completo en cada paso, por lo que el coste en tiempo crece linealmente con la longitud.
- Entrenamiento casi exclusivamente en inglés; no se ha validado su calidad en otros idiomas.
- Entrenado en dos datasets limitados (`nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding`), lo que acota el dominio aprendido.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantía alguna de calidad ni soporte.
- No está pensado para aplicaciones de alto riesgo (médicas, legales o financieras) sin evaluación adicional explícita.
- Compatibilidad de tokenizador delicada: usar `AutoTokenizer.from_pretrained(model_id)`, fijar `pad_token = eos_token` y comprobar que `vocab_size` coincide (50257).
- No es un sustituto de modelos de propósito general: debe utilizarse como modelo de investigación sobre mecanismos de atención y enrutamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento 1: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento 2: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tag "convergentintel" citado en la model card, sin URL proporcionada en la información disponible.
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la búsqueda web.
