# SLM-Records/techdotus__Ethoric-10M

## Resumen

Ethoric-10M es un pequeno modelo de lenguaje causal (decoder-only) de 9,97 millones de parametros desarrollado por Tech.us y publicado por SLM-Records. Implementa una arquitectura transformer personalizada que parte de la base moderna de RoPE, grouped-query attention (GQA) y SwiGLU, y anade cuatro modificaciones propias: normalizacion Peri-LN con RMSNorm antes y despues de cada subcapa, capas Canon (convoluciones causales depthwise de kernel 4), QK-norm por cabeza de atencion y una compuerta sigmoidea por cabeza.

El modelo se entreno en dos fases: una etapa estable con 15.000 millones de tokens y un cooldown de 4.000 millones de tokens con mezcla reorientada hacia matematicas, QA y texto tipo tutorial. Con 12 capas, dimension oculta 256 y una ventana maxima de 512 tokens, esta disenado para investigacion en eficiencia de arquitecturas de lenguaje pequenas (SLM) y como referencia en la Open SLM Leaderboard.

Su relevancia actual es metodologica: demostrar que innovaciones arquitectonicas concretas permiten a un modelo de menos de 10M de parametros competir en tareas de sentido comun y aritmetica basica frente a otros SLM del mismo orden de magnitud, con licencia MIT y pesos en FP32 de facil inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, GQA, SwiGLU, Peri-LN, QK-norm por cabeza, compuerta sigmoidea por cabeza y capas Canon (convolucion causal depthwise) |
| Parametros totales | 9.965.664 (9,97M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 capas con `d_model` de 256, 8 cabezas de atencion, 2 cabezas KV (GQA), dimension de cabeza 32 y tamano intermedio de FFN de 721. El vocabulario es de 5.048 tokens con embeddings de palabra atados (tied). El RoPE usa theta de 10.000. La normalizacion Peri-LN aplica RMSNorm (epsilon 1e-5) antes y despues de cada subcapa, y se anade QK-norm por cabeza. Las capas Canon son convoluciones causales depthwise con kernel 4 que mezclan cada token con los 3 anteriores antes de la atencion y antes del MLP. La capa 0 usa atencion local de ventana de 16 tokens y las capas 1 a 11 usan atencion causal completa. La generacion se implementa con un `generate()` personalizado que soporta decodificacion greedy y top-k sampling (`do_sample=True`, `temperature`, `top_k`); otras opciones como `repetition_penalty` se ignoran.

El entrenamiento consta de dos etapas sobre secuencias empaquetadas de 512 tokens con document masking, de modo que ni la atencion ni las convoluciones Canon cruzan un token EOS. La etapa estable (15B tokens) combino texto web educativo, libros de texto sinteticos, datos de QA y matematicas; el cooldown (4B tokens, con decaimiento del learning rate) desplazo la mezcla hacia matematicas de mayor calidad (FineMath), QA y texto tipo tutorial (FinePhrase, ELI5, GooAQ) y descarto Tiny Strange Textbooks, High-Quality English Sentences y ScienceQA. Entre las fuentes declaradas figuran FineWeb-Edu (35% / 25% entre etapas), TxT360-v2 (20% / 21%), Cosmopedia (19,5% / 17%), OpenMathInstruct-2 (11% / 7%) y Tiny Strange Textbooks (11% / 0%), ademas de FineMath, UltraData-Math, orca-math-word-problems-200k, FactBase-DCLM, smollm-corpus, Pretrain-Behaviors, natural-questions y tiny-strange-textbooks. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 512 tokens.
- Razonamiento basico de sentido comun y eleccion multiple en tareas como ARC y HellaSwag (rendimiento por debajo de modelos grandes, orientado a investigacion).
- Aritmetica y problemas matematicos sencillos (ArithMark-3 al 41,60% en 0-shot).
- Generacion autoregresiva con decodificacion greedy y top-k sampling.
- Capacidad de ejecucion con codigo personalizado via `trust_remote_code`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de arquitecturas SLM: servir de base reproducible para estudiar el efecto de Peri-LN, capas Canon, QK-norm y compuertas por cabeza frente a un transformer estandar del mismo tamano, aprovechando que el codigo es MIT y los pesos FP32 son inspeccionables.
- Experimentos academicos de bajo coste: entrenar y evaluar variantes en una unica GPU de consumo gracias a los menos de 10M de parametros y a un contexto de 512 tokens que limita el pico de memoria.
- Benchmarking de infraestructura de inferencia: usar el modelo como carga minima para validar pipelines de `transformers`, cuantizacion o servidores ligeros con requisitos de VRAM triviales.
- Generacion de texto corto en ingles para tareas controladas (completado de frases o continuaciones de 32-128 tokens) en entornos de demo o prototipado rapido.
- Educacion en IA: ejemplo didactico de modelo causal completo, con implementacion de GQA, RoPE y normalizacion publicada, adecuado para cursos de transformers.
- Comparacion frente a otros SLM de ~10M en la Open SLM Leaderboard: replicar los resultados de ARC-Easy, ARC-Challenge, HellaSwag, PIQA y ArithMark-3 y analizar diferencias por diseno.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot `acc_norm`, metodologia Open SLM Leaderboard):

