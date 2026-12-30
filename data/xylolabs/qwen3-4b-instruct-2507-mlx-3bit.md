# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon (GPU M-series). El modelo original es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion con GQA (32 cabezas de consulta, 8 de clave-valor), con 262.144 tokens de contexto nativo y modo no-thinking exclusivamente, es decir, no genera bloques de etiquetas think.

La relevancia de esta variante radica en su huella: 2.039 GB en disco con 4.05 bits por peso, cuantizados mediante OBS/GPTQ en lugar de redondeo simple. Segun la model card del autor, mantiene una divergencia KL de 0.115213 en WikiText-2 y un 85.83 % de acuerdo top-1 con el BF16 de referencia, lo que permite desplegar un modelo de contexto largo en portatiles Mac con memoria unificada limitada.

La cuantizacion es mixta y jerarquizada: capas de atencion y capas sensibles tempranas/tardias en 4 y 3 bits, proyecciones MLP en 3 bits, embeddings y LM head (atados) en 6 bits, y RMSNorms en BF16, siempre con group size 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), GQA: 32 cabezas Q / 8 cabezas KV, 36 capas |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3-bit MLX affine mixto (mixed 4/3-bit en atencion, 3-bit en MLP, 6-bit en embeddings y LM head, BF16 en RMSNorms); group size 64; 4.05 bpw |
| Idiomas soportados | no disponible (la model card del modelo upstream menciona mejoras en conocimiento de cola larga en varios idiomas, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); repo de 2.1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA) y un contexto nativo de 262.144 tokens. Qwen3-4B-Instruct-2507 corresponde a la actualizacion de julio de 2025 del modo no-thinking de la familia Qwen3-4B: se entreno con pretraining y post-training (los detalles de composicion del dataset, numero de tokens y uso de RLHF/DPO no se especifican en la informacion disponible). Segun la ficha upstream, las mejoras afectan al seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como al conocimiento de cola larga multilingue y a la alineacion en tareas subjetivas y abiertas.

La contribucion especifica de esta ficha es la cuantizacion: pesos MLX affine de 3 bits obtenidos con OBS/GPTQ (no con RTN) sobre el commit `cdbee75f17c0` del modelo base, con un mapa de precision por grupos de capas. El autor publica tambien variantes de 4, 6 y 8 bits para comparar el compromiso tamano-fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno y seguimiento de instrucciones.
- Razonamiento logico, matematicas y ciencia en modo directo (sin cadena de pensamiento explicita).
- Generacion y comprension de codigo.
- Uso de herramientas / function calling, segun las mejoras anunciadas en la ficha upstream.
- Comprension de contexto largo de hasta 262.144 tokens.
- Multilingue con mejoras en conocimiento de cola larga (idiomas concretos no disponibles).
- Modo no-thinking unico: no genera bloques con etiquetas think y no requiere `enable_thinking=False`.
- No dispone de vision ni audio.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: con 2.039 GB de pesos, el modelo cabe en equipos de 8 GB o 16 GB y permite conversaciones con 262.144 tokens de contexto sin depender de la nube.
- Procesamiento de documentos largos en local: analisis, resumen y preguntas sobre contratos, informes o bases de codigo que superan ampliamente los 32K tokens, aprovechando la ventana nativa de 256K.
- Generacion de codigo en portatiles Apple Silicon: el modelo soporta instrucciones de programacion y function calling, adecuado para autocompletado y refactorizacion asistida sin conexion.
- Automatizacion de extraccion estructurada: tareas de clasificacion, extraccion de campos y transformacion de texto dentro de scripts locales con `mlx-lm`, usando el modelo como extractor determinista.
- Prototipado de agentes de un solo modelo: combinacion de ventana larga y uso de herramientas para experimentar con flujos multi-paso en un portatil antes de pasar a modelos mayores en servidor.
- Evaluacion comparativa de cuantizaciones: la familia Xylolabs (3, 4, 6 y 8 bits) con metricas KL y acuerdo top-1 permite medir el impacto real de la cuantizacion sobre una carga de trabajo concreta antes de decidir el formato de despliegue.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-Instruct-2507 (upstream), frente a referencias:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |

