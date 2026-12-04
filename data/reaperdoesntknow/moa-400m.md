# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (publicado tambien como MoA-Metric-LM-400M Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parametros desarrollado por el usuario reaperdoesntknow. Su propuesta central es sustituir la atencion por producto escalar convencional por una atencion nativa de metrica, en la que las cabezas puntuan con distancias L2, coseno o Mahalanobis diagonal en lugar de con productos internos. Sobre esa base se anade BlackHoleRoPE, una variante aprendible y numericamente estable de RoPE, y un bloque Mixture-of-Architectures (MoA) que enruta cada token entre cuatro cabezas: convolucion local, atencion multi-cabeza de metrica, mezcla de canales tipo MLP y atencion multi-query de metrica.

El modelo esta disenado para entrenar y ejecutar en hardware modesto, con enfasis en CPU (FP32 sobre AVX2/AVX-512), y es totalmente compatible con la libreria Transformers. Se entreno con presupuestos de tokens reducidos (cientos de miles) sobre los conjuntos Agentic-Long-Context-Understanding-QA y MATH-500, con longitudes de secuencia de 512 a 1024 tokens y un maximo configurable de 2048. Su relevancia es fundamentalmente de investigacion: explora sesgos inductivos geometricos y atencion basada en distancias como alternativa al producto escalar.

La model card declara licencia Apache-2.0, aunque el campo de licencia del repositorio en Hugging Face figura como no disponible, lo que conviene verificar antes de cualquier uso. No se han publicado resultados de benchmarks ni datos de rendimiento medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion nativa de metrica y bloques MoA (LocalConv, MetricMHAttention, ChannelMix, MetricMQA) |
| Parametros totales | ~400 M (el conteo exacto depende del vocabulario; ver config.json) |
| Parametros activos | no disponible (el router mezcla cabezas de forma suave por token, no es un MoE disperso clasico) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; config permite hasta 2048 |
| Tipos de cuantizacion | no disponible (la model card solo menciona inferencia en FP32/BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 segun la model card; el campo de licencia del repo figura como no disponible |
| Formato de pesos | no disponible (repo de 3,4 GB, compatible con Transformers; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 a 24 capas (segun variante), con tamano oculto de al menos 1024 en la variante de 400 M y dimension de cabeza divisible por el numero de cabezas. La atencion multi-cabeza de metrica puntua con L2 (-||q-k||²/sqrt(d)), coseno normalizado o Mahalanobis diagonal por cabeza, con logits escalados por un alfa aprendible y una mascara opcional de poda por radio. La variante MetricMQA comparte proyecciones de K y V (multi-query) manteniendo las queries multi-cabeza, lo que reduce memoria y aumenta el throughput. El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, mezclados por el router.

BlackHoleRoPE aplica rotacion unitaria solo a Q/K (preserva normas y evita desbordamiento de valores) y una amplificacion de energia acotada a V con modulacion opcional por discrepancia; sus parametros se sintetizan desde una base de Fourier pequena, lo que reduce la cache y favorece la generalizacion en longitud. El entrenamiento usa un regularizador de desigualdad triangular (TI) que penaliza violaciones sobre tripletas aleatorias para mantener la geometria de la metrica. El recipe de referencia emplea FP32 en CPU, AdamW o Adam, LR coseno o warmup lineal, batch 2-4 y secuencias de 512-1024, con dropout moderado. Los datos de entrenamiento son Agentic-Long-Context-Understanding-QA (unos 256.000 tokens) y MATH-500 (unos 256.000 tokens); no se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto causal y conversacion multi-turno basica.
- Razonamiento matematico paso a paso, orientado a problemas de estilo MATH-500.
- Lectura y QA sobre contexto largo, ejercitado con datos de comprension de contexto largo.
- Enrutado por token entre cuatro cabezas especializadas (local, atencion de metrica, MLP y MQA).
- Inferencia en CPU en FP32, ademas de FP16/BF16 en GPU.
- Compatibilidad con la API de Transformers (AutoModelForCausalLM y pipeline de text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistentes compactos en CPU: el modelo esta implementado para funcionar en FP32 sobre AVX2/AVX-512, por lo que puede desplegarse en servidores sin GPU para tareas de generacion de texto de baja concurrencia.
- Investigacion sobre atencion basada en distancias: sirve como banco de pruebas para comparar metricas L2, coseno y Mahalanobis frente a producto escalar en tareas controladas.
- Estudio de sesgos inductivos geometricos: el regularizador TI y BlackHoleRoPE permiten experimentar con geometrias de embedding y generalizacion en longitud.
- QA sobre documentos de longitud moderada: con contexto de hasta 2048 tokens puede responder preguntas sobre fragmentos de texto o articulos, aunque la calidad mas alla de 1024 tokens no esta garantizada.
- Razonamiento matematico de juguete: util para prototipos de resolucion paso a paso de ecuaciones y problemas aritmeticos simples en entornos educativos o de demostracion.
- Experimentacion con enrutado MoA: el router por token permite investigar mezclas suaves de arquitecturas dentro de un mismo bloque y su efecto en el entrenamiento.
- Prototipado rapido en Transformers: al ser compatible con AutoModelForCausalLM, se integra en pipelines existentes sin adaptadores ni codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un descenso saludable de la perdida en entrenamientos en CPU a longitudes de 512 y 1024, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con ~400 M de parametros, en FP16 serian aproximadamente 0,8 GB de pesos y en FP32 unos 1,6 GB, mas overhead de activaciones y cache.
- GPU recomendadas: no especificadas; por tamano cabria en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, aunque el diseno prioriza CPU.
- CPU: disenado para FP32 en maquinas con AVX2/AVX-512; es la via de despliegue principal segun el autor.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y pipeline), con accelerate y sentencepiece; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512-2048 | Transformer con atencion de metrica y MoA | Apache-2.0 (segun model card) | Hugging Face |
| Qwen2.5-0.5B | ~500 M | 32.768 | Transformer denso con GQA | Apache-2.0 | Hugging Face |
| SmolLM2-360M | ~360 M | 8.192 | Transformer denso | Apache-2.0 | Hugging Face |
| GPT-2 small | ~124 M | 1.024 | Transformer denso | MIT | Hugging Face |

La comparativa es orientativa por tamano y categoria; no hay datos de rendimiento de MoA-400M que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Entrenado con presupuestos de tokens muy reducidos (cientos de miles), por lo que su conocimiento factual y su calidad general seran limitados frente a modelos de tamano similar entrenados con billones de tokens.
- La model card advierte explicitamente que no esta pensado para uso critico de seguridad, QA factual a escala web ni dominios que requieran precision garantizada.
- Riesgo elevado de alucinacion en preguntas factuales y en dominios no cubiertos por los datos de entrenamiento.
- Contexto efectivo limitado: aunque BlackHoleRoPE es extrapolable, el rendimiento y la calidad mas alla de las longitudes de entrenamiento (512-1024) dependen del hardware y los datos.
- Idiomas soportados no documentados; no se garantiza un buen comportamiento en castellano ni en otros idiomas distintos del ingles de los datasets.
- Discrepancia de licencia: la model card declara Apache-2.0, pero el campo de licencia del repositorio figura como no disponible; conviene confirmarlo antes de uso comercial.
- No se documentan formatos de cuantizacion ni soporte en motores de inferencia optimizados (vLLM, llama.cpp), lo que limita el despliegue en produccion.
- El autor advierte de posibles NaN/Inf durante el muestreo si las mascaras no son aditivas o si no se fija pad_token_id en generate().

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
