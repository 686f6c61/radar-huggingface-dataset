# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base Qwen3.5-27B es un modelo causal de lenguaje con codificador de vision, desarrollado por Qwen (Alibaba), que combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) y Gated Attention con FFN, con un total de 27.000 millones de parametros y 64 capas.

La cuantizacion se ha realizado con el metodo OBS (Optimal Brain Surgery) y aplica una precision mixta por grupos de capas: 3 bits para las proyecciones de atencion y MLP, 4 bits para embeddings y lm_head, y 8 bits para las proyecciones `in_proj_a` e `in_proj_b` de la atencion lineal. El resultado ocupa 11,990 GB, menos de la mitad que la version de 8 bits (29,080 GB), lo que permite ejecutar un modelo de 27B en equipos con memoria unificada limitada.

Su relevancia actual radica en que ofrece una alternativa de bajo consumo de memoria para modelos de la familia Qwen3.5 en Mac, manteniendo una fidelidad razonable (KL de 0,0727 en WikiText-2 y 88,45 % de acuerdo top-1 frente a BF16) y soportando decodificacion especulativa MTP en oMLX >= 0.8.6rc1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; incluye codificador de vision en el modelo base |
| Parametros totales | 27B (modelo base); el recuento del repo cuantizado no esta verificado |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (afin, group_size 64 y 128), 4 bits (embeddings y lm_head, group_size 128), 8 bits (in_proj_a/b, group_size 64), BF16/FP32 para normas y parametros de GatedDeltaNet |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no disponibles en los metadatos del repo cuantizado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-mtp.safetensors` de 500 MB para decodificacion especulativa MTP |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura hibrida con 64 capas y dimension oculta de 5120. El layout es 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)): tres bloques de atencion lineal Gated DeltaNet por cada bloque de atencion completa Gated Attention. La Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256. El vocabulario tiene 248.320 tokens (con padding).

Segun la model card del modelo base, Qwen3.5 integra fusion temprana multimodal (texto y vision) con paridad respecto a Qwen3 y mejora sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento con RL a escala de entornos multimillonarios en numero de agentes. La cuantizacion de Xylolabs se aplico sobre el checkpoint `81a287ca484a` con OBS y una mapa de precision por capas que preserva en BF16/FP32 las normas y los parametros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet.

## Capacidades

- Generacion de texto conversacional y de proposito general en 201 idiomas y dialectos (segun el modelo base).
- Razonamiento, codigo, matematicas y tareas de agentes, con mejoras declaradas frente a Qwen3-VL en los benchmarks del modelo base.
- Comprension visual: el modelo base incluye codificador de vision con fusion temprana; no se detalla si la cuantizacion MLX conserva el codificador de vision.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion proporcionada.
- Razonamiento multi-paso y uso en agentes: el modelo base se entreno con RL en entornos de agentes; la cuantizacion hereda esas capacidades en la medida en que la perdida de precision lo permita.
- Decodificacion especulativa MTP: el repo incluye un drafter MTP de 8 bits (`model-mtp.safetensors`) para oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria limitada: el modelo ocupa 11,990 GB en 3 bits y se ejecuta con `mlx_lm.generate`, lo que permite cargar un modelo de 27B en equipos Apple Silicon de 16-24 GB de memoria unificada.
- Asistentes conversacionales multilingues: el modelo base cubre 201 idiomas y dialectos, adecuado para atencion al cliente o soporte en varios idiomas en local sin depender de la nube.
- Generacion de codigo asistida en el editor: integrable via `mlx-lm` en flujos locales de desarrollo para autocompletado y explicacion de codigo, con la ventaja de no enviar codigo propietario a servicios externos.
- Prototipado de agentes con decodificacion especulativa: activando el drafter MTP en oMLX se reduce la latencia de generacion en tareas multi-paso, util para pruebas de pipelines de agentes en local.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado, lo que permite decidir entre las variantes de 3, 4, 6 y 8 bits segun el presupuesto de memoria.
- Analisis de documentos con componente visual: si se conserva el codificador de vision del modelo base, puede usarse para preguntas sobre imagenes y documentos escaneados en local; conviene verificar esta capacidad en la practica.
- Investigacion sobre atencion lineal hibrida: la arquitectura Gated DeltaNet + Gated Attention es un caso de estudio para experimentos de eficiencia en inferencia con contexto largo.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por Xylolabs, medidas en NVIDIA H200 con `mlx-lm` frente a BF16:

| Quant | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 11,990 | 0,072723 | 88,45 % | 0,059633 | 90,39 % | 0,089828 | 88,05 % | 7/7 |
| MLX 4-bit | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |
| MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. La model card del modelo base menciona una figura de benchmarks (`qwen3.5_middle_size_score.png`) sin cifras textuales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,990 GB de pesos en 3 bits; con overhead de ejecucion y cache KV, se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con `mlx-lm`; el repo indica que las mediciones de precision se hicieron en NVIDIA H200 con `mlx-lm`, pero el formato MLX esta orientado a hardware Apple.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada. En GPU NVIDIA de consumo no es el formato nativo; requeriria conversion a otro formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con soporte MTP (`mtp_enabled = true`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B (base) | no disponible | MLX safetensors, 3 bits, 11,990 GB | apache-2.0 | Menor huella; top-1 88,45 % en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (base) | no disponible | MLX safetensors, 4 bits, 15,995 GB | apache-2.0 | Top-1 93,84 % en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (base) | no disponible | MLX safetensors, 8 bits, 29,080 GB | apache-2.0 | Top-1 98,41 % en WikiText-2 |
| Qwen/Qwen3.5-27B | 27B | no disponible | Transformers safetensors (BF16) | apache-2.0 | Modelo base; compatible con vLLM, SGLang, KTransformers |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion medible: KL de 0,0727 en WikiText-2 y 88,45 % de acuerdo top-1 frente a BF16, frente al 98,41 % de la version de 8 bits. Para tareas sensibles a la precision conviene usar 4, 6 u 8 bits.
- El recuento de parametros del repo cuantizado no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de ese dato.
- El formato MLX esta orientado a Apple Silicon; el despliegue en GPU NVIDIA u otros entornos requiere conversion y no esta documentado en la informacion disponible.
- No se detalla si la cuantizacion conserva el codificador de vision del modelo base; las capacidades multimodales deben verificarse antes de usarse en produccion.
- No se dispone de datos sobre longitud de contexto, sesgos, tasas de alucinacion ni soporte de tool calling en esta cuantizacion concreta.
- La licencia apache-2.0 permite uso comercial, pero deben respetarse los avisos de licencia del modelo base Qwen/Qwen3.5-27B.
- El drafter MTP solo funciona en oMLX >= 0.8.6rc1; en otras versiones la decodificacion especulativa no estara disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit/blob/main/BENCHMARKS.md
