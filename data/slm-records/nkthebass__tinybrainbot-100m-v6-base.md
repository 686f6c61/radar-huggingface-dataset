# SLM-Records/nkthebass__tinybrainbot-100m-v6-base

## Resumen
TinyBrainBot-100M-v6-Base es un modelo de lenguaje de 100 millones de parámetros entrenado desde cero por el usuario SLM-Records (nkthebass), como una implementación estándar de Llama (`LlamaForCausalLM`) sin código personalizado. Es la continuación de TinyBrainBot-100M-v5.1-Base, ampliado con 10.000 millones de tokens adicionales de texto web general, hasta completar 39.600 millones de tokens de entrenamiento.

El modelo está orientado a investigación en modelos de lenguaje pequeños: ofrece checkpoints en safetensors y GGUF (F16, Q8_0 y Q4_K_M) con arquitectura Llama clásica (hidden 768, 12 capas, GQA, RoPE, SwiGLU), lo que facilita su integración en vLLM, llama.cpp, Ollama y LM Studio. Su relevancia radica en servir como base reproducible de estudio y como punto de partida para tareas de generación de texto con huella de memoria muy reducida.

Es un modelo base, no un chat: continúa texto y no mantiene conversación instruccional ni soporta tool calling. Su contexto es de 1.024 tokens y su entrenamiento combina datasets web, matemáticos y educativos de fuentes abiertas como FineWeb-Edu, cosmopedia, OpenMathInstruct-2 y orca-math.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only con GQA, SwiGLU, RMSNorm y RoPE |
| Parametros totales | 100.092.672 (75,5M no-embedding + 24,6M embedding atado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16 (201 MB), Q8_0 (107 MB), Q4_K_M (66 MB); safetensors en precisión original |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 32.000 tokens SentencePiece (salto de línea como token propio) |
| Dimensiones | hidden 768, 12 capas, 12 query heads de 64 con 4 KV heads (GQA), SwiGLU 2048 |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only convencional de Llama, sin modificaciones estructurales: 12 capas, 768 dimensiones ocultas, 12 cabezas de consulta de 64 dimensiones con 4 cabezas KV (GQA), MLP SwiGLU de 2048, normalización RMSNorm y embeddings posicionales rotatorios (RoPE). El embedding está atado (24,6M de parámetros) y representa aproximadamente el 25% del total. La tokenizer es SentencePiece con 32.000 tokens, donde los saltos de línea son tokens independientes.

El entrenamiento completó 39.600 millones de tokens: los 29.600 millones heredados de v5.1 más una ejecución continuada de 10.000 millones, con re-calentamiento del learning rate hasta 6e-4 durante 300 pasos, mantenimiento durante 8.000 millones de tokens de texto general y decayencia a cero sobre una mezcla densa en conocimiento de 2.000 millones. El checkpoint publicado corresponde al paso 151.147, ajustado mediante dos pasos de reducción de influencia del entrenamiento sintético aritmético (resta de delta de pesos en capas de atención 0-5 y un top-up de 13 pasos con 20% de práctica aritmética). No se empleó RLHF ni DPO; es un modelo base preentrenado exclusivamente. Los datos provienen de ClimbMix-400B, DCLM-Ultra 1.0 y 1.1, FineWeb-Edu, SmolLM-Corpus, Cosmopedia, Wikipedia, GooAQ, ELI5, FactBase-DCLM, FinePhrase y datasets matemáticos (OpenMathInstruct-2, UltraData-Math, FineMath, Orca-Math y tinybrainbot-3m-math-data).

## Capacidades
- Generación de texto autoregresiva en inglés: continuación de secuencias con ventana de 1.024 tokens.
- Razonamiento básico de sentido común y ciencias elementales (evaluado en HellaSwag, ARC-Easy y ARC-Challenge).
- Aritmética de nivel básico y problemas verbales de matemáticas (evaluado en ArithMark-3).
- Inferencia física intuitiva elemental (PIQA).
- Capacidades de codificación y tool calling: no disponible (modelo base sin fine-tuning instruccional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: limitado al inglés.
- Capacidades especiales: no dispone de modo thinking, visión, audio ni decodificación especulativa documentada.

## Casos de uso
- Investigación y experimentación con modelos pequeños: servir de referencia reproducible para estudiar escalado, curvas de aprendizaje y efectos de mezclas de datos en modelos de ~100M, gracias a la trazabilidad completa del pipeline (39,6B tokens, datasets públicos listados y ajustes documentados).
- Prototipado de generación de texto en local: continuación de prompts en inglés con huella mínima (66 MB en Q4_K_M), adecuado para validar pipelines de `transformers` o `llama.cpp` antes de migrar a modelos mayores.
- Pruebas de infraestructura de inferencia: verificar despliegues en vLLM, TGI, Ollama, LM Studio o Jan con un checkpoint ligero que consume menos de 1 GB de VRAM incluso en F16.
- Evaluación de cuantización: comparar degradación de calidad entre F16, Q8_0 y Q4_K_M con un modelo de 100M donde las diferencias se miden con facilidad y sin coste elevado.
- Generación de texto sintético controlado en lotes: producir continuaciones masivas en inglés para tareas de data augmentation, filtrado o benchmarking interno, aprovechando su baja latencia por token en GPU.
- Educación y demostraciones técnicas: ilustrar en talleres cómo funciona un transformer Llama de 100M entrenado desde cero, con código mínimo y sin dependencias pesadas.
- Línea base para comparativas internas: usar el checkpoint como baseline en evaluaciones de modelos pequeños tipo SmolLM2-135M, KLM-1.6 o GPT-X3-150M.

## Benchmarks y rendimiento
Datos declarados por el autor (model-index oficial de la model card; no verificados). Métricas 0-shot `acc_norm` sobre conjuntos de test completos:

| Benchmark | TinyBrainBot-100M-v6-Base (acc_norm) |
|---|---|
| ARC-Easy | 57,03 |
| ARC-Challenge | 36,09 |
| HellaSwag | 37,52 |
| PIQA | 68,55 |
| ArithMark-3.0 | 44,30 |

Comparativa publicada por el autor contra modelos de tamaño similar (fuente: Open SLM Leaderboard, 2026-11-23):

| Modelo | Params | Int. Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|---|
| TinyBrainBot-100M-v6-Base | 100,1M | 27,20 | 37,52 | 57,03 | 36,09 | 68,55 | 44,30 |
| TinyBrainBot-100M-v5.1-Base | 100,1M | 26,07 | 34,98 | 57,15 | 34,47 | 67,52 | 47,00 |
| KLM-1.6 | 99,0M | 33,95 | 45,28 | 61,07 | 33,53 | 70,18 | 55,90 |
| GPT-X3-150M | 149M | 33,05 | 46,16 | 59,64 | 31,31 | 71,33 | 50,90 |
| KLM-1.5 | 99,0M | 30,26 | 43,74 | 59,68 | 32,68 | 68,55 | 48,20 |
| SmolLM2-135M | 135M | 27,13 | 43,22 | 58,63 | 29,69 | 68,44 | 39,20 |
| MobileLLM-R1-140M-base | 140M | 24,64 | 33,84 | 49,92 | 24,74 | 63,22 | 65,70 |
| void.1 | 90,2M | 24,38 | 39,46 | 49,32 | 29,35 | 67,19 | 43,70 |
| Supra2-100M-Base | 101M | 19,41 | 35,98 | 47,81 | 24,83 | 65,40 | 36,90 |
| GPT-2 | 124M | 13,58 | 31,26 | 39,35 | 22,35 | 62,08 | 35,70 |

El autor también declara un 36,5 en 1.380 problemas aritméticos held-out con temas y formulaciones no vistas. Como nota de la model card, la primera subida del checkpoint puntuaba 51,6 en ArithMark-3 y los pesos se ajustaron el 2026-11-27 para reducir el entrenamiento sintético de aritmética.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,4 GB en F16 (checkpoint de ~201 MB más overhead de activaciones y KV cache), ~0,2 GB en Q8_0 (107 MB) y ~0,15 GB en Q4_K_M (66 MB). El KV cache con contexto de 1.024 tokens y GQA (4 KV heads) es mínimo.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM. Funciona en CPU sin problema y en GPU integrada. GPU recomendadas para inspección del checkpoint en fp32: A100, H100, L4 o RTX 4090, pero no son necesarias.
- Cabe en GPUs de consumo: sí; RTX 3060, RTX 4060, RTX 4090 e incluso GPU integradas (Intel UHD) o Raspberry Pi mediante `llama.cpp`.
- Opciones de despliegue: `transformers` (safetensors), llama.cpp (GGUF), LM Studio, Ollama, Jan, vLLM y TGI (los tags de la librería incluyen `text-generation-inference` y `endpoints_compatible`).
- Notas de uso en llama.cpp: los GGUF usan `add_space_prefix=false`, por lo que el prompt en crudo debe comenzar con un espacio (`-p " The water cycle..."`) para reproducir la salida greedy de `transformers`.
- Latencia y throughput estimados: no disponible (no se publican números concretos; por tamaño, se espera decenas o centenares de tokens por segundo en CPU y miles en GPU, pero no está documentado).

## Comparativa con modelos similares

| Modelo | Params | Contexto | Int. Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-100M-v6-Base | 100,1M | 1.024 | 27,20 | Apache 2.0 | safetensors + GGUF (F16/Q8_0/Q4_K_M) |
| SmolLM2-135M | 135M | 2.048 (configuración común) | 27,13 (según tabla) | no disponible en la información | no disponible en la información |
| GPT-X3-150M | 149M | no disponible | 33,05 | no disponible | no disponible |
| KLM-1.6 | 99,0M | no disponible | 33,95 | no disponible | no disponible |
| MobileLLM-R1-140M-base | 140M | no disponible | 24,64 | no disponible | no disponible |
| GPT-2 | 124M | 1.024 | 13,58 | no disponible | no disponible |

En la comparativa publicada por el autor, TinyBrainBot-100M-v6-Base empatiza con SmolLM2-135M en índice global (27,20 frente a 27,13) y supera a GPT-2, aunque queda por detrás de KLM-1.6, GPT-X3-150M y KLM-1.5. Destaca como mejor modelo en ARC-Challenge entre los comparados (36,09) y en la mitigación del sesgo hacia aritmética sintética frente a MobileLLM-R1-140M-base (que obtiene 65,70 en ArithMark-3 pero 24,64 en el índice global).

## Limitaciones y advertencias
- Es un modelo base: no está alineado con instrucciones, no mantiene conversaciones, no soporta chat templates, ni tool calling ni agentes. No debe emplearse en aplicaciones conversacionales sin fine-tuning posterior.
- Idiomas: solo inglés; cualquier uso en castellano u otras lenguas producirá resultados degradados y mezclas de idiomas.
- Contexto muy limitado: 1.024 tokens; no admite tareas de contexto largo ni resúmenes extensos.
- Riesgo de alucinación: al ser un modelo de 100M entrenado sobre texto web, su fiabilidad factual es muy baja; puede inventar datos, citas o adelantarse a la realidad.
- Sesgos: no hay documentación de auditoría de sesgos; al entrenarse con conjuntos web y sintéticos puede heredar sesgos de género, etnia y estereotipos de sus fuentes (FineWeb-Edu, Wikipedia, DCLM-Ultra).
- Los benchmarks declarados por el autor son no verificados (`verified: false` en el model-index) y se basan en un leaderboard comunitario; conviene tomarlos con cautela.
- Licencia Apache 2.0: permite uso comercial y modificaciones sin restricciones conocidas, pero el autor advierte que el modelo no está pensado para producción más allá de experimentación.
- Prompting sensible al espacio inicial en GGUF: si se omite el espacio inicial en llama.cpp, la salida difiere en la primera tokenización respecto a `transformers`.
- Riesgo de seguridad: sin filtros ni alineamiento, puede reproducir contenido tóxico presente en los datasets de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-100m-v6-base
- Modelo anterior (TinyBrainBot-100M-v5.1-Base): https://huggingface.co/nkthebass/tinybrainbot-100m-v5.1-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets citados en la model card: karpathy/climbmix-400b-shuffle, ArrowLabs/DCLM-Ultra, ArrowLabs/DCLM-Ultra-1.1, HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/cosmopedia, wikimedia/wikipedia, sentence-transformers/gooaq, sentence-transformers/eli5, AxiomicLabs/FactBase-DCLM, HuggingFaceFW/finephrase, nvidia/OpenMathInstruct-2, openbmb/UltraData-Math, HuggingFaceTB/finemath, microsoft/orca-math-word-problems-200k, nkthebass/tinybrainbot-3m-math-data
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
