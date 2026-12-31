# Zoli2k/Qwen3.8-Flash-Next-FP4-Local-AZ-FastQ-Orca-Infernix

## Resumen

Zoli2k/Qwen3.8-Flash-Next-FP4-Local-AZ-FastQ-Orca-Infernix es una cuantización NVFP4 de cuarto nivel (top-5 healed) del modelo Qwen3.8-Flash-Next, empaquetada en el formato propietario FastQ-RHT16 (`.infernix` + `.ngram`) y ejecutable mediante la librería InferNix. El autor, Zoli2k, parte del checkpoint intermedio `azampatti/Qwen3.8-Flash-Next-FP4-Local-AZ`, le aplica una "abliteración Orca" nativa en CUDA y lo optimiza con GameAsset-Infer para el kit GB10 (GPU NVIDIA DGX Spark, `sm_121a`).

El modelo es un MoE de aproximadamente 125.000 millones de parámetros totales con unos 5.000 millones activos por token, según la nomenclatura 125B-A5B del título. El objetivo declarado es maximizar el rendimiento de decodificación en una sola DGX Spark: el autor reporta una media de 178,48 tok/s en decodificación y 3.094,8 tok/s en prefill sobre un barrido de 28 tareas, con decodificación especulativa (`dflash2`) y kernels deterministas de precisión exacta.

