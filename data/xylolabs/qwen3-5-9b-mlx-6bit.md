# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-6bit es una cuantizacion de 6 bits en formato MLX affine del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer causal multimodal de 9.000 millones de parametros con arquitectura hibrida (Gated DeltaNet + Gated Attention) y ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. La cuantizacion emplea OBS/GPTQ con grupo de 64, conserva embeddings y LM head en 8 bits y RMSNorms en BF16, y ocupa 7,566 GB (6,50 bits por peso), frente a los 9,805 GB de la variante de 8 bits.

La ficha resulta relevante ahora porque el ecosistema MLX permite ejecutar modelos de 9B con contexto muy largo en equipos con memoria unificada de Apple, sin depender de CUDA. La model card documenta metricas de fidelidad frente al BF16 original (KL y acuerdo top-1) y una tabla de precision por grupos de capas, ademas de soporte para decodificacion especulativa MTP en oMLX >= 0.8.6rc1. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN tipo MoE disperso segun la model card del modelo base; incluye encoder de vision |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64, OBS/GPTQ); embeddings y LM head en 8-bit; RMSNorms en BF16. Variantes del autor: 8-bit, 6-bit, 4-bit y 3-bit |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base); la model card de la cuantizacion no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos shards: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |

Dimensiones del modelo base: hidden dimension 4096, 32 capas, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), token embedding 248.320 (padded), FFN intermedia 12.288. Gated DeltaNet: 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128. Gated Attention: 16 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de dimension 64.

## Arquitectura y entrenamiento

El modelo base combina Gated Delta Networks (atencion lineal con estado recurrente) con capas de Gated Attention clasica en un patron de 3:1 por bloque, lo que reduce el coste de atencion a contextos largos manteniendo capacidad de recuperacion. El FFN usa una arquitectura de mezcla dispersa (sparse Mixture-of-Experts segun la model card del base), con dimension intermedia de 12.288. Incluye un encoder de vision con entrenamiento de fusion temprana sobre tokens multimodales, y fue entrenado con MTP (multi-token prediction) en varios pasos, lo que habilita decodificacion especulativa.

El entrenamiento del modelo base consta de pre-entrenamiento y post-entrenamiento, con escalado de reinforcement learning sobre entornos de hasta un millon de agentes y distribuciones de tareas progresivamente complejas. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. La cuantizacion de Xylolabs aplica OBS/GPTQ con precision mixta por grupos de capas: proyecciones de atencion y recurrencia y proyecciones MLP (gate/up/down_proj) en 6-bit affine con grupo 64; token embeddings y LM head en 8-bit affine con grupo 64; RMSNorms en BF16. El repo se construyo sobre el commit fijado `c20223623576` de Qwen/Qwen3.5-9B.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Codigo y matematicas, segun los benchmarks del modelo base (datos concretos no disponibles en la informacion proporcionada).
- Comprension visual: el modelo base integra un encoder de vision con fusion temprana.
- Soporte multilingue amplio: 201 idiomas y dialectos segun la model card del base.
- Tool calling / function calling: la model card del base menciona agentes y marcos RL de agentes; no se detalla la interfaz concreta en la informacion disponible.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1 mediante `mtp_enabled = true`.
- Contexto largo de 262.144 tokens nativos, extensible a 1.010.000.
- Etiquetas think: la model card del base no detalla el modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local para macOS: ejecutar el modelo con `mlx_lm.generate` o `omlx serve` permite conversaciones multi-turno en un Mac con memoria unificada, aprovechando los 262.144 tokens de contexto nativo y el formato de 7,566 GB.
- Analisis de documentos extensos: contratos, informes o bases de codigo que superen decenas de miles de tokens caben en la ventana nativa; la extension a 1.010.000 tokens permite casos de recuperacion sobre corpus muy largos.
- Generacion y revision de codigo en flujos de desarrollo: el modelo base reporta mejoras en razonamiento y codigo; su uso con tool calling permite integrarlo en pipelines de revision o generacion asistida, siempre que se verifique el soporte de la plantilla de chat.
- Agentes de varios pasos con contexto persistente: la combinacion de contexto largo y MTP para decodificacion especulativa reduce el coste de razonamiento encadenado, adecuado para tareas de planificacion o ejecucion de herramientas.
- Procesamiento multimodal en local: al conservar el modelo base con encoder de vision, admite tareas de comprension de imagen y texto en equipos Apple Silicon, sujeto a que la cuantizacion MLX haya preservado las capas de vision (no confirmado en la informacion disponible).
- Despliegue en entornos con requisitos de privacidad: la licencia Apache 2.0 y la ejecucion local sin API externa permiten procesar datos sensibles en memoria unificada, con el limite de que el soporte MLX es especifico de Apple Silicon.
- Evaluacion de cuantizaciones: las metricas KL y acuerdo top-1 frente al BF16 permiten comparar 6-bit con 8-bit, 4-bit y 3-bit antes de decidir el compromiso memoria/fidelidad.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a Qwen/Qwen3.5-9B BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card del base referencia una figura de benchmarks sin datos numericos en el texto proporcionado.

