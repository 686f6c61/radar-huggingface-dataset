# SupraLabs/Supra2.7-M3-Base

## Resumen

Supra2.7-M3-Base es un modelo de lenguaje de 102.114.624 parámetros desarrollado por SupraLabs, construido sobre una arquitectura puramente de espacio de estados (SSM) de tipo Mamba-3 SISO, sin capas de atención. Se trata de un modelo base (no instruido) entrenado sobre 24,13 mil millones de tokens con una ventana de contexto nominal de 262.144 tokens, lo que lo convierte en un caso interesante para estudiar el escalado de SSM puros a contextos muy largos con estado recurrente constante.

Su relevancia radica en dos aspectos: por un lado, demuestra que un modelo de ~100M de parámetros puede mantener un estado recurrente fijo de 9,25 MiB independientemente de la longitud de contexto (sin KV cache), lo que abarata enormemente la inferencia en contextos largos; por otro, publica resultados honestos de recuperación de información (needle in a haystack) que muestran dónde está el límite real de esa ventana de 262k. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con código personalizado (`trust_remote_code=True`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-3 SISO (SSM puro, sin capas de atención), 12 bloques con mixer Mamba-3 y MLP SwiGLU |
| Parámetros totales | 102.114.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrenamiento); rendimiento fiable hasta ~16k, parcial en 32k-64k |
| Tipos de cuantización | No disponible (pesos publicados en bf16; el autor menciona 204 MB en bf16 y 408 MB en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código Python personalizado `modeling_mamba3.py`) |

Detalles adicionales de arquitectura: `d_inner` 1536, 24 cabezas de 64, `d_state` 128, chunk 64, rotary en 64 de las 128 dimensiones de estado (`rope_fraction` 0.5), discretización trapezoidal, matriz `A` dependiente de datos (activación heavy-tail, floor 1e-4, `dt_bias` init 0.001..0.1), embeddings de entrada/salida atados, RMSNorm, vocabulario de 4100 tokens (4096 ids BPE más 4 ids añadidos en 4096-4099: `<|im_start|>`, `<|im_end|>`, etiquetas think). EOS y pad son el id 0 (`<|endoftext|>`).

## Arquitectura y entrenamiento

La arquitectura es un transformer-like de 12 bloques con pre-norm residual, donde el mixer es un SSM Mamba-3 SISO y el MLP es SwiGLU con dimensión oculta 1920. No hay capas de atención en ningún punto. El estado recurrente ocupa 0,75 MiB por capa (matriz SSM más vectores k/v/angle), 9,25 MiB en total en fp32, constante para cualquier contexto hasta 262.144 tokens. El decodificador de referencia `modeling_mamba3.py` es una transcripción en PyTorch puro del kernel de entrenamiento (scan por chunks más un paso exacto de un solo token para generación O(1)), sin necesidad de kernels Triton.

El entrenamiento se realizó en una sola pasada sobre 24,13B tokens de 11 fuentes: 8,00B de `karpathy/climbmix-400b-shuffle`, 4,30B de `openbmb/Ultra-FineWeb`, 4,30B de `HuggingFaceTB/smollm-corpus` (Cosmopedia v2), 3,00B de `IFM/TxT360-v2`, 2,35B de `nvidia/OpenMathInstruct-2`, 1,36B de `open-web-math/open-web-math`, 0,55B de `AI-MO/NuminaMath-CoT`, 0,15B de `roneneldan/TinyStories`, 0,058B de `crumb/openstax-text`, 0,053B de `microsoft/orca-math-word-problems-200k` y 0,002B de `openai/gsm8k`. Cada paso procesa 8 ventanas de 262.144 tokens (2.097.152 tokens/paso), 11.504 pasos en total. Cada ventana de 256k se ejecuta como 8 segmentos de 32.768 tokens con el estado Mamba arrastrado entre segmentos y checkpointing de activaciones por segmento (gradientes exactos). La pérdida es cross-entropy de siguiente token en todas las posiciones, con el estado arrastrado a través de fronteras de documentos empaquetados dentro de una ventana (sin document masking). Optimizador: Muon 0.01 sobre las 60 matrices de bloque (98,87M parámetros), AdamW 3e-3 sobre embeddings, normas y sesgos (3,25M parámetros), 5 iteraciones de Newton-Schulz, momentum 0.95, grad clip 1.0. Schedule: warm-up lineal en el primer 2 %, constante hasta el 50 %, decay lineal a cero en el último 50 %. Hardware: una RTX PRO 6000 Blackwell de 96 GB en molab, bf16, 19,34 s/paso, 108,4k tok/s, pico de 60,2 GB, 13,3 % de MFU en la convención 6N frente a un pico bf16 de ~500 TFLOPS (el kernel de scan Mamba-3 SISO está limitado por latencia con 24 cabezas x batch 8). No hubo instrucción tuning, ni etapa de extensión de contexto, ni plantilla de chat.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación recurrente O(1) por token (el coste de decodificación no crece con la longitud de contexto).
- Modelo base sin instrucción: no sigue instrucciones ni mantiene formato de chat de forma fiable.
- Recuperación de información en contexto largo: funciona bien hasta 16k tokens, parcial en 32k-64k y poco fiable en 128k-256k según las pruebas del autor.
- Razonamiento matemático y de código: el corpus incluye OpenMathInstruct-2, NuminaMath-CoT, open-web-math y gsm8k, por lo que hay exposición a matemáticas y problemas de código, aunque no se reportan benchmarks específicos de HumanEval o GSM8K.
- Soporte de tool calling / function calling: no disponible (modelo base sin instrucción).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; la prueba de dos saltos del autor falla más allá de 8k tokens.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: estado recurrente constante de 9,25 MiB sin KV cache; `generate` sobrescrito para usar prefill más paso recurrente de un token; los 4 ids especiales 4096-4099 no son utilizables como especiales (nunca aparecen como objetivos de entrenamiento y sus filas reciben solo el gradiente de softmax, con norma 2.0 frente a 5.5 de media en filas entrenadas y logits de ~-7.8, rango ~3600 de 4100).

