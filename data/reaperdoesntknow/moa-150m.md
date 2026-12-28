# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (publicado tambien como MoA-Metric-LM-150M / Convergent) es un modelo de lenguaje causal de aproximadamente 150 millones de parametros, publicado por el usuario de Hugging Face reaperdoesntknow bajo licencia Apache-2.0. Su proposito no es competir con modelos frontera, sino servir como banco de pruebas para una arquitectura experimental: sustituye la atencion por producto escalar clasica por una atencion "nativa de metrica", que puntua las cabezas con distancias L2, coseno o Mahalanobis diagonal, y anade un bloque MoA (Mixture-of-Architectures) que enruta cada token entre cuatro cabezas (LocalConv, MetricMHAttention, ChannelMix y MetricMQA).

Junto a la atencion metrica introduce BlackHoleRoPE, una variante de RoPE con rotacion unitaria en Q/K y una compuerta de energia acotada en V, con parametros sintetizados a partir de una base de Fourier pequena. El diseno esta orientado a entrenar y ejecutar en hardware modesto, incluso en CPU con AVX2/AVX-512, y a la investigacion sobre inductivos geometricos en modelos de lenguaje.

Es relevante ahora por su enfoque poco comun (metric learning embebido en la atencion) y por su compatibilidad total con la libreria transformers, lo que permite experimentar con mecanismos de atencion alternativos sin salir del ecosistema estandar. La longitud de contexto de entrenamiento es modesta: 512-1024 tokens, con un maximo configurado de 2048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloque MoA (Mixture-of-Architectures): mezcla por token de LocalConv, MetricMHAttention, ChannelMix y MetricMQA; FFN HyperFFN (SwiGLU + SepConv1d + ruta low-rank) |
| Parametros totales | ~150 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | No es MoE clasico; el router mezcla cuatro cabezas por token de forma suave, sin datos de parametros activos publicados |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; el config permite hasta 2048 |
| Tipos de cuantizacion | No se listan cuantizaciones prepublicadas; el soporte de inferencia indicado es FP32, BF16 y FP16 (no se prescribe GGUF ni AWQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors / checkpoint de transformers (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

La innovacion principal es la atencion nativa de metrica: cada cabeza puntua pares consulta-clave mediante -||q-k||^2 / sqrt(d), coseno escalado o Mahalanobis diagonal por dimension, con logits escalados por un alfa aprendible y una mascara opcional de poda por radio. Existe una variante MetricMQA (multi-query attention con K y V compartidas y proyectadas una sola vez) orientada a memoria y throughput. Sobre ese mecanismo se anade un regularizador de desigualdad triangular (TI) que penaliza violaciones sobre triples aleatorios para evitar geometrias metricas degeneradas.

BlackHoleRoPE aplica rotacion unitaria solo a Q/K (preserva normas y evita desbordamientos) mientras que V recibe una amplificacion de energia acotada entre energy_min y energy_max, opcionalmente modulada por una senal de discrepancia; sus parametros se sintetizan a partir de una base de Fourier pequena para reducir tamano de cache y mejorar la generalizacion en longitud. El bloque MoA enruta cada token con un TokenRouter que produce pesos suaves sobre las cuatro cabezas y emplea compuertas multiplicativas por cabeza en (0, 2).

El entrenamiento se documento sobre datasets como WeMake/Intelligent-Content-Understanding, QingyiSi/Alpaca-CoT, HuggingFaceH4/MATH-500, zai-org/LongWriter-6k, m-a-p/DeepWriting-20K y una fase SFT con prithivMLmods/Deepthink-Reasoning, con presupuestos de cientos de miles de tokens y una loss final registrada de 0.3200 sobre 128512 tokens en la fase SFT. Se entreno en FP32 sobre CPU con AdamW/Adam, cosine LR o warmup lineal y secuencias de 512-1024. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto causal en ingles y conversacion multi-turno basica.
- Razonamiento de tipo matematico paso a paso (el propio prompt de ejemplo del modelo es una ecuacion algebraica).
- Comprension y respuesta sobre contenido y lectura de contexto, segun la descripcion de su uso previsto.
- Investigacion sobre atencion basada en distancias y sesgos geometricos inductivos.
- Ejecucion en CPU: el autor indica implementacion pensada para FP32 en maquinas AVX2/AVX-512.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Banco de pruebas de arquitecturas: el modelo permite medir en CPU el impacto de la atencion metrica frente a la atencion clasica por producto escalar, comparando perdida y calidad de generacion en experimentos controlados.
- Asistente compacto en entornos con pocos recursos: un asistente local para tareas de Q&A simple o resumenes cortos que debe correr en CPU sin GPU, aprovechando el diseno FP32 y AVX2/AVX-512.
- Razonamiento matematico de apoyo: el modelo fue entrenado con MATH-500 y un prompt de ejemplo algebraico, por lo que encaja en prototipos de generacion de pasos intermedios en problemas escolares simples, con evaluacion humana posterior.
- Generacion de texto creativo corto: los datasets LongWriter-6k y DeepWriting-20K sugieren uso experimental para continuacion de texto en ingles de longitud moderada (512-1024 tokens).
- Pruebas de generalizacion en longitud con BlackHoleRoPE: al ser sus parametros posicionales extrapolables, es util para estudiar el comportamiento del modelo por encima de la longitud de entrenamiento hasta el limite de 2048 del config.
- Docencia e investigacion academica: por su tamano (150M) y compatibilidad con transformers, es adecuado para cursos sobre mecanismos de atencion o practicas de fine-tuning con PEFT en equipos de laboratorio sin GPU dedicada.
- Prototipado de regularizadores geometricos: el regularizador TI permite experimentar con restricciones de desigualdad triangular y su efecto en la estabilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una loss final de 0.3200 en la fase SFT (128512 tokens) y una curva de descenso sana en longitudes 512 y 1024, sin metricas comparables tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~150M parametros, FP32 ronda 0,6 GB de pesos; BF16/FP16 aproximadamente 0,3 GB, mas activaciones y cache KV para contexto de hasta 2048.
- GPU recomendadas: no se publican requisitos; por tamano, cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es mas que suficiente, y una A100/H100 es innecesaria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU posterior a 2020, y tambien en CPU (diseno explicitamente CPU-first).
- Opciones de despliegue: transformers (AutoModelForCausalLM y pipeline), con accelerate y sentencepiece instalados; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que el diseno de MetricMQA y los parametros sintetizados de Fourier reducen memoria y mejoran velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-150M | ~150M | 512-1024 entrenados; 2048 max en config | Atencion por distancias + Mixture-of-Architectures | Apache-2.0 | Hugging Face (1575 descargas, 3 likes) |
| GPT-2 124M | 124M | 1024 | Transformer clasico | MIT (weights, con restricciones) | Muy extendido |
| Pythia 160M | 160M | 2048 | Transformer clasico | Apache-2.0 | EleutherAI, muy documentado |
| SmolLM2 135M | 135M | 8192 (segun su model card) | Transformer clasico moderno | Apache-2.0 | Hugging Face |

Los datos de los modelos comparables se ofrecen solo como referencia de categoria; no hay benchmarks en la informacion proporcionada para comparar rendimiento numerico con MoA-150M.

## Limitaciones y advertencias

- Entrenamiento con presupuestos muy bajos (cientos de miles de tokens): las capacidades de conocimiento factual y world knowledge seran muy limitadas.
- Uso previsto explicitamente excluido: sistemas criticos de seguridad, QA factual a escala web y dominios que requieran precision garantizada.
- Solo ingles( en); no se documenta soporte multilingue.
- Riesgo alto de alucinacion en preguntas factuales por el tamano y los datos de entrenamiento.
- Cambio de rompecabezas en la longitud: BlackHoleRoPE es extrapolable, pero throughput y calidad a 2048 o mas dependen de hardware y datos; no hay garantia.
- Inestabilidad numerica posible: la model card advierte de NaN/Inf en muestreo si las mascaras no son aditivas 0/-inf; conviene revisar el enmascarado.
- La tarjeta menciona variantes no presentes en este repositorio (MoA-400M), lo que puede causar confusion en el ejemplo de pipeline.
- Descargas y likes muy bajos (1575/3): ausencia de validacion comunitaria y de evaluaciones independientes.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo no se ha disenado ni evaluado para production systems.
- No hay datos de sesgos, filtros de contenido ni seguridad de alineacion documentados (no se realizo RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Datasets citados: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- https://huggingface.co/datasets/zai-org/LongWriter-6k
- https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset de SFT: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
- No se proporcionan paper, blog, repositorio de codigo ni demo en la informacion disponible.
