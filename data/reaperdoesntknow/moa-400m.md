# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (publicado por el autor bajo el nombre MoA-Metric-LM-400M) es un modelo de lenguaje causal de aproximadamente 400 millones de parametros desarrollado por el usuario independiente reaperdoesntknow, vinculado al proyecto Convergent. Su propuesta central es sustituir la atencion por producto escalar propia de los transformers clasicos por una atencion nativa de metrica (metric-native attention), donde las cabezas puntuan mediante distancias L2, coseno o Mahalanobis diagonal en lugar de productos internos. Sobre esa base incorpora BlackHoleRoPE, una variante aprendible y numericamente estable de RoPE, y un bloque MoA (Mixture-of-Architectures) que enruta cada token entre cuatro cabezas especializadas.

El modelo esta disenado explicitamente para entrenar y ejecutarse en hardware modesto, con enfasis en CPU (AVX2/AVX-512) y precision FP32, manteniendo compatibilidad total con la libreria Transformers de Hugging Face. Su ventana de contexto practica es corta: el entrenamiento se realizo principalmente a 512-1024 tokens, aunque la configuracion admite hasta 2048. Los presupuestos de entrenamiento son reducidos (cientos de miles de tokens en total entre los dos datasets empleados), por lo que debe interpretarse como una pieza de investigacion sobre sesgos inductivos geometricos mas que como un modelo de produccion.

Es relevante ahora porque explora una linea alternativa a la atencion estandar (distancias en lugar de productos escalares, regularizacion por desigualdad triangular, RoPE con modulacion de energia en valores) en un formato ligero y facil de inspeccionar. Para desarrolladores e investigadores interesados en arquitecturas experimentales de bajo coste, ofrece un punto de partida reproducible en CPU sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion nativa de metrica (L2, coseno, Mahalanobis diagonal), bloque MoA con enrutado por token y BlackHoleRoPE |
| Parametros totales | ~400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parametros activos | No aplica (no es MoE; el enrutado MoA mezcla cabezas, no expertos con parametros separados) |
| Longitud de contexto | Entrenado a 512-1024 tokens; la configuracion admite hasta 2048 |
| Tipos de cuantizacion | Entrenamiento en FP32; inferencia en FP32, BF16 y FP16. No se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 segun la model card (el campo de licencia del repo en Hugging Face figura como no disponible) |
| Formato de pesos | safetensors/PyTorch via Transformers (repo de 3,4 GB) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 12-24 capas segun la variante, con tamano oculto de al menos 1024 en la version de 400 M y dimension de cabeza divisible por el numero de cabezas. Cada bloque MoA incorpora un enrutador por token que combina suavemente cuatro cabezas: LocalConv (convolucion depthwise local al token), MetricMHAttention (atencion multi-cabeza con puntuacion por distancia), ChannelMix (MLP) y MetricMQA (multi-query con K/V compartidas). La FFN, denominada HyperFFN, combina un MLP SwiGLU, una SepConv1d y una ruta de bajo rango, tambien mezcladas por el enrutador. La atencion metrica escala los logits con un alfa aprendible y admite una mascara de poda por radio; la ruta de valores incorpora proyectores Up/Down con compuerta.

BlackHoleRoPE aplica rotacion de modulo unitario solo a Q/K (preservando normas y evitando desbordamiento de valores) y una amplificacion de energia acotada en V entre energy_min y energy_max, opcionalmente modulada por una senal de discrepancia. Los parametros posicionales se sintetizan desde una base de Fourier pequena, lo que reduce el cache y favorece la generalizacion en longitud. Se anade un regularizador de desigualdad triangular que penaliza violaciones sobre tripletas aleatorias para mantener la coherencia geometrica de las cabezas metricas.

El entrenamiento se realizo en CPU con FP32, optimizador AdamW (beta1=0,9, beta2 entre 0,95 y 0,999), LR coseno o warmup lineal, y lotes de [2-4, 512-1024]. Los datos provienen de Agentic-Long-Context-Understanding-QA (preguntas de lectura y recuperacion de largo alcance, ~256.000 tokens) y MATH-500 (problemas matematicos para razonamiento paso a paso, ~256.000 tokens), con presupuestos totales de cientos de miles de tokens. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto causal y conversacional en formato instruccion simple.
- Razonamiento matematico paso a paso, orientado a problemas de estilo MATH-500.
- Lectura y QA sobre contexto largo dentro de la ventana entrenada (512-1024 tokens).
- Seguimiento de contexto en tareas de recuperacion de informacion de rango largo.
- Compatibilidad con el pipeline de text-generation de Transformers y con endpoints compatibles.
- Inferencia en CPU en FP32, BF16 y FP16.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso orquestado mas alla de la generacion autoregresiva.
- No se documenta capacidad multilingue explicita ni modo thinking, vision o audio.

