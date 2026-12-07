# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (publicado bajo el nombre MoA-Metric-LM-150M Convergent) es un modelo de lenguaje causal compacto de aproximadamente 150 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow. Su propuesta diferencial no es el rendimiento bruto, sino la arquitectura: sustituye la atención de producto escalar estándar por una atención "métrica" basada en distancias (L2, coseno o Mahalanobis diagonal) y añade un esquema posicional propio denominado BlackHoleRoPE, junto con un bloque Mixture-of-Architectures que enruta cada token entre cuatro cabezas especializadas.

El modelo está pensado para entrenar y ejecutar en hardware modesto, con especial énfasis en CPU (FP32 sobre AVX2/AVX-512), y se distribuye con licencia Apache-2.0. Está orientado a investigación sobre sesgos inductivos geométricos y atención basada en distancias, además de servir como asistente compacto para tareas de lectura, QA y razonamiento matemático de estilo paso a paso.

Es relevante ahora porque explora una línea alternativa a la atención tradicional en un momento en que la eficiencia y la estabilidad del entrenamiento en modelos pequeños son áreas activas de experimentación. No obstante, conviene subrayar que se trata de un modelo de investigación con presupuestos de entrenamiento reducidos (cientos de miles de tokens), no de un modelo de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención métrica (L2/coseno/Mahalanobis diagonal), bloque Mixture-of-Architectures (LocalConv, MetricMHAttention, ChannelMix, MetricMQA) y BlackHoleRoPE |
| Parametros totales | ~150 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | No es MoE denso; el router mezcla cuatro cabezas por token de forma suave (no se especifica conteo activo) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; inferencia en FP32/BF16/FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors vía transformers (repo de 2,5 GB) |

## Arquitectura y entrenamiento

La arquitectura sustituye la puntuación por producto escalar de la atención multi-cabeza por puntuaciones de distancia: L2 (-||q-k||² / sqrt(d)), coseno normalizado y escalado, o Mahalanobis diagonal con escala por dimensión y cabeza. Los logits se escalan con un alfa aprendible y se ofrece una máscara opcional de poda por radio para eficiencia. La ruta de valores incluye proyectores Up/Down con gating. Además, la variante MetricMQA comparte proyecciones de K y V (multi-query) manteniendo las queries multi-cabeza, lo que reduce memoria y mejora el throughput. El bloque MoA incorpora un TokenRouter que mezcla suavemente, token a token, cuatro cabezas: LocalConv (convolución depthwise local), MetricMHAttention, ChannelMix (MLP) y MetricMQA.

El esquema posicional BlackHoleRoPE aplica rotación de módulo unitario solo a Q y K (preservando normas), mientras que V recibe una amplificación de energía acotada entre energy_min y energy_max, opcionalmente modulada por una señal de discrepancia. Los parámetros se sintetizan desde una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la extrapolación de longitud. Se añade un regularizador de desigualdad triangular (TI) que penaliza violaciones sobre tripletas aleatorias para evitar geometrías métricas degeneradas. El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, mezclados por el router.

El entrenamiento se realizó en CPU en FP32 con AdamW/Adam (beta1=0,9; beta2 entre 0,95 y 0,999), LR coseno o warmup lineal, y lotes de [2-4, 512-1024]. Los datos provienen de WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens) y una fase SFT con prithivMLmods/Deepthink-Reasoning (~128.512 tokens, pérdida final 0,3200). El presupuesto total de tokens es de cientos de miles, muy por debajo de los estándares de modelos de escala comparable.

## Capacidades

