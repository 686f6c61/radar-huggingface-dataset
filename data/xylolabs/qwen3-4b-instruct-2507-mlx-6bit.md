# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit es una versión cuantizada a 6 bits en formato MLX affine del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens. La cuantización la ha realizado Xylolabs aplicando optimización OBS/GPTQ sobre los pesos en BF16 del commit fijado `cdbee75f17c0`.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 4B con capacidades de razonamiento, código y tool calling en Apple Silicon con un peso de 3,366 GB a 6,69 bits por peso, manteniendo una fidelidad del 97,09 % de acuerdo top-1 frente al original BF16 en WikiText-2. Qwen3-4B-Instruct-2507 es la revisión no-thinking de Qwen3-4B publicada en julio de 2025, con mejoras sustanciales en instrucciones, matemáticas, código y conocimiento multilingüe de cola larga.

Este repositorio está pensado para desarrolladores que necesitan un modelo pequeño, con licencia Apache 2.0, desplegable localmente en Macs con 8 GB o más de memoria unificada, sin depender de servicios en la nube. No incluye modo thinking: el modelo no genera bloques con etiquetas think y la opción `enable_thinking=False` ya no es necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, decoder-only, con GQA (32 cabezas Q, 8 cabezas KV), 36 capas, RMSNorm y embeddings atados con LM head |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 6 bits con group size 64 y OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,4 GB de tamaño de repo, 3,366 GB de pesos |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 36 capas con atención por consultas agrupadas (GQA) para reducir el coste de la KV-cache: 32 cabezas de consulta frente a 8 de clave/valor. Emplea embeddings de tokens atados con la LM head y normalización RMSNorm. Qwen3-4B-Instruct-2507 se entrenó en dos fases (pretraining y post-training) y es la variante "non-thinking" de Qwen3-4B, sin modo de razonamiento extendido: no produce bloques con etiquetas think y, según la model card, ya no hace falta especificar `enable_thinking=False`. La model card de Qwen reporta mejoras en cobertura de conocimiento multilingüe de cola larga, alineación con preferencias subjetivas y comprensión de contexto largo de hasta 256K.

La cuantización de este repositorio aplica MLX affine de 6 bits con tamaño de grupo 64 y optimización OBS/GPTQ a las proyecciones de atención (q/k/v/o_proj) y de MLP (gate/up/down_proj), manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16. El resultado son 6,69 bits por peso y un peso total de 3,366 GB. Frente a BF16, la divergencia KL es 0,002537 en WikiText-2 y 0,002420 en chat, con un acuerdo top-1 del 97,09 % y 97,57 % respectivamente; en un conjunto held-out la KL es 0,002365 y el acuerdo top-1 del 97,41 %. La model card reporta 7/7 en el "answer check" para 6 bits, 4 bits y 8 bits, y 6/7 para 3 bits.

## Capacidades

- Generación de texto, razonamiento lógico y matemáticas: patrones como MMLU-Pro (69,6), GPQA (62,0), AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2) en el modelo base.
- Programación: LiveCodeBench v6 (35,1), MultiPL-E (76,8) y Aider-Polyglot (12,9).
- Instrucciones y alineación: IFEval (83,4), Arena-Hard v2 (43,4), Creative Writing v3 (83,5) y WritingBench (83,4).
- Uso de herramientas (tool calling / function calling) y capacidades de agente: la model card menciona BFCL-v3, aunque el dato numérico está truncado en la información disponible.
- Comprensión de contexto largo: ventana nativa de 262.144 tokens, con mejoras específicas para 256K según la model card.
- Conocimiento multilingüe de cola larga mejorado respecto a Qwen3-4B (sin listado explícito de idiomas).
- Modo no-thinking: no genera razonamiento extendido ni bloques con etiquetas think; responde de forma directa.
- No dispone de visión ni audio según la información disponible.

## Casos de uso