## Casos de uso

- Investigación en arquitecturas SSM: el modelo sirve como banco de pruebas reproducible para estudiar el escalado de Mamba-3 SISO puro a contextos de 256k con estado recurrente fijo, comparando curvas de pérdida y recuperación frente a híbridos como Supra2.6-Pro-Base.
- Inferencia en hardware muy limitado: con 204 MB en bf16 y 9,25 MiB de estado, cabe en GPUs de 4 GB o incluso en CPU; el autor reporta 1540 tok/s de prefill y 64 tok/s de decode en una GTX 750 de 4 GB en fp32 con 423 MB de VRAM pico.
- Procesamiento de documentos largos con memoria acotada: para tareas de resumen o extracción sobre textos de decenas de miles de tokens donde el coste de KV cache sería prohibitivo, el estado constante de 9,25 MiB permite mantener contextos largos sin crecimiento de memoria, aceptando la pérdida de recall más allá de 16k-32k.
- Base para fine-tuning específico de dominio: al ser un modelo base Apache 2.0 de 100M, es adecuado como punto de partida para ajuste supervisado en tareas concretas (clasificación, extracción, generación de texto de dominio) con requisitos de cómputo modestos.
- Estudio de límites de recuperación en contexto largo: las pruebas de needle in a haystack publicadas (6/6 hasta 16k, 5/6 en 64k, 3/6 en 128k, 2/6 en 256k) permiten usar el modelo como referencia para investigar técnicas de extensión de contexto en SSM.
- Evaluación comparativa de kernels y decodificación: el decodificador de referencia en PyTorch puro (sin Triton) y el paso de un token que coincide con el forward completo a 9,5e-6 en logits de escala 18,9 lo hacen útil para validar implementaciones de scan y kernels de Mamba-3.
- Generación de texto creativo o de dominio en inglés con sampling: el autor recomienda sampling con `temperature=0.8`, `top_p=0.9` y `repetition_penalty=1.1`, ya que la decodificación greedy tiende a entrar en bucles.

## Benchmarks y rendimiento

Evaluación final a 24,1B tokens, zero-shot `acc_norm`:

| Tarea | Resultado |
|---|---|
| HellaSwag | 33,26 |
| ARC-Easy | 35,52 |
| ARC-Challenge | 23,04 |
| PIQA | 64,20 |
| Media | 39,01 |

Comparación con Supra2.6-Pro-Base (85,1M, híbrido GDN-2/atención de 32 capas, contexto 2k, memoria n-gram, mismo corpus) a 24,0B tokens: media de 42,45 en las mismas cuatro tareas (43,4 tras la extensión de contexto a 8k). Evolución de la media de Supra2.7-M3-Base: 31,6 a 0,1B, 36,5 a 2B, 38,3 a 7B, 39,3 a 14,5B y 39,0 a 24,1B (plana entre 14,5B y el final).

