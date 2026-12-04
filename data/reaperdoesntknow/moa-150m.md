# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M es un modelo de lenguaje causal compacto de aproximadamente 150 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow (Convergent). Su principal particularidad es que sustituye la atención por producto escalar estándar por una atención nativa de métrica (L2, coseno o Mahalanobis diagonal) y añade BlackHoleRoPE, una variante aprendible de RoPE con rotaciones unitarias en Q/K y ganancia de energía acotada en V. El modelo se presenta como apto para entrenamiento e inferencia en CPU (FP32 sobre AVX2/AVX-512), lo que lo sitúa en una categoría poco habitual: investigación de sesgos geométricos en atención con requisitos de hardware mínimos.

La arquitectura incorpora un bloque MoA (Mixture-of-Architectures) con un router por token que mezcla cuatro cabezas: convolución local depthwise, atención multi-cabeza métrica, mezcla de canales (MLP) y atención multi-query métrica con K/V compartidos. El FFN combina SwiGLU, una SepConv1d y una ruta de bajo rango. Se entrenó con presupuestos de tokens modestos (cientos de miles) sobre datasets de contenido, CoT, matemáticas y escritura larga, con SFT adicional.

Es relevante ahora por dos motivos: por un lado, explora una línea de investigación (atención basada en distancias frente a producto escalar) con un coste de cómputo muy bajo; por otro, su licencia Apache-2.0 y su compatibilidad con transformers lo hacen fácilmente reproducible en entornos sin GPU. No obstante, su escala y su volumen de entrenamiento lo limitan a tareas ligeras y a experimentación, no a producción de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (LocalConv, MetricMHAttention, ChannelMix, MetricMQA); FFN HyperFFN (SwiGLU + SepConv1d + ruta de bajo rango) |
| Parametros totales | ~150 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | no disponible (no es MoE; el router MoA mezcla cabezas, no expertos) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantizacion | no disponible (la model card solo menciona FP32 en entrenamiento e inferencia FP32/BF16/FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2.5 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 a 24 capas (según variante) con atención nativa de métrica. Cada cabeza puntúa con L2 (`-||q-k||²/sqrt(d)`), coseno normalizado o Mahalanobis diagonal por cabeza, con logits escalados por un α aprendible y una máscara opcional de poda por radio. La ruta de valores incluye proyectores Up/Down con gating. La atención MetricMQA comparte una única proyección de K y V entre cabezas, lo que reduce memoria y aumenta throughput. BlackHoleRoPE aplica rotaciones de módulo unitario solo a Q/K (preservando normas) y una amplificación de energía acotada en V, con parámetros sintetizados a partir de una base de Fourier pequeña para mejorar la extrapolación de longitud y reducir el tamaño de caché. Un regularizador de desigualdad triangular penaliza violaciones sobre triplas aleatorias para evitar geometrías métricas degeneradas.

El entrenamiento se realizó en CPU en FP32 con AdamW (β₁=0.9, β₂ entre 0.95 y 0.999), LR coseno o warmup lineal, y lotes de [2-4, 512-1024]. Los datasets incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens) y SFT sobre prithivMLmods/Deepthink-Reasoning (~128.512 tokens, pérdida final 0.3200). El presupuesto total de tokens es de cientos de miles, muy por debajo de los estándares actuales, lo que condiciona fuertemente las capacidades resultantes. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con soporte de razonamiento paso a paso (estilo CoT) y matemáticas básicas de tipo escolar.
- Resolución de problemas aritméticos y algebraicos sencillos, entrenado parcialmente sobre MATH-500.
- Escritura de contenido y respuestas de comprensión lectora sobre documentos moderadamente largos (hasta 1024-2048 tokens).
- Conversación multi-turno básica (pipeline `text-generation` y `conversational`).
- Inferencia en CPU en FP32, BF16 o FP16, compatible con `transformers` y `pipeline`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.
- Capacidad multilingüe limitada al inglés; no hay evidencia de rendimiento en otros idiomas.

## Casos de uso

