# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (publicado tambien como MoA-Metric-LM-400M Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parametros desarrollado por el usuario de Hugging Face reaperdoesntknow. Su propuesta central es sustituir la atencion por producto escalar clasica por una atencion "nativa de metrica", en la que las cabezas puntuan con distancias L2, coseno o Mahalanobis diagonal en lugar de con el producto interno habitual. Sobre esa base se anade BlackHoleRoPE, una variante aprendible y numericamente estable de RoPE, y un bloque Mixture-of-Architectures (MoA) que mezcla por token cuatro submodulos.

El modelo esta disenado explicitamente para entrenar y ejecutarse en hardware modesto, con enfasis en CPU (AVX2/AVX-512) en FP32, manteniendo compatibilidad total con la libreria Transformers. La longitud de contexto de entrenamiento se situa en 512-1024 tokens, con configuracion que permite hasta 2048. Se presenta como una pieza de investigacion sobre sesgos inductivos geometricos y atencion basada en distancias, no como un asistente listo para produccion.

Es relevante ahora por su caracter experimental: propone alternativas concretas (metricas de distancia, regularizador de desigualdad triangular, enrutado por token entre cuatro cabezas) que pueden interesar a quienes investigan eficiencia y estabilidad del entrenamiento en modelos pequenos. No obstante, el presupuesto de entrenamiento declarado es muy reducido (cientos de miles de tokens), por lo que sus capacidades practicas son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion nativa de metrica (L2 / coseno / Mahalanobis diagonal), bloque MoA con enrutado por token y BlackHoleRoPE |
| Parametros totales | ~400 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | no disponible (el enrutado MoA es una mezcla suave por token, no un MoE disperso con conteo de activos publicado) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuracion permite hasta 2048 |
| Tipos de cuantizacion | no disponible (la model card solo menciona FP32 para entrenamiento e inferencia en FP32/BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (segun la model card; el campo de licencia del repo aparece como no disponible) |
| Formato de pesos | safetensors (repositorio Transformers; tamano del repo 3,4 GB) |

## Arquitectura y entrenamiento

La arquitectura se apoya en tres innovaciones principales. La primera es la atencion nativa de metrica: las puntuaciones se calculan como -||q-k||²/sqrt(d) para L2, como producto normalizado y escalado para coseno, o con una escala diagonal por cabeza para Mahalanobis diagonal; los logits se escalan por un alfa aprendible y existe una mascara opcional de poda por radio. La segunda es BlackHoleRoPE: las consultas y claves reciben una rotacion de modulo unitario (unitaria, numericamente estable), mientras que los valores reciben una amplificacion de energia acotada (energy_min..energy_max) con modulacion opcional por una senal de discrepancia; los parametros se sintetizan a partir de una base de Fourier pequena, lo que reduce la cache y mejora la generalizacion en longitud. La tercera es el bloque MoA, con un TokenRouter que mezcla suavemente cuatro cabezas por token: LocalConv (convolucion depthwise local), MetricMHAttention, ChannelMix (MLP) y MetricMQA (multi-query con K/V compartidas). El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango. Se anade un regularizador de desigualdad triangular (TI) que penaliza violaciones sobre triples aleatorios.

El entrenamiento se realizo en CPU en FP32 con AdamW o Adam (beta1=0,9; beta2 entre 0,95 y 0,999), batch de 2-4 y secuencias de 512-1024 tokens, con dropout moderado y penalizacion TI opcional. Los datos declarados son Agentic-Long-Context-Understanding-QA (preguntas de lectura y recuperacion de largo alcance) y MATH-500 (problemas matematicos para razonamiento paso a paso), con un presupuesto total de cientos de miles de tokens (aproximadamente 256.000 por dataset segun la model card). No se documenta RLHF ni DPO. El modelo tiene entre 12 y 24 capas segun variante, con hidden size minimo de 1024 en la variante de 400 M.

## Capacidades

- Generacion de texto causal en espanol e ingles (idiomas no declarados formalmente).
- Razonamiento matematico basico de estilo paso a paso, orientado por el entrenamiento en MATH-500.
- Lectura y QA de contexto largo dentro de la ventana de 512-1024 tokens de entrenamiento.
- Conversacion multi-turno basica (etiqueta conversational en el repo).
- Compatible con el pipeline de text-generation de Transformers y con endpoints_compatible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre atencion basada en distancias: el modelo sirve como banco de pruebas para comparar metricas L2, coseno y Mahalanobis frente a producto escalar en tareas controladas de modelado de lenguaje.
- Experimentos de eficiencia en CPU: su implementacion en FP32 sobre AVX2/AVX-512 permite ejecutar inferencia y ajuste fino en maquinas sin GPU, util para prototipado academico.
- Prototipos de asistentes compactos: con 400 M de parametros y contexto de hasta 2048 tokens, encaja en entornos con recursos limitados para demos de conversacion.
- Razonamiento matematico de juguete: dado su entrenamiento en MATH-500, puede emplearse para generar cadenas de pasos en problemas aritmeticos simples y evaluar la calidad del razonamiento.
- Lectura de documentos cortos con QA: el entrenamiento en Agentic-Long-Context-Understanding-QA lo hace adecuado para probar recuperacion de informacion en pasajes de hasta 1024 tokens.
- Estudio de generalizacion en longitud: BlackHoleRoPE esta pensado para extrapolar; el modelo permite medir el deterioro de calidad al superar la longitud de entrenamiento.
- Base para ablaciones de arquitectura: la mezcla MoA y el regularizador TI permiten aislar el efecto de cada componente en tareas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP32 para 400 M de parametros, mas overhead de activaciones y cache KV; en BF16/FP16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, RTX 4090); tambien A100 o H100 si se busca throughput, aunque el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de memoria.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y pipeline), accelerate con device_map; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card solo indica que funciona en CPU en FP32 con AVX2/AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512-1024 entrenamiento, hasta 2048 en config | Apache-2.0 (segun model card) | Hugging Face, Transformers | Atencion nativa de metrica, BlackHoleRoPE, bloque MoA |
| Qwen2.5-0.5B | ~500 M | 32.768 tokens | Apache-2.0 | Hugging Face, Transformers, vLLM, GGUF | Modelo generalista con contexto largo y amplio ecosistema |
| SmolLM2-360M | ~360 M | 8.192 tokens | Apache-2.0 | Hugging Face, Transformers, GGUF | Entrenado con billones de tokens, orientado a uso general |
| TinyLlama-1.1B | ~1.100 M | 2.048 tokens | Apache-2.0 | Hugging Face, Transformers, GGUF | Mayor tamano y contexto corto, ampliamente usado en investigacion |

