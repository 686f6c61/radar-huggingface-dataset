# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX (Apple Silicon) de los pesos del modelo Qwen/Qwen3.6-27B, publicado por Xylolabs. Se trata de una version pensada para entornos con memoria limitada: el repositorio ocupa 13,9 GB, frente a los 29,08 GB de la variante de 8 bits de la misma familia. El modelo base es un transformer causal de 27B parametros con arquitectura hibrida (Gated DeltaNet como atencion lineal combinada con atencion completa en capas alternas), 64 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia principal de esta variante es de despliegue: permite ejecutar un modelo de 27B con contexto masivo en equipos Apple Silicon con memoria unificada moderada, a costa de una perdida medible de fidelidad respecto al BF16 original. Los datos publicados por el autor sitúan la concordancia top-1 frente a BF16 en el 88,78% en WikiText-2, el 88,80% en un conjunto de chat y el 88,72% en un conjunto reservado, con una divergencia KL entre 0,081 y 0,116.

El modelo base Qwen3.6-27B es un lanzamiento open-weight de la serie Qwen3.6 con enfasis en coding agentico, razonamiento a nivel de repositorio y preservacion del contexto de razonamiento entre mensajes historicos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (en el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit afina (g64) en proyecciones de atencion y MLP; 6-bit en v_proj e in_proj_{a,b}; 8-bit en embed_tokens y lm_head; norms en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 13,9 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atencion en un patron repetido de 16 bloques: tres capas con Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de una capa con Gated Attention estándar (24 cabezas para Q, 4 para KV, dimension de cabeza 256, RoPE de dimension 64). El FFN tiene dimension intermedia de 17408, la dimension oculta es 5120 y el vocabulario es de 248320 tokens (padded). El modelo base incluye un modulo MTP (multi-token prediction) entrenado con multi-steps, lo que habilita decodificacion especulativa.

En cuanto al entrenamiento del modelo base, la informacion disponible indica dos fases (pre-training y post-training) y un enfoque declarado en coding agentico y preservacion del razonamiento, pero no se detallan el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF/DPO. La cuantizacion, por su parte, fue realizada por Xylolabs con un esquema mixto por grupos de modulos: las capas mas sensibles (embeddings, lm_head, proyecciones de valor e in_proj de la atencion lineal) se retienen a 6 u 8 bits, mientras que el resto se lleva a 3 bits. La evaluacion publicada compara contra el BF16 de Qwen3.6-27B con `step=1024`.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno.
- Coding agentico: el modelo base declara mejoras en flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion de contexto de razonamiento entre mensajes historicos (opcion de "thinking preservation" del modelo base), con etiquetas think.
- Razonamiento multi-paso y soporte de agentes, segun las capacidades declaradas del modelo base.
- Decodificacion especulativa via MTP, soportada en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El modelo base incorpora codificador de vision, pero esta variante se distribuye como pesos solo de texto.

## Casos de uso

- Desarrollo asistido por IA en portatiles Apple Silicon: con 13,9 GB de pesos, el modelo cabe en Macs con 24-32 GB de memoria unificada, lo que permite ejecutar un 27B con contexto de 262k tokens en local sin depender de la nube.
- Revisión de repositorios completos: la ventana de contexto de 262.144 tokens (extensible) permite cargar arboles de codigo y archivos completos para tareas de comprension y refactorizacion en una sola pasada.
- Pipelines de CI/CD con agentes de codigo: el soporte de agentes y preservacion de razonamiento del modelo base lo hace apto para tareas iterativas como correccion de tests o generacion de parches, siempre que el entorno sea Apple Silicon.
- Atencion al cliente o asistentes conversacionales multi-turno: el contexto largo reduce la necesidad de resumir historiales, y el formato MLX simplifica el despliegue local en estaciones de trabajo.
- Generacion de documentacion tecnica y resumenes de repositorios: el modelo puede procesar lotes grandes de archivos y producir resumenes estructurados en local.
- Prototipado rapido en investigacion: la variante de 3 bits permite experimentar con un 27B en hardware de consumo, aceptando una concordancia top-1 de ~88,7% con BF16 para validar ideas antes de pasar a una cuantizacion de mayor precision.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a Qwen3.6-27B BF16 (`step=1024`), segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 |
| Xylolabs MLX 3-bit (esta variante) | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La model card del modelo base enlaza a una figura de benchmarks en el blog de Qwen, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- Pesos de 13,9 GB en formato MLX; la VRAM/memoria unificada estimada para inferencia debe sumar espacio para KV cache (que con 262k tokens de contexto y 64 capas puede ser considerable si se usa el contexto completo).
- Hardware objetivo: Apple Silicon (MLX). No es compatible de forma nativa con CUDA.
- Encaje en GPU de consumo: no aplica directamente; en Mac, el modelo cabe en equipos con 24 GB de memoria unificada como minimo, y con mayor margen en 32-64 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` para decodificacion especulativa MTP. No indicado para vLLM, TGI o llama.cpp (formatos distintos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 27B | MLX, 13,9 GB | 262.144, extensible a 1.010.000 | Apache 2.0 | Top-1 ~88,7% vs BF16 |
| Xylolabs MLX 4-bit | 27B | MLX, 16,0 GB | 262.144 | Apache 2.0 | Top-1 ~93,9% vs BF16 |
| Xylolabs MLX 8-bit | 27B | MLX, 29,1 GB | 262.144 | Apache 2.0 | Top-1 ~98,3% vs BF16 |
| Qwen3.6-27B (base) | 27B | Transformers BF16 | 262.144 | Apache 2.0 | Modelo de referencia; compatible con vLLM, SGLang, KTransformers |

Otras alternativas citadas en la documentacion del modelo base (Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus) no tienen valores numericos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce una perdida significativa de fidelidad: la concordancia top-1 cae al 88,7% y la KL sube a 0,115 en chat, casi 40 veces la de la variante de 8 bits. No es recomendable para tareas sensibles a precision.
- El propio autor la etiqueta como variante "for memory-limited use", es decir, una solucion de compromiso frente a las variantes de 4, 6 y 8 bits.
- Distribucion solo de texto: aunque el base Qwen3.6-27B incluye codificador de vision, esta variante no conserva capacidades visuales.
- Riesgo de alucinacion no caracterizado en la informacion disponible; la cuantizacion agresiva puede incrementarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de desplegar.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no especifica consideraciones adicionales sobre los datos de entrenamiento del modelo base.
- La compatibilidad se limita a MLX; no es un artefacto para vLLM, SGLang ni llama.cpp.
- El recuento de parametros no esta verificado y no debe inferirse de los tags.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de despliegue: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