## Requisitos de hardware

- Memoria: el repo pesa 7,6 GB y la model card indica 7,566 GB para la cuantizacion de 6 bits; a esto hay que sumar overhead de MLX y el cache KV, que crece con el contexto. Para contextos muy largos (cientos de miles de tokens) la memoria requerida puede superar ampliamente el tamano de los pesos, y no se dispone de cifras oficiales de cache KV.
- Plataforma: exclusivamente Apple Silicon (MLX); no hay pesos GGUF ni CUDA en este repositorio.
- GPU compatibles: equipos Mac con memoria unificada. No se especifican modelos concretos (M1/M2/M3/M4) ni configuraciones de memoria recomendadas en la informacion proporcionada.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente para 7,566 GB de pesos mas cache KV segun contexto; no hay datos de VRAM para CUDA porque el formato es MLX.
- Despliegue: `mlx-lm` (ejecucion directa), `omlx serve` (con soporte MTP en >= 0.8.6rc1). No aplica a vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles; el soporte MTP puede mejorar la decodificacion especulativa pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262.144 nativos (hasta 1.010.000) | MLX safetensors, Apple Silicon | Apache 2.0 | 6,50 bpw, 7,566 GB, KL WikiText-2 0,003068 |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262.144 nativos | MLX safetensors | Apache 2.0 | 9,805 GB, KL 0,000573, mayor fidelidad |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262.144 nativos | MLX safetensors | Apache 2.0 | 5,990 GB, KL 0,024386 |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 nativos | Transformers safetensors, vLLM, SGLang, KTransformers | Apache 2.0 | BF16 de referencia; no ejecutable en MLX sin conversion |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias en la misma categoria (por ejemplo, otros modelos de 9B con contexto largo), por lo que se limita la comparacion a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce degradacion medible: KL de 0,003068 en WikiText-2 frente a 0,000573 del 8-bit, y acuerdo top-1 del 97,27 % frente al 99,05 %. El answer check baja a 6/7, por delante del 4-bit y 8-bit que obtienen 7/7 en ese test concreto.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion presente como en cualquier modelo causal de 9B; el contexto largo no elimina este riesgo.
- Limitacion de plataforma: los pesos son MLX y requieren Apple Silicon; no son directamente utilizables con CUDA, vLLM, SGLang ni llama.cpp.
- La cuantizacion se aplica sobre el checkpoint base; la model card no confirma explicitamente el tratamiento de las capas del encoder de vision, por lo que el soporte multimodal en esta variante debe validarse.
- No se proporcionan datos sobre sesgos, calidad por idioma ni evaluaciones en castellano.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y las condiciones de la licencia; el modelo base es de Qwen y la cuantizacion de Xylolabs.
- Para contextos superiores a los 262.144 tokens nativos, la extension hasta 1.010.000 requiere tecnicas de extension de contexto no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
