# Sunny8804/slm-125m-bio-base

## Resumen

`slm-125m-bio-base` es un modelo de lenguaje pequeno (SLM) de 125,8 millones de parametros, con arquitectura tipo Llama, entrenado desde cero por el usuario Sunny8804 sobre un corpus biomedical y educativo en ingles. Se distribuye bajo licencia Apache 2.0 y esta pensado como pieza base (modelo de completado de frases) antes de fases posteriores de ajuste supervisado y alineacion.

El modelo usa una arquitectura transformer decoder-only compatible con `transformers.LlamaForCausalLM` (12 capas, hidden 768, 12 cabezas MHA, MLP SwiGLU), con embeddings de entrada y salida compartidos y una ventana de contexto de 1.024 tokens. Emplea un tokenizador BPE a nivel de byte propio de 16.384 tokens, entrenado junto al modelo.

Su relevancia radica en el enfoque de eficiencia y reproducibilidad: el pretraining completo se ejecuto en 8 GPU H100 durante unos 35,5 minutos de computo, con un coste total declarado de aproximadamente 19,05 USD, sobre 1.630 millones de tokens de entrenamiento (3,26B tokens vistos en 2 epocas). Es un ejemplo de pipeline completo y documentado (limpieza, deduplicacion, descontaminacion de benchmarks y entrenamiento) para dominios biomedicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), Pre-RMSNorm, RoPE, SwiGLU, MHA |
| Parametros totales | 125.848.320 (~125,8M), embeddings de entrada/salida compartidos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Detalles adicionales de geometria: 12 capas, hidden size 768, 12 cabezas de atencion con dimension de cabeza 64, `intermediate_size` 3.072, `rms_norm_eps` 1e-5, RoPE con theta 10.000, vocabulario de 16.384 tokens BPE byte-level con tokens especiales `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|user|>`, `<|assistant|>`, `<|system|>`. Precision de publicacion: bfloat16. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

Arquitectura transformer densa tipo Llama con 12 capas, atencion multi-cabeza (no GQA), normalizacion Pre-RMSNorm y MLP SwiGLU. El tokenizador BPE byte-level de 16.384 tokens se entreno desde cero junto al modelo, con un ratio declarado de 4,89 caracteres por token en benchmarks clinicos frente a 4,06 del tokenizador de GPT-2 (50.257 tokens), lo que supone una mejora de compresion del 20,4% con un vocabulario tres veces menor.

El pretraining se realizo sobre 1.630.032.896 tokens de entrenamiento y 16.474.112 de validacion, extraidos de shards parquet publicos de Hugging Face: PMC completo (`common-pile/pubmed_filtered`, 44,36%), titulos y abstracts de PubMed (`MedRAG/pubmed`, 31,21%), libros de texto medicos (`MedRAG/textbooks`, 1,37%) y web educativa general (`HuggingFaceFW/fineweb-edu`, 23,07%). Se aplicaron filtros deterministicos (limpieza de XML, eliminacion de boilerplate, filtro de repeticion por 4-gramas, deteccion de ingles con fallback a `langdetect`), deduplicacion exacta con `blake2b` (80 documentos eliminados) y casi-duplicados con LSH por bandas vectorizado (1.100 eliminados). Tambien se aplico descontaminacion contra `PubMedQA` y `MedMCQA` (637.381 13-gramas), eliminando 173 documentos contaminados.

El entrenamiento se ejecuto con 8 H100 en un solo nodo con DDP (~1,80M tokens/s, 26,6 GB de VRAM pico por GPU), AdamW (0,9/0,95), weight decay 0,1, grad clip 1,0, cosine LR de 6e-4 a 6e-5 con warmup de 100M tokens, batch global de 524.288 tokens, 2 epocas y 6.218 pasos. La loss de validacion final fue 2,6727 (perplejidad 14,48). No se aplicaron fases de RLHF o DPO en esta version base.

## Capacidades

- Generacion autocompletiva de texto en registro biomedico (continuacion de frases y parrafos).
- Completado de abstracts, descripciones de ensayos clinicos y textos de literatura medica en ingles.
- Modelado de lenguaje de dominio para tareas de perplexidad y evaluacion tipica de base models.
- Tokenizador optimizado para terminologia biomedica (4,89 caracteres por token en benchmarks clinicos).
- Uso con API estandar de `transformers` (`AutoModelForCausalLM` / `AutoTokenizer`), compatible con text-generation-inference.
- No es un modelo de chat: aunque el tokenizador incluye tokens `<|user|>`, `<|assistant|>`, `<|system|>`, el modelo no ha recibido SFT ni alineacion, por lo que no debe usarse como asistente conversacional.

## Casos de uso

