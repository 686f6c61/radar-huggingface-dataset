# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parámetros (unos 100 millones efectivos por su esquema de mezcla) desarrollado por el usuario reaperdoesntknow. Su interés no reside en el rendimiento como modelo de propósito general, sino en la arquitectura: sustituye la atención por producto escalar clásica por un esquema de "mixture of attentions" (MoA) en el que cada bloque combina cuatro cabezas distintas (convolución local, atención multi-cabeza basada en métricas, atención multi-query métrica y una cabeza de mezcla de canales) y un router por token decide cuáles aplicar. El modelo se publica como material de investigación sobre atención geométricamente consciente, esparsidad estructurada y enrutamiento.

El entrenamiento es deliberadamente modesto: unos 500 000 tokens en total procedentes de dos datasets (nvidia/Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding), ejecutado únicamente en CPU en FP32, con una pérdida final de entrenamiento de aproximadamente 0,30. La longitud de contexto es de 2048 tokens y el tokenizador es el de GPT-2. No ha recibido alineamiento ni ajuste de seguridad.

Es relevante ahora porque propone una alternativa experimental a la atención estándar (atención basada en distancias L2, coseno o Mahalanobis, con poda por bolas y penalización de desigualdad triangular) en un momento en el que la comunidad explora variantes de atención más eficientes y geométricamente interpretables. No obstante, su escala y presupuesto de entrenamiento lo sitúan fuera de cualquier uso productivo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (custom): transformer decoder-only con mezcla de 4 cabezas de atención y HyperFFN |
| Parametros totales | ~185 M (≈100 M efectivos por la mezcla) |
| Parametros activos | no disponible (no es MoE denso; el router selecciona cabezas por token) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta FP32 en entrenamiento; no se listan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch vía `transformers` (repo de 1,3 GB) |
| Tokenizador | GPT-2 (`gpt2`), vocab 50257, `pad_token = eos_token` |
| Dimension del modelo | 768 |
| Numero de capas | 12 |
| Cabezas de atencion | 8 (MHA métrica) + 8 (MQA métrica) |
| FFN oculto | 3072 (HyperFFN con ramas SwiGLU, conv y low-rank) |
| Cache KV | no implementada (la generación recalcula todo el contexto en cada paso) |

## Arquitectura y entrenamiento

Cada bloque de MoA-100M sustituye la atención clásica por cuatro cabezas paralelas: LocalConvHead (convolución 1D depthwise-separable para contexto de corto alcance), MetricMHAttention (atención multi-cabeza donde el peso se calcula como `exp(-α_h · ||q_i - k_j||²)`, con métrica L2, coseno o Mahalanobis diagonal), MetricMQA (multi-query con K/V compartidas en el mismo espacio métrico, más barata) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posición). Un router por token, con capa oculta de 128 y dropout 0,1, decide qué cabezas activar y aplica puertas de características estilo FiLM y sesgos de enrutamiento. La FFN es una HyperFFN con tres ramas (SwiGLU, convolución separable y low-rank) combinadas por un router de rama, estabilizada con LayerScale y DropPath opcional.

