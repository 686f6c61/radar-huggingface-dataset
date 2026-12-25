# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también denominado MoA-Metric-LM-150M / Convergent en su model card) es un modelo de lenguaje causal de aproximadamente 150 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su rasgo diferencial es que sustituye la atención por producto escalar estándar por una atención "nativa de métricas": las cabezas puntúan mediante distancias L2, coseno o Mahalanobis diagonal en lugar de productos internos, lo que permite controlar directamente la geometría del espacio de representaciones y, según el autor, estabilizar el entrenamiento y mejorar la eficiencia en muestra.

El modelo incorpora además BlackHoleRoPE, una variante aprendible de RoPE con rotaciones unitarias en Q/K y amplificación acotada de energía en V, así como un bloque MoA (Mixture-of-Architectures) que mezcla por token cuatro cabezas: convolución local, atención multi-cabeza métrica, MLP de mezcla de canales y atención multi-query métrica con K/V compartidas. Está diseñado explícitamente para entrenar e inferir en CPU (FP32, AVX2/AVX-512), lo que lo hace relevante para experimentación de bajo coste y para investigación sobre sesgos inductivos geométricos en lugar de escalado masivo.

La longitud de contexto de entrenamiento es modesta (512-1024 tokens, con configuración que permite hasta 2048), los idiomas soportados son únicamente inglés y la licencia es Apache-2.0. Se trata de un modelo de nicho, orientado a investigación y prototipado, no a producción de alta exigencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención nativa de métricas y bloque MoA (Mezcla de Arquitecturas: LocalConv, MetricMHAttention, ChannelMix, MetricMQA) |
| Parámetros totales | ~150 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parámetros activos | No disponible (no es un MoE en el sentido clásico; el router mezcla cabezas, no expertos FFN) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración admite hasta 2048 |
| Tipos de cuantización | No disponible (la model card menciona FP32 en entrenamiento e inferencia en FP32/BF16/FP16; no se documentan formatos cuantizados como GGUF o GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 2,5 GB con librería transformers; se asume safetensors/PyTorch, no confirmado en la información proporcionada) |

## Arquitectura y entrenamiento

La arquitectura se aparta de la atención estándar de producto escalar. En las cabezas de atención métrica (MH) las puntuaciones se calculan como L2 negativa escalada (`-||q-k||² / sqrt(d)`), coseno normalizado escalado o Mahalanobis diagonal con escala por dimensión y por cabeza. Los logits se escalan mediante un factor α aprendible y existe una máscara opcional de poda por radio. La ruta de valores incluye proyectores Up/Down con compuerta posteriores a la atención. La variante MetricMQA comparte proyecciones de K y V entre cabezas manteniendo las queries multi-cabeza, reduciendo memoria y aumentando el rendimiento.

BlackHoleRoPE aplica rotaciones de módulo unitario únicamente a Q/K (preservando normas y evitando explosiones en los valores) y una amplificación acotada de energía en V entre `energy_min` y `energy_max`, con modulación opcional por una señal de discrepancia. Los parámetros de la codificación posicional se sintetizan a partir de una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la extrapolación de longitud. El bloque MoA usa un TokenRouter que mezcla por token las cuatro rutas (LocalConv, MetricMH, ChannelMix y MetricMQA) mediante softmax, con compuertas multiplicativas por cabeza en el rango (0, 2) y un sesgo de router opcional. El FFN se denomina HyperFFN y combina SwiGLU, SepConv1d y una ruta de bajo rango. Un regularizador de desigualdad triangular (TI) penaliza violaciones métricas sobre triples aleatorios para evitar geometrías degeneradas.