Recuperación en contexto largo (needle in a haystack, valor de 5 dígitos, haystack sintético repetitivo, opción múltiple de 4 vías, 3 profundidades x 2 semillas):

| Contexto | 1k-16k | 32k | 64k | 128k | 256k |
|---|---|---|---|---|---|
| Puntuación | 6/6 | 6/6 | 5/6 | 3/6 | 2/6 |

El horizonte creció con los tokens: a 0,9B era 10/36 en 1k-32k, a 7,8B perfecto hasta 16k, a 17,4B perfecto hasta 32k con 5/6 en 64k. En un setup más difícil (haystack de texto natural, puntuación por dígito exacto) la recuperación es mucho más débil: el margen de log-probabilidad sobre distractores cae de 1,8 nats/token a 1k hasta 0,26 a 32k, los 5/5 dígitos exactos son raros más allá de 2k, y una pregunta de dos saltos (el número de beta es el número de alpha) se rompe más allá de 8k.

## Requisitos de hardware

- VRAM para inferencia: pesos de 204 MB en bf16 (408 MB en fp32) más 9,25 MiB de estado recurrente en fp32, constante para cualquier contexto hasta 262.144 tokens (sin KV cache).
- GPU recomendadas: el autor reporta 423 MB de VRAM pico en una GTX 750 de 4 GB en fp32; cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~0,5-1 GB de VRAM libre, y en GPUs antiguas de 4 GB como la GTX 750.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el código `modeling_mamba3.py` incluido; no se mencionan soportes de vLLM, llama.cpp, Ollama o TGI (no disponibles en la información proporcionada).
- Latencia y throughput: 1540 tok/s de prefill y 64 tok/s de decode en una GTX 750 de 4 GB en fp32; en entrenamiento, 108,4k tok/s con una RTX PRO 6000 Blackwell de 96 GB en bf16 (19,34 s/paso de 2.097.152 tokens, 13,3 % MFU).

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Media HellaSwag/ARC-E/ARC-C/PIQA | Licencia |
|---|---|---|---|---|---|
| Supra2.7-M3-Base | 102,1M | Mamba-3 SISO puro (SSM) | 262.144 (fiable ~16k) | 39,01 | Apache 2.0 |
| Supra2.6-Pro-Base | 85,1M | Híbrido GDN-2/atención, 32 capas, memoria n-gram | 2k (8k tras extensión) | 42,45 (43,4 tras extensión 8k) | No disponible en la información |
| Otros modelos de ~100M | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo en la información proporcionada es Supra2.6-Pro-Base del mismo autor y mismo corpus: Supra2.7-M3-Base obtiene una media 3,4 puntos inferior (39,01 frente a 42,45) pero ofrece una ventana nominal de 262k frente a 2k y un estado recurrente constante sin KV cache. No se dispone de datos de otros modelos de la misma categoría (SSM puros de ~100M) en la información disponible.

## Limitaciones y advertencias

- Modelo base sin instrucción tuning ni plantilla de chat: no es adecuado para uso conversacional directo sin fine-tuning.
- Los 4 ids especiales 4096-4099 (`<|im_start|>`, `<|im_end|>`, etiquetas think) nunca aparecen en el corpus de entrenamiento; sus filas reciben solo el gradiente de softmax y no son utilizables como tokens especiales.
- Calidad inferior a Supra2.6-Pro-Base en los cuatro benchmarks publicados (media 39,0 frente a 42,45) y curva de pérdida plana tras 14,5B tokens, lo que sugiere saturación del entrenamiento.
- Recall en contexto largo: fiable hasta 16k, parcial en 32k-64k y no fiable en 128k-256k; el autor recomienda tratar la banda 32k-64k como límite blando, no como garantía dura.
- En haystack de texto natural con puntuación por dígito exacto, la recuperación es mucho más débil (margen de 1,8 nats/token a 1k cayendo a 0,26 a 32k; preguntas de dos saltos rotas más allá de 8k).
- Decodificación greedy tiende a entrar en bucles; se recomienda sampling con penalización de repetición.
- Solo inglés: no hay capacidades multilingües.
- Riesgo de alucinación: al ser un modelo base de 100M entrenado en una sola pasada, la generación de hechos es poco fiable; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el código personalizado (`trust_remote_code=True`) debe revisarse antes de desplegar en producción.
- Requiere `trust_remote_code=True` y ejecuta código Python del repositorio, lo que implica un riesgo de seguridad en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/Supra2.7-M3-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