- Asistente compacto en dispositivos sin GPU: el modelo corre en CPU con AVX2/AVX-512 en FP32, lo que permite desplegarlo en portátiles o servidores de bajo coste para respuestas conversacionales breves.
- Investigación sobre atención basada en distancias: sirve como banco de pruebas reproducible para comparar atención métrica (L2, coseno, Mahalanobis) frente a producto escalar en tareas controladas.
- Experimentos con BlackHoleRoPE: su diseño extrapolable y su caché reducida permiten estudiar generalización de longitud y estabilidad numérica en contextos de 512-2048 tokens.
- Tutor de matemáticas elementales: entrenado sobre MATH-500 y Deepthink-Reasoning, puede generar pasos intermedios para problemas aritméticos y algebraicos sencillos en entornos educativos de bajo riesgo.
- Comprensión lectora y resumen de documentos cortos: con contexto de hasta 1024-2048 tokens, adecuado para resumir artículos o responder preguntas sobre textos acotados.
- Generación de texto creativo breve: el dataset DeepWriting-20K y LongWriter-6k permiten producir párrafos y borradores de escritura en inglés.
- Prototipado rápido de pipelines de `transformers`: al ser ligero y Apache-2.0, es útil para validar integraciones (tokenizadores, `pipeline`, `device_map`) antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una pérdida final de SFT de 0.3200 sobre 128.512 tokens del dataset Deepthink-Reasoning, sin métricas estandarizadas (MMLU, HumanEval, GSM8K) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB en FP32 para 150 M de parámetros; ~0,3 GB en FP16/BF16. El repo ocupa 2,5 GB por incluir pesos y posibles checkpoints adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer e incluso en iGPU con suficiente memoria compartida; también en CPU con AVX2/AVX-512.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `pipeline`; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI, y la atención métrica personalizada probablemente requiera código propio.
- Latencia y throughput: no disponibles. La model card indica entrenamiento en CPU con lotes [2-4, 512-1024] y FP32, lo que sugiere velocidades de decodificación del orden de decenas de tokens por segundo en CPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MoA-150M | ~150 M | 512-1024 (hasta 2048) | Apache-2.0 | Atención métrica + BlackHoleRoPE, CPU-first |
| GPT-2 small | 124 M | 1024 | MIT | Referencia clásica de atención por producto escalar, sin router MoA |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Mayor escala y contexto, entrenado con muchos más tokens |
| SmolLM2-135M | 135 M | 8.192 | Apache-2.0 | Alternativa moderna compacta con contexto largo y entrenamiento extensivo |

La comparación es orientativa: no hay benchmarks publicados de MoA-150M que permitan contrastar rendimiento real frente a estas alternativas. La diferencia principal es arquitectónica (atención métrica, router MoA, BlackHoleRoPE) y de filosofía de despliegue (CPU-first), no de escala.

## Limitaciones y advertencias

- Entrenado con un presupuesto de tokens muy reducido (cientos de miles), lo que limita conocimiento factual, fluidez y coherencia en comparación con modelos de tamaño similar entrenados con billones de tokens.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo alto de alucinación en preguntas factuales y de conocimiento general; la model card lo desaconseja explícitamente para QA factual a escala web.
- Contexto efectivo limitado a 512-1024 tokens en entrenamiento; el uso más allá de 2048 no está validado y depende de la extrapolación de BlackHoleRoPE.
- No apto para usos críticos de seguridad ni para dominios que requieran precisión garantizada.
- La atención métrica personalizada puede no ser compatible con herramientas estándar de inferencia optimizada (vLLM, llama.cpp, TGI) sin adaptaciones.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene evaluar el modelo en el dominio concreto antes de desplegarlo.
- Posibles problemas de estabilidad numérica (NaN/Inf) en muestreo si las máscaras no son aditivas 0/-inf o si hay filas totalmente enmascaradas, según advierte la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Dataset QingyiSi/Alpaca-CoT: https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Dataset m-a-p/DeepWriting-20K: https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset prithivMLmods/Deepthink-Reasoning: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
