# vparkash/gpt2-small-rope-gutenberg.0

## Resumen

GPT-2 small con RoPE (`vparkash/gpt2-small-rope-gutenberg.0`) es un modelo de lenguaje causal de 162 millones de parámetros entrenado desde cero por el usuario vparkash, que reimplementa la arquitectura GPT-2 small en PyTorch sustituyendo los embeddings posicionales absolutos aprendidos por Rotary Position Embeddings (RoPE). El objetivo es experimental: evaluar cómo afecta RoPE, técnica empleada en modelos modernos como Llama, a una arquitectura clásica de decoder pre-LayerNorm con MLP GELU de 12 capas, 12 cabezas y dimensión oculta 768.

El entrenamiento se realizó sobre unos 5.200 millones de tokens de libros de Project Gutenberg durante una época, con un tokenizador BPE de GPT-2 (50.257 tokens) y una longitud de contexto de 1024 tokens. El modelo compara favorablemente con GPT-2 small en perplejidad sobre tres conjuntos de evaluación, incluidos dos sin solapamiento con los datos de entrenamiento (BookCorpus y WikiText-2), lo que sugiere una generalización razonable dentro de su escala.

Es relevante ahora por su valor didáctico y de investigación: es un ejemplo reproducible y de licencia MIT de cómo integrar RoPE en una arquitectura GPT-2, con código personalizado (`trust_remote_code=True`) y pesos en safetensors. No está pensado para producción ni para seguir instrucciones: es un modelo base de continuación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder GPT-2, pre-LayerNorm, MLP GELU, con RoPE (θ = 10000) aplicado a Q y K en cada capa |
| Parametros totales | 162M segun la model card; 174.806.016 segun metadatos del Hub (embeddings de entrada y salida no compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder de tipo GPT-2 con pre-LayerNorm y MLP GELU, compuesta por 12 capas, 12 cabezas de atencion y una dimension oculta de 768. La innovacion principal respecto al GPT-2 original es el reemplazo de los embeddings posicionales absolutos aprendidos por RoPE, aplicado a las matrices de consulta (Q) y clave (K) en cada capa con θ = 10000. Los embeddings de entrada y salida no estan atados. El tokenizador es el BPE de GPT-2 con 50.257 tokens.

El entrenamiento se hizo desde cero sobre libros de Project Gutenberg, aproximadamente 5.200 millones de tokens en una sola epoca. Se ejecutaron unos 10.000 pasos de optimizador de unos 524.000 tokens cada uno (batch de 4 x 1024 tokens x 128 pasos de acumulacion de gradiente), con AdamW (β = 0,9 y 0,95, weight decay 0,1), tasa de aprendizaje 6e-4 con 715 pasos de calentamiento y decaimiento coseno hasta 6e-5, clipping de gradiente de 1,0 y precision mixta bfloat16 sin dropout. La perdida final de entrenamiento fue de aproximadamente 3,27 (media de los ultimos 100 pasos). No se documenta uso de RLHF, DPO ni instruccion tuning.

## Capacidades

- Generacion de texto libre en ingles por continuacion de prefijo (modelo base, sin ajuste de instrucciones).
- Modelado de lenguaje autoregresivo con contexto de 1024 tokens por forward pass.
- Generacion con muestreo configurable (`do_sample`, `top_k`, `temperature`).
- Uso con KV cache para secuencias de generacion mas largas que 1024 tokens, aunque la calidad mas alla de ese limite no esta probada.
- No dispone de tool calling, function calling, modo de razonamiento ni soporte de agentes.
- No dispone de capacidades de vision, audio ni multilingues: solo ingles.
- Código de arquitectura personalizado, integrable con la libreria `transformers` mediante `trust_remote_code=True`.

## Casos de uso

- Investigacion sobre esquemas de codificacion posicional: permite comparar RoPE frente a embeddings absolutos en una arquitectura controlada (mismas capas, cabezas y dimension) con el mismo corpus de entrenamiento; util para estudios academicos sobre extrapolacion de longitud de contexto.
- Docencia y reproduccion de entrenamiento: al caber en una GPU de consumo y estar entrenado con un pipeline simple (AdamW, cosine, bfloat16), sirve como referencia para practicas de preentrenamiento a pequena escala.
- Generacion experimental de texto literario en estilo de epoca victoriana: el entrenamiento con Project Gutenberg lo hace adecuado para prototipar completado de narrativa clasica, con la advertencia de su baja calidad frente a modelos mayores.
- Evaluacion de perplejidad y benchmarks de lenguaje: su inclusion en pruebas sobre BookCorpus o WikiText-2 permite medir el efecto de RoPE en modelos de 162M parametros.
- Base para experimentos de fine-tuning ligero: al ser un modelo MIT pequeno, se puede adaptar a tareas de continuacion de dominio especifico (poesia, guiones, texto legal antiguo) con recursos limitados.
- Pruebas de integracion de modelos de codigo personalizado en pipelines de `transformers`: sirve para validar flujos que requieren `trust_remote_code`, carga de safetensors y generacion con muestreo.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card, comparando el modelo con GPT-2 small:

| Benchmark | Solapamiento | Dominio | Avg Loss (GPT2-RoPE) | Avg Loss (GPT2) | Perplejidad (GPT2-RoPE) | Perplejidad (GPT2) |
|---|---|---|---|---|---|---|
| emozilla/pg19-test | En datos de entrenamiento | Libros del siglo XIX | 3,5693 | 3,7214 | 35,49 | 41,32 |
| rojagtap/bookcorpus | Sin solapamiento | Ficcion moderna | 4,2902 | 4,3340 | 72,98 | 76,25 |
| Salesforce/wikitext:wikitext-2-v1 | Sin solapamiento | Wikipedia moderna | 4,7331 | 4,8755 | 113,65 | 131,04 |

Perdida final de entrenamiento: aproximadamente 3,27 (media de los ultimos 100 pasos). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en punto flotante de 32 bits: aproximadamente 0,7 GB de pesos; en bfloat16 o float16 alrededor de 0,35 GB, mas el KV cache (pequeno para 1024 tokens y 12 capas).
- GPU recomendadas: practicamente cualquier GPU consumer moderna sirve; cabe en RTX 3060, RTX 3090 o RTX 4090 con holgura, y tambien en GPU de 4 GB o menos en cuantizacion o float16. En entornos de datacenter, A100 o H100 no son necesarias pero lo ejecutan sin problema.
- Despliegue: compatible con `transformers` y, previsiblemente, con `vLLM` o `TGI` si se soporta el codigo personalizado; no se documenta conversion a GGUF ni disponibilidad en Ollama o llama.cpp en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Limitacion practica: la generacion por lotes requiere prompts de igual longitud; no se soportan lotes con left-padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vparkash/gpt2-small-rope-gutenberg.0 | 162M (174,8M metadatos Hub) | 1024 | 113,65 | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | No disponible en la informacion | MIT | Hugging Face |
| GPT-2 small con embeddings absolutos segun la model card | No disponible | 1024 | 131,04 | MIT | No disponible |

La comparativa directa se limita a GPT-2 small, referencia usada por el autor. En los tres conjuntos evaluados, la variante con RoPE obtiene perplejidades menores (35,49 frente a 41,32 en pg19-test; 72,98 frente a 76,25 en BookCorpus; 113,65 frente a 131,04 en WikiText-2). Los resultados de otros modelos de la misma categoria con RoPE no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin instruccion tuning ni filtrado de seguridad: continua texto y no sigue instrucciones.
- Entrenado con libros de dominio publico, por lo que su estilo, vocabulario y sesgos reflejan literatura antigua; probablemente tenga sesgos historicos y de genero propios del corpus.
- Riesgo de alucinacion alto en un modelo de 162M parametros sin grounding: produce texto plausible pero no verificado.
- Contexto limitado a 1024 tokens; aunque el KV cache permite generar mas, la calidad mas alla de 1024 tokens no esta probada.
- Solo ingles.
- Requiere `trust_remote_code=True` por codigo personalizado, lo que implica ejecutar codigo del repositorio en local; revisar el codigo antes de usar en produccion.
- No soporta lotes con left-padding; la generacion por lotes necesita prompts de igual longitud.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no ofrece garantias ni esta verificado para aplicaciones criticas.
- No hay datos publicados de benchmarks de razonamiento, codigo o matematicas; no debe usarse para tareas que requieran capacidades avanzadas.

## Enlaces

- Hugging Face: https://huggingface.co/vparkash/gpt2-small-rope-gutenberg.0
- Repositorio de codigo, paper o demo: no disponibles en la informacion proporcionada.
