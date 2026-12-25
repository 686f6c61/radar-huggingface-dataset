# reaperdoesntknow/MoA-400M

## Resumen
MoA-400M (también referido en su model card como MoA-Metric-LM-400M) es un modelo de lenguaje causal compacto de aproximadamente 400 millones de parámetros desarrollado por el usuario reaperdoesntknow. Su rasgo diferencial es que sustituye la atención basada en producto escalar por atención nativa de métricas (puntuaciones L2, coseno o diag-Mahalanobis) y amplía la geometría de secuencia con BlackHoleRoPE, una variante de RoPE aprendible. Resuelve la experimentación con inductivos geométricos alternativos en transformers pequeños, con un diseño pensado para entrenar y ejecutarse en hardware modesto, incluyendo CPU.

El bloque MoA (Mixture-of-Architectures) enruta por token cuatro cabezas: convolución local profunda, atención multi-cabeza métrica, mezclador de canales (MLP) y MQA métrica con K/V compartidas. El modelo se distribuye en formato transformers (safetensors/PyTorch) y es compatible con el pipeline estándar de Hugging Face. Su relevancia radica en ser un banco de pruebas público de atención por distancias y regularización por desigualdad triangular, no en su rendimiento de producción: se ha entrenado con presupuestos de tokens muy reducidos (del orden de cientos de miles).

