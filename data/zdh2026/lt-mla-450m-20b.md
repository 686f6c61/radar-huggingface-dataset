# zdh2026/LT-MLA-450M-20B

## Resumen

LT-MLA-450M-20B es un modelo de lenguaje base de tipo transformer con capas recurrentes (looped transformer) desarrollado por Dehong Zheng y colaboradores, publicado en el articulo arXiv:2611.39694 bajo el titulo "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". El modelo es la linea base LT-MLA del paper TALA y sirve como referencia de comparacion con cache de historial completo (matched-cache) para aislar el efecto de las capacidades de cache persistente en arquitecturas con recursividad.

El modelo cuenta con 414.933.696 parametros unicos distribuidos en 18 capas fisicas con 4 recursiones, atencion MLA (Multi-head Latent Attention) con rango de contenido 160 por recursion, proyecciones de contenido atadas, 32 dimensiones posicionales, contexto de 4.096 tokens y vocabulario GPT-2 de 50.257 tokens. Fue entrenado sobre FineWeb-Edu con atencion causal empaquetada y reinicios de posicion, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones con decaimiento WSD final.

Su relevancia radica en que aborda el cuello de botella del KV cache en transformers con recursividad, un area activa de investigacion para reducir costes de inferencia en contextos largos. El checkpoint publico esta verificado (SHA-256, carga estricta en CPU, forward determinista de cinco posiciones y completado de referencia de ocho tokens) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (looped), atencion MLA (Multi-head Latent Attention), proyecciones de contenido atadas |
| Parametros totales | 414.933.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (219 tensores FP32, fichero de 1.659.758.360 bytes) |

## Arquitectura y entrenamiento

LT-MLA es un transformer con 18 capas fisicas y 4 recursiones, lo que implica que el modelo reutiliza el mismo bloque de capas varias veces durante el forward pass. La atencion emplea MLA (Multi-head Latent Attention) con un rango de contenido de 160 por recursion, proyecciones de contenido atadas y 32 dimensiones posicionales. El modelo mantiene historial completo en la cache, lo que lo convierte en la linea base de "matched-cache" del paper TALA para comparar con arquitecturas de cache persistente de capacidad similar.

El entrenamiento se realizo sobre FineWeb-Edu con atencion causal empaquetada y reinicios de posicion, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones, con decaimiento WSD (Warmup-Stable-Decay) final. El modelo es un LM base entrenado para prediccion del siguiente token, sin RLHF ni DPO documentados. El checkpoint publico preserva los 219 tensores FP32 exactos del export original y ha sido verificado mediante SHA-256, carga estricta en CPU, forward determinista de cinco posiciones y completado de referencia de ocho tokens.

## Capacidades

- Generacion de texto autoregresiva (prediccion del siguiente token).
- Razonamiento basico y continuacion de texto, evaluado en nueve tareas zero-shot (CS9, incluyendo variantes de LAMBADA y MMLU continuation).
- Recuperacion de informacion en contexto (needle retrieval) evaluada en seis tareas RULER NIAH a 4K.
- Capacidad multilingue: no documentada; el entrenamiento con FineWeb-Edu sugiere predominancia de ingles.
- Tool calling / function calling: no soportado de forma nativa (modelo base sin post-entrenamiento para instrucciones).
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en eficiencia de KV cache: el modelo sirve como linea base reproducible para comparar tecnicas de compresion o cache persistente en transformers con recursividad, cargandolo con el bundle verificado y ejecutando el forward de referencia en CPU.
- Reproduccion de resultados academicos: permite replicar las tablas 2 y 6 del paper TALA con lm-evaluation-harness 0.4.13, prompts zero-shot y 500 ejemplos por tarea RULER NIAH a 4K.
- Experimentos de arquitectura con recursiones: al tener 18 capas fisicas y 4 recursiones, es adecuado para estudiar el efecto del peso compartido entre recursiones en tareas de modelado de lenguaje.
- Validacion de pipelines de evaluacion: su tamano compacto (414M parametros) permite ejecutar smoke tests de harnesses de evaluacion y adaptadores en entornos con recursos limitados.
- Prototipado de decodificacion en CPU: el comando `tala-complete` permite generar completados cortos sin GPU, util para pruebas de integracion y validacion de toolchains.
- Estudio de recuperacion en contexto corto: con 4.096 tokens de contexto, sirve para analizar el comportamiento de NIAH en ventanas moderadas y comparar con variantes de cache persistente.
- Ensenanza y divulgacion: modelo pequeno y verificable para explicar mecanismos de atencion MLA y transformers recurrentes en entornos docentes.

