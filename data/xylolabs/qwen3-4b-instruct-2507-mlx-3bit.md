# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs. El modelo base es un transformer causal de 4.022 millones de parametros (3.6B no-embedding) desarrollado por el equipo Qwen de Alibaba, entrenado en dos fases (pretraining y post-training) y optimizado para el modo no-thinking. Esta version cuantizada reduce el peso a 2.039 GB (4.05 bits por peso) para hacer viable la inferencia en equipos Apple Silicon con memoria limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con contexto nativo de 262.144 tokens en hardware de consumo con GPU unificada de Apple, algo impensable en BF16. La cuantizacion emplea una tecnica de Full-Hessian 2-pass OBS con reconstruccion por bloques, y aplica una precision mixta: capas de atencion y sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, y RMSNorms en BF16.

El modelo resuelve tareas de generacion de texto, razonamiento, codigo, matematicas y tool calling, con licencia Apache 2.0 que permite uso comercial. Es especialmente interesante para desarrolladores que trabajan en portatiles Mac y necesitan un LLM local con ventana de contexto amplia sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 3-bit (mixta: 3/4-bit en atencion, 3-bit en MLP, 6-bit en embeddings/LM head, BF16 en RMSNorms); grupo de 64 |
| Idiomas soportados | No disponible (el modelo base declara cobertura multilingue amplia, pero no se detalla lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2.039 GB, 4.05 bpw |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal decoder-only denso con 36 capas, atencion con grouped-query attention (32 cabezas de query y 8 de key/value) y 4.0B parametros totales (3.6B sin contar embeddings). Soporta de forma nativa 262.144 tokens de contexto. Pertenece a la familia Qwen3 en su variante "Instruct-2507", que corresponde al modo no-thinking: el modelo no genera bloques de etiquetas think y no requiere desactivar explicitamente el razonamiento extendido.

El entrenamiento del modelo base incluye pretraining y post-training (fase de instruccion y alineacion). La model card upstream menciona mejoras sustanciales en instruction following, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como mayor cobertura de conocimiento long-tail multilingue y mejor alineacion con preferencias subjetivas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica de esta publicacion concreta es la cuantizacion: Xylolabs aplica Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques sobre los pesos BF16 del commit `cdbee75f17c0`, y usa un mapa de precision por capas (atencion y capas sensibles en 4/3 bits, MLP en 3 bits, embeddings y LM head en 6 bits, RMSNorms en BF16). El resultado son 2.039 GB a 4.05 bits por peso, con evaluacion KL frente al BF16 en tres conjuntos (WikiText-2, Chat y held-out).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento logico y resolucion de problemas de matematicas y ciencia (AIME25, HMMT25, GPQA en la evaluacion upstream).
- Generacion de codigo en multiples lenguajes (LiveCodeBench, MultiPL-E, Aider-Polyglot).
- Tool calling / function calling y uso de herramientas en pipelines.
- Capacidades multilingues con cobertura long-tail mejorada respecto a versiones anteriores de Qwen3.
- Modo no-thinking nativo: no emite bloques de etiquetas think, lo que simplifica el parseo de salidas en produccion.
- Comprension de contexto largo (256K tokens declarados por el autor upstream).

## Casos de uso

- Asistente de codigo local en Mac: gracias a sus 2.039 GB y al backend MLX, el modelo cabe en un MacBook con 8-16 GB de memoria unificada y permite autocompletado, explicacion y refactorizacion de codigo sin conexion.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, sin truncar contexto.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o articulos de decenas de miles de tokens en un solo paso, algo viable por la ventana nativa y el bajo coste de memoria del 3-bit.
- Agentes con tool calling en local: integrable en pipelines de agentes que invocan APIs y funciones, aprovechando el soporte de function calling del modelo base y la latencia reducida del formato MLX.
- Prototipado rapido en Apple Silicon: investigadores que necesitan iterar sobre prompts y evaluaciones sin GPU dedicada pueden usar `mlx_lm` con este checkpoint y comparar contra las variantes 4/6/8-bit del mismo autor.
- Educacion y tutoria: generacion de explicaciones paso a paso de matematicas y ciencia con el modo no-thinking, adecuado para respuestas directas sin cadenas de razonamiento extensas.
- Generacion de contenido creativo: redaccion y escritura creativa (Creative Writing v3 = 83.5 en la evaluacion upstream), util para borradores y variaciones en local.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al BF16 (proporcionados por el autor de la cuantizacion):

| Quant | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.274 | 0.000614 | 98.63 | 0.000708 | 98.69 | 0.000567 | 98.96 | 7/7 |
| Xylolabs MLX 6-bit | 3.366 | 0.002537 | 97.09 | 0.002420 | 97.57 | 0.002365 | 97.41 | 7/7 |
| Xylolabs MLX 4-bit | 2.318 | 0.061853 | 87.95 | 0.051801 | 88.94 | 0.055271 | 88.92 | 7/7 |
| Xylolabs MLX 3-bit | 2.039 | 0.115213 | 85.83 | 0.116386 | 85.57 | 0.104573 | 86.02 | 6/7 |

Resultados del modelo base Qwen3-4B-Instruct-2507 (upstream, en BF16):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B | Qwen3-4B (anterior) | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2.1 GB de pesos (2.039 GB) mas overhead de KV cache y activaciones; con contexto largo el KV cache crece y puede dominar el consumo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o superior; el backend es MLX, no CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD (requiere `mlx-lm`).
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), integrable en `mlx-lm.server` para servir via API compatible con OpenAI; no compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX-3bit (este) | 4.0B | 262.144 | MLX safetensors, 2.039 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX-4bit | 4.0B | 262.144 | MLX safetensors, 2.318 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX-6bit | 4.0B | 262.144 | MLX safetensors, 3.366 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4.0B | 262.144 | safetensors BF16, ~8 GB | Apache 2.0 | Hugging Face |

Las variantes 4/6/8-bit del mismo autor ofrecen mayor fidelidad (KL mas bajo y top-1 mas alto) a cambio de mas memoria; la 3-bit es la opcion mas agresiva y la unica con un fallo en el answer check (6/7).

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada la fidelidad: KL de 0.115 en WikiText-2 y top-1 del 85.83 %, frente al 98.63 % de la variante 8-bit; el answer check baja a 6/7.
- Riesgo de alucinacion inherente al modelo base, agravado por la perdida de precision de la cuantizacion en tareas de conocimiento factual.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA/AMD ni en stacks CUDA habituales.
- La model card no detalla la lista de idiomas soportados; el modelo base declara cobertura multilingue pero sin enumeracion.
- El modelo base es modo no-thinking: no genera cadenas de razonamiento extendidas y puede rendir peor en tareas que se benefician de razonamiento explicito.
- El KV cache para 262.144 tokens puede consumir varios GB de memoria adicionales; en equipos de 8 GB el contexto practico sera mucho menor.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base y de los datos de entrenamiento para uso comercial en dominios regulados.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
