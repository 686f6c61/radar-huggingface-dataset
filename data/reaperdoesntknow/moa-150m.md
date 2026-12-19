# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también denominado MoA-Metric-LM-150M) es un modelo de lenguaje causal de aproximadamente 150 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado bajo el paraguas de "Convergent". Su rasgo diferencial es que sustituye la atención por producto escalar estándar por una atención "métrica" que puntúa las relaciones entre tokens mediante distancias (L2, coseno o Mahalanobis diagonal), y combina cuatro cabezas por bloque en un bloque Mixture-of-Architectures (MoA) con enrutamiento por token.

El modelo está diseñado explícitamente para entrenamiento e inferencia en hardware modesto, con especial énfasis en CPU (FP32 sobre AVX2/AVX-512), y es totalmente compatible con la librería `transformers` de Hugging Face. Incorpora una variante propia de codificación posicional llamada BlackHoleRoPE y un regularizador de desigualdad triangular para mantener la coherencia geométrica de las cabezas métricas.

Es relevante ahora como pieza de investigación reproducible sobre sesgos inductivos geométricos y alternativas a la atención clásica, no como modelo de producción: su presupuesto de entrenamiento es muy reducido (cientos de miles de tokens) y su contexto efectivo se limita a 512-1024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención métrica (L2 / coseno / Mahalanobis diagonal), bloque MoA con router por token y BlackHoleRoPE |
| Parámetros totales | ~150 M (el recuento exacto depende del vocabulario; consultar `config.json`) |
| Parámetros activos | No es MoE denso; el bloque MoA mezcla cuatro cabezas por token (LocalConv, MetricMHAttention, ChannelMix, MetricMQA) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No disponible (se menciona soporte de inferencia en FP32/BF16/FP16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos de `transformers` (safetensors/PyTorch); tamaño del repo 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 a 24 capas (según variante) con dimensión oculta de al menos 1024 en la variante de 400 M, y dimensión de cabeza divisible por el número de cabezas. Cada bloque MoA contiene cuatro cabezas mezcladas mediante un router token a token con pesos softmax: LocalConv (convolución depthwise local), MetricMHAttention (atención multi-cabeza métrica), ChannelMix (MLP) y MetricMQA (multi-query con K/V compartidas). La atención métrica puntúa con L2 (`-||q-k||² / sqrt(d)`), coseno normalizado o Mahalanobis diagonal por cabeza, con logits escalados por un α aprendible y una máscara opcional de poda por radio. BlackHoleRoPE aplica rotación unitaria solo a Q/K (preservando normas) y una amplificación de energía acotada a V; sus parámetros se sintetizan desde una base de Fourier pequeña. Un regularizador de desigualdad triangular penaliza violaciones métricas sobre triples aleatorios. El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, también mezclados por el router.

El entrenamiento se realizó en CPU en FP32 con AdamW/Adam (β₁=0,9, β₂=0,95-0,999), LR coseno o warmup lineal y lotes de [2-4, 512-1024]. Los datasets declarados son WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens), m-a-p/DeepWriting-20K y una fase SFT con prithivMLmods/Deepthink-Reasoning (~128.512 tokens, pérdida final 0,3200). No se documenta RLHF ni DPO. El presupuesto total de entrenamiento es del orden de cientos de miles de tokens, muy por debajo de los modelos de su tamaño entrenados a escala web.

## Capacidades

- Generación de texto autoregresiva en inglés con modo conversacional.
- Razonamiento matemático de estilo paso a paso (entrenado con MATH-500 y datos de tipo "deepthink").
- Escritura de contenido largo y comprensión de contenido (LongWriter-6k, Intelligent-Content-Understanding).
- Instrucciones generales y diálogo (Alpaca-CoT, SFT).
- Compatible con el pipeline `text-generation` y con `AutoModelForCausalLM` de `transformers`.
- Endpoints compatibles según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre atención métrica: el modelo sirve como banco de pruebas reproducible para comparar atención por distancias (L2, coseno, Mahalanobis) frente a producto escalar en un presupuesto de cómputo reducido, ejecutable en CPU.
- Experimentos de generalización de longitud: BlackHoleRoPE está diseñado para extrapolar más allá de las longitudes de entrenamiento, por lo que es útil para estudiar el comportamiento posicional en secuencias de 1024-2048 tokens.
- Prototipado de asistentes compactos en local: con ~150 M de parámetros y FP32 en CPU, permite iterar sobre prompts y flujos conversacionales sin GPU.
- Evaluación de regularizadores geométricos: el regularizador de desigualdad triangular se puede activar o desactivar para medir su efecto en la estabilidad del entrenamiento y en la calidad de las representaciones.
- Docencia y divulgación: implementación autocontenida y ligera que ilustra cómo se construye un bloque Mixture-of-Architectures con router por token y FFN híbrido.
- Generación de texto corto en entornos sin acelerador: resúmenes, respuestas a preguntas sencillas y borradores de texto en inglés, siempre con validación humana por la limitada escala de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una pérdida final de SFT de 0,3200 sobre 128.512 tokens con prithivMLmods/Deepthink-Reasoning, sin métricas comparativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en FP32 para 150 M de parámetros (sin contar caché KV ni activaciones); ~0,3 GB en FP16/BF16. El repositorio ocupa 2,5 GB, lo que sugiere que puede contener checkpoints adicionales o la variante de mayor tamaño.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con AVX2/AVX-512. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada para el tamaño de 150 M.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: `transformers` (con `accelerate` y `sentencepiece`), pipeline `text-generation`, y endpoints compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el entrenamiento se ejecutó en CPU en FP32 con secuencias de 512-1024, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MoA-150M | ~150 M | 512-1024 (hasta 2048 en config) | Apache-2.0 | Atención métrica, MoA, BlackHoleRoPE; entrenamiento muy reducido |
| GPT-2 small | 124 M | 1024 | MIT | Referencia clásica de tamaño similar; entrenado a escala web |
| Qwen2.5-0.5B | ~500 M | 32.768 | Apache-2.0 | Mayor tamaño y contexto; entrenamiento a gran escala |
| SmolLM-135M | 135 M | 2048 | Apache-2.0 | Entrenado con billones de tokens; orientado a producción ligera |

La comparación debe interpretarse con cautela: MoA-150M prioriza la experimentación arquitectónica sobre el rendimiento bruto, y su presupuesto de entrenamiento es órdenes de magnitud inferior al de los modelos de referencia de su tamaño.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy limitado (cientos de miles de tokens): cabe esperar conocimiento factual escaso y alta tasa de alucinación en preguntas abiertas.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto efectivo de 512-1024 tokens; aunque la configuración permite 2048, la calidad más allá de las longitudes de entrenamiento no está garantizada.
- El autor declara explícitamente que no es apto para usos críticos de seguridad, QA factual a escala web ni dominios que requieran precisión garantizada.
- No se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de benchmarks y de validación en producción desaconseja su despliegue sin evaluación previa.
- La model card menciona posibles NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf) o si no se recortan los logits en filas totalmente enmascaradas.
- El repositorio referencia una variante "MoA-400M" en el ejemplo de pipeline, lo que puede generar confusión sobre qué checkpoint corresponde a cada tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Dataset QingyiSi/Alpaca-CoT: https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Dataset m-a-p/DeepWriting-20K: https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset prithivMLmods/Deepthink-Reasoning: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
