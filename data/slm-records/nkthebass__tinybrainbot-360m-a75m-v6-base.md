# SLM-Records/nkthebass__tinybrainbot-360m-a75m-v6-base

## Resumen

TinyBrainBot-360M-A75M-v6-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el autor independiente nkthebass y publicado bajo el perfil SLM-Records. Con 383,4 millones de parámetros totales y solo 75,7 millones activos por token, emplea 24 expertos SwiGLU por capa con enrutamiento top-4, y se carga como un `MixtralForCausalLM` estándar de la librería transformers sin código personalizado.

El modelo se entrenó sobre 26,8 mil millones de tokens repartidos entre texto web de alta calidad (ClimbMix, DCLM-Ultra, FineWeb-Edu), libros, textos escolares, matemáticas y问答. Esta sexta versión continúa el entrenamiento de v5.1-Base durante 8,7B tokens adicionales y mejora sus resultados en HellaSwag (+5,3), ARC-Easy (+4,4), ARC-Challenge (+2,3) y PIQA (+4,5). Su contexto es de 2.048 tokens y su licencia Apache 2.0.

Su relevancia radica en ser un experimento reproducible de MoE de tamaño muy reducido, con apenas 75M parámetros activos por token, lo que permite ejecutarlo en hardware muy modesto (incluso en CPU con GGUF Q4_K_M de 239 MB) manteniendo un rendimiento competitivo frente a alternativas densas como SmolLM2-135M o KLM-1.6 en los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (MixtralForCausalLM), GQA, RMSNorm, RoPE |
| Parametros totales | 383,4 M (383.429.376 según metadatos del Hub) |
| Parametros activos | 75,7 M no-embedding por token + 24,6 M de embedding compartido |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF F16 (768 MB), Q8_0 (409 MB), Q4_K_M (239 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Especificaciones adicionales: hidden size 768, 12 capas, 12 cabezas de consulta de 64 dimensiones con 4 cabezas KV (GQA), 24 expertos SwiGLU de anchura 512 por capa con top-4, vocabulario de 32.000 tokens SentencePiece.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con atención de consulta agrupada (GQA, 4 cabezas KV) y enrutamiento de mezcla de expertos top-4 sobre 24 expertos SwiGLU por capa. Al ser compatible con `MixtralForCausalLM`, no requiere código personalizado de atención ni de enrutamiento y se puede servir con herramientas estándar de transformers. El tokenizador es SentencePiece con 32.000 entradas, y los saltos de línea se tokenizan por separado.

El entrenamiento se realizó desde cero en tres fases que suman 26,8B tokens: los 17,9B originales de v5.1-Base, 8,7B de continuación y 0,20B de ajuste en un subconjunto de expertos con datos de ciencia. En la continuación, la tasa de aprendizaje se recalentó durante 300 pasos hasta 6e-4, se mantuvo durante 7,5B tokens de texto general y se decae sobre una mezcla con mayor densidad de conocimiento. La mezcla de 6,5B tokens incluye ClimbMix (38%), DCLM-Ultra (27%), FineWeb-Edu (6%), libros de Gutenberg y BookCorpus (6%), Cosmopedia y WikiHow (6%), matemáticas de OpenMathInstruct-2, UltraData-Math, FineMath y Orca-Math (5%), preguntas y respuestas de GooAQ, FactBase-DCLM y finephrase (5%), Wikipedia (4%) y práctica aritmética sintética propia (3%). Se añadió una extensión de 1,0B tokens con transcripciones de YouTube-Commons, entre otros. El autor indica que no usó datos de entrenamiento ni de test de los benchmarks evaluados.

## Capacidades

- Generación de texto en inglés en modo continuación, propio de un modelo base.
- Razonamiento de sentido común y conocimiento general en el rango habitual de los modelos de 100-400M.
- Aritmética elemental y problemas de matemáticas escolares, con datos específicos de entrenamiento.
- Capacidad de complementar texto sobre temas científicos y factuales.
- Salida compatible con transformers (safetensors) y con llama.cpp, LM Studio, Ollama y Jan mediante GGUF.
- No soporta chat ni formato instructivo: es un modelo base.
- No soporta tool calling, function calling ni modo agente.
- No dispone de capacidades de visión ni de audio.
- Multilingüismo: solo inglés.

## Casos de uso

- **Autocompletado de texto corto en entornos locales**: el modelo continúa texto en inglés y cabe en GGUF Q4_K_M (239 MB), por lo que puede integrarse en editores o utilidades de línea de comandos ejecutándose en CPU o GPU de gama baja.
- **Generación de contenidos escolares o técnicos breves**: su entrenamiento incluye Cosmopedia, WikiHow y libros, lo que le permite producir párrafos explicativos sobre temas didácticos en ventanas de hasta 2.048 tokens.
- **Prototipado de pipelines MoE**: al cargarse como `MixtralForCausalLM`, sirve como banco de pruebas para estudiar enrutamiento de expertos, cuantización y rendimiento de MoE de tamaño reducido sin necesidad de infraestructura grande.
- **Evaluación comparativa de modelos pequeños**: es útil como referencia en experimentos de scaling laws o de entrenamiento desde cero con presupuesto de tokens, dado que el autor publica la mezcla detallada de datos y las puntuaciones por benchmark.
- **Generación de problemas y soluciones aritméticas simples**: el modelo fue entrenado con datasets de matemáticas escolares y práctica aritmética sintética, por lo que puede usarse para generar ejercicios de aritmética elemental en inglés.
- **Educación en investigación de IA abierta**: por su licencia Apache 2.0 y su publicidad de datos y hotpot de entrenamiento, sirve como material didáctico para estudiar el proceso completo de entrenamiento de un MoE desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, `acc_norm`; entre paréntesis la exactitud bruta cuando el autor la publica):

