# wiltodelta/raiw-text-rewriter-9b

## Resumen

RAIW Text Rewriter 9B es un modelo de reescritura de prosa entrenado por wiltodelta sobre Qwen/Qwen3.5-9B (Apache-2.0). Su objetivo es transformar texto generado por IA en prosa con cadencia humana natural, preservando la fidelidad factual y la estructura del documento. Forma parte del proyecto open source `remove-ai-watermarks` y se distribuye con pesos abiertos en `bfloat16`, además de variantes cuantizadas GGUF y MLX.

El modelo se entrenó en tres fases: SFT con 13.665 pares limpios en 9 idiomas y 35 dominios, DPO offline estratificado por idioma y DPO on-policy con GPTZero 5.0b como oráculo. Cubre inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano, con un contexto de 4.096 tokens durante el entrenamiento. Es relevante porque aborda una tarea concreta (humanización de texto con restricciones factuales estrictas) que los modelos generalistas no optimizan de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max_seq_length de entrenamiento); contexto nativo de Qwen3.5-9B no disponible |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M (5,3 GiB), GGUF Q8_0 (8,9 GiB), MLX 4-bit (4,69 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en `bfloat16` (~16,7 GiB de pesos). La fase 1 aplica LoRA (`r=64`, `alpha=128`, `completion_only_loss=True`, `max_seq_length=4096`) durante una época sobre 13.665 pares `(AI -> humano auténtico pre-2022)` estrictamente filtrados por exactitud numérica, Markdown y consistencia de script. Los datos cubren 9 idiomas y 35 dominios (negocio, finanzas personales, derecho, política, ingeniería de software, academia, arXiv, Hacker News, Wikinews, RFC de IETF 7200-8104 y Wikipedia en Markdown de 750-1.600 palabras), generados con tres familias de profesores: `gpt-4o-mini`, `gpt-4.1-mini` y `gemini-3.1-flash-lite-preview`.

La fase 2 realiza DPO offline en `bf16` (`beta=0.08`, `lr=5e-6`, `max_new_tokens=2000`) sobre 2.000 prompts estratificados: 1.500 en inglés optimizando un stack sustituto `Desklib + RoBERTa` calibrado y condicionado por `trigram_jaccard < 0.55`, números exactos, encabezados Markdown y un juez factual `gpt-4.1-mini`; y 500 prompts no ingleses (RU, DE, FR, ES, PT, ZH, JA, KO) con controles factuales y de script duros. La fase 3 (v7 -> v9) incorpora DPO on-policy con GPTZero Model 5.0b como oráculo: 1.243 ejemplos SFT y 436 pares DPO (231 pares directos de GPTZero 5.0b, 54 pares de estilo de alto margen y 151 pares negativos con guardas factuales explícitas). La inferencia usa plantilla ChatML con `enable_thinking=False`, `temperature=1.0`, `top_p=0.95` y `bfloat16` en CUDA/MPS.

## Capacidades

- Reescritura de prosa generada por IA hacia cadencia humana en una sola pasada (1-shot, sin Best-of-K).
- Preservación de fidelidad factual estricta (juez factual LLM) y de números exactos.
- Preservación de estructura Markdown (encabezados, listas, formato).
- Transferencia de estilo factual: mantiene el contenido y cambia el registro.
- Multilingüe en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Cobertura de 35 dominios, incluidos negocio, finanzas, legal, política, ingeniería de software, academia, RFC y Markdown largo.
- Modo conversacional con plantilla ChatML y `enable_thinking=False`.
- Integración con la librería `remove-ai-watermarks` (API Python y CLI).
- Compatible con backends GGUF (llama.cpp, Ollama) y MLX en Apple Silicon.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Humanización de borradores Markdown en pipelines editoriales: el modelo reescribe documentos generados por IA manteniendo encabezados y números exactos, con 98,3% de fidelidad numérica en el benchmark de 9 idiomas, lo que permite integrarlo en flujos de publicación sin revisión manual completa.
- Limpieza de documentación técnica y RFC: entrenado explícitamente con RFC de IETF 7200-8104 y prosa de ingeniería de software, puede reescribir especificaciones manteniendo terminología y referencias numéricas.
- Reescritura de artículos académicos y de arXiv: con cobertura de dominios de academia y arXiv, sirve para ajustar el registro de resúmenes o secciones manteniendo cifras y citas numéricas.
- Localización de contenido en 9 idiomas: el DPO multilingüe (500 prompts no ingleses) permite reescribir textos en ES, FR, DE, PT, ZH, JA, KO y RU sin dilución por detectores en inglés.
- Generación de prosa de marketing y landing pages: la fase on-policy con GPTZero 5.0b incluye dominios de landing pages y prosa de portfolio de desarrollador, adecuada para textos comerciales que deben sonar humanos.
- Publicaciones sociales y blogs clínicos: el benchmark held-out de prosa moderna (N=24) cubre posts sociales y blogs clínicos/salud, escenarios donde el registro informal y la precisión factual son críticos.
- Despliegue local en estaciones de trabajo: la variante GGUF Q4_K_M (5,3 GiB) y MLX 4-bit (4,69 GiB) permiten ejecutar la reescritura en portátiles con GPU consumer o Apple Silicon sin infraestructura cloud.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9% |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3% |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Held-Out 35-Domain 9-Language Benchmark (v6) | 95,5% |

Datos adicionales de la model card (evaluación 1-shot, N=180): 177/180 (98,3%) de números exactos y 174/180 (96,7%) de preservación de Markdown; 100% de números exactos en de, es, fr, ja, ko, pt y zh; 59/60 (98,3%) en en; 13/15 (86,7%) en ru. Mejora sobre v5 (97,2% / 93,3%).

## Requisitos de hardware

- VRAM para inferencia en bf16: ~16,7 GiB de pesos más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más (A100 40 GB, H100, RTX 4090 24 GB).
- GGUF Q8_0: 8,9 GiB de pesos; cabe en RTX 4090, RTX 3090 y GPUs de 12-16 GB con margen.
- GGUF Q4_K_M: 5,3 GiB de pesos; cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) y en Apple Silicon con 8 GB unificados.
- MLX 4-bit: 4,69 GiB; orientado a Apple Silicon (M1/M2/M3/M4).
- Opciones de despliegue: transformers (bf16), llama.cpp, Ollama (Modelfile incluido en `wiltodelta/ai-text-humanizer`), MLX, y la CLI de `remove-ai-watermarks`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-9b | ~8,95 B | 4.096 (entrenamiento) | Reescritura factual con preservación numérica | Apache-2.0 | HF (safetensors, GGUF, MLX) |
| wiltodelta/raiw-text-rewriter-4b | no disponible | no disponible | Misma tarea, familia compacta | Apache-2.0 (según repo) | HF (bf16, GGUF 2,6 GiB, MLX 2,22 GiB) |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Modelo base generalista | Apache-2.0 | HF |
| Modelos humanizadores genéricos | no disponible | no disponible | Reescritura sin garantías factuales | variable | no disponible |

No se dispone de benchmarks comparativos con otros humanizadores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como `verified: false`; no hay verificación independiente.
- La tasa de humanización frente a GPTZero 5.0b (95,5%) se midió con N=22 en 12 dominios en inglés; la muestra es pequeña y no cubre los 9 idiomas.
- El ruso muestra la fidelidad numérica más baja del benchmark (13/15, 86,7%) frente al 100% en de, es, fr, ja, ko, pt y zh.
- El objetivo declarado (evadir detectores como GPTZero) plantea riesgos de uso: puede emplearse para ocultar autoría de contenido generado por IA, con implicaciones éticas y de cumplimiento en entornos educativos, editoriales o regulatorios.
- La ventana de contexto de entrenamiento es de 4.096 tokens; documentos más largos requieren troceado y pueden perder coherencia global.
- El modelo está especializado en reescritura; no se documentan capacidades de razonamiento, tool calling, visión ni agentes.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe evaluar la idoneidad legal de la tarea de humanización en su jurisdicción.
- El tamaño del repo (89,6 GB) incluye múltiples formatos; no implica un único checkpoint de ese tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Repositorio `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- GGUF y Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- GGUF alternativo: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Familia 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
