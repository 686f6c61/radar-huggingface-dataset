# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Qwen3.5-4B-MLX-3bit es una cuantizacion a 3 bits en formato MLX affine del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El repositorio ocupa 2,3 GB y los pesos cuantizados pesan 2,248 GB con 4,28 bits por peso (bpw), obtenidos mediante cuantizacion OBS/GPTQ sobre el checkpoint BF16 del commit `851bf6e806ef` del modelo base.

El modelo base Qwen3.5-4B es un modelo causal con codificador de vision, de 4.000 millones de parametros, dimension oculta 2560 y 32 capas, que combina Gated DeltaNet (atencion lineal) con atencion con compuerta en un diseno hibrido. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000, y soporta 201 idiomas y dialectos segun la model card upstream.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con contexto muy largo en equipos Apple Silicon de gama consumer, a cambio de una perdida de fidelidad medible: la cuantizacion a 3 bits reduce la coincidencia top-1 con el BF16 al 85,72 % en WikiText-2, frente al 97,71 % de la variante de 8 bits. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 3-bit con grupo de 64; mapa de precision mixto (atencion y capas sensibles 4-bit/3-bit, MLP 3-bit, embeddings y LM head 6-bit, RMSNorms BF16); 4,28 bpw |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base); no se detallan en la ficha del cuantizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX affine), archivo `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida: 32 capas organizadas en bloques de 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE 64. La FFN tiene dimension intermedia 9216, la dimension oculta es 2560 y el vocabulario (embeddings y LM head, atados) es de 248.320 tokens. Se entreno con multi-step prediction (MTP) y fusion temprana multimodal, lo que le permite procesar texto e imagen con un codificador de vision integrado.

La cuantizacion de Xylolabs se aplico con OBS/GPTQ sobre el checkpoint BF16 y un mapa de precision por grupos de capas: atencion y capas tempranas/tardias sensibles en 4-bit/3-bit mixto, proyecciones MLP (gate/up/down_proj) en 3-bit, embeddings y LM head en 6-bit, y RMSNorms en BF16, todo con grupo de 64. La model card del cuantizado no detalla el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; la model card upstream menciona RL escalado en entornos de millones de agentes y entrenamiento asincrono, sin cifras concretas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento segun la familia Qwen3.5 (etiquetas think).
- Codigo y matematicas, con rendimiento evaluado por el autor del modelo base en benchmarks de lenguaje (grafica publicada, sin cifras en texto).
- Vision: el modelo base incluye codificador de vision y fusion temprana multimodal; la cuantizacion MLX conserva la arquitectura, aunque no se documenta verificacion especifica de la rama de vision tras cuantizar.
- Soporte de tool calling / function calling y uso en agentes multi-paso, segun las capacidades declaradas del modelo base.
- Capacidades multilingues: 201 idiomas y dialectos en el modelo base.
- Contexto largo: 262.144 tokens nativos, extensible a 1.010.000.
- Inferencia en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un Mac con 8-16 GB de memoria unificada, aprovechando los 2,248 GB de pesos para dejar espacio al KV cache de contexto largo.
- Procesamiento de documentos extensos: analisis de contratos, informes o libros completos gracias al contexto nativo de 262.144 tokens, con la advertencia de que la fidelidad a 3 bits es menor (85,72 % top-1 en WikiText-2).
- Generacion de codigo asistida en local: integracion en editores o scripts CLI via `mlx-lm` para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Prototipado de agentes y tool calling en estaciones de trabajo Apple: el soporte de function calling del modelo base permite probar flujos multi-paso localmente antes de desplegar en servidor.
- Chat multilingue: atencion en 201 idiomas y dialectos para aplicaciones de soporte o traduccion en local, sujeto a la perdida de precision de la cuantizacion.
- Evaluacion comparativa de cuantizaciones: usar esta variante junto a las de 4, 6 y 8 bits del mismo autor para medir el compromiso entre memoria y calidad (KL y top-1) en un pipeline propio.
- Inferencia offline en entornos sin GPU: portatiles Apple Silicon sin acceso a CUDA pueden servir el modelo como backend de texto para tareas de resumen y clasificacion.

## Benchmarks y rendimiento

Datos publicados por el autor del cuantizado (divergencia KL y coincidencia top-1 frente a Qwen/Qwen3.5-4B BF16, `step=1024`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,470 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,577 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,416 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,248 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion; la model card upstream solo enlaza una grafica de resultados del modelo base sin cifras en texto.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,248 GB de pesos; con overhead de runtime y KV cache, se recomienda al menos 6-8 GB de memoria unificada para contextos moderados. Para contextos cercanos a 262.144 tokens el KV cache crece de forma significativa y puede requerir 16 GB o mas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 8 GB o superior para uso basico; en GPUs NVIDIA no se puede usar directamente el formato MLX.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`); no disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B | 262.144 (ext. 1.010.000) | MLX affine 3-bit, 2,248 GB | Apache 2.0 | Top-1 85,72 % vs BF16 |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (ext. 1.010.000) | MLX affine 4-bit, 2,416 GB | Apache 2.0 | Top-1 89,99 % vs BF16 |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (ext. 1.010.000) | MLX affine 8-bit, 4,470 GB | Apache 2.0 | Top-1 97,71 % vs BF16 |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (ext. 1.010.000) | safetensors BF16 | Apache 2.0 | Referencia de calidad |

No se dispone de datos en la informacion proporcionada sobre modelos de otros autores comparables en formato MLX 3-bit.

## Limitaciones y advertencias

- Perdida de calidad notable: la coincidencia top-1 con el BF16 baja al 85,72 % en WikiText-2 y 85,25 % en held-out; la KL de 0,095749 es dos ordenes de magnitud superior a la de 8 bits. No recomendada para tareas sensibles a fidelidad.
- La model card indica explicitamente que la variante 3-bit es "for memory-limited use" (uso con memoria limitada).
- Riesgo de alucinacion incrementado por la cuantizacion agresiva, especialmente en razonamiento largo y contexto extenso.
- Formato exclusivo MLX: no se puede cargar en vLLM, TGI, llama.cpp ni Ollama sin conversion; limita el despliegue a Apple Silicon.
- No se documenta verificacion especifica del codificador de vision tras la cuantizacion; el uso multimodal debe validarse.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos; el modelo base tambien es Apache 2.0.
- Idiomas: aunque el modelo base declara 201 idiomas, no hay evaluacion multilingue publicada para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