## Benchmarks y rendimiento

Resultados publicados en las tablas 2 y 6 del paper en el punto de 20B de entrenamiento. CS9 es la media de nueve tareas zero-shot (incluye ambas variantes de LAMBADA y MMLU continuation). NIAH6 es la media de seis tareas RULER de recuperacion a 4K.

| Modelo | Parametros unicos | BF16 KV B/token | EFLOPs de entrenamiento | NLL de validacion | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|---:|
| LT-MLA | 414.933.696 | 27.648 | 199,211 | 2,552 | 49,37 | 74,87 |
| TALA | 445.937.312 | 27.904 | 213,561 | 2,511 | 51,31 | 80,74 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 ocupa aproximadamente 1,66 GB; en BF16 serian unos 0,83 GB y en FP16 similar. No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que la VRAM real depende de la implementacion.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia poder alojar el modelo en FP32 o BF16; para lotes grandes o contexto completo de 4.096 tokens se recomienda 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: el autor documenta carga en CPU mediante el paquete `tala[release]` (Python 3.12.14, PyTorch 2.10.0, safetensors 0.8.0, tiktoken 0.14.0) y el comando `tala-complete`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor indica que el comportamiento de serving y la memoria pico en dispositivo requieren mediciones separadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CS9 % | NIAH6 % | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LT-MLA | 414.933.696 | 4.096 | 49,37 | 74,87 | Apache 2.0 | Hugging Face (zdh2026/LT-MLA-450M-20B) |
| TALA | 445.937.312 | 4.096 | 51,31 | 80,74 | No disponible en la informacion | Referenciado en el paper |
| GPT-2 (referencia de vocabulario) | 124M-1.5B | 1.024 | No disponible | No disponible | MIT | Ampliamente disponible |

La comparativa directa se limita a TALA, la variante con cache persistente del mismo paper, que supera a LT-MLA en CS9 (+1,94 puntos) y NIAH6 (+5,87 puntos) con un coste de entrenamiento ligeramente superior (213.561 frente a 199.211 EFLOPs). No se dispone de comparaciones con modelos de proposito general del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base entrenado para prediccion del siguiente token; no esta alineado con instrucciones ni optimizado para dialogos, por lo que puede generar contenido incoherente o inapropiado en uso conversacional.
- Riesgo de alucinacion inherente a los LM base; no se documentan mitigaciones.
- Contexto limitado a 4.096 tokens, insuficiente para casos de uso que requieran ventanas largas.
- Idiomas soportados no documentados; el entrenamiento con FineWeb-Edu sugiere sesgo hacia el ingles.
- No se documentan sesgos especificos, pero al derivarse de un corpus web educativo puede heredar sesgos de dicha fuente.
- No soporta tool calling ni function calling de forma nativa.
- El bundle excluye el orden original de los datos, por lo que la reproduccion exacta del entrenamiento no es posible; solo se proporcionan agregados.
- El autor advierte que el comportamiento de serving y la memoria pico en dispositivo requieren mediciones separadas; los numeros de KV en BF16 describen almacenamiento logico persistente a 4K, no memoria pico.
- Uso comercial permitido bajo Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/LT-MLA-450M-20B
- Paper: https://arxiv.org/abs/2611.39694v1
- Project page: https://ddshif.github.io/TALA/
- Repositorio GitHub: https://github.com/ddshif/TALA
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Guia de I/O del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guia de evaluacion: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuracion resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/lt_mla_l18_20b.json
