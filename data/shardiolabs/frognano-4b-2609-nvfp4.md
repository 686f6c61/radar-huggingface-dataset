# shardiolabs/FrogNano-4B-2609-NVFP4

## Resumen

FrogNano-4B-2609-NVFP4 es una cuantización en precisión mixta NVFP4 del modelo microsoft/FrogNano-4B-2609 (revisión `b90468c1`), publicada por shardiolabs mediante NVIDIA ModelOpt 0.47.0. El checkpoint original es un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration, que combina capas de atención completa con capas GatedDeltaNet (atención lineal) y una torre de visión, orientado a generación de texto, código y tool calling.

La cuantización reduce el tamaño de los pesos de 8,8 GB a aproximadamente 4,8 GB (el repositorio ocupa 5,1 GB), aplicando NVFP4 a las proyecciones MLP y a `lm_head`, FP8 a las proyecciones de atención y GatedDeltaNet, y manteniendo en BF16 las embeddings, normas, torre de visión y capa MTP. El resultado es un checkpoint `modelopt` de tipo `MIXED_PRECISION` que cargan vLLM, SGLang y TensorFold, pensado para despliegue en GPUs con memoria limitada o con soporte nativo de FP4.

Su relevancia radica en que permite ejecutar un modelo de 4B con contexto largo (hasta 256k tokens según las mediciones publicadas) en hardware de consumo o en GPUs Blackwell con aceleración FP4, manteniendo el tokenizador, la plantilla de chat y la arquitectura del modelo original sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido: 8 capas de atención completa + 24 capas GatedDeltaNet, más torre de visión y capa MTP) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en los comandos de despliegue documentados; se han medido prompts de hasta 256k tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en MLP y `lm_head`; FP8 E4M3 (W8A8) en proyecciones de atención y GatedDeltaNet; BF16 en embeddings, normas, conv1d, torre de visión y MTP; KV cache sin cuantizar |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint ModelOpt `MIXED_PRECISION`), compatible con transformers, vLLM, SGLang y TensorFold |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida Qwen3_5ForConditionalGeneration con 32 capas: 8 capas de atención completa con proyecciones `q`, `k`, `v`, `o` y 24 capas GatedDeltaNet con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, además de parámetros `conv1d`, `A_log` y `dt_bias`. Incluye una torre de visión y una capa MTP (multi-token prediction). La cuantización no altera la arquitectura: conserva la torre de visión y la capa MTP en BF16 para mantener el nombre de arquitectura original, aunque la torre de visión no fue probada con este checkpoint.