La comparacion debe interpretarse con cautela: los modelos alternativos se entrenaron con presupuestos de datos muy superiores, mientras que MoA-400M declara solo cientos de miles de tokens. No hay datos de benchmarks que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens), lo que limita severamente la calidad y generalidad frente a modelos generalistas del mismo tamano.
- Riesgo alto de alucinacion y de respuestas factualmente incorrectas; la propia model card desaconseja QA factual a escala web.
- Contexto efectivo limitado a 512-1024 tokens; aunque la configuracion permite 2048, la calidad mas alla de la longitud de entrenamiento no esta garantizada.
- Idiomas soportados no declarados; no hay evidencia de capacidades multilingues.
- No apto para usos de seguridad critica ni dominios que requieran precision garantizada, segun el autor.
- La licencia figura como Apache-2.0 en la model card, pero el campo de licencia del repositorio aparece como no disponible; conviene verificar antes de un uso comercial.
- El conteo exacto de parametros depende del vocabulario y debe consultarse en config.json.
- Puede producir NaN/Inf durante el muestreo si las mascaras no son aditivas (0/-inf) o si no se fija pad_token_id; la model card incluye recomendaciones al respecto.
- No se documenta soporte de tool calling, agentes ni cuantizacion GGUF, lo que limita su integracion en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
