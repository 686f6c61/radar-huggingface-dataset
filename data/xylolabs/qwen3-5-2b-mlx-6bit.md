# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-6bit es una cuantizacion de 6 bits en formato MLX de Qwen/Qwen3.5-2B, un modelo de lenguaje causal de 2.000 millones de parametros desarrollado por Alibaba Qwen. La distribucion la firma Xylolabs y esta orientada a inferencia local en Apple Silicon mediante la libreria mlx-lm, con pesos safetensors en formato cuantizado afín de grupo 64.

El modelo base pertenece a la generacion Qwen3.5, que introduce una arquitectura hibrida de Gated Delta Networks (atencion lineal) combinada con capas de atencion con compuerta, un vocabulario de 248.320 tokens y una longitud de contexto nativa de 262.144 tokens. Su tamano lo situa en la categoria de modelos pequenos, pensados para prototipado, ajuste fino especifico de tarea y desarrollo en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con una perdida de calidad medida y documentada: frente al BF16 de referencia, la variante de 6 bits obtiene un KL de 0,003406 en WikiText-2 y un 95,65 % de acuerdo top-1, con un peso de 1,602 GB. Ademas, el repo soporta decodificacion especulativa MTP en versiones recientes de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; base causal con encoder de vision en el modelo original |
| Parametros totales | 2B (modelo base Qwen3.5-2B); el recuento del repo MLX no esta verificado |
| Parametros activos | no disponible (no se indica configuracion MoE en la informacion del modelo base) |
| Longitud de contexto | 262.144 tokens de forma nativa |
| Tipos de cuantizacion | 6 bits afín con grupo de 64 para proyecciones; embeddings y LM head (atados) en 8 bits; RMSNorms en BF16. El repo publica variantes de 8, 6, 4 y 3 bits |
| Idiomas soportados | no disponible en la metadata del repo; el modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida con 24 capas y dimension oculta 2048. El patron de apilamiento es 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). Las capas Gated DeltaNet usan 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las capas Gated Attention usan 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El FFN tiene dimension intermedia 6144 y la salida LM (248.320, atada a los embeddings) se entrena con multi-step MTP (multi-token prediction), lo que habilita decodificacion especulativa.

Segun la model card del modelo base, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales, RL escalado en entornos de millones de agentes y cobertura linguistica de 201 idiomas. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs aplica 6 bits afín con grupo de 64 sobre las proyecciones de atencion, GDN y MLP mediante OBS/GPTQ, mantiene embeddings y LM head en 8 bits y deja las RMSNorms en BF16. El repo indica que los tamanos publicados incluyen el drafter MTP separado cuando se suministra.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 262.144 tokens en el modelo base).
- Razonamiento, codigo y matematicas como capacidades declaradas de la familia Qwen3.5.
- Capacidad multimodal en el modelo base (fusion temprana de tokens de vision); la cuantizacion MLX publicada no documenta soporte de vision en el repo.
- Decodificacion especulativa mediante MTP en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Soporte multilingue amplio declarado para el modelo base (201 idiomas y dialectos); no verificado en la variante cuantizada.
- Etiquetas think no mencionadas en la informacion disponible para esta variante.
- No se documenta tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar `mlx_lm.generate` con el modelo cuantizado para validar prompts y flujos conversacionales antes de pasar a un modelo mayor o a un despliegue en servidor.
- Asistentes de codigo en editor: integracion mediante mlx-lm u oMLX para autocompletado y explicacion de fragmentos en un portatil Apple Silicon con memoria unificada limitada, aprovechando el contexto largo del modelo base.
- Ajuste fino especifico de tarea: partir de un checkpoint de 2B para fine-tuning de dominio (soporte, clasificacion, extraccion) con requisitos de VRAM reducidos frente a modelos de 7B o mayores.
- Procesamiento de documentos largos: resumen y preguntas sobre contratos, informes o transcripciones aprovechando la ventana nativa de 262.144 tokens, siempre que el entorno MLX soporte esa longitud.
- Generacion aumentada por recuperacion (RAG) en local: indexar documentacion propia y usar el modelo como generador en un pipeline offline sin salida a la nube, con la latencia de una GPU integrada.
- Evaluacion comparativa de cuantizaciones: usar las variantes de 3, 4, 6 y 8 bits del mismo repo para medir el compromiso entre tamano y calidad (KL y acuerdo top-1) antes de fijar una configuracion de produccion.
- Decodificacion especulativa en oMLX: activar MTP para reducir la latencia de generacion en tareas interactivas sobre Apple Silicon.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de la cuantizacion frente a Qwen3.5-2B BF16 (step=1024), no benchmarks de capacidad de la tarea.

| Variante | Peso (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card del modelo base menciona una seccion de benchmarks de lenguaje, pero no incluye las cifras en el extracto disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,6 GB de pesos para la variante de 6 bits, mas overhead de KV cache y activaciones; el repo ocupa 1,6 GB en disco.
- Plataforma recomendada: Apple Silicon (chips M) con mlx-lm; el modelo esta etiquetado como `apple-silicon` y `mlx`.
- Cabe en GPUs de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior, dado el tamano de pesos; en GPUs NVIDIA no es directamente desplegable en formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1 para servidor local con MTP especulativo. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para esta variante MLX; el modelo base en Transformers si es compatible con vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada, mas alla de la mejora cualitativa que se atribuye a la decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 (base) | MLX safetensors, Apple Silicon | apache-2.0 | KL 0,003406 en WikiText-2; top-1 95,65 % frente a BF16 |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Transformers safetensors, vLLM/SGLang | no disponible en el extracto | no disponible |
| Xylolabs Qwen3.5-2B MLX 8-bit | 2B | 262.144 (base) | MLX safetensors | apache-2.0 | KL 0,000400; top-1 98,77 %; 2,073 GB |
| Xylolabs Qwen3.5-2B MLX 4-bit | 2B | 262.144 (base) | MLX safetensors | apache-2.0 | KL 0,044418; top-1 87,91 %; 1,151 GB |

Las alternativas comparables son las otras cuantizaciones del mismo modelo base; no se han proporcionado datos de modelos de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la variante de 6 bits pierde un 4,35 % de acuerdo top-1 frente al BF16 en WikiText-2 y un 4,43 % en el conjunto held-out.
- Riesgo de alucinacion inherente a un modelo de 2B; la model card del base recomienda su uso para prototipado, fine-tuning y desarrollo, no como modelo de produccion de alta exigencia.
- No hay informacion sobre sesgos del modelo ni sobre el idioma de evaluacion de la cuantizacion; los 201 idiomas declarados corresponden al modelo base y no estan verificados tras la cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero el repo no incluye en el extracto el texto de LICENSE ni el NOTICE completos; conviene revisarlos antes de producción.
- El formato MLX solo es utilizable en Apple Silicon; no hay pesos GGUF ni safetensors estandar de Transformers en este repo.
- Descargas registradas: 759; 0 likes, lo que indica una adopcion baja y poca validacion comunitaria del checkpoint.
- El recuento de parametros del repo MLX figura como no verificado por la plataforma.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la firma cuantizadora: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia del repo: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit/blob/main/LICENSE
- Atribucion: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit/blob/main/NOTICE