El entrenamiento usó unos 500 000 tokens (2 × ~256k) de nvidia/Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding, con AdamW a LR 5e-4, batch de 4, secuencias de hasta 512 tokens, en CPU Intel en FP32. La pérdida final de entrenamiento fue de aproximadamente 0,30. Incluye regularización opcional: penalización de desigualdad triangular sobre tripletas muestreadas para forzar comportamiento de métrica real, y poda por bolas (cada cabeza aprende un origen y un radio; las claves fuera de la bola se enmascaran, generando esparsidad estructurada). No se documenta RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generación de texto causal autoregresiva en inglés, con contexto de hasta 2048 tokens.
- Razonamiento matemático y de sentido común a pequeña escala, condicionado por los datasets de entrenamiento (matemáticas y comprensión de contenido).
- Mezcla adaptativa de mecanismos de atención por token mediante router (capacidad arquitectónica, no una habilidad de usuario final).
- Atención geométricamente interpretable: los pesos se derivan de distancias en un espacio métrico aprendido.
- Esparsidad estructurada por poda de bolas en las claves.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Multilingüe: no; solo inglés.
- Sin modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre atención basada en métricas: reproducir y extender el esquema MoA comparando L2, coseno y Mahalanobis diagonal en tareas controladas de modelado de lenguaje.
- Estudio de routers por token: analizar qué cabezas activa el router en distintos tipos de token (puntuación, cifras, palabras de contenido) para entender el enrutamiento aprendido.
- Experimentos de esparsidad estructurada: evaluar el efecto de la poda por bolas y la penalización de desigualdad triangular sobre la calidad del modelo y la interpretabilidad de las cabezas.
- Prototipado de arquitecturas alternativas: usar el código y la configuración como base para variantes con más capas o contexto mayor antes de escalar.
- Docencia y divulgación: ejemplo didáctico y ejecutable de un transformer no estándar con tokenizador GPT-2 y API de `transformers`.
- Pruebas de integración en `transformers`: validar pipelines de carga, generación determinista y serialización con un `model_type` personalizado (`moa_metric`).
- Análisis de coste de generación sin KV-cache: medir empíricamente el crecimiento lineal del tiempo de generación con la longitud de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (≈0,30) sobre unos 500 000 tokens, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,75 GB para los ~185 M de parámetros, más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En FP16/BF16: en torno a 0,4 GB de pesos; cuantización a 8 bits o 4 bits no está documentada pero sería viable con herramientas estándar.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también A100/H100, aunque no aportan ventaja a esta escala.
- Cabe en CPU: el propio modelo se entrenó en CPU Intel, por lo que la inferencia en CPU es perfectamente viable, aunque lenta sin KV-cache.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM` con `trust_remote_code` si el `model_type` no está en la versión instalada). No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI; la ausencia de KV-cache y el `model_type` personalizado complican su integración en estos motores.
- Latencia y throughput: no disponibles de forma medida; la model card advierte que, al no implementar KV-cache, el tiempo de generación crece linealmente con la longitud total del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (~100 M efectivos) | 2048 | MoA con atención métrica y router por token | Apache-2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer decoder-only clásico | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | Transformer decoder-only clásico | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer decoder-only (Llama) | Apache-2.0 | Hugging Face |

La comparación es solo estructural: MoA-100M no está entrenado para competir en calidad de generación con GPT-2 ni con TinyLlama, dado su presupuesto de ~500 000 tokens frente a miles de millones en los modelos citados. Su valor es arquitectónico y experimental.

## Limitaciones y advertencias

- Entrenado con solo ~500 000 tokens: no es un modelo de propósito general y su calidad de generación será muy limitada fuera de los dominios de sus datasets.
- Sin alineamiento ni ajuste de seguridad: puede producir sesgos, contenido inapropiado o afirmaciones incorrectas.
- Riesgo alto de alucinación por la escasez de datos y la ausencia de ajuste de instrucciones.
- Solo inglés; no hay soporte multilingüe.
- Sin KV-cache: la generación es lenta y escala linealmente con el contexto, lo que desaconseja su uso interactivo.
- `model_type` personalizado (`moa_metric`): puede requerir `trust_remote_code=True` y una versión de `transformers` compatible; no está garantizada la integración con motores de inferencia estándar.
- Contexto limitado a 2048 tokens.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está evaluado para aplicaciones de alto riesgo (médicas, legales, financieras); la propia model card lo declara fuera de alcance.
- Solo 1 like y ~1416 descargas en el momento de la consulta: ecosistema y mantenimiento muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset nvidia/Nemotron-Math-HumanReasoning: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
- Documentación de `transformers` para modelos personalizados: https://huggingface.co/docs/transformers
- Paper, blog o demo adicionales: no disponible