Es relevante como referencia de ingeniería de inferencia local: documenta con detalle cómo técnicas agresivas de poda de expertos en el drafter (`INFERNIX_DRAFT_EXPERT_PRUNE`) y estados recurrentes en FP16 degradan la calidad en contextos largos (typos de identificadores y bucles de razonamiento), y cómo revertirlas a cambio de ~5-8 puntos de rendimiento. Los datos de benchmarks del modelo base (MMLU, HumanEval, etc.) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con estado recurrente GDN (según referencias al estado GDN por capas); decodificación especulativa dflash2; cuantización NVFP4 con FastQ-RHT16 |
| Parametros totales | 125B (según nomenclatura 125B-A5B) |
| Parametros activos | 5B (según nomenclatura A5B) |
| Longitud de contexto | Hasta 100.000 tokens verificados en los benchmarks del autor; longitud máxima oficial no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA) convertido a FastQ-RHT16 (`.infernix`); no disponible si se ofrecen otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` + `.ngram` (formato propietario de InferNix); tamaño del repositorio: 103,0 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de Qwen3.8-Flash-Next. La arquitectura base es un Mixture-of-Experts con aproximadamente 125B parámetros totales y 5B activos, enrutado con top-5 expertos sobre una red transformer con capas que mantienen un estado recurrente GDN (la model card menciona explícitamente "FP32 GDN recurrent state" y la acumulación de deriva en FP16 a más de 140.000 tokens). La cuantización NVFP4 se convierte a FastQ-RHT16, un formato de bloques de 16 bits de rango/escala optimizado para los núcleos de InferNix.

El autor aporta dos modificaciones principales: una "abliteración Orca" nativa en CUDA, que elimina la dirección de rechazo de los pesos tras el entrenamiento (sin entrenamiento adicional documentado), y un conjunto de optimizaciones de kernel para GB10 (`CUDA 13.0 sm_121a`) denominadas GameAsset-Infer: verificación top-5 exacta de expertos enrutados, kernels deterministas bit-exactos, estado recurrente GDN en FP32, residuales HC en BF16 y prefill A4 con dos términos de residual. La decodificación especulativa usa un drafter `dflash2` con ajuste sin pérdida (`INFERNIX_DRAFT_TEMP_CAP=0`, `INFERNIX_DRAFT_PAIR_COST_RATIO=0.28`). No se documentan en la información disponible los datos de preentrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; la alineación heredada del modelo base no está detallada.

## Capacidades

- Generación de texto conversacional en modo `text-generation`.
- Razonamiento multi-turno y agentes de código de contexto largo: el autor documenta pruebas en codificación agéntica de un solo usuario con ventanas de 21.000 a 195.000 tokens.
- Codificación en contexto largo, con énfasis en la fidelidad de identificadores (el cambio a poda de expertos en el drafter provocaba typos de un solo token).
- Inferencia determinista bit-exacta: los kernels del paquete están diseñados para producir resultados reproducibles.
- Decodificación especulativa integrada mediante `dflash2`, con verificación exacta de los top-5 expertos.
- Modo sin censura mediante abliteración Orca (elimina la dirección de rechazo del modelo base).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, function calling, visión o audio: no disponible en la información proporcionada.
- Etiquetas think: no se menciona su soporte en la información disponible.

## Casos de uso

- Codificación agéntica de contexto largo en estación local: con ventanas verificadas de hasta 100.000 tokens y una media de 85-95 tok/s en decodificación a profundidades de 32K-100K, el modelo es adecuado para sesiones de edición de repositorios largos con un solo usuario sobre una DGX Spark GB10.
- Asistencia a la programación con múltiples peticiones concurrentes: a profundidad 8K y 10 peticiones concurrentes el autor mide 299,7 tok/s, lo que permite servir a un pequeño equipo (5-10 desarrolladores) desde un único nodo sin GPU de datacenter.
- Generación de texto sin filtros editoriales: la abliteración Orca elimina el mecanismo de rechazo, útil para escritura creativa o investigación que requiera contenido que otros modelos rechazarían, siempre que el caso de uso cumpla los requisitos legales y de política internos.
- Evaluación reproducible de inferencia: los kernels deterministas y la verificación de perplejidad/KL-divergencia del autor (PPL 4,12 sobre un corpus mixto de código y documentación) lo convierten en una referencia para comparar configuraciones de cuantización en el mismo hardware.
- Procesamiento de documentos extensos en local: la ventana de 65K-100K tokens con 282-284 tok/s de decodificación a concurrencia 10 permite resumir o extraer información de documentos largos en una máquina de escritorio con GB10.
- Prototipado de agentes que requieren privacidad de datos: al ejecutarse íntegramente en una DGX Spark sin conexión externa, resulta adecuado para flujos con datos sensibles que no pueden salir de la organización.
- Prompts con sistema extensos y few-shot masivo: la preservación de prefill a 3.000-3.700 tok/s mantiene el coste de entrada bajo incluso con plantillas de sistema de decenas de miles de tokens.

## Benchmarks y rendimiento

El autor publica resultados de `sparkrun benchmark` (`llama-benchy 0.4.0`, `pp=2048`, `tg=128`, 3 repeticiones) sobre una sola DGX Spark GB10, con verificación top-5 exacta y estado GDN en FP32 (envío `sub1798649867021`):

| Profundidad | Concurrencia | pp2048 (tok/s) | tg128 (tok/s) | TTFR (ms) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 3.703,3 | 100,7 | 555,1 |
| 0 | 10 | 3.699,5 | 299,9 | 5.537,9 |
| 4.096 | 2 | 3.289,6 | 144,5 | 1.245,0 |
| 8.192 | 2 | 3.292,0 | 137,7 | 1.244,3 |
| 8.192 | 10 | 3.272,8 | 299,7 | 6.256,5 |
| 16.384 | 2 | 3.227,6 | 126,0 | 1.268,9 |
| 32.768 | 2 | 3.161,5 | 136,0 | 1.295,5 |
| 65.535 | 10 | 3.184,7 | 283,8 | 6.426,8 |
| 100.000 | 1 | 2.989,9 | 94,6 | 688,4 |
| 100.000 | 10 | 319,6 | 257,5 | 64.647,1 |
| Media de 28 tareas | — | 3.094,8 | 178,48 | — |

Frente al récord previo (`0d95bd5a-dd01-42e6-a937-f4b911d8e6dd`), la media mejora un 8,7 % en decodificación y un 7,6 % en prefill, con 24 victorias de 28 tareas.

En la verificación de perplejidad (`infernix-perplexity`, corpus mixto de código y documentación de 2.525 tokens, contexto 2.048, stride 1.024):

| Configuración | mean_nll | PPL | KL vs BF16 exacto | Concordancia top-1 |
|---|---:|---:|---:|---:|
| Exact Reproducible (BF16 KV, A16, sin ablación) | 1,4166 | 4,1229 | 0,0000 | 100,00 % |
| Exact Reproducible + Orca | 1,4173 | 4,126 (valor truncado en la información disponible) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: repositorio de 103,0 GB en FastQ-RHT16; debe caber en la memoria unificada de una DGX Spark GB10 (el autor lo ejecuta en una sola unidad).
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121a`, CUDA 13.0). No se documenta soporte para A100, H100 u otras GPU en la información disponible.
- GPU de consumo: no disponible; el formato `.infernix` es específico de InferNix y los kernels están compilados para `sm_121a`, por lo que no se espera ejecución directa en RTX 4090 u otras tarjetas consumer (no confirmado en la información disponible).
- Opciones de despliegue: InferNix con el paquete `GameAsset-Infer` (CUDA 13.0) y `sparkrun benchmark` sobre `@official/spark-arena-v2`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 3.094,8 tok/s de prefill y 178,48 tok/s de decodificación de media en las 28 tareas; pico de 299,9 tok/s de decodificación a concurrencia 10; TTFR de 555-688 ms a concurrencia 1 y de hasta 64,6 s en el caso de 100K con 10 peticiones concurrentes.
- Variables de entorno críticas: mantener `INFERNIX_DRAFT_EXPERT_PRUNE=0` y no usar `--fast-path fp16-gdn-state` en cargas de trabajo de código o contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zoli2k/Qwen3.8-Flash-Next-FP4-Local-AZ-FastQ-Orca-Infernix | 125B / 5B | 100K verificado; oficial no disponible | Apache 2.0 | Solo InferNix, GPU GB10 |
| azampatti/Qwen3.8-Flash-Next-FP4-Local-AZ | 125B / 5B | no disponible | no disponible en la información | Checkpoint intermedio del que deriva |
| Qwen/Qwen3.8-Flash-Next | 125B / 5B | no disponible | Apache 2.0 (heredada) | Modelo base original |

