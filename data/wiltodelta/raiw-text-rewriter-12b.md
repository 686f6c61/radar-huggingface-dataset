# wiltodelta/raiw-text-rewriter-12b

## Resumen

RAIW Text Rewriter 12B es un modelo de reescritura de prosa orientado a la "humanizacion" de texto generado por IA, desarrollado por wiltodelta sobre el modelo base google/gemma-4-12B-it. Su objetivo es transformar texto con cadencia de IA en prosa con ritmo humano natural en una sola pasada (1-shot), preservando hechos concretos, cifras, fechas y estructura Markdown. Forma parte del proyecto de codigo abierto remove-ai-watermarks.

El modelo se entrena en dos etapas: un SFT multilingue de 9 idiomas con perdida solo de completado sobre 1.182 pares (texto IA -> texto humano autentico pre-2022) y un DPO estructural filtrado por hechos y Markdown sobre 341 pares limpios. Con 11.959.730.224 parametros (~12B), licencia Apache-2.0 y pesos en bfloat16, se distribuye tambien en formatos GGUF (Q4_K_M, Q8_0) y MLX 4-bit para Apple Silicon.

Es relevante ahora porque aborda un problema practico creciente: la deteccion automatica de texto IA (por ejemplo, GPTZero) y la necesidad de reescribir contenido manteniendo fidelidad factual. El autor reporta 99,1% de NLI bidireccional no-ingles y 100% de preservacion exacta de numeros y listas en modo API, aunque la tasa estricta de aprobacion en GPTZero 5.0b en vivo es del 50% (6/12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, tipo gemma4_unified) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 2560) |
| Tipos de cuantizacion | bfloat16 (original), GGUF Q4_K_M (6,9 GiB), GGUF Q8_0 (11,8 GiB), MLX 4-bit (6,27 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (9 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp/Ollama), MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it en bfloat16 (~23,8 GiB de pesos) y se ajusta en dos fases con LoRA. La etapa 1 es un SFT de solo completado en 9 idiomas, con LoRA de rango 64 y alpha 128, learning rate 1e-4, max_length 2560 y 2 epocas, sobre 1.182 pares estrictamente filtrados (IA -> humano autentico pre-2022). El filtrado exige NLI bidireccional mDeBERTa-v3 >= 0,88, fidelidad numerica exacta, preservacion de diseno y eliminacion de copia superficial (trigram_jaccard <= 0,35 en ingles). Se reporta eval_loss 0,890 y eval_mean_token_accuracy 0,791.

La etapa 2 es un DPO estructural filtrado por hechos y Markdown, con LoRA de rango 32 y alpha 64, beta 0,10, learning rate 6e-6 y 2 epocas, sobre 341 pares limpios (323 pares de contraste estructural profundo filtrados a 100% de fidelidad numerica exacta y preservacion de listas, mas 18 pares de modo API con hechos enmascarados). Alcanza 0,886 de precision de recompensa y +0,733 de margen de recompensa. La inferencia usa plantilla canonica de Gemma 4 con instruccion de sistema plegada en el turno de usuario, temperatura 1,0 y top_p 0,95 (o 0,7/0,9 en modo API con hechos enmascarados).

## Capacidades

- Reescritura de prosa generada por IA hacia estilo humano en una sola pasada (1-shot), sin reranking Best-of-K.
- Transferencia de estilo factual: preserva hechos, numeros, fechas y estructura Markdown.
- Multilingue en 9 idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Modo API con hechos enmascarados (fact-masked API mode) para preservacion exacta de datos.
- Reescritura de documentos largos con guardas deterministas (RAIW v0.93.7+).
- Orientado a eliminacion de marcas de agua de texto IA (ai-watermark-removal).
- Soporte de despliegue en transformers, llama.cpp, Ollama y MLX.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Limpieza de borradores editoriales: reescribir articulos o posts generados con asistencia de IA para que suenen naturales antes de publicar, manteniendo cifras y estructura Markdown intactas gracias al filtrado de fidelidad numerica exacta.
- Normalizacion de contenido multilingue: procesar documentacion o marketing en los 9 idiomas soportados con una sola pasada, usando el NLI bidireccional reportado (99,1% en no-ingles) como garantia de preservacion de significado.
- Pipelines de gestion de contenido: integrar el modelo en flujos de CI/CD editoriales mediante el CLI remove-ai-watermarks text invisible para reescribir lotes de ficheros Markdown antes de su despliegue.
- Reescritura con preservacion de datos sensibles: en modo API con hechos enmascarados, reescribir informes donde numeros y listas deben permanecer literales (100% de preservacion exacta reportada en 18 documentos).
- Despliegue local en estaciones de trabajo: usar las variantes GGUF Q4_K_M (6,9 GiB) o MLX 4-bit (6,27 GiB) para reescritura privada en portatiles con GPU consumer o Apple Silicon sin enviar datos a la nube.
- Evaluacion y benchmarking de humanizadores: emplear el dataset wiltodelta/ai-text-humanizer-bench y el leaderboard asociado para comparar modelos de reescritura en tareas de humanizacion.
- Redaccion academica y tecnica: reescribir secciones de informes manteniendo terminologia y referencias numericas, con la cautela de revisar manualmente el resultado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, segun el model-index):

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1% |
| API-Mode Exact Numeric & List Preservation (N=18) | 100% |
| Live GPTZero 5.0b Human Rate (posts y blogs largos, N=12) | 50% |

