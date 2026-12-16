# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por Xylolabs para ejecucion en Apple Silicon. Se trata de un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar embeddings) con una ventana de contexto nativa de 262.144 tokens, disenado para tareas de generacion de texto, razonamiento, codigo y uso de herramientas en modo no-thinking.

La cuantizacion emplea el metodo OBS/GPTQ con precision afin de 6 bits y tamano de grupo 64 en las proyecciones de atencion y MLP, manteniendo los embeddings y la cabeza LM en 8 bits y las RMSNorm en BF16. El resultado ocupa 3,366 GB en disco (6,69 bits por peso) y conserva una divergencia KL de 0,002537 frente al modelo BF16 en WikiText-2, con un 97,09 % de acuerdo top-1, lo que lo convierte en una opcion practica para desplegar Qwen3-4B en portatiles y equipos Mac con memoria unificada limitada.

Es relevante ahora porque permite ejecutar un modelo de 4B con contexto de 256K en hardware de consumo Apple sin renunciar apenas a precision respecto al BF16 original, algo especialmente util para desarrolladores que trabajan en local con `mlx-lm` y necesitan un equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6-bit MLX affine (grupo 64) en proyecciones de atencion y MLP; 8-bit affine en embeddings y LM head; BF16 en RMSNorm |
| Idiomas soportados | no disponible (la model card del modelo base menciona cobertura multilingue de cola larga, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo unico `model.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer causal de 36 capas con atencion de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave/valor. La version 2507 corresponde a un refinamiento del modo no-thinking de Qwen3-4B, con mejoras declaradas en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como en conocimiento de cola larga multilingue y alineacion con preferencias del usuario. No se dispone de datos sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset o el uso de RLHF/DPO en la informacion proporcionada.

La cuantizacion de Xylolabs aplica OBS/GPTQ (quantization-aware con correccion de error basada en observaciones) con precision de 6 bits y grupo de 64 en las proyecciones `q/k/v/o_proj` y `gate/up/down_proj`, mientras que los embeddings y la cabeza LM (atados) se mantienen en 8 bits y las RMSNorm en BF16. El modelo base fija un commit concreto (`cdbee75f17c0`) y la cuantizacion se evalua contra el BF16 original con tres conjuntos (WikiText-2, Chat y Held-out) midiendo divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional y de uso general en modo no-thinking (no emite bloques de razonamiento con etiquetas think).
- Razonamiento logico y resolucion de problemas matematicos (AIME25, HMMT25, ZebraLogic).
- Generacion de codigo y tareas de programacion multilingue (LiveCodeBench, MultiPL-E).
- Comprension de contexto largo gracias a su ventana nativa de 262.144 tokens.
- Soporte de tool calling y function calling, con buen rendimiento en BFCL-v3 (61,9) y TAU1-Retail (48,7).
- Capacidades de agente y razonamiento multi-paso.
- Cobertura multilingue de cola larga (sin listado explicito de idiomas).
- Alineacion mejorada en tareas subjetivas y abiertas (Arena-Hard v2 43,4, Creative Writing v3 83,5).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) en local sobre Apple Silicon, lo que permite mantener historiales extensos de cliente sin truncar y sin enviar datos a la nube.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten autocompletado, explicacion de codigo y refactorizacion en un Mac de desarrollo.
- Agentes autonomos locales: con BFCL-v3 de 61,9 y TAU1-Retail de 48,7, es adecuado para prototipos de agentes que encadenan llamadas a herramientas y razonamiento multi-paso en un entorno controlado.
- Analisis de documentos largos: la ventana de 256K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Asistente de escritura creativa y marketing: con Creative Writing v3 de 83,5 y WritingBench de 83,4, es util para generacion de contenido editorial en local con privacidad.
- Tutoria educativa y resolucion de problemas matematicos: los resultados en AIME25 (47,4) y HMMT25 (31,0) lo hacen viable para asistentes de estudio que explican paso a paso.
- Prototipado rapido en investigacion: al ejecutarse con `mlx-lm` en un portatil, permite iterar sobre prompts y evaluaciones sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al modelo BF16 de referencia (evaluacion de fidelidad de la cuantizacion):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

Rendimiento del modelo base Qwen3-4B-Instruct-2507 (BF16) frente a alternativas, segun la model card de Qwen:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits; con cache KV para contexto de 256K la huella crece de forma significativa (no se proporciona cifra exacta en la informacion disponible).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de al menos 8 GB; en equipos con 8 GB el contexto practico queda limitado.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no esta pensado para GPUs NVIDIA/AMD, ya que el formato MLX es especifico de Apple.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` o API Python); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | Cuantizacion 6-bit, 3,366 GB, 97,09 % top-1 vs BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 4,274 GB, 98,63 % top-1 vs BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 2,318 GB, 87,95 % top-1 vs BF16 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors | Referencia sin cuantizar |

## Limitaciones y advertencias

- El modelo solo funciona en modo no-thinking: no genera bloques de razonamiento con etiquetas think, por lo que no es adecuado para tareas que requieran cadena de pensamiento explicita.
- Al estar cuantizado a 6 bits, existe una perdida medible de fidelidad frente al BF16 (KL de 0,002537 en WikiText-2), aunque el acuerdo top-1 se mantiene por encima del 97 %.
- El formato MLX es exclusivo de Apple Silicon; no se puede desplegar en GPUs NVIDIA, AMD ni en servidores Linux con CUDA sin reconvertir.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en conocimiento factual de cola larga y tareas de razonamiento complejo.
- La model card no detalla sesgos conocidos ni lista explicita de idiomas soportados; la cobertura multilingue se menciona de forma generica.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 por si hubiera terminos adicionales.
- El contexto nativo de 262.144 tokens es teorico; en la practica, la memoria disponible en equipos de 8-16 GB limita el contexto efectivo.
- La cuantizacion se evaluo con un conjunto limitado de benchmarks de fidelidad (KL y top-1 en tres dominios) y una comprobacion de respuestas de 7 preguntas, insuficiente para garantizar el comportamiento en todos los dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
