# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (publicado tambien como MoA-Metric-LM-400M Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parametros desarrollado por el usuario reaperdoesntknow. Su propuesta central es sustituir la atencion por producto escalar estandar por una atencion "metrica" en la que las puntuaciones entre query y key se calculan mediante distancias L2, coseno o Mahalanobis diagonal, y anade un esquema posicional propio llamado BlackHoleRoPE basado en rotaciones unitarias para Q/K y una amplificacion de energia acotada en V.

La arquitectura combina un bloque Mixture-of-Architectures (MoA) con un router por token que mezcla cuatro cabezas: una convolucion local depthwise, atencion multi-cabeza metrica, un MLP de mezcla de canales y una atencion multi-query metrica con K/V compartidas. Incorpora ademas un regularizador basado en la desigualdad triangular para mantener la coherencia geometrica de las cabezas metricas.

El modelo esta pensado para ejecutarse en CPU en FP32 (compatible con AVX2/AVX-512) y para investigacion sobre sesgos geometricos y atencion basada en distancias. El contexto de entrenamiento se situa en 512-1024 tokens, con configuracion que admite hasta 2048. Es relevante como banco de pruebas de alternativas al producto escalar en transformers pequenos, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion metrica (L2/coseno/Mahalanobis diagonal), bloque MoA con router por token, BlackHoleRoPE, HyperFFN (SwiGLU + SepConv1d + camino de bajo rango) |
| Parametros totales | ~400 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | No es MoE denso clasico; el bloque MoA mezcla cuatro cabezas por token con router suave (no se especifica conteo activo) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuracion admite hasta 2048 |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; inferencia en FP32/BF16/FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (segun la model card; el campo de licencia en Hugging Face figura como no disponible) |
| Formato de pesos | Pesos PyTorch para transformers (safetensors/bin no especificado); tamano del repo 3.4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 a 24 capas (segun variante), con hidden size de al menos 1024 en la variante de 400 M y dimension de cabeza divisible por el numero de cabezas. La innovacion principal es la atencion metrica: en lugar de producto escalar, las puntuaciones se calculan como -||q-k||²/sqrt(d) para L2, como producto normalizado reescalado para coseno, o con una escala diagonal por cabeza para Mahalanobis diagonal. Los logits se escalan con un alfa aprendible y existe una mascara opcional de poda por radio. La cabeza MetricMQA comparte proyecciones de K y V y mantiene Q multi-cabeza para reducir memoria y aumentar throughput.

BlackHoleRoPE aplica rotaciones unitarias solo a Q/K (preservando normas) y una amplificacion de energia acotada en V entre energy_min y energy_max, con modulacion opcional por senal de discrepancia. Los parametros posicionales se sintetizan desde una base de Fourier pequena, lo que reduce el tamano de cache y favorece la extrapolacion de longitud. El bloque MoA usa un TokenRouter que pondera LocalConv, MetricMH, ChannelMix y MetricMQA por token, con puertas multiplicativas por cabeza en (0, 2) y sesgo opcional antes del softmax. Se anade un regularizador de desigualdad triangular sobre triples aleatorios.

