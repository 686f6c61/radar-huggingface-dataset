# wiltodelta/raiw-text-rewriter-9b

## Resumen

RAIW Text Rewriter 9B (identificador `wiltodelta/raiw-text-rewriter-9b`) es un modelo de reescritura de prosa entrenado por el desarrollador independiente wiltodelta a partir del modelo base Qwen3.5-9B (8.953.803.264 parámetros). Su propósito es transformar texto generado por IA en prosa con cadencia humana natural, preservando la fidelidad factual y los datos numéricos exactos. Forma parte del proyecto `remove-ai-watermarks`, una herramienta de código abierto para eliminar marcas de agua invisibles en texto.

El modelo se entrenó en tres fases: SFT con LoRA sobre 13.665 pares limpios en 9 idiomas y 35 dominios, DPO offline estratificado por idioma con verificación factual, y DPO on-policy con GPTZero 5.0b como oráculo. El resultado declarado por el autor es una tasa de aprobación del 93,9% en fidelidad factual estricta y un 98,3% de fidelidad numérica exacta en una sola pasada (1-shot), sin necesidad de muestreo Best-of-K.

Es relevante ahora porque aborda un problema práctico creciente: la detección de texto generado por IA (GPTZero y similares) afecta a flujos editoriales, académicos y de desarrollo, y este modelo ofrece una alternativa abierta (Apache-2.0) y desplegable localmente frente a servicios propietarios de humanización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_seq_length = 4096`) |
| Tipos de cuantización | bf16, GGUF (Q4_K_M 5,3 GiB, Q8_0 8,9 GiB), MLX 4-bit (4,69 GiB) |
| Idiomas soportados | EN, RU, DE, FR, ES, PT, ZH, JA, KO (9 idiomas; metadatos Hub solo declaran en, ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B en `bfloat16` (~16,7 GiB de pesos) y se ajusta mediante tres etapas documentadas por el autor. La etapa 1 es un SFT de una época con LoRA (`r = 64`, `alpha = 128`, `completion_only_loss = True`, `max_seq_length = 4096`) sobre 13.665 pares `(IA -> humano auténtico pre-2022)` estrictamente limpiados, con exactitud numérica y de Markdown, y consistencia de alfabeto. El conjunto total (train/valid/test) suma 15.135 pares, con un único prompt de sistema, cubriendo 9 idiomas y 35 dominios (empresa, finanzas personales, derecho, política/Federal Register, ingeniería de software, escritura, academia, arXiv, Hacker News, Wikinews, RFC de IETF 7200-8104 y Wikipedia en Markdown de 750-1.600 palabras). Los pares se generaron con tres familias de profesores: `gpt-4o-mini`, `gpt-4.1-mini` y `gemini-3.1-flash-lite-preview`.

La etapa 2 aplica DPO offline en `bf16` (`beta = 0.08`, `lr = 5e-6`, `max_new_tokens = 2000`) sobre 2.000 prompts estratificados: 1.500 en inglés optimizando un apilamiento sustituto calibrado `Desklib + RoBERTa`, condicionado a `trigram_jaccard < 0.55`, números exactos, encabezados Markdown y un juez factual estricto `gpt-4.1-mini`; y 500 prompts no ingleses (RU, DE, FR, ES, PT, ZH, JA, KO) solo con comprobaciones duras factuales/de alfabeto y el juez `gpt-4.1-mini`, sin dilución por detectores ingleses. La etapa 3 (v7 a v9) añade DPO on-policy con GPTZero Model 5.0b como oráculo en vivo: 1.243 ejemplos SFT y 436 pares DPO on-policy (231 pares directos de GPTZero 5.0b, 54 pares de estilo de alto margen y 151 pares negativos de protección factual). La inferencia recomendada usa plantilla ChatML con `enable_thinking=False`, `temperature=1.0`, `top_p=0.95` y `bfloat16` en CUDA/MPS.

## Capacidades

- Reescritura de texto generado por IA hacia prosa con cadencia humana, preservando números exactos y estructura Markdown.
- Transferencia de estilo factual en 9 idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO).
- Cobertura de 35 dominios, incluidos negocios, finanzas, derecho, política, ingeniería de software, academia y RFC técnicos.
- Procesamiento de documentos Markdown medios y extra-largos (hasta 750-1.600 palabras en los datos de entrenamiento).
- Reducción de detección por GPTZero 5.0b declarada por el autor (95,5% de tasa humana en 12 dominios en inglés, N=22).
- Integración con la biblioteca `remove-ai-watermarks` y CLI `remove-ai-watermarks text invisible`.
- Compatible con `llama.cpp`, Ollama y MLX (Apple Silicon) mediante las builds cuantizadas publicadas.
- No se declara soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza editorial de borradores asistidos por IA: el modelo reescribe pasajes generados por IA en un documento Markdown conservando cifras, encabezados y estructura, de modo que el texto final mantiene la fidelidad factual (98,3% de exactitud numérica declarada) mientras reduce las señales de detección.
- Publicación de contenido técnico en blogs y documentación: con cobertura de dominios de ingeniería de software, RFC y arXiv, puede reescribir notas técnicas o resúmenes de papers manteniendo terminología y referencias numéricas.
- Flujos académicos y de política: la cobertura de los dominios de derecho, política/Federal Register y academia permite reescribir borradores de informes o resúmenes legales preservando fechas, importes y citas numéricas.
- Atención al cliente y comunicaciones corporativas multilingües: al soportar 9 idiomas, puede normalizar respuestas generadas por IA en inglés, español, alemán, francés, portugués, ruso, chino, japonés y coreano con un único prompt de sistema.
- Integración en pipelines de CI/CD de contenido: mediante la CLI `remove-ai-watermarks text invisible draft.md -o clean.md` y la API Python `raiw.remove_text_invisible`, puede añadirse como paso de prepublicación que reescribe Markdown antes de desplegar documentación.
- Despliegue local en Apple Silicon: la build MLX 4-bit (4,69 GiB) permite ejecutar la reescritura en portátiles con chip Apple sin enviar texto a servicios externos, útil para material confidencial.
- Evaluación de robustez de detectores: investigadores pueden usar el modelo como generador controlado para medir la sensibilidad de GPTZero y otros detectores, con la salvedad de las limitaciones éticas y de licencia indicadas más abajo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el benchmark `Held-Out 35-Domain 9-Language Benchmark (v6)`, evaluación 1-shot:

| Métrica | Valor | Ámbito |
|---|---|---|
| Strict LLM Fact Judge Pass Rate | 93,9% | 9 idiomas, N=115 |
| Exact Numeric Fidelity | 98,3% | 9 idiomas, N=115 |
| Live GPTZero 5.0b Human Rate | 95,5% | 12 dominios EN, N=22 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~16,7 GiB de pesos, por lo que se necesita una GPU con al menos 24 GiB para inferencia cómoda con contexto moderado.
- GGUF Q4_K_M: 5,3 GiB; Q8_0: 8,9 GiB. La versión Q4_K_M cabe en GPUs consumer de 8 GiB (RTX 3060 Ti, RTX 4060, RTX 4070) con margen para contexto.
- MLX 4-bit: 4,69 GiB, apta para Apple Silicon (M1/M2/M3/M4 con 8 GiB o más de memoria unificada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16 en producción; RTX 4090 (24 GiB) para bf16 en un solo equipo; RTX 3090/4080 para Q8_0.
- Opciones de despliegue: `transformers` (bf16), `llama.cpp` y Ollama (GGUF), MLX (Apple Silicon), y la CLI/API de `remove-ai-watermarks`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| raiw-text-rewriter-9b | ~9B | No disponible | Reescritura factual / humanización, 9 idiomas | Apache-2.0 |
| raiw-text-rewriter-12b (Gemma-4-12B, v11) | ~12B | No disponible | Sucesor declarado por el autor; NLI multilingüe 0,991 y 2,6x menos rechazos factuales | No disponible |
| raiw-text-rewriter-4b | ~4B | No disponible | Versión compacta de la misma familia (bf16, GGUF 2,6 GiB, MLX 2,22 GiB) | No disponible |
| Qwen3.5-9B (base) | ~9B | No disponible | Modelo generalista; no especializado en reescritura factual | Apache-2.0 |

El autor indica que este modelo ha sido superado por `wiltodelta/raiw-text-rewriter-12b` (v11), con mayor NLI multilingüe (0,991), 2,6 veces menos rechazos factuales por API y mejor rendimiento en GPTZero 5.0b en vivo. Para despliegues con menos memoria, la familia 4B ofrece builds más ligeras.

## Limitaciones y advertencias

- El modelo está declarado como superado por el autor en favor de la versión 12B (v11); conviene evaluar esa alternativa antes de desplegar la 9B.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); las métricas de GPTZero se basan en N=22 en 12 dominios en inglés, una muestra pequeña.
- Los metadatos del Hub declaran solo `en` y `ru` como idiomas, aunque la model card y las etiquetas indican 9; la cobertura real de los otros 7 idiomas debe validarse en el caso de uso concreto.
- Riesgo de alucinación y de deriva factual inherente a cualquier reescritura generativa; el autor mitiga con un juez factual y comprobaciones numéricas, pero no hay garantía de fidelidad absoluta en dominios fuera de los 35 entrenados.
- Uso dual: la finalidad declarada es eliminar marcas de agua de IA y evadir detectores como GPTZero, lo que puede entrar en conflicto con políticas de integridad académica, editorial o de plataformas; la licencia Apache-2.0 permite uso comercial, pero el usuario debe evaluar el cumplimiento normativo y ético en su jurisdicción y contexto.
- El repositorio ocupa 89,6 GB, mayormente por las múltiples variantes de pesos; conviene descargar solo la build necesaria.
- No se declara soporte de tool calling ni de razonamiento extendido, por lo que no es adecuado como modelo generalista de agentes.
- No hay datos de latencia ni de rendimiento en producción publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Sucesor 12B (v11): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Versión compacta 4B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Familia 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Build GGUF 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Build GGUF/Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- Build MLX 4-bit 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Repositorio `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
