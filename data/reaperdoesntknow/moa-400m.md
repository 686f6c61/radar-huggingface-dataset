# reaperdoesntknow/MoA-400M

## Resumen
MoA-Metric-LM-400M (Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su principal singularidad es que sustituye la atención basada en producto escalar por una atención nativa de métricas (distancias L2, coseno o diag-Mahalanobis), complementada con una codificación posicional propia denominada BlackHoleRoPE y un bloque Mixture-of-Architectures (MoA) que enruta por token entre cuatro cabezas: LocalConv, MetricMHAttention, ChannelMix y MetricMQA.

El modelo está diseñado para entrenarse y ejecutarse en hardware modesto, con especial énfasis en CPU (AVX2/AVX-512), manteniendo compatibilidad total con la librería Transformers. Se entrenó con presupuestos de tokens reducidos (cientos de miles) sobre los conjuntos Agentic-Long-Context-Understanding-QA y MATH-500, según la model card.

Resulta relevante como objeto de investigación sobre atención basada en distancias y sesgos inductivos geométricos, así como para prototipos de asistentes compactos y razonamiento matemático paso a paso en entornos sin GPU. No está pensado para uso en sistemas críticos ni para QA factual a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención nativa de métricas y bloques MoA (Mixture-of-Architectures) con enrutado por token entre LocalConv, MetricMHAttention, ChannelMix y MetricMQA |
| Parametros totales | ~400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parametros activos | no disponible (el enrutado es una mezcla suave por token, no un MoE disperso con recuento publicado) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración admite hasta 2048 |
| Tipos de cuantizacion | no disponible (se menciona inferencia en FP32/BF16/FP16; no se publican pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 según la model card (el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | Pesos compatibles con Transformers (el repositorio ocupa 3,4 GB); no se indica explícitamente safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura sustituye el producto escalar de la atención por puntuaciones de distancia: L2 normalizada por la raíz de la dimensión, coseno escalado o Mahalanobis diagonal por cabeza. Los logits se escalan con un alfa aprendible y se contempla una máscara de poda por radio para eficiencia. La ruta de valores incorpora proyectores Up/Down con compuerta tras la atención. La cabeza MetricMQA comparte proyecciones K/V (multi-query) mientras mantiene múltiples consultas, lo que reduce memoria y mejora el rendimiento.

BlackHoleRoPE aplica rotación unitaria solo a Q/K (preserva normas) y una amplificación de energía acotada a V entre energy_min y energy_max, con modulación opcional por una señal de discrepancia. Los parámetros posicionales se sintetizan desde una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la generalización en longitud. El bloque MoA usa un TokenRouter que mezcla suavemente cuatro cabezas por token, con compuertas multiplicativas por cabeza en (0, 2) alrededor de 1.0 y sesgo opcional del router. El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, mezclados por el router. Un regularizador de desigualdad triangular penaliza violaciones sobre triples aleatorios para mantener la coherencia de las métricas.

El entrenamiento se realizó en CPU en FP32 con AdamW o Adam (beta1=0.9, beta2 entre 0.95 y 0.999), LR coseno o warmup lineal y lotes de [2-4, 512-1024]. Los datos citados son Agentic-Long-Context-Understanding-QA (~256.000 tokens) y MATH-500 (~256.000 tokens), con presupuestos totales de cientos de miles de tokens según la model card. No se mencionan RLHF ni DPO. La model card incluye la etiqueta Convergent y la referencia a convergentintel en las tags.

## Capacidades
- Generación de texto causal y conversacional en formato instrucción.
- Razonamiento matemático paso a paso, orientado por el ajuste sobre MATH-500.
- Comprensión y QA de contexto largo, apoyada en el conjunto Agentic-Long-Context-Understanding-QA.
- Seguimiento de contexto y recuperación dentro de ventanas de 512-1024 tokens, con configuración hasta 2048.
- Compatibilidad con el pipeline text-generation de Transformers y con endpoints_compatible.
- Ejecución en CPU en FP32 con optimizaciones para AVX2 y AVX-512.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Prototipado de asistentes compactos en CPU: el modelo cabe en memoria y se ejecuta sin GPU, lo que permite desplegar un asistente conversacional básico en servidores sin acelerador.
- Investigación sobre atención basada en métricas: sirve como banco de pruebas reproducible para comparar distancias L2, coseno y Mahalanobis frente a atención por producto escalar.
- Estudio de codificación posicional: BlackHoleRoPE permite evaluar generalización en longitud y estabilidad numérica en secuencias más largas que las de entrenamiento.
- Razonamiento matemático formativo: con ejemplos de MATH-500, puede emplearse para generar cadenas de razonamiento paso a paso en entornos educativos o de demostración.
- QA sobre documentos de longitud moderada: con ventanas de 512-1024 tokens, es adecuado para preguntas y respuestas sobre pasajes o informes cortos.
- Análisis de sesgos inductivos geométricos: el regularizador de desigualdad triangular y las compuertas del router permiten estudiar cómo la geometría afecta al entrenamiento.
- Evaluación de eficiencia en inferencia: MetricMQA con K/V compartidos permite medir ahorro de memoria y rendimiento frente a atención multi-cabeza estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente un descenso saludable de la pérdida durante el entrenamiento en secuencias de 512 y 1024 tokens, sin cifras concretas de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,6 GB en FP32 para ~400 M de parámetros, sin contar caché KV ni overhead; en BF16/FP16 se reduce aproximadamente a la mitad.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU. Cualquier GPU con al menos 2-4 GB de VRAM puede ejecutarlo en FP32 o FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060) y en GPUs integradas con memoria suficiente.
- Opciones de despliegue: Transformers con AutoModelForCausalLM y pipeline text-generation; se mencionan accelerate y sentencepiece. No se documentan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles. El entrenamiento se hizo en CPU con AVX2/AVX-512 en FP32, lo que sugiere viabilidad en CPU, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-Metric-LM-400M | ~400 M | 512-1024 entrenamiento; hasta 2048 en config | Atención métrica + MoA + BlackHoleRoPE | Apache-2.0 según model card | Hugging Face (reaperdoesntknow/MoA-400M) |
| GPT-2 355M | 355 M | 1024 | Transformer estándar | MIT | Hugging Face (openai-community/gpt2-medium) |
| SmolLM-360M | ~360 M | 2048 | Transformer estándar | Apache-2.0 | Hugging Face (HuggingFaceTB/SmolLM-360M) |
| Qwen2.5-0.5B | ~494 M | 32.768 | Transformer estándar | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-0.5B) |

Los tres modelos comparables son transformers convencionales con atención por producto escalar. MoA-Metric-LM-400M se diferencia por la atención métrica y el enrutado MoA, pero su contexto de entrenamiento (512-1024) es menor que el de SmolLM-360M o Qwen2.5-0.5B. No hay datos de benchmarks públicos que permitan comparar rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al entrenarse con presupuestos de tokens muy reducidos, es probable que el modelo no haya visto suficiente diversidad lingüística.
- Riesgo de alucinación: alto en QA factual, ya que la model card lo desaconseja explícitamente para QA factual a escala web y dominios que requieran precisión garantizada.
- Limitaciones de contexto: el entrenamiento se centró en 512-1024 tokens; aunque BlackHoleRoPE es extrapolable, la calidad y el throughput más allá de esas longitudes dependen del hardware y los datos.
- Idiomas: no disponibles; no se especifica si el modelo es multilingüe o solo inglés.
- Restricciones de licencia: la model card declara Apache-2.0, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Uso en producción: la model card lo excluye para sistemas críticos de seguridad. No se documentan tool calling, agentes ni cuantizaciones listas para producción.
- Estabilidad numérica: si aparecen NaN o Inf en muestreo, la model card recomienda máscaras aditivas 0/-inf, recorte de logits en filas totalmente enmascaradas y fijar pad_token_id en generate().
- Recuento exacto de parámetros: depende del vocabulario y debe consultarse en config.json; no se publica una cifra cerrada.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Dataset Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA (citado en la model card, sin URL explícita)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