(La tabla upstream queda truncada en la seccion de Coding: LiveCodeBench v6 muestra 31.5 para GPT-4.1-nano y 29.0 para Qwen3-30B-A3B; el resto no esta disponible.)

Fidelidad de la cuantizacion respecto al BF16 de referencia (step=1024; KL menor es mejor):

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.274 | 0.000614 | 98.63 | 0.000708 | 98.69 | 0.000567 | 98.96 |
| Xylolabs MLX 6-bit | 3.366 | 0.002537 | 97.09 | 0.002420 | 97.57 | 0.002365 | 97.41 |
| Xylolabs MLX 4-bit | 2.318 | 0.061853 | 87.95 | 0.051801 | 88.94 | 0.055271 | 88.92 |
| Xylolabs MLX 3-bit | 2.039 | 0.115213 | 85.83 | 0.116386 | 85.57 | 0.104573 | 86.02 |

## Requisitos de hardware

- Huella de pesos de 2.039 GB en disco y en memoria; el repo ocupa 2.1 GB.
- Exclusivo para Apple Silicon (GPU M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no hay soporte CUDA en este formato.
- Cabe en Mac con 8 GB de memoria unificada; 16 GB o mas dejan margen para el contexto KV y otras aplicaciones.
- El consumo de memoria del KV cache crece con la ventana usada: a 262.144 tokens el coste es significativo pese al peso reducido, por lo que conviene evaluar el contexto efectivo en equipos de 8 GB.
- Despliegue con `mlx-lm` (`mlx_lm.generate`); compatible con el ecosistema ml-explore/mlx-lm. No hay soporte directo de vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 4.0B | 262K | Apache 2.0 | MLX, Apple Silicon | 2.039 GB, 4.05 bpw, KL 0.115 en WikiText-2 |
| Xylolabs MLX 4-bit | 4.0B | 262K | Apache 2.0 | MLX, Apple Silicon | 2.318 GB, KL 0.062; mejor fidelidad con solo +0.28 GB |
| Qwen3-4B-Instruct-2507 BF16 (upstream) | 4.0B | 262K | Apache 2.0 | Transformers, CUDA/CPU | Referencia de precision; tamano completo no indicado en la ficha |
| Qwen3-30B-A3B Non-Thinking (MoE) | 30B totales / 3B activos | no disponible | Apache 2.0 | Transformers | Mejor rendimiento general, pero requiere hardware mucho mayor |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: 85.83 % de acuerdo top-1 en WikiText-2 y 85.57 % en Chat frente al BF16, con KL de aproximadamente 0.115. Para tareas sensibles a la precision, valora la variante de 4 bits o superior.
- No genera modo thinking; si el caso de uso requiere razonamiento explicito paso a paso, este modelo no lo ofrece.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en conocimiento factual de cola larga y tareas encadenadas.
- El listado de idiomas soportados no esta disponible en la ficha; no asumas cobertura multilingue uniforme sin evaluarla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B-Instruct-2507 y conviene verificar las condiciones del modelo upstream.
- Dependencia total de MLX y Apple Silicon: no es portable a GPU NVIDIA ni a entornos x86 sin reconvertir los pesos.
- La ventana de 262.144 tokens es nativa, pero en inferencia local el KV cache puede comprometer la memoria disponible en equipos pequenos.
- El autor indica que a 3 bits esta pensado para escenarios con restricciones de memoria; como eleccion por defecto, la variante de 4 bits ofrece un equilibrio mas favorable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-3bit/
- Biblioteca mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado: arxiv:2505.09388
- Chat de Qwen: https://chat.qwen.ai
