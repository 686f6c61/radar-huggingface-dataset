# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen3.6-35B-A3B, desarrollado por Xylolabs a partir de los pesos oficiales de Qwen (Alibaba). El modelo base es un transformer causal con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto y cargas de trabajo agenticas y de programacion.

La cuantizacion se ha realizado con calibracion OBS, GPTQ y reconstruccion por bloques (group_size=64), logrando 6,65 bits efectivos por peso y un tamano de repositorio de 29,700 GB. El modelo base destaca por su contexto nativo de 262.144 tokens, extensible hasta 1.010.000, y por incorporar decodificacion especulativa MTP (multi-token prediction) entrenada con multiples pasos.

Su relevancia radica en que permite ejecutar un MoE de 35B en hardware Apple Silicon con MLX, manteniendo una fidelidad alta respecto a BF16 (97,17 % de top-1 en WikiText-2 y 98,02 % en chat), lo que facilita el despliegue local de un modelo de gama alta sin necesidad de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Gated Attention) con vision encoder |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 6-bit (6,65 bits efectivos/peso, group_size=64); el autor publica tambien variantes de 8, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards: model-00001-of-00006 a model-00006-of-00006) |

## Arquitectura y entrenamiento

El modelo base emplea un layout hibrido de 40 capas organizado como 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)). Las capas Gated DeltaNet usan atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128; las capas Gated Attention usan 16 cabezas para Q y 2 para KV, dimension 256 y RoPE de 64 dimensiones. La capa MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. La dimension oculta es 2048 y el embedding de tokens es 248.320 (con padding). El modelo se entreno en dos fases (pre-entrenamiento y post-entrenamiento) e incorpora MTP entrenado con multiples pasos para decodificacion especulativa.

La cuantizacion de Xylolabs aplica un mapa de precision diferenciado: `embed_tokens` y `lm_head` en 8 bits afines (g64); `linear_attn`, `self_attn`, `shared_expert` y los `switch_mlp` enrutados de las 40 capas en 6 bits afines (g64, con OBS de dos pasadas para MoE); y `norms` y las puertas del router MoE en bfloat16. La calibracion combino OBS, GPTQ y reconstruccion por bloques. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion agentica: flujos de frontend y razonamiento a nivel de repositorio segun la documentacion del modelo base.
- Thinking preservation: opcion para retener contexto de razonamiento de mensajes historicos y reducir sobrecarga en desarrollo iterativo (etiquetas think).
- Decodificacion especulativa MTP, soportada en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Capacidades de vision segun la ficha del modelo base (tipo "Causal Language Model with Vision Encoder"), aunque esta cuantizacion se distribuye como text-only.
- Contexto largo de hasta 262.144 tokens nativos, extensible a 1.010.000.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en macOS: el modelo puede ejecutarse con `mlx-lm` en Apple Silicon y gestionar tareas de generacion de codigo y razonamiento de repositorio, aprovechando el contexto de 262.144 tokens para incluir varios ficheros en el prompt.
- Refactorizacion de codebases extensas: con hasta 1.010.000 tokens de contexto extensible, es adecuado para analizar repositorios completos y proponer cambios coherentes entre modulos.
- Desarrollo iterativo con thinking preservation: al retener el contexto de razonamiento entre turnos, reduce la repeticion de analisis en sesiones largas de depuracion.
- Inferencia local en portatiles Apple Silicon: al ocupar 29,700 GB en 6 bits y activar solo 3B parametros, permite desplegar un MoE de 35B en equipos con memoria unificada de 32-64 GB.
- Generacion de texto a gran escala con cuantizacion agresiva: la variante de 4 bits (21,627 GB) mantiene 94,53 % de top-1 en WikiText-2, util para entornos con menos memoria.
- Servicio de chat conversacional: la fidelidad de 98,02 % de top-1 en chat respecto a BF16 lo hace apto para despliegues conversacionales donde se prioriza calidad con menor huella de memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado, util como referencia para investigadores.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo cuantizado; la model card del modelo base incluye una tabla comparativa en imagen con Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B, pero los valores numericos no estan disponibles en texto.

## Requisitos de hardware

- VRAM/memoria estimada: 29,700 GB para los pesos en 6 bits; el autor indica 37,734 GB en 8 bits, 21,627 GB en 4 bits y 17,435 GB en 3 bits.
- GPU recomendadas: el modelo esta en formato MLX, orientado a Apple Silicon con memoria unificada; el autor midio la fidelidad en NVIDIA H200 con `mlx-lm`, pero no se detallan requisitos de GPU NVIDIA para inferencia.
- Cabe en GPU de consumo: en Apple Silicon, requiere equipos con memoria unificada de al menos 32 GB para la variante de 6 bits; no disponible para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve` y decodificacion especulativa MTP; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion concreta es MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | MLX safetensors 6-bit | Cuantizacion OBS+GPTQ, 29,700 GB |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Transformers safetensors | Modelo base en BF16 |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Comparado en la tabla del modelo base |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | no disponible | no disponible | Comparado en la tabla del modelo base |

Los datos de Qwen3.5-35BA3B y Gemma4-26BA4B provienen de la tabla comparativa del modelo base, cuyos valores numericos no estan disponibles en texto.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una perdida medible frente a BF16: KL de 0,005390 en WikiText-2 y 0,005816 en chat, con 6/7 en answer check.
- La variante de 3 bits degrada notablemente la fidelidad (KL de 0,049861 en WikiText-2 y 90,91 % de top-1), por lo que no se recomienda para tareas sensibles a la precision.
- La model card del cuantizador indica que los pesos son text-only, aunque el modelo base declara un vision encoder; no se garantiza soporte de vision en esta cuantizacion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico.
- El formato MLX limita el despliegue a entornos Apple Silicon o a `mlx-lm`; no es directamente compatible con vLLM, SGLang o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de atribucion correspondientes.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de arquitectura provienen de la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