El entrenamiento se realizo en CPU en FP32 con AdamW (beta1=0.9, beta2 entre 0.95 y 0.999), batch de 2-4 y secuencias de 512-1024, con presupuestos de tokens modestos (cientos de miles). Los datasets citados son Agentic-Long-Context-Understanding-QA y MATH-500, aproximadamente 256 000 tokens cada uno. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto causal y conversacion multi-turno basica.
- Razonamiento matematico de estilo paso a paso, entrenado sobre MATH-500.
- Lectura y QA de contexto largo dentro del rango entrenado (512-1024 tokens, hasta 2048 en configuracion).
- Mezcla adaptativa por token de operaciones locales, atencion metrica y MLP mediante el router MoA.
- Inferencia en CPU en FP32 con soporte para BF16/FP16 si el hardware lo permite.
- Compatibilidad con el ecosistema transformers (AutoModelForCausalLM, pipeline de text-generation) y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre atencion basada en distancias: el modelo sirve como banco de pruebas reproducible para comparar L2, coseno y Mahalanobis diagonal frente a producto escalar en un transformer pequeno, con el regularizador TI activable.
- Experimentos de extrapolacion posicional: BlackHoleRoPE permite estudiar generalizacion de longitud mas alla de 1024 tokens en hardware modesto, midiendo degradacion de perplejidad a 1536 y 2048.
- Asistente compacto en CPU: para entornos sin GPU, el modelo corre en FP32 sobre AVX2/AVX-512 y puede integrarse en herramientas de escritorio o CLI con requisitos de memoria reducidos.
- Razonamiento matematico elemental: con prompts de estilo "Reasoning:", puede generar cadenas de pasos para problemas aritmeticos y algebraicos simples, util en demos educativas.
- QA sobre documentos cortos: con contexto de hasta 1024 tokens puede responder preguntas extractivas sobre articulos o informes breves, aprovechando el entrenamiento en Agentic-Long-Context-Understanding-QA.
- Prototipado de arquitecturas hibridas: el bloque MoA con router por token permite experimentar con mezclas de convolucion local, atencion y MLP sin salir del ecosistema transformers.
- Evaluacion de eficiencia de cache: la sintesis de parametros posicionales desde base de Fourier reduce el coste de cache, lo que facilita pruebas de throughput en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los logs de entrenamiento mostraron un descenso saludable de la perdida a longitudes de 512 y 1024 en ejecuciones en CPU, sin cifras concretas de MMLU, HumanEval, GSM8K ni otras evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 0,8-1 GB para los pesos de 400 M mas overhead de activaciones; en FP32, alrededor de 1,6 GB solo para pesos.
- Memoria RAM: el modelo esta disenado para CPU; se recomienda al menos 8 GB de RAM para FP32 con margen para el tokenizador y el runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede alojarlo con holgura; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas, y en CPU con AVX2/AVX-512.
- Opciones de despliegue: transformers nativo (AutoModelForCausalLM y pipeline), accelerate para device_map; no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados la cuantizacion requeriria conversion propia.
- Latencia y throughput: no disponibles. La model card solo indica comportamiento correcto en FP32 sobre AVX2/AVX-512, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512-1024 entrenado, 2048 en config | Transformer con atencion metrica y MoA | Apache-2.0 (segun model card) | Hugging Face, transformers |
| SmolLM2-360M | 360 M | 8192 | Transformer denso estandar | Apache-2.0 | Hugging Face, transformers, GGUF |
| Qwen2.5-0.5B | 494 M | 32768 | Transformer denso con GQA | Apache-2.0 | Hugging Face, transformers, GGUF, vLLM |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer denso | Apache-2.0 | Hugging Face, transformers, GGUF |

La comparativa es orientativa: MoA-400M prioriza la experimentacion arquitectonica sobre el rendimiento bruto, mientras que SmolLM2-360M y Qwen2.5-0.5B estan optimizados para uso practico con contextos mucho mayores y ecosistema de cuantizacion maduro. No hay datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Entrenamiento con presupuesto de tokens muy reducido (cientos de miles), lo que limita severamente el conocimiento factual y la calidad general frente a modelos entrenados con billones de tokens.
- Contexto de entrenamiento de 512-1024 tokens; aunque la configuracion admite 2048, la calidad mas alla de la longitud de entrenamiento no esta garantizada.
- Riesgo elevado de alucinacion en QA factual: la propia model card desaconseja uso en QA factual a escala web.
- No apto para usos de seguridad critica ni dominios que requieran precision garantizada, segun el autor.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingues.
- La licencia figura como Apache-2.0 en la model card, pero el campo de licencia en Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- No se documentan cuantizaciones oficiales ni pesos GGUF, lo que complica el despliegue en llama.cpp u Ollama sin conversion manual.
- El modelo es de investigacion; no hay garantias de soporte, mantenimiento ni actualizaciones.
- Solo 1 like y ~1715 descargas en Hugging Face: comunidad practicamente inexistente, sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset akoksal/LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Dataset yzhuang/Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
