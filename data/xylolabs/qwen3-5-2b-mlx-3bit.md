# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX (Apple Silicon) del modelo Qwen3.5-2B, desarrollado por Qwen (Alibaba) y cuantizado por Xylolabs. El modelo base es un transformer causal con encoder de vision de 2B parametros, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion completa condicionada, y una ventana de contexto nativa de 262.144 tokens.

La cuantizacion emplea un mapa de precision mixta: capas de atencion en 4/3 bits, proyecciones MLP en 3 bits con group size 64 y optimizacion OBS/GPTQ, embeddings y LM head (tied) en 6 bits, y RMSNorms en BF16. Con 0,897 GB de pesos, esta orientada a ejecucion en memoria limitada en Apple Silicon, a costa de una degradacion notable de precision respecto a BF16 (75,69 % de top-1 en WikiText-2 frente a 98,77 % del 8-bit).

Su relevancia practica es poder ejecutar un modelo de 2B con contexto de 262K y soporte multilingue en portatiles Apple sin cuantizacion GGUF ni GPU dedicada, aunque con un compromiso de calidad que lo limita a prototipado y tareas de baja sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention por bloques, con encoder de vision |
| Parametros totales | 2B (modelo base); pesos cuantizados: 0,897 GB |
| Parametros activos | no disponible (MoE esparcido mencionado en la model card del base, sin datos de parametros activos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3-bit affine para MLP, mixed 4/3-bit affine para atencion, 6-bit affine para embeddings/LM head, BF16 para RMSNorms; group size 64; OBS/GPTQ |
| Idiomas soportados | no disponible en esta ficha (la model card del base menciona 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B usa una arquitectura hibrida con layout `6 × (3 × (Gated DeltaNet -> FFN) -> 1 × (Gated Attention -> FFN))`, 24 capas, dimension oculta 2048, 16 cabezas de atencion lineal (V y QK) con dimension 128, 8 cabezas Q y 2 KV en la Gated Attention con dimension 256, RoPE de dimension 64 y FFN de dimension intermedia 6144. El embedding de tokens tiene 248.320 entradas (padded) y el LM head esta tied. Incluye MTP (multi-token prediction) entrenado con multi-steps, lo que permite decodificacion especulativa en `mlx-lm`/oMLX.

El entrenamiento del base combina pre-entrenamiento y post-entrenamiento con fusion temprana multimodal (tokens de vision y texto) y RL escalado en entornos multi-agente; la model card del base cita cobertura de 201 idiomas y dialectos. La cuantizacion de Xylolabs se aplico sobre el checkpoint `15852e8c1636` de Qwen/Qwen3.5-2B mediante GPTQ con correccion OBS, manteniendo precisiones diferenciadas por grupo de capas (ver tabla de precision map). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y no conversacional en contexto muy largo (hasta 262.144 tokens).
- Razonamiento y matematicas (caracteristicas del modelo base Qwen3.5-2B).
- Generacion y comprension de codigo.
- Comprension visual (el modelo base integra encoder de vision; esta cuantizacion MLX no documenta soporte de vision en la model card).
- Soporte multilingue amplio segun el modelo base (201 idiomas); no verificado en esta cuantizacion.
- Tool calling y function calling: heredado del base segun la model card upstream; no documentado especificamente para esta cuantizacion.
- Agentes y razonamiento multi-paso: el base fue entrenado con RL en entornos de agentes; no hay validacion publicada para esta version de 3 bits.
- Decodificacion especulativa con MTP en oMLX >= 0.8.6rc1 (`mtp_enabled = true`).
- Ejecucion en Apple Silicon via `mlx-lm`.

## Casos de uso

- Prototipado local en Mac: usar `mlx_lm.generate` para validar prompts, plantillas de chat y flujos antes de mover el modelo a un entorno de produccion con GPU, aprovechando que 0,897 GB de pesos caben en cualquier Mac con Apple Silicon.
- Asistente de desarrollo en portatil sin conexion: integracion en editores o CLIs de codigo en un MacBook para autocompletado y refactorizacion de snippets, aceptando un techo de calidad reducido por la cuantizacion de 3 bits.
- Resumen y clasificacion de documentos largos en local: la ventana de 262.144 tokens permite procesar contratos, informes o hilos de correo en una sola pasada sin fragmentacion, aunque con perdida de fidelidad por la cuantizacion (top-1 del 69,39 % en held-out).
- Pipeline de RAG muy restringido en memoria: indexacion y generacion sobre corpus pequenos en un Mac Studio, usando la longitud de contexto para inyectar muchos fragmentos a la vez.
- Evaluacion comparativa de cuantizaciones: servir el 3-bit junto al 4-bit, 6-bit y 8-bit en oMLX y medir KL/top-1 frente a BF16 para decidir el punto de equilibrio memoria-calidad antes de desplegar.
- Fine-tuning ligero experimental o LoRA sobre MLX: cargar esta cuantizacion como base de bajo consumo para pruebas de adaptacion a dominios concretos, con la advertencia de que conviene partir del 6-bit u 8-bit para resultados utiles.
- Generacion de borradores en decodificacion especulativa: usar el modelo como draft model de 2B en oMLX con MTP para acelerar un modelo mayor en Apple Silicon.

## Benchmarks y rendimiento

Comparativa interna de cuantizaciones Xylolabs sobre Qwen3.5-2B BF16 (`step=1024`). Las metricas son KL y agreement top-1 (%) frente a BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 |
| MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 |
| MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 |
| MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion en la informacion disponible. La model card upstream cita tablas de resultados del modelo base, pero no aparecen cifras en el extracto facilitado.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: ~0,9 GB de pesos para el 3-bit; sumando overhead de KV cache y activaciones, entre 1,5 y 3 GB segun longitud de contexto. Con 262.144 tokens de contexto el KV cache crece de forma significativa y puede dominar el consumo.
- GPU recomendadas: no aplica GPU CUDA; estos pesos son exclusivos de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; el formato no es compatible con RTX 4090 ni con GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` (`omlx serve --model-dir`), y cualquier wrapper basado en MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI (requieren safetensors en formato Hugging Face Transformers o GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B | 262.144 | 3-bit MLX, 0,897 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 262.144 | 4-bit MLX, 1,151 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 | 6-bit MLX, 1,602 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 262.144 | 8-bit MLX, 2,073 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-2B (base BF16) | 2B | 262.144 | BF16, ~4 GB | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

Frente al base BF16, el 3-bit sacrifica significativamente fidelidad (69,39 % de top-1 en held-out) a cambio de reducir el espacio de pesos en mas de 4x. Frente al 4-bit de la misma familia, gana ~0,25 GB de memoria pero baja de 86,12 % a 69,39 % en held-out top-1, una perdida desproporcionada.

## Limitaciones y advertencias

- Degradacion de calidad notable: 0,286883 de KL y 69,39 % de top-1 en held-out frente a 0,056776 y 86,12 % del 4-bit. El propio autor indica que el 3-bit es "for memory-limited use".
- Riesgo de alucinacion elevado por la cuantizacion agresiva en las proyecciones MLP; no recomendado para tareas factuales o de alta precision sin validacion.
- Exclusivo de Apple Silicon: los pesos MLX no se pueden cargar en CUDA, ROCm ni CPU generica; el despliegue en servidores NVIDIA exige recurrir al modelo base.
- Contexto efectivo inferior al nominal: aunque el base soporta 262.144 tokens, el KV cache a esa longitud es muy costoso en memoria unificada y la calidad en contextos largos con 3-bit no esta verificada.
- Soporte de vision, tool calling y agentes no documentado para esta cuantizacion; la model card upstream los atribuye al base en formato Transformers.
- Idiomas: la cuantizacion no declara lista de idiomas; el comportamiento multilingue degradado en 3-bit no esta medido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte para esta cuantizacion.
- Fecha de actualizacion del repo: 2026-12-28; 891 descargas y 0 likes, sin validacion comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (assets y referencia GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Benchmarks de la cuantizacion: BENCHMARKS.md dentro del repositorio de Hugging Face