| Benchmark | Ethoric-10M |
|---|---|
| HellaSwag (validation) | 28,75% |
| ARC-Easy (test) | 37,58% |
| ARC-Challenge (test) | 24,66% |
| PIQA (validation) | 59,85% |
| ArithMark-3 (test) | 41,60% |

Comparativa segun la model card:

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Chal | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|---|
| Ethoric-10M (Tech.us) | 9,97M | 12,94 | 28,75% | 37,58% | 24,66% | 59,85% | 41,60% |
| ForgePlex-M2.2-10M | 9,99M | 12,12 | 29,19% | 39,77% | 22,70% | 59,79% | 37,40% |
| heron1i-flash-lite-v2 | 9,92M | 11,11 | 28,86% | 38,89% | 23,38% | 58,54% | 36,70% |
| min-spark-1.6 | 9,96M x 4* | 11,08 | 28,52% | 38,30% | 22,44% | 59,14% | 36,90% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en FP32 (9,97M parametros); con embeddings atados y codigo personalizado, el modelo cabe holgadamente en cualquier GPU consumer, CPU o incluso movil.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 4090, A100, H100 sobran); tambien funciona en CPU en milisegundos por token para secuencias cortas.
- Cabe en GPU consumer: si, en practicamente todas las gamas actuales e incluso en iGPU mediante CPU offload o ejecucion directa en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; `llama.cpp`, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Int Index | Comentario |
|---|---|---|---|---|---|
| Ethoric-10M | 9,97M | 512 | MIT | 12,94 | Mejor ARC-Challenge, PIQA y ArithMark-3 del grupo; mejor indice entero |
| ForgePlex-M2.2-10M | 9,99M | No disponible | No disponible | 12,12 | Mejor HellaSwag y ARC-Easy del grupo |
| heron1i-flash-lite-v2 | 9,92M | No disponible | No disponible | 11,11 | Rendimiento intermedio en HellaSwag y ARC-Easy |
| min-spark-1.6 | 9,96M x 4 | No disponible | No disponible | 11,08 | Configuracion con multiplicador x4 no detallada |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: con 10M de parametros y contexto de 512 tokens, los resultados en ARC-Challenge (24,66%) y HellaSwag (28,75%) son compatibles con capacidad de lenguaje muy limitada; no es apto para tareas de produccion generales.
- Alucinacion: alta probabilidad de continuaciones incoherentes o factualmente incorrectas; la ventana de 512 tokens limita el contexto util y la capacidad de seguir instrucciones complejas.
- Idioma: unicamente ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Especializacion de contexto: entrenado con document masking a 512 tokens, por lo que no debe esperarse extrapolacion fiable mas alla de esa longitud.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar el script antes de usar en entornos de confianza.
- Generacion restringida: `generate()` personalizado solo soporta greedy y top-k; ni `repetition_penalty` ni beam search estan disponibles.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes mas alla de mantener la atribucion de copyright; no se exige atribucion en la generacion.
- Datos de benchmark no verificados: el campo `verified` de los resultados es `false`; proceden del autor y se recomienda replicarlos con la metodologia oficial antes de comparar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/techdotus__Ethoric-10M
- Referencia del autor (model_id citado en la model card): techdotus/Ethoric-10M
- Datasets citados en la model card: HuggingFaceFW/fineweb-edu, HuggingFaceFW/finephrase, HuggingFaceTB/cosmopedia, HuggingFaceTB/finemath, HuggingFaceTB/smollm-corpus, IFM/Pretrain-Behaviors, IFM/TxT360-v2, microsoft/orca-math-word-problems-200k, nampdn-ai/tiny-strange-textbooks, nvidia/OpenMathInstruct-2, openbmb/UltraData-Math, armanc/ScienceQA, AxiomicLabs/FactBase-DCLM, agentlans/high-quality-english-sentences, sentence-transformers/eli5, sentence-transformers/gooaq, sentence-transformers/natural-questions
- Otros enlaces relevantes (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