- Asistente conversacional en local para desarrolladores en macOS: con 3,366 GB de pesos y una ventana de 262.144 tokens se puede ejecutar vía `mlx-lm` en un Mac con 8–16 GB de memoria unificada para consultas de código y documentación con fragmentos largos de contexto.
- Generación y revisión de código en pipelines locales: el modelo base obtiene 76,8 en MultiPL-E y 35,1 en LiveCodeBench v6; integrado en scripts con `mlx_lm.generate` o `mlx_lm.server`, sirve para autocompletar y explicar fragmentos sin salir del portátil.
- Agentes con uso de herramientas (tool calling): al soportar function calling, se puede conectar a APIs locales o MCP para tareas multi-paso (búsqueda en ficheros, ejecución de comandos, consultas a bases de datos).
- Procesamiento de documentos extensos: los 262.144 tokens de contexto permiten resumir o consultar manuales, repositorios o transcripciones en una sola pasada sin trocear en exceso.
- Razonamiento matemático y de lógica paso a paso: el modelo base alcanza 80,2 en ZebraLogic y 47,4 en AIME25, útil para asistentes educativos o validación de problemas estructurados.
- Atención al cliente offline y prototipado: IFEval 83,4 y Arena-Hard 43,4 permiten construir prototipos de chatbot con respuestas alineadas y buena redacción antes de escalar a un modelo mayor.
- Evaluación comparativa de cuantizaciones en Apple Silicon: sirve como referencia práctica para medir el equilibrio entre latencia y calidad frente a las variantes 8-bit (4,274 GB, KL 0,000614) y 4-bit (2,318 GB, KL 0,061853) del mismo autor.

## Benchmarks y rendimiento

### Rendimiento del modelo base (Qwen3-4B-Instruct-2507)

| Tarea | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | truncado en la fuente | truncado en la fuente |

### Fidelidad de la cuantización frente a BF16 (step=1024)

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

## Requisitos de hardware

- Peso del modelo: 3,366 GB en safetensors (6,69 bits por peso). La memoria total necesaria incluye pesos más la KV-cache; con 262.144 tokens de contexto la KV-cache crece de forma significativa y conviene limitar la ventana efectiva en máquinas pequeñas.
- Ejecución nativa en Apple Silicon mediante `mlx-lm`; es la plataforma objetivo del formato MLX.
- Cabe en Macs con 8 GB de memoria unificada para prompts moderados y contextos reducidos; cómodo en configuraciones de 16 GB o superiores, especialmente con contexto largo.
- GPU recomendadas: no disponible de forma explícita; el formato MLX está pensado para chips Apple (M1/M2/M3/M4). Para GPUs NVIDIA/AMD no es el formato recomendado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`). No hay confirmación de soporte GGUF, vLLM, TGI u Ollama para estos pesos MLX concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | MLX safetensors 6-bit | Apache 2.0 | Este repositorio; 3,366 GB, KL 0,002537 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; mayor memoria |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | MLX safetensors 8-bit | Apache 2.0 | 4,274 GB, KL 0,000614 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | MLX safetensors 4-bit | Apache 2.0 | 2,318 GB, KL 0,061853 |

## Limitaciones y advertencias

- No dispone de modo thinking: no genera bloques con etiquetas think ni razonamiento extendido. La model card indica que `enable_thinking=False` ya no es necesario.
- La cuantización 6-bit introduce una divergencia KL de 0,002537 en WikiText-2 y un 97,09 % de acuerdo top-1 respecto a BF16; para tareas sensibles a precisión conviene evaluar la variante 8-bit.
- Riesgo de alucinación inherente a un modelo de 4B: los benchmarks muestran buen rendimiento relativo, pero el conocimiento de cola larga sigue siendo limitado frente a modelos mayores.
- Idiomas soportados no detallados en la información disponible; la model card del base menciona mejoras en multilingüe de cola larga, sin listado explícito.
- El modelo está orientado a Apple Silicon (formato MLX); no es directamente utilizable en GPUs NVIDIA/AMD sin reconvertir pesos.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones finales dependerán del uso concreto y de las dependencias (MLX, `mlx-lm`).
- El repositorio no incluye la model card del autor en español ni listado de idiomas; la documentación de referencia está en inglés.
- La cifra BFCL-v3 del modelo base está truncada en la fuente proporcionada; no se ha podido verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variantes MLX del mismo autor:
  - https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
  - https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-6bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper relacionado (arXiv): https://arxiv.org/abs/2505.09388