No hay datos de benchmarks del modelo base ni del checkpoint intermedio en la información disponible, por lo que no es posible comparar rendimiento por calidad (perplejidad, MMLU u otros). La única comparación cuantitativa publicada es frente al récord anterior del propio autor (+8,7 % en decodificación media).

## Limitaciones y advertencias

- Formato y hardware propietarios: los pesos `.infernix`/`.ngram` solo funcionan con InferNix y los kernels compilados para GB10 (`sm_121a`); no son cargables en ecosistemas estándar (transformers, vLLM, llama.cpp) salvo conversión no documentada.
- Abliteración: al eliminar la dirección de rechazo, el modelo puede producir contenido sensible sin las salvaguardas del modelo base; revisar la política de uso antes de exponerlo a usuarios finales.
- Calidad en contexto largo: el autor advierte que la poda de expertos en el drafter causaba typos de identificadores y bucles de razonamiento, y que el estado GDN en FP16 acumulaba deriva por encima de 140.000 tokens. Cualquier receta que reactive `INFERNIX_DRAFT_EXPERT_PRUNE > 0` o `--fast-path fp16-gdn-state` degrada la fidelidad de decodificación en codificación.
- Deriva de cuantización: la perplejidad frente al BF16 exacto se documenta en 4,12-4,13 sobre un corpus pequeño (2.525 tokens); la degradación a contextos y tareas más amplios no está evaluada.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación ni de precisión factual.
- Idiomas: no se especifica la cobertura idiomática del modelo cuantizado.
- Latencia con concurrencia alta: con 100K de contexto y 10 peticiones concurrentes el TTFR alcanza 64,6 s, inaceptable para interactividad.
- Licencia Apache 2.0: permite uso comercial; no obstante, el código de InferNix y GameAsset-Infer no aparece en la información disponible, por lo que sus condiciones de licencia deben verificarse por separado.
- Sin comunidad ni madurez: 0 descargas y 0 likes en el momento de la ficha; creado el 30 de diciembre de 2026, no existe todavía validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Zoli2k/Qwen3.8-Flash-Next-FP4-Local-AZ-FastQ-Orca-Infernix
- Modelo base intermedio: https://huggingface.co/azampatti/Qwen3.8-Flash-Next-FP4-Local-AZ
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