| Benchmark | acc_norm | raw acc | Verificado |
|---|---|---|---|
| ARC-Easy (test) | 62,54 | 69,11 | No (declarado por el autor) |
| ARC-Challenge (test) | 38,05 | 36,09 | No |
| HellaSwag (validation) | 43,20 | 35,10 | No |
| PIQA (validation) | 72,03 | 70,95 | No |
| ArithMark-3.0 (test) | 44,70 | — | No |

Comparativa publicada por el autor (Intelligence Index definido por el Open SLM Leaderboard):

| Modelo | Params | Int Index | HellaSwag | ARC-E | ARC-C | PIQA |
|---|---:|---:|---:|---:|---:|---:|
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M act.) | 32,64 | 43,20 | 62,54 | 38,05 | 72,03 |
| TinyBrainBot-360M-A75M-v5.1-Base | 383M (75M act.) | 25,96 | 37,90 | 58,12 | 35,75 | 67,57 |
| SmolLM2-360M | 362M | 41,86 | 56,30 | 68,48 | 38,31 | 71,60 |
| MobileLLM-R1-360M-base | 359M | 38,65 | 44,20 | 61,32 | 34,56 | 68,44 |
| KLM-1.6 | 99,0M | 33,95 | 45,28 | 61,07 | 33,53 | 70,18 |
| GPT-X3-150M | 149M | 33,05 | 46,16 | 59,64 | 31,31 | 71,33 |
| Rambley-V3-350M | 343M | 31,54 | 49,11 | 58,96 | 31,66 | 71,65 |
| LFM-2.5-350M-Base | 355M | 30,62 | 45,16 | 68,86 | 41,13 | 67,63 |
| SmolLM2-135M | 135M | 27,13 | 43,22 | 58,63 | 29,69 | 68,44 |

El autor reporta además 46,7 sobre 1.380 problemas aritméticos retenidos, con habilidades y formulaciones no vistas en entrenamiento. No consta si los demás modelos de la tabla se evaluaron con la misma metodología por parte del autor o si los valores proceden directamente del leaderboard.

