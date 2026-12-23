# wiltodelta/raiw-text-rewriter-12b

## Resumen

RAIW Text Rewriter 12B es un modelo de reescritura y transferencia de estilo factual desarrollado por wiltodelta, afinado a partir de `google/gemma-4-12B-it`. Su objetivo es reescribir texto generado por IA para que suene mas humano sin alterar hechos, cifras ni estructura de listas y Markdown, una tarea conocida como humanizacion de texto o eliminacion de marcas invisibles de IA. El checkpoint publicado es `gemma4-12b-v11-2-dpo`, con 11.959.730.224 parametros y pesos en safetensors de aproximadamente 23,8 GiB en bfloat16.

El modelo cubre nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y se distribuye bajo licencia Apache-2.0, con variantes cuantizadas en GGUF y MLX para ejecucion local con Ollama, llama.cpp o Apple Silicon. Su relevancia actual radica en que aborda un problema creciente: detectores como GPTZero puntuan texto IA, y este modelo ofrece una alternativa de reescritura controlada con evaluacion reproducible y un CLI especifico (`remove-ai-watermarks`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, `gemma4_unified`), multimodal image-text-to-text |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_length = 2560`) |
| Tipos de cuantizacion | bf16 original, GGUF Q4_K_M, MLX 4-bit |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` en bfloat16 y se afina en dos etapas. La primera es un SFT completion-only de 2 epocas con LoRA en bf16 (`r=64`, `alpha=128`, `lr=1e-4`, `completion_only_loss=True`, `max_length=2560`) sobre 1.182 pares estrictamente filtrados de tipo IA a humano autentico pre-2022, repartidos en nueve idiomas. El filtrado exige NLI bidireccional con mDeBERTa-v3 (`>= 0.88`), fidelidad numerica exacta, preservacion de layout y eliminacion de copia superficial (`trigram_jaccard <= 0.35` en ingles). El resultado de evaluacion de esta etapa es `eval_loss = 0.890` y `eval_mean_token_accuracy = 0.791`.

La segunda etapa aplica DPO estructural filtrado por hechos y Markdown: 2 epocas con LoRA en bf16 (`r=32`, `alpha=64`, `beta=0.10`, `lr=6e-6`) sobre 341 pares limpios (323 pares de contraste estructural profundo y 18 pares de API con hechos enmascarados), alcanzando una precision de recompensa de 0.886 y un margen de recompensa de +0.733. La inferencia recomendada usa la plantilla canonica de Gemma 4 con la instruccion de sistema integrada en el turno de usuario, `temperature = 1.0` y `top_p = 0.95` en bfloat16 sobre CUDA o MPS, o `0.7 / 0.9` en modo API con hechos enmascarados.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano autentico con preservacion factual.
- Transferencia de estilo factual: mantiene fechas, cifras, porcentajes y entidades sin alterarlos.
- Preservacion de listas y de formato Markdown en modo API.
- Soporte multilingue en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko).
- Eliminacion de marcas invisibles de IA (watermarks) en texto.
- Capacidad multimodal image-text-to-text heredada del modelo base Gemma 4.
- Integracion con tooling de reescritura: CLI `remove-ai-watermarks`, backend MLX y Ollama.
- Modo API con enmascaramiento de hechos para preservar numeros y listas de forma exacta.
- Generacion conversacional y text-generation estandar mediante transformers.

## Casos de uso

- Limpieza de borradores de blog y articulos: el modelo reescribe parrafos generados por IA en estilo humano manteniendo cifras y fechas exactas, util para redaccion editorial que necesita pasar revisiones de estilo y detectores.
- Reescritura de documentacion tecnica: con el modo API y preservacion de listas Markdown, se pueden humanizar manuales e informes sin romper estructuras ni numeros de version.
- Pipelines de publicacion en Markdown: el CLI `remove-ai-watermarks text invisible draft.md -o clean.md` permite integrar la reescritura en flujos de CI o scripts de publicacion.
- Contenido multilingue: un mismo flujo sirve para articulos en espanol, frances, aleman, ruso, chino o japones sin cambiar de modelo, gracias a los nueve idiomas soportados.
- Redaccion asistida en local para equipos con hardware modesto: la variante GGUF Q4_K_M ocupa 6,9 GiB y corre en Ollama o llama.cpp, adecuada para entornos con 8-10 GB de memoria.
- Investigacion sobre deteccion y evasión de detectores: el benchmark `ai-text-humanizer-bench` y la suite v11 permiten reproducir evaluaciones comparativas frente a modelos previos como Qwen3.5-9B.
- Prototipado en Apple Silicon: la variante MLX 4-bit (6,27 GiB) permite ejecutar el modelo en Mac con memoria unificada de 16-32 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset `RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11)`:

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 |
| API-Mode Exact Numeric & List Preservation (N=18) | 100,0 |
| Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12) | 50,0 |

Evaluacion 1-shot sin Best-of-K reranking. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10 GB de memoria para 12B en 4 bits; ~32 GB de memoria unificada para 12B en bfloat16 en Mac.
- Tamanos de fichero: GGUF Q4_K_M 6,9 GiB; MLX 4-bit 6,27 GiB; bf16 original ~23,8 GiB.
- GPU recomendadas: no disponible de forma explicita; el modelo indica ejecucion en CUDA y MPS. Por tamano, encaja en GPUs con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) en bf16, y en GPUs consumer de 8-12 GB con cuantizacion Q4.
- Cabe en GPU consumer: si, en RTX 4090 con bf16 y en GPUs de 8-12 GB con GGUF Q4_K_M (el autor menciona maquinas de 8 GB para la variante 4B con borradores cortos).
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer`), llama.cpp (GGUF), MLX en Apple Silicon, transformers con safetensors y el CLI `remove-ai-watermarks`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b | ~12B | no disponible | 9 | Apache-2.0 | Base Gemma 4 12B, DPO estructural |
| wiltodelta/raiw-text-rewriter-9b | ~9B | no disponible | no disponible | no disponible | Base Qwen3.5, checkpoint previo |
| wiltodelta/raiw-text-rewriter-4b | ~4B | no disponible | no disponible | no disponible | Base Gemma 4 E4B, para 8 GB |
| google/gemma-4-12B-it | ~12B | no disponible | no disponible | Apache-2.0 | Modelo base sin afinado de humanizacion |

## Limitaciones y advertencias

- El modelo puede cometer errores: la propia model card advierte que cualquiera de los modelos puede equivocarse al reescribir.
- Riesgo de cambio de significado: aunque los numeros coincidan, una reescritura puede alterar la relacion temporal o causal de los hechos; conviene revisar manualmente.
- Tasa de humanizacion frente a GPTZero 5.0b del 50 % en posts largos y blogs (N=12): no garantiza pasar detectores en produccion.
- Benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Longitud de contexto no especificada; el entrenamiento uso `max_length = 2560`, por lo que textos muy largos pueden requerir troceado.
- Cobertura limitada a nueve idiomas; no se garantiza calidad fuera de ellos.
- Uso etico y legal: la eliminacion de marcas de IA puede entrar en conflicto con politicas de plataformas o normativas de transparencia; la licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido reescrito recae en el usuario.
- No se han publicado datos de sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Leaderboard comparativo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset de benchmark: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Repositorio CLI: https://github.com/wiltodelta/remove-ai-watermarks
- Variante GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Variante 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Variante 4B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo previo Qwen3.5-9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
