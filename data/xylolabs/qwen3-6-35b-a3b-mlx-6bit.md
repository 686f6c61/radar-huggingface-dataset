# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por Qwen (Alibaba). El modelo base es un transformer causal con arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos, disenado para generacion de texto, razonamiento y codificacion agentica. Esta version cuantizada, publicada por Xylolabs, reduce el peso a 28,795 GB con 6,65 bits efectivos por peso, pensada para ejecucion en hardware Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de 35B en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con 32-64 GB), manteniendo una fidelidad alta respecto al modelo BF16 de referencia. El modelo base incorpora una arquitectura hibrida con capas Gated DeltaNet (atencion lineal) y Gated Attention, ademas de una cabeza MTP (multi-token prediction) entrenada con multiples pasos. La cuantizacion excluye el encoder de vision y la cabeza MTP, por lo que esta variante es solo de texto.

El contexto nativo del modelo base es de 262.144 tokens, extensible hasta 1.010.000 tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio acumula 181 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Gated Attention), 40 capas |
| Parametros totales | 34.660.608.768 (aprox. 35B) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6-bit affine (group_size=64, 6,65 bits efectivos/peso); repo incluye variantes 8-bit, 4-bit y 3-bit en el mismo proyecto |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el modelo base Qwen suele ser multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards (`model-00001-of-00006.safetensors` a `model-00006-of-00006.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura causal con encoder de vision (aunque esta variante cuantizada omite el encoder de vision). El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), es decir, combina capas de atencion lineal Gated DeltaNet (32 cabezas para V y 16 para QK, dimension de cabeza 128) con capas de atencion completa Gated Attention (16 cabezas Q y 2 KV, dimension 256, RoPE de 64). La dimension oculta es 2048 y el embedding de tokens es 248.320 (padded). El MoE tiene 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento. La model card menciona que Qwen3.6 se construyo con retroalimentacion directa de la comunidad y prioriza estabilidad y utilidad real, con mejoras en codificacion agentica (frontend y razonamiento a nivel de repositorio) y una opcion de "Thinking Preservation" para retener contexto de razonamiento de mensajes historicos. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. La cabeza MTP fue entrenada con multiples pasos.

La cuantizacion de Xylolabs aplica Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, con calibracion de tres datasets (WikiText-2, Chat y held-out). El mapa de precision asigna 8-bit affine (g64) a `embed_tokens` y `lm_head`, 6-bit affine (g64, OBS MoE de 2 pasadas) a `linear_attn`, `self_attn`, `shared_expert` y `routed switch_mlp` (40 capas), y bfloat16 a normas y compuertas del router MoE.

## Capacidades

- Generacion de texto y razonamiento general.
- Codificacion agentica: flujos de frontend y razonamiento a nivel de repositorio.
- Razonamiento multi-paso y soporte de agentes.
- Tool calling / function calling (el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers).
- Capacidades multilingues (el modelo base Qwen es multilingue; idiomas exactos no disponibles).
- Thinking Preservation: retencion de contexto de razonamiento de mensajes historicos.
- Capacidad de vision en el modelo base, pero excluida en esta variante cuantizada (solo texto).
- Cabeza MTP (multi-token prediction) en el modelo base, excluida en esta variante.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: ejecutar el modelo con MLX en un MacBook Pro o Mac Studio permite autocompletado, refactorizacion y explicacion de codigo sin conexion, aprovechando los 3B parametros activos para latencia baja.
- Razonamiento agentico sobre repositorios: el modelo base esta optimizado para razonamiento a nivel de repositorio y flujos de frontend, por lo que esta variante sirve para agentes que navegan y modifican codigo en pipelines locales.
- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, puede gestionar conversaciones multi-turno largas y documentos de referencia extensos.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o bases de codigo que superan la ventana de modelos de 8K-32K.
- Generacion aumentada por recuperacion (RAG) en local: el contexto largo permite inyectar muchos fragmentos recuperados sin truncar, y la licencia Apache 2.0 facilita su integracion en productos comerciales.
- Prototipado e investigacion en Apple Silicon: investigadores que necesitan un MoE de 35B en hardware consumer pueden usar esta cuantizacion de 6 bits para experimentar con agentes y tool calling.
- Educacion y tutoria tecnica: explicaciones de conceptos y resolucion de problemas paso a paso con razonamiento preservado entre mensajes.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente a la referencia BF16 de Qwen/Qwen3.6-35B-A3B (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

La model card del modelo base menciona una figura de benchmarks (qwen3.6_35b_a3b_score.png) y comparaciones con Qwen3.5-27B, Gemma4-31B y Qwen3.5-35BA3B, pero los valores numericos no estan incluidos en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28,795 GB para los pesos en 6 bits; se recomienda al menos 32 GB de memoria unificada para inferencia comoda, y 36-40 GB para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 32 GB o superior; el formato MLX esta disenado para Metal en macOS. No es compatible de forma nativa con CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 32 GB o mas de memoria unificada (MacBook Pro M3/M4 Max, Mac Studio). En GPUs NVIDIA consumer no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX); el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta variante cuantizada requiere MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (MLX) | Cuantizacion 6-bit, solo texto |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face | BF16, incluye vision y MTP |
| Qwen3.5-27B | 27B | no disponible | no disponible | no disponible | Referencia en benchmarks del modelo base |
| Gemma4-31B | 31B | no disponible | no disponible | no disponible | Referencia en benchmarks del modelo base |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Referencia en benchmarks del modelo base |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el encoder de vision y la cabeza MTP del modelo base fueron excluidos, por lo que no hay capacidades multimodales ni decodificacion especulativa MTP en esta variante.
- Formato MLX exclusivo: no es directamente compatible con vLLM, TGI o llama.cpp; requiere `mlx-lm` y hardware Apple Silicon.
- Perdida de fidelidad por cuantizacion: la KL de 6 bits es mayor que la de 8 bits (0,005390 frente a 0,004650 en WikiText-2), con top-1 del 97,17 % frente al 97,48 %.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: la model card no detalla los idiomas soportados, aunque el modelo base Qwen suele ser multilingue; conviene validar el rendimiento en castellano antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de la cuantizacion por separado.
- Contexto extensible: la extension hasta 1.010.000 tokens puede degradar la calidad y aumentar el consumo de memoria; no se documentan pruebas a esa longitud.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
