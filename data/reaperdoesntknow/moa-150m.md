# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (publicado en Hugging Face como MoA-Metric-LM-150M) es un modelo de lenguaje causal de aproximadamente 150 millones de parámetros desarrollado por el usuario reaperdoesntknow. Su propuesta principal es sustituir la atención por producto escalar estándar por una atención "métrica" basada en distancias (L2, coseno o Mahalanobis diagonal), combinada con una variante propia de codificación posicional denominada BlackHoleRoPE. El modelo está pensado para entrenar y ejecutarse en hardware modesto, incluso en CPU con instrucciones AVX2/AVX-512, manteniendo compatibilidad con la librería transformers.

La arquitectura incorpora bloques MoA (Mixture-of-Architectures) con un router por token que mezcla cuatro cabezas: una convolución local, atención multi-cabeza métrica, un MLP de mezcla de canales y una atención multi-query métrica con K/V compartidas. Este diseño busca estabilidad numérica y eficiencia de muestra en el entrenamiento, así como un consumo de memoria reducido.

El modelo se distribuye bajo licencia Apache 2.0, está orientado a texto en inglés y se posiciona como una pieza de investigación sobre sesgos geométricos en atención más que como un modelo de producción. Su contexto de entrenamiento se sitúa entre 512 y 1024 tokens, con una configuración que permite hasta 2048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención métrica (L2 / coseno / Mahalanobis diagonal), bloques MoA y BlackHoleRoPE |
| Parametros totales | ~150 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parametros activos | No es MoE; el router MoA mezcla cuatro cabezas por token, pero no hay expertos con parámetros activos separados |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; inferencia en FP32, BF16 y FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con transformers (safetensors/PyTorch); el repo ocupa 2.5 GB |

## Arquitectura y entrenamiento

El modelo emplea una pila de 12 a 24 capas (según la variante) con tamaño oculto de al menos 1024 en la variante de 400 M. Cada bloque MoA contiene un router por token que asigna pesos suaves a cuatro cabezas: LocalConv (convolución depthwise local), MetricMHAttention (atención multi-cabeza con puntuaciones por distancia), ChannelMix (MLP) y MetricMQA (multi-query con K/V compartidas). La FFN se denomina HyperFFN y combina un MLP SwiGLU, una convolución separable 1D y una ruta de bajo rango, todo mezclado por el router.

La atención métrica calcula puntuaciones mediante L2 negativa escalada, coseno normalizado o Mahalanobis diagonal por cabeza, con un escalado logarítmico aprendible y una posible máscara de poda por radio. BlackHoleRoPE aplica rotaciones de módulo unitario solo a Q y K (preservando normas) y una amplificación de energía acotada a V, con parámetros sintetizados a partir de una base de Fourier pequeña para reducir la caché y mejorar la generalización en longitud. Se añade un regularizador de desigualdad triangular (TI) sobre triples aleatorios para evitar geometrías degeneradas.

El entrenamiento se realizó en CPU en FP32 con AdamW/Adam, batch de 2–4 y secuencias de 512–1024, sobre presupuestos de cientos de miles de tokens. Los datasets citados incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens) y una fase SFT con prithivMLmods/Deepthink-Reasoning (loss final 0.3200, 128.512 tokens). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con compatibilidad completa con transformers (AutoModelForCausalLM y pipeline).
- Razonamiento matemático de estilo paso a paso, entrenado parcialmente con MATH-500 y Deepthink-Reasoning.
- Lectura y respuesta sobre contexto medio (hasta 1024–2048 tokens según configuración).
- Escritura y generación de contenido largo, apoyada por el dataset LongWriter-6k.
- Instrucciones conversacionales y de formato, gracias a la fase SFT.
- Inferencia en CPU en FP32 con buen rendimiento en máquinas AVX2/AVX-512.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente compacto en local: el modelo cabe en CPU y en GPUs de gama baja, por lo que puede desplegarse como asistente de texto en entornos sin acelerador dedicado, usando el pipeline de transformers con device_map="cpu".
- Investigación sobre atención basada en distancias: sirve como banco de pruebas para estudiar atención L2, coseno y Mahalanobis, el regularizador TI y BlackHoleRoPE en comparación con atención por producto escalar.
- Experimentos de destilación y ajuste fino: con 150 M de parámetros y licencia Apache 2.0, es viable afinarlo en una sola GPU consumer para tareas concretas de dominio en inglés.
- Respuesta a preguntas sobre documentos cortos: su contexto de 512–1024 tokens permite resumir o responder sobre correos, notas o fragmentos técnicos, siempre con verificación humana.
- Generación de texto creativo y redacción asistida: la inclusión de LongWriter-6k y DeepWriting-20K en el entrenamiento lo hace adecuado para borradores y textos de extensión media en inglés.
- Educación y práctica de razonamiento matemático: puede generar cadenas de razonamiento para problemas sencillos de álgebra, útil en entornos de demostración o docencia, no en evaluación automática de alto riesgo.
- Prototipado rápido de pipelines de NLP: al ser compatible con transformers y ejecutable en CPU, permite validar integraciones (tokenización, generación, evaluación) antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una loss final de SFT de 0.3200 sobre 128.512 tokens en la fase de ajuste con Deepthink-Reasoning, sin comparativas con MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en FP32 para 150 M de parámetros, más overhead de activaciones y caché KV; en BF16/FP16 se reduce a unos 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para inferencia; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente, aunque el modelo está optimizado para CPU.
- Cabe en GPUs consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: transformers (AutoModelForCausalLM y pipeline), accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser una arquitectura personalizada es probable que requiera código propio.
- Latencia y throughput: no disponibles; el autor indica que el entrenamiento en CPU con AVX2/AVX-512 mostró una pérdida descendente saludable, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-150M | ~150 M | 512–2048 | Apache 2.0 | Hugging Face (transformers) | Atención métrica y BlackHoleRoPE; orientado a CPU e investigación |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face, ampliamente soportado | Arquitectura transformer estándar; ecosistema maduro |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face | Entrenado con más datos y con soporte en herramientas estándar |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face | Mayor tamaño y contexto; mejor rendimiento general esperado |

No se dispone de comparativas de rendimiento publicadas entre MoA-150M y estos modelos; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado con presupuestos de tokens muy reducidos (cientos de miles), muy por debajo de los estándares actuales; el conocimiento factual y la fluidez general serán limitados.
- Riesgo elevado de alucinación en preguntas factuales y de conocimiento del mundo.
- Solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto efectivo de 512–1024 tokens; aunque la configuración permita 2048, la calidad más allá de la longitud de entrenamiento no está garantizada.
- Arquitectura no estándar (atención métrica, MoA, BlackHoleRoPE): puede no ser compatible con herramientas de inferencia optimizadas como vLLM, llama.cpp u Ollama sin trabajo adicional.
- El autor advierte explícitamente que no es apto para usos críticos de seguridad, QA factual a escala web ni dominios que requieran precisión garantizada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluación de sesgos hace recomendable una validación propia antes de producción.
- No se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Dataset QingyiSi/Alpaca-CoT: https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Dataset m-a-p/DeepWriting-20K: https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset prithivMLmods/Deepthink-Reasoning: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