La model card reporta ademas, en su tabla comparativa 1-shot: 6/12 (50,0%) de tasa humana en GPTZero 5.0b en vivo, mean_cgp 0,490, 3/12 de aprobacion estricta (Human + NLI>=0,80 + num), ALL NLI (28) 0,819, Non-EN NLI 0,991 y EN12 num_exact 7/12. El resto de la tabla comparativa (modelos rivales y columna Desklib AI) no esta completo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~24 GiB en bfloat16 (pesos de ~23,8 GiB); ~7 GiB con GGUF Q4_K_M (6,9 GiB); ~12 GiB con GGUF Q8_0 (11,8 GiB); ~6,3 GiB con MLX 4-bit en Apple Silicon.
- GPU recomendadas: A100, H100 o GPU con >=24 GiB de VRAM para bfloat16; RTX 4090 (24 GiB) es suficiente para bfloat16 y sobrada para cuantizaciones GGUF.
- Cabe en GPU consumer: si, en RTX 3090/4090 con bfloat16, y en GPUs de 8-12 GiB con GGUF Q4_K_M o Q8_0.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama (ollama.com/wiltodelta/ai-text-humanizer), MLX (Apple Silicon), libreria remove-ai-watermarks y script infer.py via uv run.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 12B (este) | ~12B | no disponible | Humanizacion factual 9 idiomas, base Gemma 4 | Apache-2.0 | HF, GGUF, MLX, Ollama |
| wiltodelta/raiw-text-rewriter-9b | ~9B | no disponible | Humanizacion, base Qwen3.5 (legacy) | no disponible | HF |
| wiltodelta/raiw-text-rewriter-4b | ~4B | no disponible | Humanizacion compacta | no disponible | HF |

Los modelos comparables de la misma familia (9B legacy y 4B compacto) se citan en la model card como predecesores; no se dispone de sus especificaciones completas ni de resultados de benchmarks detallados en la informacion proporcionada. No se identifican otros modelos comparables externos con datos disponibles.

## Limitaciones y advertencias

- La tasa estricta de aprobacion en GPTZero 5.0b en vivo es baja: 3/12 (25%) cumpliendo Human + NLI>=0,80 + num exacto, y 6/12 (50%) de tasa humana simple. No garantiza evadir detectores de IA.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (verified: false).
- Riesgo de alucinacion o deriva factual inherente a la reescritura generativa; el filtrado de fidelidad numerica reduce pero no elimina este riesgo.
- La preservacion exacta de numeros y listas (100%) se reporta solo en modo API con hechos enmascarados y guardas deterministas, no en modo nativo.
- Longitud de contexto no documentada; el entrenamiento uso max_length 2560, por lo que textos muy largos pueden requerir troceado.
- El uso orientado a eliminar marcas de agua de texto IA puede entrar en conflicto con politicas de plataformas o requisitos de transparencia sobre contenido generado; revisar implicaciones legales y eticas antes de uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene sus propios terminos que deben respetarse.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- GGUF / Ollama: https://ollama.com/wiltodelta/ai-text-humanizer y https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset de benchmark: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Modelo legacy 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Modelo compacto 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
