# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen

Qwen3.5-0.8B-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo base Qwen/Qwen3.5-0.8B, publicada por Xylolabs el 11 de diciembre de 2026. El modelo original es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba), de 0.8B parametros y 262.144 tokens de contexto nativo, disenado para prototipado, ajuste fino especifico de tarea e investigacion.

Esta variante aplica cuantizacion OBS/GPTQ sobre los pesos en formato MLX, orientada a ejecucion en Apple Silicon con memoria limitada: el archivo pesa 0,555 GB (por debajo de 4,5 bits por peso), frente a los 0,649 GB de la variante de 4 bits o los 1,025 GB de la de 8 bits. La relevancia practica radica en que permite ejecutar un modelo con atencion hibrida (Gated DeltaNet + Gated Attention) y ventana de 262.144 tokens en equipos con poca memoria unificada, a costa de una degradacion notable de la fidelidad respecto al modelo de referencia en BF16.

La model card reporta metricas de divergencia KL y coincidencia top-1 frente a la referencia PyTorch BF16, asi como un drafter MTP en 8 bits para decodificacion especulativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention (layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE; la model card menciona MoE en la descripcion generica de la familia Qwen3.5) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ, MLX); el repositorio hermano ofrece 4, 6 y 8 bits; tensores de vision en BF16 sin perdida |
| Idiomas soportados | no disponible en esta ficha; la familia Qwen3.5 declara soporte de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` (24 MB) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer causal con codificador de vision, con dimension oculta de 1024, 24 capas, embedding de tokens de 248.320 (con padding) y salida LM atada al embedding. La arquitectura alterna bloques de Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) y Gated Attention (8 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64), con FFN de dimension intermedia 3584. El modelo incluye MTP (multi-token prediction) entrenado con multiples pasos, lo que habilita decodificacion especulativa.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (unified vision-language foundation) y RL escalado en entornos de millones de agentes segun la model card de Qwen. La cuantizacion de esta ficha es una conversion de terceros (Xylolabs) sobre el checkpoint `2fc06364715b` mediante OBS/GPTQ a 3 bits; los 153 tensores multimodales de vision (`vision_tower.*`, 201 MB) se conservan en BF16 sin perdida, mientras que `embed_tokens` (atado) se cuantiza a 3 bits. Se anade un drafter MTP en 8 bits (29 tensores `language_model.mtp.*`) para oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento, codigo y matematicas segun las capacidades declaradas de la familia Qwen3.5 (la model card del modelo base menciona paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual).
- Capacidades de vision: el repositorio conserva el `vision_tower` en BF16, aunque la cuantizacion afecta al backbone de lenguaje.
- Decodificacion especulativa mediante MTP (`mtp_enabled = true` en oMLX >= 0.8.6rc1).
- Soporte de agentes y razonamiento multi-paso segun las capacidades declaradas de la familia Qwen3.5.
- Capacidades multilingues: la familia declara 201 idiomas y dialectos; la ficha del modelo cuantizado no detalla el subconjunto efectivo.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada para esta variante.

## Casos de uso

- Prototipado local en Apple Silicon: ejecucion de un modelo de 0.8B con 262.144 tokens de contexto en Macs con memoria unificada limitada, usando `mlx_lm.generate` o `omlx serve`, gracias a los 0,555 GB de pesos.
- Asistentes conversacionales de bajo consumo: despliegue de chat multi-turno en portatiles con GPU integrada, donde la ventana de contexto larga permite mantener historiales extensos sin truncar.
- Generacion de codigo asistida en el editor: el modelo base esta orientado a tareas de codigo y agentes; la variante de 3 bits sirve para autocompletado y explicaciones en entornos de desarrollo con recursos restringidos.
- Ajuste fino especifico de tarea: la model card del modelo base indica que su uso previsto incluye fine-tuning para tareas concretas; esta variante sirve como punto de partida de bajo coste en memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite medir el compromiso precision/memoria antes de elegir una variante en produccion.
- Investigacion sobre decodificacion especulativa: el drafter MTP en 8 bits permite experimentar con MTP en oMLX y medir aceleracion de inferencia en modelos pequenos.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto nativo, resumen y extraccion sobre documentos extensos en equipos sin GPU dedicada, aceptando la perdida de fidelidad de la cuantizacion a 3 bits.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia PyTorch BF16 (`eval_dtype=bf16`) en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512), con decodificacion greedy en `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.555 | 0.253661 | 72.81% | 0.315798 | 72.73% | 0.308041 | 71.06% | 5/7 |
| Xylolabs MLX 4-bit | 0.649 | 0.063224 | 84.99% | 0.072679 | 85.91% | 0.076980 | 84.23% | 5/7 |
| Xylolabs MLX 6-bit | 0.837 | 0.004380 | 95.99% | 0.005243 | 96.23% | 0.005338 | 95.71% | 5/7 |
| Xylolabs MLX 8-bit | 1.025 | 0.001146 | 97.89% | 0.001129 | 98.24% | 0.001219 | 97.89% | 5/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La model card del modelo base menciona una seccion de benchmarks de lenguaje, pero los datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: 0,555 GB de pesos en 3 bits; el repo completo ocupa 0,6 GB. Con overhead de KV cache para 262.144 tokens, el consumo real depende del backend y de la longitud efectiva de contexto.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); no es compatible directamente con CUDA sin reconversion.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y al menos 2-4 GB de memoria unificada disponibles; en GPUs NVIDIA consumer requeriria convertir a GGUF u otro formato.
- Opciones de despliegue: `mlx_lm.generate`, `mlx-lm` como libreria, `omlx serve` (con soporte de MTP en >= 0.8.6rc1). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio MLX concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-0.8B-MLX-3bit | 0.8B | 262.144 | MLX safetensors, 3 bits | apache-2.0 | 0.555 GB; top-1 72,81% en WikiText-2 |
| Xylolabs Qwen3.5-0.8B-MLX-4bit | 0.8B | 262.144 | MLX safetensors, 4 bits | apache-2.0 | 0.649 GB; top-1 84,99% |
| Xylolabs Qwen3.5-0.8B-MLX-8bit | 0.8B | 262.144 | MLX safetensors, 8 bits | apache-2.0 | 1.025 GB; top-1 97,89% |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | 262.144 | Transformers safetensors (BF16) | apache-2.0 | Referencia de fidelidad; compatible con Transformers, vLLM, SGLang, KTransformers |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de fidelidad: la cuantizacion a 3 bits reduce la coincidencia top-1 frente a BF16 al 72,81% en WikiText-2 y al 71,06% en prosa reservada, con KL de 0,25-0,32; es la variante menos fiel de la familia publicada por Xylolabs.
- La propia model card recomienda esta variante solo para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use").
- Riesgo de alucinacion: la divergencia KL elevada respecto a BF16 puede incrementar errores factuales y de formato en produccion.
- El modelo base esta declarado por Qwen para prototipado, fine-tuning especifico e investigacion, no necesariamente para produccion de alta exigencia.
- Idiomas: la ficha del cuantizado no detalla el subconjunto efectivo; la familia declara 201 idiomas, pero la cuantizacion agresiva puede degradar idiomas de baja representacion.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar los avisos del modelo base y del repositorio.
- La cuantizacion es de terceros (Xylolabs), no del equipo Qwen; los resultados de calidad dependen del algoritmo OBS/GPTQ aplicado.
- Compatibilidad limitada a MLX/Apple Silicon; no hay pesos GGUF ni soporte CUDA declarado en este repositorio.
- El recuento de parametros del repositorio figura como no verificado por Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