## Requisitos de hardware

- VRAM estimada en F16: alrededor de 800 MB para los pesos, más la caché KV; holgado por debajo de 1,5 GB en GPU.
- VRAM estimada en Q8_0: ~450 MB; en Q4_K_M: ~250-300 MB.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, incluso iGPUs o CPU con 4-8 GB de RAM para los GGUF cuantizados.
- No requiere GPU de gran formato (A100, H100); su uso principal sería prototipado o inferencia en lotes grandes.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, LM Studio, Ollama y Jan mediante GGUF; text-generation-inference aparece entre las tags y el modelo es compatible con la API de endpoints.
- Latencia y throughput: no publicados. Con 75M parámetros activos y contexto de 2.048, la inferencia en CPU con Q4_K_M es viable en tiempo real para respuestas cortas.
- Recomendación del autor para llama.cpp: iniciar el prompt con un espacio para que la generación greedy coincida con transformers.

## Comparativa con modelos similares

| Aspecto | TinyBrainBot-360M-A75M-v6-Base | SmolLM2-360M | MobileLLM-R1-360M-base | KLM-1.6 (99M) |
|---|---|---|---|---|
| Parámetros totales | 383M | 362M | 359M | 99,0M |
| Parámetros activos | 75,7M (MoE) | 362M (denso) | 359M (denso) | 99M (denso) |
| Contexto | 2.048 tokens | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente |
| HellaSwag | 43,20 | 56,30 | 44,20 | 45,28 |
| ARC-Easy | 62,54 | 68,48 | 61,32 | 61,07 |
| ARC-Challenge | 38,05 | 38,31 | 34,56 | 33,53 |
| PIQA | 72,03 | 71,60 | 68,44 | 70,18 |
| Intelligence Index | 32,64 | 41,86 | 38,65 | 33,95 |
| Licencia | Apache 2.0 | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente |
| Formatos | safetensors, GGUF | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente |

Frente a los modelos densos del mismo rango de tamaño (SmolLM2-360M, MobileLLM-R1-360M-base), TinyBrainBot-360M-A75M-v6-Base queda por detrás en HellaSwag y ARC-Easy, aunque empata o supera en PIQA y se queda cerca en ARC-Challenge. Su ventaja diferencial es el coste de inferencia por token (75,7M parámetros activos) y una licencia Apache 2.0 explícita, además de pesos GGUF de hasta 239 MB.

## Limitaciones y advertencias

- Es un modelo base: no responde a instrucciones ni mantiene formato de conversación; requiere prompt de continuación.
- Solo inglés; no se ha entrenado para otros idiomas.
- Contexto muy limitado: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno prolongadas.
- Riesgo elevado de alucinación y datos incorrectos, típico de modelos de este tamaño y con presupuesto de 26,8B tokens.
- Sesgos heredados de los datasets de origen (web, libros, Wikipedia); sin filtros o alineación reportados, no hay RLHF ni DPO documentados.
- Evaluaciones no verificadas: los resultados del model-index tienen `verified: false`, por lo que proceden del autor y no de un tercero independiente.
- Los datos de la tabla comparativa del autor pueden no ser directamente comparables si los demás modelos se evaluaron con otra configuración o versión.
- En GGUF y llama.cpp, el autor indica que el prompt debe empezar con un espacio para que la salida greedy coincida con transformers; de lo contrario el comportamiento puede diferir.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir el riesgo de calidad y debe verificar la exactitud factual de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-360m-a75m-v6-base
- Versión anterior v5.1-Base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-base
- Open SLM Leaderboard (definición del Intelligence Index): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset ArrowLabs/DCLM-Ultra: https://huggingface.co/datasets/ArrowLabs/DCLM-Ultra
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset nkthebass/tinybrainbot-3m-math-data: https://huggingface.co/datasets/nkthebass/tinybrainbot-3m-math-data