El proceso de cuantización se realizó con `nvidia-modelopt` 0.47.0, `transformers` 5.14.1 y `torch` 2.13.0, usando la receta `huggingface/qwen3_5/ptq/w4a16_nvfp4-fp8_attn-kv_fp8_cast` modificada para aplicar cuantizadores de entrada NVFP4 (W4A4) en MLP y `lm_head` y eliminar el cast de KV cache. La calibración empleó 256 conversaciones de 512 tokens con algoritmo `max`: 128 de HuggingFaceH4/ultrachat_200k (`test_sft`) y 128 problemas de código de ise-uiuc/Magicoder-OSS-Instruct-75K (mayoritariamente Python, además de PHP, TypeScript, Swift, C++, Rust y C#). El `lm_head` se desvincula de `embed_tokens` (`tie_word_embeddings: false`) y se cuantiza a NVFP4, mientras las embeddings permanecen en BF16. No se dispone de información sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés con soporte de razonamiento (thinking mode, con parser `qwen3`).
- Generación de código en múltiples lenguajes (Python, PHP, TypeScript, Swift, C++, Rust, C#, entre otros, según el dataset de calibración).
- Tool calling y function calling, con parser `qwen3_coder` y auto-tool-choice en vLLM.
- Capacidades multimodales de tipo image-text-to-text heredadas de la arquitectura (torre de visión presente en BF16, aunque no probada en este checkpoint).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Contexto largo: despliegue documentado con 16.384 tokens y mediciones con prompts de 32k y 256k tokens.
- Multi-token prediction (capa MTP conservada en BF16).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistente de código en IDE o CLI: el modelo puede generar y completar código en varios lenguajes y usar tool calling para invocar herramientas del entorno (linters, ejecutores de tests) gracias al parser `qwen3_coder` y al modo thinking.
- Agente autónomo multi-paso: con tool calling y razonamiento encadenado, puede descomponer tareas, llamar a APIs y verificar resultados en pipelines de automatización.
- Atención al cliente automatizada en inglés: gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens en despliegue estándar, suficiente para historiales largos e instrucciones de sistema extensas.
- Procesamiento de documentos largos: las mediciones con prompts de 32k y 256k tokens lo hacen adecuado para resumen y preguntas sobre documentos extensos en inglés.
- Despliegue en GPU de consumo: con ~4,8 GB de pesos, cabe en GPUs de 16 GB como la RTX 4090 Laptop (SM 8.9), ejecutando las capas NVFP4 como W4A16 mediante kernels Marlin.
- Servicio de inferencia de alto rendimiento en Blackwell: en GB10 con FP4 nativo alcanza hasta 415,9 tok/s con 8 streams en SGLang, adecuado para servir múltiples usuarios concurrentes.
- Clasificación y extracción estructurada con function calling: puede devolver llamadas a funciones con argumentos tipados para integrarse en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento de inferencia en una NVIDIA GB10 (SM 12.1, memoria unificada) con Keystone 0.1.1, FP4 x FP4 nativo, KV cache BF16, greedy, thinking activado, 512 tokens por petición (mediana de 10 rondas) y prompts de 128 tokens (mediana de 3 ejecuciones):

| Metrica | TensorFold 0.6.3 | vLLM 0.30.0 | SGLang 0.5.21 |
|---|---|---|---|
| Throughput conjunto, 1 / 4 / 8 streams | 60,3 / 206,5 / 352,3 tok/s | 66,2 / 232,5 / 413,8 tok/s | 69,2 / 237,2 / 415,9 tok/s |
| Un stream, prompt de 32k / 256k | 46,8 / 18,0 tok/s | 51,4 / 20,0 tok/s | 52,6 / 19,7 tok/s |
| Time to first token, prompt de 32k | 3,24 s | 3,42 s | 3 s (dato truncado en la fuente) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,8 GB de pesos en NVFP4/FP8 mixto; con KV cache BF16 y contexto de 16.384 tokens, el consumo total depende del motor y del número de peticiones concurrentes (los comandos documentados usan `--gpu-memory-utilization 0.75` en vLLM y `--mem-fraction-static 0.7` en SGLang sobre una GPU de 16 GB).
- GPU con FP4 nativo (SM 10.x, SM 12.x, p. ej. GB10): ejecuta las capas NVFP4 como FP4 x FP4 con los kernels nativos de cada motor.
- GPU sin FP4 nativo (SM 8.9, p. ej. RTX 4090 Laptop de 16 GB): ejecuta las capas NVFP4 como W4A16 con kernels Marlin; vLLM avisa de la ausencia de FP4 nativo y SGLang requiere `SGLANG_DISABLE_SILU_FP4_QUANT_FUSION=1` y `--fp4-gemm-backend marlin`.
- Cabe en GPU de consumo de 16 GB o superior; no se documenta el comportamiento en GPUs de 8 GB.
- Opciones de despliegue: vLLM 0.30.0, SGLang 0.5.21 y TensorFold 0.6.3 (CUDA). En TensorFold es obligatorio `--no-drafts` porque no hay drafter para este modelo, y en SM 8.9 la primera petición tras una instalación limpia espera varios minutos mientras compilan los kernels CUDA.
- Latencia y throughput: ver la tabla de benchmarks (hasta 415,9 tok/s con 8 streams en SGLang sobre GB10; time to first token de ~3,2-3,4 s con prompt de 32k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/FrogNano-4B-2609-NVFP4 | 4B (sin verificar) | 16.384 en despliegue documentado; medido hasta 256k | NVFP4/FP8 mixto, safetensors | MIT | Hugging Face (31 descargas) |
| microsoft/FrogNano-4B-2609 | 4B (sin verificar) | no disponible en la información | BF16, safetensors (8,8 GB) | MIT | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (según el nombre) | no disponible | NVFP4/FP8 mixto (layout de referencia) | no disponible | Hugging Face |

El modelo original de Microsoft es la alternativa directa cuando se necesita máxima fidelidad numérica o cuando el hardware no soporta FP4/FP8; la versión NVFP4 reduce el tamaño a casi la mitad (~4,8 GB frente a 8,8 GB) a cambio de una posible pérdida de precisión no cuantificada en benchmarks. nvidia/Qwen3.8-27B-NVFP4 se cita únicamente como referencia del layout de cuantización, no como alternativa de mismo tamaño.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en otros idiomas.
- No hay benchmarks de calidad publicados para esta cuantización: el impacto de NVFP4/FP8 en precisión (especialmente en código y razonamiento) no está medido en la información disponible.
- La torre de visión se conserva en BF16 pero no fue probada con este checkpoint; no debe asumirse que las capacidades de imagen funcionen correctamente.
- Las advertencias, sesgos y límites de seguridad del modelo original (microsoft/FrogNano-4B-2609) aplican sin cambios; deben consultarse en su model card.
- Riesgo de alucinación inherente a modelos de 4B, no evaluado específicamente para esta cuantización.
- En GPUs sin FP4 nativo (SM 8.9) el rendimiento es inferior al de GPUs Blackwell y SGLang requiere flags específicos para arrancar.
- TensorFold no dispone de drafter para este modelo (`--no-drafts` obligatorio) y omite la torre de visión y la capa MTP en checkpoints NVFP4.
- El KV cache no está cuantizado, por lo que el consumo de memoria crece con el contexto y la concurrencia.
- El campo de alcance del recuento de parámetros está sin verificar; el tamaño de 4B procede del nombre del modelo.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del modelo base de Microsoft.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/FrogNano-4B-2609-NVFP4
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Checkpoint de referencia del layout: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Comparativa de tres motores en GB10: https://github.com/shardiolabs/recipes/tree/main/comparisons/frognano-4b-nvfp4-three-engines-gb10
- Dataset de calibración (chat): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración (código): https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
