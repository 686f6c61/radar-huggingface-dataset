# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (también referido en su model card como MoA-Metric-LM-400M) es un modelo de lenguaje causal de aproximadamente 400 millones de parámetros desarrollado por el usuario reaperdoesntknow y asociado a la etiqueta "convergentintel". Su principal particularidad es que sustituye la atención por producto escalar estándar por una atención métrica nativa basada en distancias (L2, coseno y Mahalanobis diagonal), junto con un bloque Mixture-of-Architectures (MoA) que enruta cada token entre cuatro cabezas especializadas.

El modelo está diseñado para entrenarse y ejecutarse en hardware modesto, con especial énfasis en CPU (AVX2/AVX-512) en precisión FP32, manteniendo compatibilidad total con la librería Transformers de Hugging Face. Incorpora además BlackHoleRoPE, una variante de codificación posicional con rotaciones unitarias en Q/K y amplificación de energía acotada en V, pensada para mejorar la generalización en longitud y reducir el tamaño de caché.

Su relevancia radica en su carácter de investigación: explora sesgos inductivos geométricos alternativos a la atención estándar y ofrece una implementación ligera y reproducible para estudiar atención basada en distancias. El contexto de entrenamiento es corto (512-1024 tokens, con configuración que permite hasta 2048) y los presupuestos de entrenamiento son reducidos (cientos de miles de tokens), por lo que debe considerarse un modelo experimental más que un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención métrica nativa (L2, coseno, Mahalanobis diagonal), bloque Mixture-of-Architectures (MoA) y BlackHoleRoPE |
| Parametros totales | ~400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parametros activos | No es MoE; el router MoA mezcla cuatro cabezas por token dentro de cada bloque |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantizacion | No disponible (se documenta inferencia en FP32, BF16 y FP16; no se mencionan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según la model card; el campo de licencia del repositorio en Hugging Face figura como no disponible) |
| Formato de pesos | Pesos de Transformers (formato del repositorio: 3.4 GB; no se especifica safetensors de forma explícita) |

## Arquitectura y entrenamiento

La arquitectura se basa en bloques MoA (Mixture-of-Architectures) de 12 a 24 capas según la variante, con tamaño oculto de al menos 1024 en la variante de 400 M. Cada bloque contiene cuatro cabezas que un router por token mezcla de forma suave: LocalConv (convolución depthwise local al token), MetricMHAttention (atención multi-cabeza métrica), ChannelMix (MLP) y MetricMQA (atención multi-query con K/V compartidas). La atención métrica puntúa con L2, coseno o Mahalanobis diagonal, con logits escalados por un alfa aprendible y un posible enmascarado por radio para eficiencia. La FFN es una HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, mezcladas por el router. BlackHoleRoPE aplica rotaciones unitarias a Q/K y una amplificación de energía acotada a V, con parámetros sintetizados desde una base de Fourier pequeña. Un regularizador de desigualdad triangular penaliza violaciones sobre triples aleatorios para mantener la coherencia geométrica de las cabezas métricas.