## Casos de uso

- Investigacion sobre atencion basada en distancias: el modelo sirve como banco de pruebas reproducible para comparar puntuacion por L2, coseno y Mahalanobis frente a producto escalar, con codigo compatible con Transformers y ejecutable en CPU.
- Estudio de regularizacion geometrica: permite evaluar el efecto del regularizador de desigualdad triangular sobre la estabilidad del entrenamiento y la calidad de las representaciones en un modelo pequeno.
- Prototipado de asistentes compactos en entornos sin GPU: al ejecutarse en FP32 sobre AVX2/AVX-512, encaja en portatiles y servidores de bajo coste para demos internas de generacion de texto.
- Razonamiento matematico de juguete: util para experimentar con cadenas de razonamiento paso a paso en problemas acotados, dado su entrenamiento sobre MATH-500.
- Evaluacion de generalizacion en longitud con BlackHoleRoPE: permite medir como se degrada la calidad al pasar de 1024 a 2048 tokens y validar la hipotesis de extrapolacion posicional.
- Docencia y divulgacion: su tamano y su implementacion en FP32 lo hacen adecuado para explicar en clase mecanismos de atencion alternativa, enrutado por token y RoPE.
- Lectura de documentos cortos: QA extractivo sobre textos de hasta ~1000 tokens, como articulos o fragmentos de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona un descenso saludable de la perdida durante el entrenamiento en longitudes de 512 y 1024 tokens, sin cifras concretas de MMLU, HumanEval, GSM8K ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP32 para 400 M de parametros, mas overhead de activaciones y cache; en BF16/FP16 baja a ~0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria (GTX 1650, RTX 3050, T4) es suficiente; A100 y H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con memoria compartida.
- Ejecucion en CPU: disenado para ello; se recomienda AVX2 o AVX-512 y FP32.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y pipeline), accelerate para device_map; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp sin conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512-1024 entrenado, 2048 config | Atencion metrica + MoA + BlackHoleRoPE | Apache-2.0 (segun model card) | Hugging Face, Transformers |
| Qwen2.5-0.5B | ~500 M | 32.768 tokens | Transformer denso estandar | Apache-2.0 | Hugging Face, GGUF, vLLM, Ollama |
| SmolLM2-360M | ~360 M | 8.192 tokens | Transformer denso estandar | Apache-2.0 | Hugging Face, GGUF, vLLM, Ollama |
| TinyLlama-1.1B | ~1.100 M | 2.048 tokens | Transformer denso estandar | Apache-2.0 | Hugging Face, GGUF, vLLM, Ollama |

La comparacion debe leerse con cautela: los tres alternativos son modelos de produccion con contexto largo y ecosistema de despliegue amplio, mientras que MoA-400M es una propuesta de investigacion con contexto corto y sin cuantizaciones publicadas. No se dispone de benchmarks del modelo para comparar calidad.

## Limitaciones y advertencias

- Entrenamiento con presupuesto muy reducido (cientos de miles de tokens), lo que limita severamente el conocimiento factual y la fluidez frente a modelos entrenados con billones de tokens.
- Ventana de contexto efectiva corta (512-1024 tokens); mas alla de esa longitud la calidad depende de la extrapolacion de BlackHoleRoPE y no esta validada.
- Riesgo elevado de alucinacion en QA factual a escala web; el autor lo desaconseja explicitamente.
- No apto para usos criticos de seguridad ni dominios que requieran precision garantizada.
- Idiomas soportados no documentados; no hay evidencia de capacidad multilingue.
- Ausencia de datos de benchmarks publicos, lo que impide una evaluacion objetiva frente a alternativas.
- La licencia figura como Apache-2.0 en la model card pero como no disponible en el campo de licencia del repositorio; conviene verificar antes de uso comercial.
- El autor advierte de posibles NaN/Inf durante el muestreo si las mascaras no son aditivas (0/-inf), si no se hace clamp de logits en filas totalmente enmascaradas o si no se define pad_token_id en generate().
- Sin soporte documentado de tool calling, agentes o cuantizaciones GGUF, lo que complica su integracion en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
