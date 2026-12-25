# Xylolabs/gemma-4-26B-A4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` es una cuantizacion a 6 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, desarrollado por Google DeepMind. Se trata de la variante instruction-tuned de la linea Gemma 4, una familia multimodal de pesos abiertos que procesa texto e imagen (y audio en las variantes E2B, E4B y 12B) y genera texto. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) de 26B parametros totales con 4B activos, ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas.

La relevancia de esta ficha concreta reside en que Xylolabs ofrece una version cuantizada especificamente para `mlx-lm`, el stack de inferencia de Apple para Apple Silicon, con cuantizacion OBS de 6 bits por grupos de 64 y un mapa de precision mixta que mantiene los routers en 8 bits y el vision tower en BF16/FP32. Esto permite ejecutar un modelo MoE multimodal de 26B parametros totales en hardware de consumo de Apple reduciendo el peso de 26.8 GB (8 bits) a 21.6 GB (6 bits), con una perdida de fidelidad medida frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, 30 capas, 128 expertos por capa (switch_glu) |
| Parametros totales | 26B (etiqueta del nombre del modelo) |
| Parametros activos | 4B (A4B, etiqueta del nombre del modelo) |
| Longitud de contexto | 256.000 tokens (segun la model card de Gemma 4 para modelos medianos) |
| Tipos de cuantizacion | 6 bits afines, group_size=64; routers a 8 bits; vision tower y normas en BF16/FP32 |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx`, pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un Mixture-of-Experts multimodal con 30 capas Transformer, cada una con 128 expertos en el bloque switch_glu (gate, up y down proj), routers MLP en cada capa, y una torre de vision (`vision_tower`) para entrada de imagen. La modalidad de entrada incluye texto e imagen con soporte de relacion de aspecto y resolucion variable; la salida es exclusivamente texto. La familia Gemma 4 introduce razonamiento configurable con etiquetas think, soporte nativo del rol `system` y function calling nativo.

Esta version concreta es una cuantizacion post-entrenamiento generada por Xylolabs mediante tecnicas OBS (Optimal Brain Surgeries o similar, segun la model card) usando `mlx-lm`. El mapa de precision aplicado es: routers `language_model.model.layers.*.router.proj` (las 30 capas) en 8-bit affine group_size=64; `embed_tokens` y `embed_vision.embedding_projection` en 6-bit affine group_size=64; self-attention y MLP denso (`gate_proj`, `up_proj`, `down_proj`) en 6-bit affine group_size=64; expertos `switch_glu` (30 x 128 expertos) en 6-bit affine group_size=64; y `vision_tower` junto con todos los parametros de norm y scale en BF16/FP32. No se dispone de informacion sobre datos exactos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento configurable mediante etiquetas think.
- Procesamiento multimodal de entrada: texto e imagen con soporte de relacion de aspecto y resolucion variable.
- Capacidades de programacion (`Enhanced Coding & Agentic Capabilities` segun la documentacion de Gemma 4).
- Function calling nativo y soporte para agentes autonomos.
- Prompt de sistema nativo con rol `system`.
- Multilingue: mas de 140 idiomas.
- Contexto largo de hasta 256K tokens.
- Modo conversacional (instruction-tuned, token `-it`).

## Casos de uso

- Atencion al cliente en conversaciones multi-turno: el modelo soporta un contexto de hasta 256K tokens y prompt de sistema nativo, lo que permite mantener historiales largos de cliente, politicas de empresa y reglas de negocio dentro de una unica ventana de contexto sin truncar.
- Generacion de codigo asistida en IDE local: al ejecutarse via `mlx-lm` en Apple Silicon, se puede integrar en un plugin de IDE o editor local para autocompletado y refactorizacion de codigo con funcionamiento offline y privacidad total del codigo fuente.
- Agentes autonomos con function calling: la combinacion de function calling nativo, razonamiento configurable y contexto extenso permite construir agentes que encadenan llamadas a APIs y herramientas en multiples pasos.
- Analisis de imagenes con texto asociado (OCR y descripcion): el pipeline `image-text-to-text` permite extraer informacion de capturas de pantalla, documentos escaneados o diagramas y resumirla en texto, util para pipelines de extraccion documental.
- Procesamiento y clasificacion de documentos extensos: el contexto de 256K tokens posibilita clasificar, resumir o extraer campos estructurados de contratos o articulos largos sin chunking previo, reduciendo perdida de contexto entre fragmentos.
- Chatbot multilingue para producto: al soportar mas de 140 idiomas, el mismo modelo puede atender usuarios en distintos idiomas sin desplegar variantes separadas.
- Prototipado de investigacion en IA local: investigadores en Apple Silicon pueden evaluar un MoE multimodal de 26B con un peso de 21.6 GB y 6 bits, evitando depender de GPU cloud solo para pruebas iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card de Xylolabs publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 6-bit (esta ficha) | 21.647 | 0.997255 | 71.93% | 0.692054 | 78.81% | 0.879581 | 75.31% | 7/7 |
| Xylolabs MLX 8-bit | 26.811 | 0.743817 | 76.27% | 0.501671 | 82.75% | 0.634294 | 79.60% | 7/7 |
| Xylolabs MLX 4-bit | 14.468 | 1.860242 | 59.86% | 1.487521 | 66.80% | 1.699165 | 63.73% | 7/7 |

Interpretacion de las cifras: el 6-bit reduce el tamano en un ~19% respecto al 8-bit (21.647 GB frente a 26.811 GB) a costa de una caida de 4.34 puntos en top-1 de WikiText-2 y 3.94 puntos en top-1 de chat. Frente al 4-bit, el 6-bit gana 12.07 puntos de top-1 en WikiText-2 y todavia conserva un tamano de 21.6 GB, que es el principal argumento de esta cuantizacion para Apple Silicon.

## Requisitos de hardware

- Tamano en disco de esta cuantizacion: 21.7 GB (segun el repositorio de Hugging Face).
- VRAM/unified memory recomendados: aproximadamente 22-26 GB para la cuantizacion 6-bit con overhead de KV cache; 24 GB de memoria unificada en Apple Silicon es el minimo practico y se recomienda 32 GB o mas para contexto largo.
- GPU no Apple: el modelo usa libreria `mlx` y esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En NVIDIA hay que usar el modelo base `google/gemma-4-26B-A4B-it` en transformers/safetensors, no esta ficha.
- No cabe en consumer GPU convencional de NVIDIA con menos de 24 GB (RTX 4090 de 24 GB queda en el limite practico); A100 de 40 GB, H100 de 80 GB y H200 son opciones holgadas.
- Opciones de despliegue: `mlx-lm` (libreria principal documentada). El autor no menciona vLLM, llama.cpp u Ollama, aunque llama.cpp no consume safetensors MLX sin conversion adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon (M4 Max, M3 Ultra, etc.) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Libreria | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-6bit | 26B totales / 4B activos (MoE) | 256K | safetensors MLX, `mlx` | Apache 2.0 | 21.6 GB en disco, cuantizado 6 bits |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B / 4B | 256K | safetensors MLX, `mlx` | Apache 2.0 | 26.8 GB, mayor fidelidad |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B / 4B | 256K | safetensors MLX, `mlx` | Apache 2.0 | 14.5 GB, mayor degradacion |
| google/gemma-4-26B-A4B-it (base) | 26B / 4B | 256K | safetensors, transformers | Apache 2.0 | Modelo original sin cuantizar |

No se dispone en la informacion proporcionada de comparativas con otros modelos de terceros (Llama, Qwen, Mistral, etc.) de tamano o categoria equivalente.

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits, no el modelo original: la top-1 de WikiText-2 cae a 71.93% frente al 76.27% del 8-bit, y la KL media es notablemente mayor (0.997 frente a 0.744). Para tareas de alta precision (matematicas, generacion de codigo estricto) conviene validar antes de sustituir el 8-bit o el BF16.
- El formato MLX solo es consumible por `mlx-lm` u otras herramientas compatibles MLX; no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama.
- Aunque la licencia es Apache 2.0, y por tanto permite uso comercial, las model cards de la familia Gemma han incorporado historicamente condiciones de uso especificas; conviene revisar la licencia del modelo base `google/gemma-4-26B-A4B-it` y sus terminos en `ai.google.dev/gemma/docs/gemma_4_license` antes de produccion.
- El modelo generativo puede alucinar contenido, especialmente en tareas de razonamiento multi-paso o cuando se le pide informacion factual actual; aplicar tecnicas de validacion (RAG, verifiers) en produccion.
- La torre de vision se mantiene en BF16/FP32 (no cuantizada), lo que anade overhead de memoria frente a lenguajes solo-texto.
- La model card del cuantizador esta en ingles y la informacion multilingue de la cuantizacion no se ha validado de forma independiente; el soporte de 140 idiomas proviene del modelo base.
- El modelo no procesa audio en esta variante (solo la familia E2B/E4B/12B lo hace nativamente).
- Las metricas de cuantizacion fueron medidas por Xylolabs en NVIDIA H200 con `mlx-lm`; en Apple Silicon real pueden variar por diferencias de precision de kernels.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Benchmark completo del cuantizador: ./BENCHMARKS.md (dentro del repo de Hugging Face)
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-6bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Pagina de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia Apache 2.0 de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