- Completado de abstracts biomedicos: dado el inicio de un abstract o de una frase metodologica, el modelo genera continuaciones coherentes con la terminologia de PubMed, aprovechando que 75,6% del corpus de entrenamiento procede de fuentes de PubMed y PMC.
- Aumento de datos sinteticos para dominios biomedicos: generacion de variaciones de frases y parrafos para entrenar clasificadores o modelos de extraccion de informacion en un registro clinico controlado.
- Punto de partida para fine-tuning de dominio: base de 125,8M parametros apta para SFT sobre tareas especificas (clasificacion, NER, QA extractiva) con coste de adaptacion bajo en una sola GPU.
- Evaluacion comparativa de tokenizadores en texto clinico: su vocabulario de 16.384 tokens y su ratio de 4,89 caracteres por token sirven para estudiar el impacto de la tokenizacion especializada en corpus biomedicos.
- Investigacion en eficiencia de entrenamiento: pipeline reproducible con coste aproximado de 19 USD que permite experimentar con recetas de pretraining y data curation a escala pequena.
- Prototipado en entornos con recursos limitados: al ocupar ~0,25 GB en bfloat16, cabe en GPU de consumo y permite iterar rapidamente sobre prompts y decodificacion antes de escalar a modelos mayores.
- Generacion de texto educativo en ingles general: el 23,07% del corpus procede de `fineweb-edu`, lo que permite generar explicaciones educativas no especializadas.
- Generacion de datos de evaluacion de perplejidad: calculo de metricas de lenguaje sobre conjuntos de validacion externos en biomedicina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta curvas de perdida de validacion durante el pretraining:

| Paso | Tokens vistos | Val loss | Perplejidad |
|---:|---:|---:|---:|
| 500 | 0,26B | 3,5783 | 35,81 |
| 1.000 | 0,52B | 3,1376 | 23,05 |
| 2.000 | 1,05B | 2,8876 | 17,95 |
| 3.109 (epoca 1) | 1,63B | 2,7705 | 15,97 |
| 4.500 | 2,36B | 2,6978 | 14,85 |
| 5.500 | 2,88B | 2,6772 | 14,54 |
| 6.218 (epoca 2) | 3,26B | 2,6727 | 14,48 |

No hay resultados de MMLU, HumanEval, GSM8K, PubMedQA ni MedMCQA publicados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~0,25 GB solo para los pesos (125,8M parametros), mas la memaoria del contexto (1.024 tokens) y buffers de decodificacion; en practica cabe holgadamente en cualquier GPU con >= 1 GB de VRAM.
- Cuantizacion: no publicada en la informacion disponible; en formatos de 4 bits ocuparia aproximadamente 60-80 MB, aunque no se confirma que existan pesos GGUF o de cuantizacion oficiales.
- GPU recomendadas: funciona en CPU para cargas baja o batch pequeno; en GPU, cualquier modelo moderno (RTX 3060/4090, A10, A100, H100) sobredimensiona el modelo. La model card reporta 26,6 GB de VRAM pico por GPU durante el entrenamiento en 8xH100, dato de entrenamiento, no de inferencia.
- Cabe en GPU de consumo: si, ampliamente; incluso cabria en entornos integrados con >= 1 GB de memoria.
- Opciones de despliegue: `transformers` (API estandar), text-generation-inference (tag `text-generation-inference` presente en el modelo), endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte en llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no se han publicado datos de inferencia. Como referencia del entrenamiento, el pipeline alcanzo ~1,80M tokens/s en 8 H100 (DDP), cifra no representativa de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion proporcionada. A modo de contexto de categoria (SLM de ~125M parametros), se resumen atributos conocidos de alternativas comunes, marcando los datos no verificados como "no disponible":

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| `slm-125m-bio-base` | 125,8M | 1.024 | Apache 2.0 | Biomedico, entrenado desde cero |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | General, tokenizador de 50.257 tokens |
| Llama 3.2 1B | 1.236M | 131.072 | Llama 3.2 Community | General, con SFT y alineacion |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada; no se ha publicado ninguna evaluacion del modelo frente a estas u otras alternativas.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es una demostracion de investigacion e ingenieria y no debe usarse como consejo medico ni para decisiones clinicas.
- Puede alucinar hechos, dosis y mecanismos fisiologicos: es un modelo base de 125,8M de parametros, sin alineacion ni verificacion factual.
- No es un asistente conversacional: no ha recibido SFT, DPO ni RLHF; los tokens de rol del tokenizador no implican capacidad de chat.
- Ventana de contexto limitada a 1.024 tokens, insuficiente para articulos completos o conversaciones largas.
- Solo ingles: no hay soporte multilingue, y el corpus de entrenamiento esta en su totalidad en ingles.
- Sesgos del corpus: procede de PubMed, PMC y `fineweb-edu`, por lo que hereda los sesgos de publicacion y de seleccion de la literatura biomedica.
- Riesgo de repeticion y degeneracion en generaciones largas: es habitual en modelos base pequenos; el autor recomienda `repetition_penalty` de 1,15, `temperature` 0,8 y `top_p` 0,9.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre la calidad o seguridad del contenido generado.
- Descontaminacion limitada a `PubMedQA` y `MedMCQA`; puede existir solapamiento residual con otros benchmarks no verificados.
- No hay pesos cuantizados ni guias de despliegue en llama.cpp/Ollama publicadas en la informacion disponible, lo que puede limitar la adopcion en entornos de bajo nivel tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Dataset `common-pile/pubmed_filtered`: https://huggingface.co/datasets/common-pile/pubmed_filtered
- Dataset `MedRAG/pubmed`: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset `MedRAG/textbooks`: https://huggingface.co/datasets/MedRAG/textbooks
- Dataset `HuggingFaceFW/fineweb-edu`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset `qiaojin/PubMedQA`: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset `openlifescienceai/medmcqa`: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