El entrenamiento se realizó en CPU en FP32 con AdamW o Adam (beta1=0.9, beta2=0.95-0.999), learning rate coseno o warmup lineal, y lotes de 2-4 secuencias de 512-1024 tokens. Los datasets citados en la model card son Agentic-Long-Context-Understanding-QA (preguntas de lectura y recuperación de largo alcance, ~256 000 tokens) y MATH-500 (prompts matemáticos para razonamiento paso a paso, ~256 000 tokens); las etiquetas del repositorio mencionan además HuggingFaceH4/MATH-500 y akoksal/LongForm. Los presupuestos de entrenamiento son reducidos (cientos de miles de tokens) y no se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto causal en inglés (idiomas adicionales no documentados).
- Razonamiento matemático paso a paso, orientado por el uso de MATH-500 en el entrenamiento.
- Comprensión de contexto largo y preguntas de recuperación, ejercitadas con Agentic-Long-Context-Understanding-QA.
- Conversación multi-turno básica (etiqueta "conversational").
- Compatibilidad con la API de Transformers: AutoModelForCausalLM, AutoTokenizer y pipeline de text-generation.
- Ejecución en CPU en FP32, con soporte de inferencia en BF16 y FP16.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo permite experimentar con cabezas L2, coseno y Mahalanobis diagonal y con el regularizador de desigualdad triangular en un entorno reproducible y ligero.
- Estudio de enrutado por token en arquitecturas híbridas: el router MoA sobre LocalConv, MetricMH, ChannelMix y MetricMQA sirve para analizar cómo se distribuyen los tokens entre operaciones locales, de atención y de mezcla de canales.
- Prototipado educativo de modelos de lenguaje en CPU: con ~400 M de parámetros y FP32, se puede ejecutar en portátiles con AVX2/AVX-512 para demostraciones de generación de texto y ajuste fino a pequeña escala.
- Evaluación de generalización en longitud con BlackHoleRoPE: útil para medir el comportamiento más allá de 1024 tokens (hasta 2048 según configuración) en tareas de lectura y QA.
- Generación de razonamiento matemático elemental: adecuado para probar cadenas de razonamiento en problemas de tipo MATH-500 en un entorno de bajo coste.
- Banco de pruebas para comparar atención métrica frente a atención por producto escalar: permite aislar el efecto de la geometría de las puntuaciones en el entrenamiento y la estabilidad numérica.
- Base para ajuste fino experimental en dominio con recursos limitados: su tamaño reducido facilita iteraciones rápidas en tareas de conversación o QA de contexto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los registros de entrenamiento mostraron un descenso saludable de la pérdida en longitudes de 512 y 1024 tokens en ejecuciones en CPU, y que las métricas exactas variarán según tokenizador, preprocesado y optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP32 para ~400 M de parámetros, más el coste de la caché KV; alrededor de 0,8 GB en BF16/FP16.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente (por ejemplo, RTX 3050, RTX 4060, T4).
- Cabida en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, con margen amplio.
- Ejecución en CPU: es el modo documentado y recomendado por el autor, en FP32 sobre máquinas con AVX2/AVX-512.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y pipeline), con accelerate para gestión de dispositivos; no se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512-1024 en entrenamiento; hasta 2048 en configuración | Atención métrica + MoA + BlackHoleRoPE | Apache-2.0 (según model card) | Hugging Face, Transformers |
| GPT-2 (small/medium) | 124 M / 355 M | 1024 | Transformer estándar con atención por producto escalar | MIT | Hugging Face, ampliamente soportado |
| Pythia-410M | 410 M | 2048 | Transformer estándar (GPT-NeoX) | Apache-2.0 | Hugging Face, EleutherAI |
| SmolLM-360M | 360 M | 2048 | Transformer estándar moderno | Apache-2.0 | Hugging Face |

La comparación se limita a parámetros, contexto y licencia porque no hay benchmarks publicados para MoA-400M; los modelos alternativos citados tienen evaluaciones públicas, pero no se dispone de datos comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con entrenamiento muy reducido (cientos de miles de tokens): el conocimiento factual y la fluidez serán limitados frente a modelos entrenados con billones de tokens.
- Riesgo elevado de alucinación en preguntas factuales; la model card desaconseja explícitamente su uso para QA factual a escala web.
- Contexto efectivo corto: entrenado a 512-1024 tokens; aunque BlackHoleRoPE es extrapolable, la calidad y el rendimiento más allá de esas longitudes no están garantizados.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingües.
- No apto para usos críticos de seguridad ni dominios que requieran precisión garantizada.
- La licencia figura como Apache-2.0 en la model card, pero el campo de licencia del repositorio en Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- No hay pesos cuantizados publicados ni soporte documentado en motores de inferencia optimizados (vLLM, llama.cpp, Ollama), lo que limita el despliegue en producción.
- El autor advierte de posibles NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf) o si no se fija pad_token_id en generate().
- Sin datos de benchmarks ni de sesgos evaluados; se recomienda evaluación propia antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset akoksal/LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Dataset yzhuang/Agentic-Long-Context-Understanding-QA (citado en la model card): https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
