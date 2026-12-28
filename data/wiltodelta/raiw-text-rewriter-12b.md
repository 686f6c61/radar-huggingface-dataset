# wiltodelta/raiw-text-rewriter-12b

## Resumen

RAIW Text Rewriter 12B es un modelo de reescritura de texto derivado de `google/gemma-4-12B-it` mediante ajuste fino en dos etapas (SFT + DPO) por el autor wiltodelta. Su objetivo no es generar contenido nuevo sino reescribir textos manteniendo estrictamente los hechos, cifras y estructura, con un estilo mas humano y menos reconocible como generado por IA (etiquetas del autor: humanizer, ai-text-humanizer, remove-ai-watermarks). Funciona en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.

El modelo tiene 11.959.730.224 parametros (aproximadamente 12B) y un tamano de repositorio de 24,0 GB en safetensors. Los metadatos del Hub lo listan con arquitectura `gemma4_unified` y pipeline `image-text-to-text`, pero el entrenamiento descrito se centra en reescritura de texto. El autor distribuye variantes GGUF, MLX 4-bit y una CLI `remove-ai-watermarks` para reescribir documentos Markdown.

Es relevante porque combina reescritura multilingue con una restriccion fuerte de fidelidad numerica y estructural: el autor declara un 100 % de preservacion exacta de numeros y listas en modo API (N=18) y un 99,1 % en NLI bidireccional no-ingles con mDeBERTa-v3. Las cifras son no verificadas y provienen del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4; transformer, detalles internos no disponibles) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No disponible (no indicado como MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_length = 2560`) |
| Tipos de cuantizacion | bf16 (original), GGUF Q4_K_M, MLX 4-bit |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El checkpoint publicado corresponde a `gemma4-12b-v11-2-dpo`, un ajuste fino de `google/gemma-4-12B-it` (Apache-2.0, `bfloat16`, ~23,8 GiB de pesos). El entrenamiento se realizo en dos etapas con LoRA en bf16:

- **Etapa 1 (SFT 9 idiomas, solo completions):** 2 epocas de LoRA (`r = 64`, `alpha = 128`, `lr = 1e-4`, `completion_only_loss = True`, `max_length = 2560`) sobre 1.182 pares `(AI -> humano autentico pre-2022)` filtrados en 9 idiomas. El filtrado exige NLI bidireccional con mDeBERTa-v3 >= 0,88, fidelidad numerica exacta, preservacion de layout y eliminacion de copia superficial (`trigram_jaccard <= 0,35` en ingles). El entrenamiento incluia formato de prompt en modo nativo y en modo API con hechos enmascarados. Resultado: `eval_loss = 0,890`, `eval_mean_token_accuracy = 0,791`.
- **Etapa 2 (DPO estructural filtrado por hechos y Markdown):** 2 epocas de LoRA DPO (`r = 32`, `alpha = 64`, `beta = 0,10`, `lr = 6e-6`) sobre 341 pares limpios (323 pares de contraste estructural profundo filtrados a 100 % de fidelidad numerica y preservacion de listas, mas 18 pares API con hechos enmascarados). Alcanza 0,886 de `reward accuracy` y +0,733 de `reward margin`.

Ajustes de inferencia indicados por el autor: plantilla canonica de Gemma 4 con la instruccion de sistema integrada en el turno de usuario, `temperature = 1.0`, `top_p = 0.95` en `bfloat16` sobre CUDA/MPS, o `0,7 / 0,9` en modo API con hechos enmascarados.

## Capacidades

- Reescritura de texto orientada a estilo humano (humanizacion) en 9 idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Transferencia de estilo factual: conserva numeros, fechas, nombres y listas mientras cambia la formulacion.
- Eliminacion de marcas de agua de texto de IA (el autor la enlaza con detectores como GPTZero).
- Modo API con hechos enmascarados: protege campos criticos durante la reescritura.
- Preservacion de formato Markdown en el flujo de la CLI `remove-ai-watermarks`.
- Pipeline declarado `image-text-to-text` en los metadatos del Hub, aunque la model card no documenta capacidades de vision.
- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- **Edicion y humanizacion de articulos en 9 idiomas:** reescribir borradores generados por IA para publicarlos en un blog o newsletter manteniendo cifras y estructura; el modelo fue entrenado sobre pares AI/humano pre-2022 en esos nueve idiomas.
- **Correccion de documentos tecnicos Markdown:** la CLI `remove-ai-watermarks text invisible draft.md -o clean.md` reescribe el documento conservando layout y listas, util en documentacion de producto o wikis internas.
- **Pipelines de contenido editorial con salida verificable:** el modo API con hechos enmascarados permite forzar que numeros, fechas y nombres no se alteren (el autor declara 100 % de preservacion exacta en N=18).
- **Localizacion de textos conservando referencias:** reescribir en otro de los idiomas soportados manteniendo cifras y listas, por ejemplo comunicados en espanol/portugues/frances a partir de un original en ingles.
- **Ejecucion local en portatiles y Macs:** las variantes GGUF Q4_K_M (6,9 GiB) y MLX 4-bit (6,27 GiB) permiten correr el 12B en un Mac con memoria unificada de 32 GB o en una GPU de consumo con 8-10 GB de memoria disponible.
- **Sustitucion de texto en herramientas de escritura:** integrarlo via Ollama (`ollama run wiltodelta/ai-text-humanizer`) o llama.cpp como backend de reescritura en un editor o plugin de escritura.
- **Investigacion sobre deteccion y evasion de detectores:** el proyecto publica un leaderboard y un dataset de benchmark, util para estudiar la robustez de detectores de texto IA frente a reescrituras.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 % | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | No |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 % | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | No |
| Live GPTZero 5.0b Human Rate (posts y blogs largos, N=12) | 50 % | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | No |

Tarea declarada en el model-index: "Factual AI Text Humanization (9 Languages)". No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de razonamiento en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia:** ~23,8 GiB en bf16 (pesos originales); ~6,9 GiB en GGUF Q4_K_M; ~6,27 GiB en MLX 4-bit. El autor recomienda presupuestar unos 10 GB de memoria para 12B en 4 bits (con margen para contexto y otras apps) y unos 32 GB de memoria unificada en un Mac para 12B en bf16.
- **GPU recomendadas:** no disponibles de forma especifica en la informacion proporcionada. Por tamano, encaja en A100/H100 en bf16 y en RTX 3090/4090 o similar para cuantizacion 4-bit.
- **GPU de consumo:** si, con cuantizacion Q4_K_M (~6,9 GiB) cabe en GPUs de 8-10 GB de memoria una vez anadido contexto.
- **Opciones de despliegue:** Transformers, llama.cpp, Ollama (`ollama run wiltodelta/ai-text-humanizer`), MLX 4-bit, CLI `remove-ai-watermarks`, y `uv run` con `infer.py` alojado en el repo.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b | ~12B | no disponible (entren. a 2560) | apache-2.0 | HF, GGUF, MLX, Ollama |
| wiltodelta/raiw-text-rewriter-4b | ~4B (Gemma 4 E4B) | no disponible | no disponible | HF, GGUF, MLX |
| wiltodelta/raiw-text-rewriter-9b (Qwen3.5-9B) | ~9B | no disponible | no disponible | HF (checkpoint anterior) |
| google/gemma-4-12B-it (base) | ~12B | no disponible | apache-2.0 | HF |

Alternativas no pertenecientes a la familia publicado por el autor (otros humanizadores open source): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las metricas del model-index estan marcadas como `verified: false`: son resultados declarados por el autor sobre conjuntos propios (N=12 y N=18 en varias metricas), con tamanos de muestra muy reducidos.
- La tasa de humanizacion contra GPTZero 5.0b es solo del 50 % en textos largos (posts y blogs, N=12): el modelo no garantiza evadir detectores.
- Riesgo de cambio de significado: el propio autor advierte que una reescritura puede conservar cifras y aun asi alterar el sentido (por ejemplo, convertir una accion futura en una accion ya realizada).
- Sesgos de idioma: el filtrado de `trigram_jaccard` solo se aplica en ingles; el resto de idiomas puede presentar menor control de copia superficial.
- Ventana de contexto: el entrenamiento usa `max_length = 2560`, por lo que textos largos pueden quedar fuera de la distribucion observada; la longitud maxima real no esta documentada.
- Capacidades multimodales: los metadatos declaran `image-text-to-text`, pero la model card no documenta manejo de imagenes; no asumir vision.
- Uso comercial: la licencia apache-2.0 lo permite, pero debe tenerse en cuenta que el caso de uso de "eliminar marcas de agua" puede chocar con politicas de plataformas o terminos de servicio de terceros.
- Es una variante especializada: para tareas generales de razonamiento o codigo es preferible usar el modelo base `google/gemma-4-12B-it`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Variante 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Variante 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Variante 12B GGUF/Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- Checkpoint anterior 9B (Qwen3.5-9B): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Demo (Space): https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- CLI: https://github.com/wiltodelta/remove-ai-watermarks
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- Herramientas alojadas: https://raiw.cc
- Resumen del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