El repositorio acumula 1.728 descargas y 1 like en el momento de la consulta, con fecha de creación en septiembre de 2025. La licencia indicada en la model card es Apache-2.0, aunque el campo de licencia de Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloque MoA (Mixture-of-Architectures); atención nativa de métricas (L2 / coseno / diag-Mahalanobis) + MetricMQA; FFN HyperFFN (SwiGLU + SepConv1d + ruta low-rank) |
| Parámetros totales | ~400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parámetros activos | No aplica (no es MoE; el router mezcla arquitecturas por token, no expertos) |
| Longitud de contexto | Entrenamiento principal a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No disponible (la model card indica soporte de FP32/BF16/FP16 en inferencia, no cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 según la model card; campo de licencia en HF no disponible |
| Formato de pesos | Repositorio transformers (PyTorch/safetensors presuntamente; la model card solo indica library_name: transformers) |

Otros datos de configuración declarados: 12–24 capas según variante, hidden size ≥ 1024 en la variante de 400 M, head dim divisible por número de cabezas, router por token con soft mixture sobre las cuatro cabezas y gate de sesgo opcional.

## Arquitectura y entrenamiento
La innovación central es la atención métrica: las puntuaciones se calculan por L2 (-||q-k||²/√d), coseno normalizado o Mahalanobis diagonal por cabeza, con logits escalados por un α aprendible y máscara opcional de poda por radio. La variante MetricMQA comparte K y V (proyección única) y conserva las queries multi-cabeza para mejorar throughput y memoria. BlackHoleRoPE aplica rotaciones de módulo unitario solo a Q/K (preservando normas) y una amplificación acotada de energía (energy_min..energy_max) a V, con modulación opcional por una señal de discrepancia; los parámetros se sintetizan a partir de una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la extrapolación de longitud.

El enrutado TokenRouter asigna a cada token pesos sobre {LocalConv, MetricMH, ChannelMix, MetricMQA}, con gates multiplicativos por cabeza en (0, 2) alrededor de 1.0 y sesgo opcional antes del softmax. Un regularizador de desigualdad triangular penaliza sobre tripletas aleatorias las violaciones de la geometría métrica. El entrenamiento de referencia se realizó en CPU (AVX2/AVX-512) en FP32, con AdamW/Adam (β₁=0.9, β₂=0.95–0.999), LR coseno o warmup lineal y batch/seq de [2–4, 512–1024]; no se declara RLHF ni DPO. Los datasets citados incluyen HuggingFaceH4/MATH-500 y akoksal/LongForm en los tags, y Agentic-Long-Context-Understanding-QA (~256.000 tokens) más MATH-500 (~256.000 tokens) en la descripción, con presupuestos de entrenamiento en el orden de cientos de miles de tokens.

## Capacidades
- Generación de texto causal y conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento matemático de estilo paso a paso, orientado por el dataset MATH-500.
- Lectura y QA sobre contexto largo, con seguimiento de contexto según el dataset Agentic-Long-Context-Understanding-QA.
- Enrutado adaptativo por token entre rutas locales, métricas y MQA dentro de cada bloque MoA.
- Compatibilidad con los endpoints de Hugging Face (tag endpoints_compatible) y con transformers/accelerate.
- Ejecución en CPU en FP32, pensada para máquinas AVX2/AVX-512.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Investigación sobre atención métrica: sustituir la atención por distancia y estudiar estabilidad y eficiencia de muestras frente a dot-product en un transformer de 400 M, usando el repositorio como base reproducible.
- Experimentos de extrapolación posicional: evaluar BlackHoleRoPE con secuencias por encima de 1024 tokens para medir degradación de calidad y throughput en distintos hardwares.
- Prototipado de asistentes compactos: generar respuestas conversacionales en entornos con CPU (servidores sin GPU, portátiles), aprovechando la compatibilidad directa con el pipeline de transformers.
- QA de documentos cortos a medios: responder preguntas sobre pasajes de hasta 512–1024 tokens en tareas de lectura y recuperación, con la advertencia de que el modelo no está entrenado para QA factual a escala web.
- Razonamiento matemático académico: reproducir ejercicios paso a paso similares a los de MATH-500 para comparación de recetas de entrenamiento en entornos de bajo presupuesto.
- Benchmark de arquitecturas híbridas: usar el bloque MoA (LocalConv + atención métrica + MLP + MQA) como referencia en estudios de enrutado por token frente a transformers densos de tamaño similar.
- Docencia y pruebas de concepto: demostrar el efecto de la regularización por desigualdad triangular y de los gates por cabeza en la estabilidad del entrenamiento (detección de NaN/Inf y clamps de logits documentados).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente que los logs de entrenamiento mostraban descenso sano de la pérdida a longitudes de 512 y 1024 en ejecuciones en CPU, y que las métricas exactas variarán con el tokenizador, el preprocesado y el optimizador.

## Requisitos de hardware
- VRAM estimada: ~1,6 GB en FP32 para los pesos de 400 M; ~0,8 GB en BF16/FP16. Con contexto de 1024–2048 tokens y caché KV, el consumo añade unas décimas de GB, por lo que la inferencia cabe de sobra en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU (AVX2/AVX-512). Cualquier GPU con ≥ 4 GB (por ejemplo RTX 3050/4060 en adelante, A100, H100) es suficiente, aunque sobredimensionada.
- Consumer GPU: sí, cabe en prácticamente cualquier GPU moderna y también en CPU convencional.
- Opciones de despliegue: transformers (AutoTokenizer/AutoModelForCausalLM) y pipeline de Hugging Face; soporte de accelerate y sentencepiece según las instrucciones de instalación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no aporta cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rasgo diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512–1024 de entrenamiento; config hasta 2048 | Atención por métricas + BlackHoleRoPE + bloque MoA | Apache-2.0 (model card) | Hugging Face (1.728 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables verificables con los que contrastar parámetros, contexto, rendimiento o licencia; cualquier comparación con transformers densos de ~400 M sería especulativa.

## Limitaciones y advertencias
- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens): la calidad esperada en tareas generales es baja frente a modelos entrenados con miles de millones de tokens.
- La model card advierte explícitamente de que el modelo no está destinado a uso en sistemas críticos de seguridad, QA factual a escala web ni dominios que requieran precisión garantizada.
- Riesgo de alucinación alto en conocimiento factual; la evaluación debe hacerse caso por caso antes de cualquier despliegue.
- Longitud de contexto: aunque la configuración permite 2048 tokens, el entrenamiento se centró en 512–1024; el rendimiento más allá de 1024 depende del hardware y los datos.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Licencia: la model card indica Apache-2.0, pero el campo de licencia en Hugging Face no está informado; conviene verificar antes de un uso comercial.
- Estabilidad numérica: la model card documenta riesgos de NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf), si no se hace clamp de logits en filas totalmente enmascaradas o si no se define pad_token_id en generate().
- Se trata de un lanzamiento de investigación con 1 like y sin benchmarks publicados; su madurez para producción no está demostrada.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Dataset Agentic-Long-Context-Understanding-QA (citado en la model card; no se proporciona URL específica en la información disponible)
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