El entrenamiento se realizó en CPU en precisión FP32 con AdamW (β1=0,9, β2 entre 0,95 y 0,999), learning rate coseno o warmup lineal, y lotes de [2-4, 512-1024]. Los presupuestos de tokens son modestos (cientos de miles). Los datasets citados incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens), m-a-p/DeepWriting-20K y una fase SFT sobre prithivMLmods/Deepthink-Reasoning (~128.512 tokens, loss final ~0,3200). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con decodificación muestreada o greedy.
- Razonamiento matemático de estilo paso a paso, entrenado con MATH-500 y datos de "deep think".
- Escritura de contenido largo (LongWriter-6k, DeepWriting-20K), aunque limitada por la ventana efectiva de entrenamiento.
- Preguntas y respuestas conversacionales de un solo turno o pocos turnos (Alpaca-CoT).
- Comprensión de contenido (Intelligent-Content-Understanding) orientada a lectura y extracción.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento en razonamiento paso a paso sugiere capacidad limitada.
- Capacidades multilingües: únicamente inglés.
- Capacidades especiales: atención métrica configurable (L2, coseno, Mahalanobis diagonal), MQA con K/V compartidas, router por token y modo de precisión FP32/BF16/FP16.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo permite comparar directamente cabezas L2, coseno y Mahalanobis diagonal dentro de una misma arquitectura, útil para estudiar estabilidad y eficiencia en muestra con presupuestos reducidos.
- Prototipado de asistentes compactos en CPU: al ejecutarse en FP32 sobre AVX2/AVX-512, sirve para validar pipelines de generación en entornos sin GPU antes de escalar a modelos mayores.
- Generación de pasos matemáticos en entornos educativos de bajo coste: el SFT sobre datos de razonamiento y MATH-500 permite producir explicaciones paso a paso para problemas aritméticos y algebraicos sencillos.
- Experimentos de extrapolación posicional: BlackHoleRoPE está diseñado para generalizar más allá de la longitud de entrenamiento, por lo que el modelo es adecuado para probar técnicas de extensión de contexto en un entorno controlado.
- Benchmarking de regularizadores geométricos: el regularizador TI (desigualdad triangular) puede activarse o desactivarse para medir su impacto en la calidad de las representaciones métricas.
- Generación de texto largo asistida en tareas de escritura: con los datos de LongWriter y DeepWriting, se puede usar para borradores de artículos o documentación técnica en inglés, siempre validando la coherencia más allá de 1024 tokens.
- Educación e investigación reproducible: el repo incluye receta de entrenamiento en CPU, lo que facilita replicar experimentos en máquinas modestas con presupuestos de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una pérdida final de SFT de aproximadamente 0,3200 sobre 128.512 tokens, sin métricas comparativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~0,6 GB de pesos (150 M × 4 bytes), más caché KV y activaciones; en FP16/BF16 aproximadamente la mitad (~0,3 GB de pesos).
- GPU recomendadas: no se especifican; el diseño es CPU-first. Cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: transformers con accelerate y sentencepiece (documentado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible (no se documentan pesos GGUF).
- Latencia y throughput estimados: no disponibles. El autor indica compatibilidad con AVX2/AVX-512 en CPU y entrenamiento viable con lotes [2-4, 512-1024], pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-150M (este modelo) | ~150 M | 512-1024 entrenamiento (hasta 2048 config) | Transformer con atención métrica + MoA + BlackHoleRoPE | Apache-2.0 | Hugging Face (transformers) |
| Alternativas de ~150 M tipo GPT-2/SmolLM | ~124-135 M | 1024-2048 | Transformer estándar con atención por producto escalar | MIT / Apache-2.0 / otras | Hugging Face, llama.cpp, Ollama |
| Alternativas de razonamiento compactas (p. ej. Qwen2.5-0.5B) | ~0,5 B | 32k | Transformer estándar con RoPE | Apache-2.0 | Hugging Face, vLLM, llama.cpp |

No se dispone de comparativas de rendimiento publicadas para MoA-150M frente a estos modelos; la tabla refleja únicamente datos de arquitectura, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al entrenarse solo en inglés y con datasets mixtos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: alto en preguntas factuales; el propio autor advierte que no está pensado para QA factual a escala web.
- Limitaciones de contexto e idioma: ventana efectiva de 512-1024 tokens en entrenamiento (aunque la configuración permita 2048) y soporte exclusivo de inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; el autor declara explícitamente que no es apto para usos críticos de seguridad.
- Caveats para producción: el entrenamiento usó presupuestos de tokens muy reducidos (cientos de miles), por lo que la calidad está lejos de modelos de tamaño similar entrenados con billones de tokens; el repo pesa 2,5 GB, lo que sugiere pesos en FP32 y puede requerir ajustes de formato para despliegue eficiente; la model card advierte de posibles NaN/Inf en muestreo si las máscaras no son aditivas 0/-inf y recomienda limitar logits cuando las filas estén totalmente enmascaradas.
- El bloque MoA y las cabezas métricas son innovaciones de investigación sin validación externa publicada; conviene evaluar empíricamente antes de integrar en flujos de trabajo reales.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Datasets citados: WeMake/Intelligent-Content-Understanding, QingyiSi/Alpaca-CoT, HuggingFaceH4/MATH-500, zai-org/LongWriter-6k, m-a-p/DeepWriting-20K, prithivMLmods/Deepthink-Reasoning (disponibles en Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
