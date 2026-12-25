# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen
Xylolabs/Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX de los pesos de Qwen/Qwen3.6-27B, publicada por Xylolabs. El modelo base es un transformer causal de 27.000 millones de parametros con arquitectura hibrida (Gated DeltaNet y atencion con compuerta) y un contexto nativo de 262.144 tokens, extensible hasta 1.010.000. Esta variante comprime los pesos con OBS/GPTQ (group_size=64) hasta 3,99 bits efectivos por peso, reduciendo el repositorio a 13,9 GB.

El objetivo es permitir la ejecucion de Qwen3.6-27B en equipos con memoria limitada, especialmente Apple Silicon mediante la libreria mlx-lm. La model card advierte explicitamente que esta por debajo de 4,5 bits por peso y recomienda la variante 4-bit (15,995 GB, 7/7 aciertos) cuando haya memoria suficiente, ya que la 3-bit obtiene 6/7 en la comprobacion de respuestas. La licencia Apache 2.0 y el base_model publico hacen relevante evaluar el equilibrio entre ahorro de memoria y perdida de fidelidad frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Gated Attention), con encoder de vision en el modelo base |
| Parametros totales | 27B (segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit MLX (OBS/GPTQ, group_size=64, 3,99 bits efectivos); capas selectas en 6-bit y 8-bit; norms en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards) en formato MLX |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-27B es un transformer causal con un encoder de vision. Su layout oculto es 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con dimension oculta 5120, 64 capas, dimension intermedia del FFN de 17408 y embeddings de 248.320 (con relleno). Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimension 128; Gated Attention usa 24 cabezas para Q y 4 para KV con dimension 256 y RoPE de dimension 64. Incluye MTP entrenado en varios pasos. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens del preentrenamiento ni la composicion del dataset.

Esta variante concreta aplica cuantizacion OBS/GPTQ que mantiene capas criticas con mayor precision: embed_tokens y lm_head en 8-bit affine (g64), v_proj y linear_attn.in_proj_{a,b} en 6-bit affine (g64) en las 64 capas, y el resto de proyecciones de atencion y MLP en 3-bit affine (g64), mientras que las normalizaciones permanecen en bfloat16. Segun la model card, la cuantizacion se mide contra el modelo BF16 con step=1024 y pierde aproximadamente 9 puntos de top-1 agreement en WikiText-2 respecto a la referencia.

## Capacidades
- Generacion de texto causal y conversacional en el modelo base.
- Razonamiento agentico y "agentic coding": la model card del base destaca mejoras en flujos de frontend y razonamiento a nivel de repositorio.
- "Thinking preservation": retencion de contexto de razonamiento de mensajes historicos para desarrollo iterativo.
- Soporte de vision en el modelo base (encoder de vision); en la model card cuantizada se describe como "text-only quantized MLX weights", por lo que la modalidad de vision puede no estar operativa en esta variante.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1 (mtp_enabled = true).
- Capacidades multilingues: no disponibles en la informacion proporcionada (los idiomas no se listan).
- Tool calling y function calling: no detallados en la informacion proporcionada.

## Casos de uso
- Ejecucion local en Mac con Apple Silicon: el modelo cabe en 13,9 GB de pesos en formato MLX y se carga con mlx-lm, permitiendo generar texto de un modelo de 27B en ordenadores sin GPU dedicada de gran VRAM.
- Analisis de contextos extensos: el rango de 262.144 tokens nativos permite sumar repositorios, corpora legales o documentacion tecnica larga en una sola pasada, con extension hasta 1.010.000 tokens si se usa la tecnicistica de extension del modelo base.
- Asistencia de codigo con razonamiento a nivel de repositorio: el modelo base enfatiza flujos de desarrollo agentico; en entornos con memoria restringida la cuantizacion 3-bit permite usar esa capacidad a cambio de algo de fidelidad (6/7 en la comprobacion de respuestas).
- Desarrollo iterativo con "thinking preservation": en pipelines de agentes sobre MLX/oMLX, mantener el razonamiento de turnos anteriores reduce la sobrecarga de replanteo en tareas de varios pasos.
- Evaluacion de cuantizacion: util como referencia para estudiar la perdida de calidad de 3 bits frente a 4, 6 y 8 bits del mismo modelo, con metricas publicadas de WikiText-2, chat y held-out.
- Generacion de texto en entornos con presupuesto de memoria estricto: escenarios donde 16 GB de pesos no caben pero 13,9 GB si, aceptando la advertencia del autor de que es "for memory-limited use".
- Decodificacion acelerada con MTP especulativo: habilitando mtp_enabled en oMLX >= 0.8.6rc1 se puede mejorar el throughput de generacion en clústeres locales de Apple Silicon.

## Benchmarks y rendimiento
Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion frente al modelo BF16 de referencia (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Aciertos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| MLX 3-bit | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La model card del modelo base enumera benchmarks de lenguaje (Qwen3.5-27B vs Qwen3.5-397B-A17B vs Gemini), pero la tabla aparece truncada en la informacion disponible y no incluye numeros verificables de MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- Peso en disco para esta cuantizacion: 13,9 GB (3 shards safetensors); el KRV/overhead de ejecucion anadira memoria adicional no especificada en la model card.
- Foco de despliegue: MLX en Apple Silicon (mlx-lm, oMLX >= 0.8.6rc1). No esta pensado para GPU NVIDIA con vLLM/llama.cpp en este formato; para eso habria que usar el modelo base en Transformers/vLLM/SGLang o crear otro formato.
- Capa de memoria: aunque la model card no da VRAM minima, el uso previsto es equipos con memoria unificada limitada; la comparativa con la variante 4-bit (15,995 GB) sugiere un objetivo por debajo de 16 GB de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (generacion) y oMLX (servidor) con MTP especulativo.
- Latencia y throughput: no disponibles; solo se indica que MTP especulativo puede habilitarse como mejora opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Aciertos / top-1 |
|---|---:|---:|---|---|---|
| Xylolabs MLX 3-bit (este) | 27B base | 262.144 nativos | MLX, 3,99 bits/peso, 13,9 GB | Apache 2.0 | 6/7, 88,78% WikiText-2 |
| Xylolabs MLX 4-bit | 27B base | 262.144 nativos | MLX, ~4 bits, 15,995 GB | Apache 2.0 | 7/7, 93,56% |
| Xylolabs MLX 6-bit | 27B base | 262.144 nativos | MLX, 6 bits, 22,357 GB | Apache 2.0 | 7/7, 97,56% |
| Qwen/Qwen3.6-27B BF16 | 27B | 262.144 nativos | safetensors, BF16 | Apache 2.0 | referencia |

Otras alternativas comparables fuera de la familia Qwen3.6: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Perdida de precision notable frente a BF16: ~9,2 puntos de top-1 agreement en WikiText-2 (88,78% vs 98,00% del 8-bit) y un fallo en la comprobacion de respuestas (6/7). El autor recomienda la 4-bit cuando la memoria lo permite.
- La model card describe estos pesos como "text-only", aunque el modelo base tenga encoder de vision; no asumir capacidades visuales en esta variante sin verificacion.
- Idiomas soportados no documentados; el rendimiento en castellano u otros idiomas no esta respaldado por datos publicados.
- No hay benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) especificos para esta cuantizacion; solo metricas de fidelidad KL y top-1.
- Requiere ecosistema MLX/oMLX; no es un formato portable a vLLM o llama.cpp directamente.
- Riesgo de alucinacion inherente a un modelo causal, no cuantificado en la informacion disponible; la perdida de calidad de 3 bits puede agravarlo en tareas de razonamiento largo.
- No se describen sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.6-27B antes de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