- Generación de texto causal en inglés con decodificación por muestreo (top-p, temperatura) o greedy.
- Razonamiento matemático de estilo paso a paso, orientado por el dataset MATH-500 y la fase SFT de razonamiento.
- Lectura y QA sobre contexto moderado (512-1024 tokens de entrenamiento, hasta 2048 en configuración).
- Escritura de contenido y redacción larga, apoyada en LongWriter-6k y DeepWriting-20K.
- Conversación multi-turno básica (pipeline conversational declarado en los tags).
- Compatibilidad con el ecosistema transformers (AutoModelForCausalLM, pipeline de text-generation) y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo sirve como banco de pruebas reproducible en CPU para comparar atención métrica frente a producto escalar, gracias a sus cabezas L2, coseno y Mahalanobis conmutables y al regularizador TI.
- Estudio de esquemas posicionales: BlackHoleRoPE permite experimentar con extrapolación de longitud y estabilidad numérica de Q/K en entornos de recursos limitados.
- Asistente compacto en dispositivos sin GPU: al ejecutarse en FP32 sobre AVX2/AVX-512, puede desplegarse en servidores de CPU o portátiles para tareas de generación de texto de baja exigencia.
- Prototipado rápido de pipelines de generación: su integración directa con transformers y pipeline permite validar flujos de inferencia antes de migrar a modelos mayores.
- Razonamiento matemático elemental: con prompts de estilo "Reasoning:", puede resolver ecuaciones simples y problemas aritméticos de pocos pasos, útil como ejemplo didáctico.
- Generación de texto y redacción breve: adecuado para borradores y resúmenes de documentos cortos dentro de su ventana de contexto.
- Educación e investigación docente: sirve para ilustrar arquitecturas alternativas (MoA, atención métrica) en cursos y talleres sin requerir clústeres GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una pérdida final de SFT de 0,3200 sobre 128.512 tokens, sin métricas estandarizadas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en FP32 para 150 M de parámetros; ~0,3 GB en BF16/FP16 (sin contar caché KV ni overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo está diseñado prioritariamente para CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (GTX 1050 Ti en adelante, RTX 3060, RTX 4090, etc.), aunque el autor lo optimiza para CPU.
- CPU: FP32 sobre AVX2/AVX-512; el entrenamiento de referencia se realizó íntegramente en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM, pipeline), accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MoA-150M | ~150 M | 512-2048 | Apache-2.0 | Atención métrica, BlackHoleRoPE, MoA, orientado a CPU |
| SmolLM2-135M | 135 M | 8192 | Apache-2.0 | Transformer estándar, entrenado con billones de tokens, disponible en GGUF |
| Qwen2.5-0.5B | 494 M | 32768 | Apache-2.0 | Mayor escala y contexto, multilingüe, ampliamente desplegable |
| GPT-2 small | 124 M | 1024 | MIT | Referencia histórica, solo inglés, sin instrucciones |

La comparación de rendimiento con estos modelos no está disponible porque MoA-150M no publica benchmarks. La diferencia principal es arquitectónica y de propósito: MoA-150M es un vehículo de investigación, mientras que las alternativas están orientadas a uso general con entrenamiento a gran escala.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens), lo que limita gravemente la calidad factual y la coherencia frente a modelos entrenados con billones de tokens.
- Riesgo elevado de alucinación en QA factual y en dominios especializados; el propio autor desaconseja su uso para QA factual a escala web.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto efectivo limitado a 512-1024 tokens en entrenamiento; el rendimiento más allá de esas longitudes depende del hardware y los datos, pese a la extrapolabilidad teórica de BlackHoleRoPE.
- No apto para usos críticos de seguridad ni para dominios que exijan precisión garantizada.
- No se documentan sesgos específicos ni evaluaciones de alineación o seguridad.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su despliegue en producción sin evaluación exhaustiva.
- La model card menciona variantes (400 M) y ejemplos de código que referencian otros repositorios; conviene verificar el config.json del repositorio concreto antes de usarlo.
- El nombre del modelo y la variante pueden inducir a confusión (MoA-150M frente a MoA-Metric-LM-150M); el ejemplo de pipeline de la model card apunta a un repositorio distinto.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Dataset QingyiSi/Alpaca-CoT: https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Dataset m-a-p/DeepWriting-20K: https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset prithivMLmods/Deepthink-Reasoning: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
